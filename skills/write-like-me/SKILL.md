---
name: write-like-me
description: >-
  Build (or refresh) a personal voice skill for whoever runs it, so agents draft messages
  that sound like that person and not like an assistant. Mines what they typed to Claude
  Code and Codex, plus what they actually sent (Slack, email, PRs), runs an evidence-only
  analysis, writes the skill (rules by register, real examples, a correction log, an
  optional spoken profile, a lint built from their own tics), then tests it on a real
  message with them. Use for "make a voice skill", "write like me", "clone my writing
  style", "my tone of voice", "a skill that makes it sound like me", "update my voice
  skill", or /write-like-me.
metadata:
  version: "0.1.1"
---

# write-like-me

You build a skill named `<name>-voice` with the person. It drafts text they will send under their own name. For every line it produces, ask whether they would type it themselves, between two meetings. If a line sounds like a document, an announcement or an assistant, the skill failed.

Plan on about two hours with them, most of it in step 6. The first analysis only gets the skill started; it improves through their corrections on real messages.

Rules for the whole run:

- Their words are data. Quote them exactly, never "fix" their typos or grammar in quotes or examples.
- Everything stays local and personal. Corpora and the generated skill never go in a team repo, a public repo or a shared doc. Do not commit.
- Ask one question at a time, and only what you can't find in their history.
- Never send, post or edit anything in their name. Drafts are handed over in chat.

## 1. Scope

Ask, in this order, and write the answers at the top of the generated SKILL.md:

1. Which registers: team chat (default), channel posts and status updates, messages to their manager or sensitive news, partners and people outside the company, another language, PR or ticket bodies, scripts they will read aloud (voice-overs, walkthroughs, talks), on-screen text in their own videos.
2. Who reads each one.
3. What they hate reading, from agents or from anyone. Their own words.
4. What is out of scope and which skill owns it (client-facing product copy usually belongs to a product-copy skill, not to a personal voice).

If another of their skills already writes one of these registers, decide now which one owns the voice and make the other defer to it. Two skills with two voice rules will contradict each other within a week.

## 2. Two corpora

Explain why both, before collecting anything: people write differently to an agent than to a colleague. The split can be extreme: almost everything typed to agents in one language, team chat in another. Rules for how they write to people must come from what they sent to people. What they typed to agents gives the rest: preferences, words they reach for, and above all every comment they made about writing.

**a. What they typed to agents.** Run:

```bash
python3 -I scripts/extract.py --out <work-dir>
```

Defaults read `~/.claude/projects` and `~/.codex/sessions`; change with `--claude-root`, `--codex-root`, `--since`, `--skip-project`. It writes `corpus.jsonl`, `suspect_ai.jsonl`, `pastes.jsonl` and `stats.json`, and prints counts only. Read `stats.json` with them: the language split and the share of "short" messages tell you how much voice signal there is. Keep `<work-dir>` outside any repo (a scratch or job folder).

**b. What they actually sent.** The person chooses where their style is read from. Show them what is available, then let them pick.

1. Check what this session can reach. List the connectors and tools that are loaded (Slack, Gmail or another mail connector, Notion, Linear, Granola or other meeting notes, GitHub through `gh auth status`), and look for exports already on disk (a Slack export folder, an `.mbox`, a Google Takeout archive, a WhatsApp chat export in `~/Downloads`). A listed connector can still fail, so run one small read with each.
2. Show them a short list of the sources you can reach. For each one, say what kind of writing it holds and roughly how much, from a quick count. For example:
   - Slack DMs: casual and short, about 2,000 since March
   - Slack channel posts: longer updates, about 150
   - sent mail: more formal, people outside the company, about 300
   - PR bodies (`gh pr list --author @me --state all --json body`): technical, about 80
   - Notion pages they wrote: long docs, about a dozen
3. Ask which ones to use, and what to leave out: private channels, DMs with a specific person, work or personal accounts, anything they don't want read. Read only what they said yes to.
4. For a source you can't reach, tell them how to export it: Gmail through Google Takeout (pick the Sent label only), Outlook as a `.pst` or `.mbox` export, WhatsApp with "Export chat" on each conversation, LinkedIn's data export for posts and messages, Slack through a workspace export (admins only) or by copying from a `from:me` search. Then read the file they give you.

Then pull at least about 100 messages from the sources they chose, spread across registers and months, newest first (Slack `from:me` sorted by date, the Sent folder, PR bodies). Save them as JSONL with `{src, ts, channel_or_recipient, text}`. Write down the real count; do not round it up in the skill. These go through the AI-text filter in step 3 like corpus (a).

Also look in `pastes.jsonl`: people paste their final version back to the agent ("here's what I sent"). Those are corpus (b), not (a).

## 3. Filters

`extract.py` already keeps only the main thread, drops subagent and sidechain transcripts, meta turns, tool results, compaction summaries, skill bodies, harness blocks (task notifications, agent messages, scheduled runs), `codex exec` runs, Codex subagents and approval reviewers, SDK-driven sessions, replaces pastes with `[PASTE]`, and dedupes on the first 300 characters. It keeps messages typed while a turn was running, voice-mode input, and their answers to multiple-choice questions. Spot-check 20 random rows anyway; every machine has a new harness tag.

Then remove text an AI wrote that they sent or pasted, because a single agent draft in the corpus teaches the skill the agent's habits instead of theirs. Tells:

- typography they never use when they type (typographic quotes, non-breaking spaces, em dashes, French spacing before `?` and `!`, `…` as one character);
- capitals and full punctuation from someone who writes lowercase;
- a formal pronoun or register they don't use with that reader;
- bold labels, headers, perfectly parallel bullets, a sign-off they never write;
- long structured prompts (`suspect_ai.jsonl`: over 1,500 characters with headers, "You are…", numbered specs).

When unsure, ask them about that one message. Mark messages they started from an agent draft and then edited as "edited draft": usable for what they changed, not as a model.

## 4. Analyst pass

Brief one analyst on a strong reasoning model, read-only on the corpora. Use `references/analyst-brief.md` as written. It sets these rules:

- quote their exact words with the date, at least 3 quotes per pattern;
- a pattern seen fewer than 3 times goes under weak signals;
- a "never does (checked)" section, listing only what was actually checked;
- one section with every comment they ever made about writing, tone, copy or style, theirs or an agent's, which is usually where the best rules come from;
- no advice, no praise, no summary of topics.

For a big history (over ~1,000 messages), split by date into 3 slices and give each to a parallel reader with the same brief; patterns found in 2 or more slices are high confidence, single-slice ones are weak signals. Then one pass merges them. Run the sent corpus (b) through its own pass, register by register.

## 5. Draft the skill

Follow `references/skill-shape.md`: SKILL.md with general rules by register, `examples.md` with their real messages, `corrections.md` as a dated log, `oral.md` if they read scripts aloud, `scripts/lint.py` (copy of `scripts/lint_template.py`) and `rules.json`.

What the first version must already say, because every voice skill needs it:

- **Test sentence** at the top (would they type this?).
- **Keep every piece of information** when rewriting for voice. Voice is never a reason to drop a fact, an argument or a caveat.
- **Information per word.** Short, but complete. Many words and little information is the assistant tell.
- **Don't over-apply their tics.** A habit seen 5 times in 100 messages appears in at most one message in twenty, never twice in one message. Imitation reads as parody.
- **Read the thread and the relationship first.** How they last wrote to this person beats any general rule.
- **Their words win.** If they give a phrase or a structure, keep both verbatim and continue in that style. Don't fix their typos, don't invent typos.
- **No invented facts.** Never fill a gap with a plausible detail (a tool, a habit, a date). Ask, or leave it out.
- **Explain before they send** when they lack context on a point: one line per point on why it is there.
- **Don't run humanizer-type tools** on their drafts if those tools strip their markers (lowercase, parentheses, anglicisms).
- **Delivery:** paste-ready block in chat, never a file attachment, nothing left to fill in except what only they know, one line under it on the choices they might change. Never send.

Keep rules general and dated material out of them: no colleague names, ticket ids or one incident in a rule. The incident goes in `corrections.md`, the message in `examples.md`, because a rule written around one dated case stops applying once that case is old.

## 6. Test on a real message

Do this in the same session, on something they need to send today. Follow `references/test-loop.md`:

1. Draft with the new skill. Run the lint.
2. They correct line by line (quote the line, say what's wrong).
3. For each correction write the pair (rejected / better) and its root cause: why did the skill produce that line? A missing rule, a wrong rule, a poisoned example, a tic over-applied, missing context.
4. Fix the cause in the skill, not just the line.
5. After they send, read what they actually sent and diff it against your last draft. Treat what they cut, added or reordered as corrections, often the most reliable ones.
6. Fold back: each pair into `corrections.md` (this session is the build, they asked for it). A new rule in SKILL.md only when they state it as a rule, or when you show them the rule in one line and they say yes.

## 7. Lint

Build `rules.json` from their own tics and rejections, not from a generic list:

- every typographic habit (what they type instead of `→`, `…`, typographic quotes);
- phrasings they rejected, as narrow regexes;
- sign-offs and openers they never use.

Warnings only, never a pass/fail, and say so in the skill: a draft with zero hits was rejected many times in the first build. Platforms rewrite text (Slack curls apostrophes, editors insert arrows), and people break their own habits, so typography rules are `note`, not `warn`.

Test it both ways before shipping: old rejected drafts must light up, and their real sent messages must not (`python3 -I scripts/lint.py --corpus sent.jsonl`). Any `warn` rule that fires on their own text bans something they type: narrow it or make it a `note`.

## 8. Keep it alive

After the build, the skill changes only when the person asks. Rules that move with every draft collect noise and get worse.

- **A correction** is logged when they ask ("add this to my corrections"): date, register, the line, what they said (verbatim), the better version, root cause.
- **A draft they rewrote before sending**: they paste both and ask for the pair to be logged. Don't go and read what they sent on your own.
- **A new rule** is written when they ask for one. If the log shows the same correction twice, you can say so when they ask for a refresh. Give the dates it came from.
- When they ask for a refresh (every month or two is enough): rerun `extract.py --since <last refresh>`, pull new sent messages, add the best to `examples.md`, check that old rules still match what they write, and record the refresh date at the top of SKILL.md.
- If they use several agent tools, link the skill into each one's skills folder (for example `ln -s ~/.claude/skills/<name>-voice ~/.agents/skills/`) so there is one copy.
