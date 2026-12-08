# Test loop

The analysis gives a first draft of the skill. The corrections make it right. Run this loop on a real message the person has to send, the same day the skill is written.

## 1. Draft

- Load the voice skill. Read the thread you are answering and the last few messages between them and this reader.
- Draft. Run `python3 -I scripts/lint.py draft.txt`. Fix what is real, ignore notes that don't apply.
- Hand it over as a paste-ready block, with one line per point on why it is there if they lack context.

## 2. Line-by-line correction

Ask them to quote each line they dislike and say why, in their own words. Accept anything: "weird", "ai sounding", "too defensive". Then write one pair per line:

```text
rejected: <the line, verbatim>
said:     <their comment, verbatim>
better:   <their version, or the direction they gave>
cause:    <why the skill produced it>
```

Causes seen most often, check them in this order:

1. **Poisoned evidence.** An example or quote in the skill was an agent draft they sent. Find it, mark it, remove it as a model.
2. **Missing rule.** Nothing in the skill covered this. Add it to `corrections.md`. It becomes a rule when they say so.
3. **Wrong or too broad rule.** The skill told the agent to do it. Narrow the rule.
4. **Tic over-applied.** A real habit of theirs, used too often or in the wrong register ("you're overusing this pattern"). Add a frequency limit, not a ban.
5. **Missing context.** The agent didn't know the facts, the relationship, or why they were asking. Fix the process step (read the thread, ask), not the voice rules.
6. **Lost information.** The rewrite dropped a fact or an argument to sound more like them. Never acceptable; restore it.

Fix the cause in the skill, then redraft the whole message, not just the line.

## 3. Diff against what they sent

After they send, get the sent text (they paste it, or read it with the connector). Diff it against your last draft:

- **cut**: what they removed (often intros, dates, extra facts, a colleague named as owner);
- **added**: context the reader needed, their own phrasing for an option;
- **reordered**: their structure beats yours;
- **changed words**: their vocabulary.

If something they cut turns out to have mattered (the reader answered the wrong question), note it too: that line was right and needs a short reason so it survives the next cut.

## 4. Fold back

- During the build, every pair and every diff goes into `corrections.md`, dated, with the register.
- A rule goes into SKILL.md when they state one, or when you propose it in one line and they agree. Write it without names or dates; leave those in the log.
- Add the sent message to `examples.md` if it is a good model for its register.
- Update `rules.json` only with patterns that are mechanical and narrow. Rerun the lint on their real messages (`--corpus`) after each change.

## 5. Checks before showing any draft

- Every piece of information from their notes or the earlier version is still there.
- Each sentence carries information the reader doesn't already have.
- Any point that questions someone's choice ends as a real question, in their way of asking.
- Anything from a quick check is hedged the way they hedge.
- No tic appears more often than in their real messages.
- Nothing left to fill in, no dangling phrase.
- Lint run; zero hits is not the test.
