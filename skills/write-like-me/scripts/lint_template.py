#!/usr/bin/env python3
"""Flag the tics this person never types. Warnings only: always exits 0.

Copy this file into the generated skill as scripts/lint.py. The rules live in the skill's own
rules.json (default: ../rules.json next to this script), never in this file.

Usage:
  python3 -I lint.py [--rules rules.json] [--register NAME] [draft.txt | -]
  python3 -I lint.py --corpus sent.jsonl      # how often each rule fires on their REAL messages

rules.json:
  {"rules": [
    {"id": "em-dash", "pattern": "[\\u2014\\u2013]", "message": "em/en dash: use ' - ' or a comma",
     "level": "warn", "registers": ["chat", "post"], "source": "2025-03-02 correction"}
  ]}
  level: "warn" (they rejected it) or "note" (they rarely do it; check, don't force).
  registers: optional; the rule only runs when --register is one of them.
  flags: optional string of re flags, e.g. "i".
  max: optional; the rule only fires when the pattern occurs more than `max` times in the whole
       draft. Use it for real habits that turn into parody when repeated ({"max": 1}).

--corpus reads JSONL ({"text": ...} per line) or plain text (one message per blank-line block).
A rule that fires on their real messages bans something they actually type: narrow it or make it a note.
"""

import argparse
import json
import os
import re
import sys

FLAGS = {"i": re.I, "m": re.M, "s": re.S}


def load_rules(path):
    with open(path) as fh:
        data = json.load(fh)
    rules = []
    for r in data.get("rules", []):
        flags = 0
        for ch in r.get("flags", ""):
            flags |= FLAGS.get(ch, 0)
        rules.append({**r, "re": re.compile(r["pattern"], flags), "level": r.get("level", "warn")})
    return rules


def applies(rule, register):
    regs = rule.get("registers")
    return not regs or register is None or register in regs


def lint(text, rules, register):
    hits = []
    lines = text.splitlines()
    for rule in rules:
        if not applies(rule, register):
            continue
        found = [(n, m.start() + 1, line.strip()) for n, line in enumerate(lines, 1) for m in rule["re"].finditer(line)]
        if "max" in rule:
            if len(found) > rule["max"]:
                n, col, line = found[rule["max"]]
                hits.append((n, col, {**rule, "message": f"{rule['message']} ({len(found)} times, max {rule['max']})"}, line))
            continue
        hits.extend((n, col, rule, line) for n, col, line in found)
    hits.sort(key=lambda h: (h[0], h[1]))
    return hits


def read_messages(path):
    with open(path, errors="ignore") as fh:
        raw = fh.read()
    lines = raw.splitlines()
    if lines and lines[0].lstrip().startswith("{"):
        out = []
        for line in lines:
            try:
                out.append(json.loads(line).get("text", ""))
            except json.JSONDecodeError:
                continue
        return out
    return [b for b in re.split(r"\n\s*\n", raw) if b.strip()]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", default="-")
    ap.add_argument("--rules", default=os.path.join(here, "..", "rules.json"))
    ap.add_argument("--register", help="only run rules tagged for this register")
    ap.add_argument("--corpus", help="report per-rule hit counts on real sent messages")
    args = ap.parse_args()

    if not os.path.exists(args.rules):
        print(f"no rules file at {args.rules}", file=sys.stderr)
        return 0
    rules = load_rules(args.rules)

    if args.corpus:
        msgs = read_messages(args.corpus)
        print(f"{len(msgs)} real messages")
        for rule in rules:
            if not applies(rule, args.register):
                continue
            fired = sum(1 for m in msgs if len(rule["re"].findall(m)) > rule.get("max", 0))
            mark = "  <- fires on their own text: narrow it or make it a note" if fired and rule["level"] == "warn" else ""
            print(f"{fired:4d}  {rule['level']:4s}  {rule['id']}{mark}")
        return 0

    text = sys.stdin.read() if args.file == "-" else open(args.file).read()
    hits = lint(text, rules, args.register)
    for n, col, rule, line in hits:
        print(f"{n}:{col}: {rule['level']}: {rule['id']}: {rule['message']}: {line[:90]}")
    warns = sum(1 for h in hits if h[2]["level"] == "warn")
    print(f"{warns} warning(s), {len(hits) - warns} note(s). A clean lint is not a pass: reread for register, density and framing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
