#!/usr/bin/env python3
"""Pull the messages a person typed themselves out of their Claude Code and Codex history.

Usage:
  python3 -I extract.py --out DIR [--claude-root PATH] [--codex-root PATH]
                        [--since YYYY-MM-DD] [--skip-project TEXT ...]
                        [--long-chars 1500] [--no-claude] [--no-codex]

Writes into DIR:
  corpus.jsonl       what they typed: {src, kind, ts, project, lang, chars, text}
                     kind: typed | queued (typed while a turn ran) | command-args | spoken (voice mode) | answer
  suspect_ai.jsonl   long structured prompts that were probably written by an AI (not used for voice)
  pastes.jsonl       pasted blocks cut out of their messages (may hold text they really sent; review by hand)
  stats.json         counts per source, per skip reason, language split, lengths

Prints counts only, never message text. Python 3 standard library only.
"""

import argparse
import collections
import json
import os
import re
import statistics
import sys

# Text that the harness, a skill or a tool injected into a "user" turn. Never the person's words.
INJECTED_PREFIXES = (
    "<local-command",
    "<task-notification",
    "<system-reminder",
    "<user-prompt-submit-hook",
    "<side-sessions",
    "<user_shell_command",
    "<environment_context",
    "<permissions",
    "<INSTRUCTIONS",
    "<user_instructions",
    "<turn_aborted",
    "<artifact-content",
    "<tools-used-before-summary",
    "Caveat:",
    "[Request interrupted",
    "# AGENTS.md",
    "This session is being continued",
    "[Artifact comment sent",
    "Base directory for this skill",
    "The following is the Codex agent history",
    "(The JSON line above",
)
PASTE_TAG = re.compile(r"<pasted_content[^>]*>(.*?)</pasted_content[^>]*>", re.S)
REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
COMMAND = re.compile(r"<command-name>(.*?)</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
HEADER = re.compile(r"^\s{0,3}#{1,4}\s", re.M)
NUMBERED = re.compile(r"^\s*\d+[.)]\s", re.M)
LEADING_BLOCK = re.compile(r"\s*<(?!pasted_content)([a-zA-Z][\w-]*)\b[^>]*>(.*?)</\1>", re.S)
LEADING_TAG = re.compile(r"\s*<(?!pasted_content)[a-zA-Z][\w-]*\b[^>]*>")
SPOKEN_INPUT = re.compile(r"<input>(.*?)</input>", re.S)
AI_OPENERS = re.compile(r"\b(you are (a|an|the)\b|context\s*&\s*objective|# ?mission|your task is)", re.I)

STOPWORDS = {
    "en": "the and is are to of it that this you i we for with not but on in what so just can be do my me",
    "fr": "le la les et est un une des du que qui pas pour dans sur avec ce ça je tu on nous mais c'est il elle",
    "es": "el la los las y es un una que de en por para con no pero lo se mi yo",
    "de": "der die das und ist nicht ein eine ich du wir mit auf für aber zu den dem",
    "it": "il lo la gli e è un una che di per con non ma sono io noi questo",
    "pt": "o a os as e é um uma que de para com não mas eu nós isso",
}
STOP = {lang: set(words.split()) for lang, words in STOPWORDS.items()}
WORD = re.compile(r"[a-zà-ÿ']+", re.I)


def guess_lang(text):
    counts = collections.Counter()
    for w in WORD.findall(text.lower()):
        for lang, words in STOP.items():
            if w in words:
                counts[lang] += 1
    total = sum(counts.values())
    if total < 3:
        return "short"
    (top, n1), *rest = counts.most_common(2) + [(None, 0)]
    n2 = rest[0][1]
    if n2 >= 0.3 * total:
        return "mixed"
    return top


def looks_ai_written(text, long_chars):
    """Long structured prompts are usually written by an AI and pasted in. Flag, do not use."""
    if len(text) < long_chars:
        return None
    if HEADER.search(text):
        return "markdown headers"
    if AI_OPENERS.search(text):
        return "prompt opener"
    if len(NUMBERED.findall(text)) >= 5:
        return "numbered spec"
    return None


class Corpus:
    def __init__(self, args):
        self.args = args
        self.stats = collections.Counter()
        self.seen = set()
        self.rows, self.suspect, self.pastes = [], [], []

    def add(self, src, kind, ts, project, raw):
        if self.args.since and ts and ts[:10] < self.args.since:
            self.stats[f"{src}:skip:before_since"] += 1
            return
        text = REMINDER.sub("", raw).strip()
        if not text:
            return
        if text.startswith("<command-") or "<command-name>" in text[:200]:
            name = COMMAND.search(text)
            args = COMMAND_ARGS.search(text)
            text = (args.group(1).strip() if args else "")
            self.stats[f"{src}:command:{'with_args' if text else 'bare'}"] += 1
            if not text:
                return
            kind = "command-args"
            if name:
                text = f"{name.group(1).strip()} {text}"
        # Harness blocks such as <agent-message>, <scheduled-task>, <bash-stdout> wrap text the
        # person did not type. Two are worth keeping: voice-mode input (their spoken words) and
        # their answers to an agent's multiple-choice question.
        while True:
            m = LEADING_BLOCK.match(text)
            if not m:
                break
            tag, inner = m.group(1), m.group(2)
            if tag == "realtime_delegation":
                for said in SPOKEN_INPUT.findall(inner):
                    self.add(src, "spoken", ts, project, said)
            elif tag.endswith("question_reply"):
                try:
                    for item in json.loads(inner.strip()):
                        if isinstance(item, dict) and isinstance(item.get("answer"), str):
                            self.add(src, "answer", ts, project, item["answer"])
                except (json.JSONDecodeError, TypeError):
                    pass
            self.stats[f"{src}:stripped:{tag}"] += 1
            text = text[m.end():].strip()
        if not text:
            return
        if LEADING_TAG.match(text) or text.startswith(INJECTED_PREFIXES):
            self.stats[f"{src}:skip:injected"] += 1
            return
        for m in PASTE_TAG.finditer(text):
            self.pastes.append({"src": src, "ts": ts, "project": project, "text": m.group(1).strip()})
        text = PASTE_TAG.sub("[PASTE]", text).strip()
        key = re.sub(r"\s+", " ", text)[:300]
        if key in self.seen:
            self.stats[f"{src}:skip:duplicate"] += 1
            return
        self.seen.add(key)
        row = {"src": src, "kind": kind, "ts": ts, "project": project, "chars": len(text), "text": text}
        reason = looks_ai_written(text, self.args.long_chars)
        if reason:
            row["reason"] = reason
            self.suspect.append(row)
            self.stats[f"{src}:suspect_ai"] += 1
            return
        row["lang"] = guess_lang(text)
        self.rows.append(row)
        self.stats[f"{src}:kept:{kind}"] += 1


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        if any(isinstance(c, dict) and c.get("type") == "tool_result" for c in content):
            return None
        return "\n".join(c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text")
    return None


def read_claude(root, corpus, skip_projects):
    for dirpath, dirnames, filenames in os.walk(root):
        # Subagent transcripts live in their own folder: never the person.
        dirnames[:] = [d for d in dirnames if d != "subagents"]
        project = os.path.relpath(dirpath, root).split(os.sep)[0]
        for name in filenames:
            if not name.endswith(".jsonl"):
                continue
            if any(s in project for s in skip_projects):
                corpus.stats["claude:skip:project"] += 1
                continue
            corpus.stats["claude:files"] += 1
            with open(os.path.join(dirpath, name), errors="ignore") as fh:
                for line in fh:
                    if '"user"' not in line and "queued_command" not in line:
                        continue
                    try:
                        o = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    ts = o.get("timestamp", "")
                    att = o.get("attachment") or {}
                    if att.get("type") == "queued_command" and isinstance(att.get("prompt"), str):
                        # Typed while a turn was running. Easy to miss, often the most candid lines.
                        corpus.add("claude", "queued", ts, project, att["prompt"])
                        continue
                    if o.get("type") != "user":
                        continue
                    if o.get("isSidechain") or o.get("isMeta") or o.get("isCompactSummary"):
                        corpus.stats["claude:skip:sidechain_meta_summary"] += 1
                        continue
                    if o.get("userType") not in (None, "external"):
                        corpus.stats["claude:skip:not_human"] += 1
                        continue
                    entry = str(o.get("entrypoint") or "")
                    if entry.startswith("sdk"):
                        # Automation driving Claude Code through the SDK, not a person typing.
                        corpus.stats["claude:skip:sdk"] += 1
                        continue
                    text = text_of((o.get("message") or {}).get("content"))
                    if text is None:
                        corpus.stats["claude:skip:tool_result"] += 1
                        continue
                    corpus.add("claude", "typed", ts, project, text)


def read_codex(root, corpus, skip_projects):
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            if not name.endswith(".jsonl"):
                continue
            with open(os.path.join(dirpath, name), errors="ignore") as fh:
                try:
                    meta = json.loads(fh.readline()).get("payload", {})
                except json.JSONDecodeError:
                    corpus.stats["codex:skip:unreadable"] += 1
                    continue
                source = meta.get("source")
                # Keep threads a person opened (Desktop/IDE or interactive CLI).
                # Drop `codex exec` runs, subagents and approval reviewers.
                if isinstance(source, dict) or source not in ("vscode", "cli") or meta.get("originator") == "codex_exec":
                    corpus.stats[f"codex:skip:source:{'subagent' if isinstance(source, dict) else source}"] += 1
                    continue
                project = os.path.basename(meta.get("cwd", "") or "") or "?"
                if any(s in project for s in skip_projects):
                    corpus.stats["codex:skip:project"] += 1
                    continue
                corpus.stats["codex:files"] += 1
                for line in fh:
                    if '"role":"user"' not in line.replace(" ", ""):
                        continue
                    try:
                        o = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    p = o.get("payload", {})
                    if o.get("type") != "response_item" or p.get("type") != "message" or p.get("role") != "user":
                        continue
                    text = "\n".join(c.get("text", "") for c in p.get("content", []) if c.get("type") == "input_text")
                    corpus.add("codex", "typed", o.get("timestamp", ""), project, text)


def main():
    home = os.path.expanduser("~")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--claude-root", default=os.path.join(home, ".claude", "projects"))
    ap.add_argument("--codex-root", default=os.path.join(home, ".codex", "sessions"))
    ap.add_argument("--since", help="only messages on or after this date (YYYY-MM-DD)")
    ap.add_argument("--skip-project", action="append", default=[], help="skip projects whose folder name contains this (repeatable)")
    ap.add_argument("--long-chars", type=int, default=1500, help="length above which a structured prompt is treated as AI-written")
    ap.add_argument("--no-claude", action="store_true")
    ap.add_argument("--no-codex", action="store_true")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    corpus = Corpus(args)
    if not args.no_claude and os.path.isdir(args.claude_root):
        read_claude(args.claude_root, corpus, args.skip_project)
    if not args.no_codex and os.path.isdir(args.codex_root):
        read_codex(args.codex_root, corpus, args.skip_project)

    for rows, name in ((corpus.rows, "corpus.jsonl"), (corpus.suspect, "suspect_ai.jsonl"), (corpus.pastes, "pastes.jsonl")):
        rows.sort(key=lambda r: r["ts"])
        with open(os.path.join(args.out, name), "w") as out:
            for r in rows:
                out.write(json.dumps(r, ensure_ascii=False) + "\n")

    lengths = [r["chars"] for r in corpus.rows]
    langs = collections.Counter(r["lang"] for r in corpus.rows)
    by_src = collections.Counter(r["src"] for r in corpus.rows)
    summary = {
        "kept": len(corpus.rows),
        "kept_by_source": dict(by_src),
        "suspect_ai": len(corpus.suspect),
        "pastes": len(corpus.pastes),
        "language_share_pct": {k: round(100 * v / max(1, len(corpus.rows)), 1) for k, v in langs.most_common()},
        "median_chars": statistics.median(lengths) if lengths else 0,
        "first_ts": corpus.rows[0]["ts"] if corpus.rows else None,
        "last_ts": corpus.rows[-1]["ts"] if corpus.rows else None,
        "counters": dict(sorted(corpus.stats.items())),
    }
    with open(os.path.join(args.out, "stats.json"), "w") as out:
        json.dump(summary, out, indent=2, ensure_ascii=False)
    print(json.dumps({k: v for k, v in summary.items() if k != "counters"}, indent=2, ensure_ascii=False))
    print(f"details: {os.path.join(args.out, 'stats.json')}", file=sys.stderr)


if __name__ == "__main__":
    main()
