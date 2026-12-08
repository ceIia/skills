# Shape of the generated skill

```text
~/.claude/skills/<name>-voice/
  SKILL.md          general rules by register. No names, no dates, no single incidents.
  examples.md       their real messages, by register. Models beat rules.
  corrections.md    dated log of every correction, with root cause.
  oral.md           optional: how they speak, for scripts they read aloud.
  rules.json        lint rules built from their tics.
  scripts/
    lint.py         copy of write-like-me/scripts/lint_template.py
    extract.py      copy of write-like-me/scripts/extract.py, for refreshes
```

Personal: keep it in the user skills folder, never in a project repo.

Everything below in `<angle brackets>` is to fill. Examples marked "illustration" are invented.

## SKILL.md

```markdown
---
name: <name>-voice
description: >-
  Write text <Name> sends under their own name, the way they write it: <registers in scope>.
  Use when drafting <...>, when they say "<their phrases: 'in my style', 'make it sound like
  me', ...>", or /<name>-voice. Not for <out of scope> (<owning skill>). Personal.
---

# <Name>'s voice

Built <date> from <N> messages they sent (<sources, months>) and <M> messages they typed to
agents. Last refresh: <date>. Real messages: examples.md. Corrections: corrections.md.

The test for any line: would they type this themselves, between two meetings?

## Before drafting
- Read the thread and the last messages between them and this reader.
- Load examples.md for the register. Copy the shape of a real message, not its words.
- If they gave you words or a structure, keep both.

## Every register
<rules true everywhere: information kept, density, no invented facts, tic frequency,
 typography they really type, what they reject. One line each, with the reason when it
 isn't obvious.>

## <Register 1: default, e.g. team chat>
<openers, closers, sentence shape, vocabulary, lists, references, emoji, pronoun>

## <Register 2 ...>
...

## Delivering a draft
- Run `python3 -I scripts/lint.py <file>`. Warnings only. A clean lint is not a pass.
- Paste-ready block in chat. One line under it on choices they might change.
- If they lack context on a point, one line per point on why it is there.
- Never send.

## Keeping it current
This skill never edits itself. To improve it, ask:
- "add this to my corrections" after rejecting a line, or paste a draft and what you sent;
- "make that a rule" when the same correction keeps coming back;
- "refresh my voice skill" every month or two (`scripts/extract.py --since <date>` plus new sent messages).
```

Rules that age well say what to do and why, in general terms. "Pushback ends as a question, because a flat statement reads as blame" ages well. "In the message to <colleague> about <ticket>, don't say X" does not: that goes in `corrections.md`.

## examples.md

Real messages only, verbatim (typos included), grouped by register, newest first. 10 to 30 in total. For each:

```markdown
### <register> · <date> · <reader type, e.g. "colleague, thread reply">
> <the message, verbatim>

Why it's a model: <one line: the shape worth copying>.
Provenance: typed by them | edited from an agent draft (say what they changed)
```

Remove or mask personal data of third parties (client emails, phone numbers). Mark any message that started as an agent draft; never use one unmarked.

## corrections.md

Newest first. One entry per correction round:

```markdown
## <YYYY-MM-DD> · <register> · <what was drafted>
- rejected: "<line>"
  said: "<their words, verbatim>"
  better: "<their version or direction>"
  cause: <poisoned example | missing rule | rule too broad | tic over-applied | missing context | lost information>
  status: logged | rule (SKILL.md § <section>) | lint (<rule id>)
```

A rule is written when the person asks for one. When it is, update `status` on the entries it came from.

## oral.md (if they read scripts aloud)

Spoken voice is a different register from written voice. Build it from a recording, not from their messages:

1. Transcribe a real take (any local speech-to-text works; keep the model path in this file).
2. Put the script they were given and what they actually said side by side.
3. Record: what they cut (numbers, long lists), what they added (the why, context), their connectors and openers, fillers to leave for them (never write their fillers into the script), sentence length, words per second, how far ahead of or behind the picture they ran.
4. Turn that into rules: sentence length, how many list items and numbers per part, how much of each block to fill (leave breathing room), how parts are linked, how to open and close, the pronoun for spoken scripts.
5. After every new take, repeat 1 to 3 and log the diff in `corrections.md`.

## rules.json

Each rule comes from their corrections or a "never does (checked)" finding, and is checked against their real messages before it ships.

```json
{
  "rules": [
    {"id": "em-dash", "pattern": "[\u2014\u2013]", "level": "warn",
     "message": "em/en dash: they type ' - ' or a comma", "source": "illustration"},
    {"id": "typo-quotes", "pattern": "[\u201c\u201d]", "level": "note",
     "message": "typographic quotes: they type straight ones, but the chat app may convert them", "source": "illustration"},
    {"id": "sign-off", "pattern": "\\b(best regards|let me know if you have any questions)\\b", "flags": "i",
     "level": "warn", "registers": ["chat"], "message": "sign-off they never use", "source": "illustration"}
  ]
}
```

`warn`: they rejected it, or it never appears in their sent messages and they said so. `note`: rare in their text but not wrong, or something the platform may insert.
