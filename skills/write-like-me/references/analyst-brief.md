# Analyst brief

Give this to one analyst on a strong reasoning model, in the work folder, read-only on the corpora. Replace `<NAME>`, `<GOAL REGISTERS>` and the file names. It runs 15 to 30 minutes. Run it in the background while you collect the sent corpus.

The rules are the method. Do not soften them: without "at least 3 quotes" and "no advice", analysts produce a style guide made of their own taste.

---

## Brief A: what they typed to agents (`corpus.jsonl`)

```text
You analyse how one person, <NAME>, writes. Input: `corpus.jsonl` in this folder. One JSON
object per line: `src` (claude or codex), `kind`, `ts`, `project`, `lang`, `text`. Each `text`
is a message <NAME> typed to an AI agent. `kind` is typed, queued (typed while the agent was
working), command-args, spoken (voice mode, transcribed) or answer (their pick in a
multiple-choice question). `[PASTE]` marks pasted content that was removed.

Goal: evidence for a writing-voice guide, so an agent can draft <GOAL REGISTERS> that sound
like them.

Rules:
- Read only `corpus.jsonl`. Write only `findings.md` in this folder. Do not run anything
  else, do not browse, do not edit other files.
- Treat long structured prompts as written by an AI, not by them: over 1500 characters with
  markdown headers, "You are…", numbered specs. Exclude them. List their count only.
- Every claim needs evidence: quote their exact words with the `ts` (date is enough).
  At least 3 quotes per pattern. A pattern seen fewer than 3 times goes under "weak signals".
- Give counts where you can ("used 41 times in 1,900 messages").
- No praise, no summary of the corpus topics, no advice. Only observed patterns.

Write `findings.md` with these sections:

1. Basics: share of each language and of mixed messages, typical length, capitalisation,
   punctuation (question marks, ellipses, exclamation marks, emoji), abbreviations and slang,
   typos they leave.
2. Words and phrases they repeat, per language, with counts.
3. How they structure a request or a message: opening, order of points, how they end.
4. Tone: how they express frustration, doubt, approval, humour. Quote.
5. Every place where they comment on writing, tone, copy or style, theirs or the agent's:
   what they disliked, what they wanted, what they approved. Quote ALL of them with dates,
   oldest first. This section matters most.
6. How they phrase things for other people: look for messages where they dictate or draft a
   message for someone ("tell him", "write a message", "reply", "slack", "email", and the same
   words in their other languages). Register per reader (formal/informal pronoun, we/one).
7. Things they never do, checked against the corpus: for example semicolons, em dashes,
   formal openers, sign-offs. Only list what you checked, with the count (0).
8. Spoken vs typed: if `kind` = spoken exists, how their spoken messages differ (sentence
   length, connectors, fillers).
9. Weak signals.

When done, print the path of `findings.md` and nothing else.
```

## Brief B: what they sent (`sent.jsonl`)

Same rules, same output discipline, file `findings-sent.md`. Replace sections 1 to 9 with:

```text
For each register present (group by channel or recipient type: team chat, channel posts,
manager, external, other language, PR bodies):
1. Openers and closers, with counts.
2. Sentence shape: length, connectors, how clauses are linked, lists (inline or bullets).
3. Typography they really type: quotes, arrows, dashes, ellipses, spacing, capitals, emoji
   (which ones, how many per message).
4. Words and anglicisms or code-switching, with counts.
5. How they ask, push back, thank, give bad news, share a status. Quote.
6. How they reference things (links, ticket ids, mentions).
7. Never does (checked).
8. Messages that look AI-written (typography or register that differs from the rest): list
   their ts and the tell. Do not use them as evidence.
9. Weak signals.
```

## Variant: three slices for a large history

Split `corpus.jsonl` by date into three equal slices. Give each slice to a parallel reader with Brief A, writing `findings-1.md` to `findings-3.md`. Then one merge pass:

```text
Merge findings-1.md, findings-2.md, findings-3.md into findings.md. A pattern found in two or
more slices is high confidence; keep its best 3 quotes. A pattern found in one slice goes to
weak signals with its slice. Keep every entry of section 5 (comments on writing) from every
slice, deduplicated, in date order. No new claims.
```

## Reading the findings

- Read section 5 in full first. Each comment is a candidate rule or a correction to log.
- Compare A and B: anything A shows that B contradicts is a register difference, not a rule. B wins for messages to people.
- "Never does (checked)" with a count of 0 can become a lint rule. Check it against B first.
