# Tiers 3/5 and 4/5: the produced clip

A product clip built as a coded deck of stageshow scenes and real captures, recorded deterministically, reviewed on frames, then handed over with a VO script and a post. The reference standard is the owner's best approved clip (the profile names it). A clip is never "just a recording": "make it actually good… not too marketing-y".

## 3/5 vs 4/5

| | 3/5 | 4/5 |
|---|---|---|
| Typical ask | "share with the team before I deploy", "3/5" | "amping up", "SOTA video for my colleagues", one cohesive clip replacing several |
| Execution bar | the same as the best approved clip | the same |
| Sound | none, or one effect the owner supplies | one or two effects at exact frames |
| Bento | light, 3–4 tiles | full, about 9 tiles, denser if the content is |
| Length | what the story needs, often 55–90 s | 85–130 s |
| Review | full protocol + instruction checklist | as 3/5 + followability pass |

Lighter never means lazier. The difference is scope (fewer beats, a lighter bento, no sound), never the polish of a shot.

## Builder

One Fable builder per clip, launched with the brief in `references/agents-and-models.md`. The main session reviews on frames, talks to the owner, writes nothing the builder owns. Keep the same builder across rounds (SendMessage) so it keeps what it learned.

## Steps

1. **Before anything.** Read the taste log, the gotchas, the disk (`df -h`), orphan servers on your ports, the demo app answers. Back up the last approved version of anything you will touch.
2. **Direction.** Write `BEATS.md`: one row per beat with what the viewer must understand (one sentence), the focal point, the words on screen, the hold. Facts come from the merged code, real screens and the profile's sources; never invent a number. Put the opening (or three opening options) to the owner as a decision page. Then run through.
3. **Audit what the clip leaves out** early, not after the render: decisions, behaviours, numbers, caveats from the PRs, the code, meetings. One read-only agent, one output file. Give the owner the list as a decision page (one card per item: a shot, the bento, the voice-over, the post, nowhere), never as a table in chat. Fix factual errors without asking.
4. **Brief the builder** (template in `agents-and-models.md`): paths, the diagnosis of any rejected version, the owner's rules as a checklist, golds, `--gate`, write limits, cleanup, honest report.
5. **Captures** per `references/captures.md`. Check where each UI comes from: a rebuilt or older screen can be uglier than the real one.
6. **Build shot by shot** per `references/pipeline.md`, each shot next to its closest stageshow gold, until `rehearsal passed`. Never silence a gate line by hiding what it points at.
7. **Time, render, sound** per `pipeline.md`. Version every render.
8. **Review** per `references/review.md` before the owner sees anything. Send a numbered fix list; re-review the next render.
9. **Hand back** with the template in SKILL.md.
10. **Polish rounds.** For each note: find the cause on frames first; change only that stretch; re-time, re-render, re-review it at 10–30 fps; sweep for the same fault everywhere else (a note about one transition is a note about all of them). Report cause and fix in a line or two each. When the owner says "don't touch too much", change only what they named.
11. **VO script and post**, once the picture is settled: `prompter` for the script, the owner's voice skill for the voice of both script and post, both in `SCRIPTS.md` beside the mp4. Re-time both after the final cut.
12. **Clean up** per `pipeline.md`.

## Treatment rules (from rejections)

- One focal point at a time. While the viewer reads, nothing else moves. Hold text at least 0.4 s per word plus 1 s.
- No recipe: no shot titles, numbered side lists, section badges, meta captions, intro or outro cards. Different beats get different layouts.
- Real UI lives in a frame: a page in a browser window with a readable URL bar, a panel on a sheet with a shadow, a phone screen in a whole device.
- Nothing floats small in an empty frame. A fragment that is the subject fills the frame, or two fragments compose it together.
- Devices stay whole in frame, even during a camera move. Scale the rig instead.
- Real content where the eye lands. No skeleton bars, no lorem.
- A stand-in for a real screen keeps its real header, title and structure.
- The story never reopens a closed book: put the explanation inside the wait.
- Things that are one idea happen together (two readings overlap; an arrival on two sides lands on both at once).
- A click shows its effect on the thing it changes, not only a toast.
- If the product has an upload, drag the file from a small Finder window, offset from the main window's edge.
- Cursors leave when their job is done. No cursor on a touch screen.
- Follow one client or record through the clip; recapture rather than explain a name change.
- Effects (zooms, annotations, progress bars) are options chosen per beat for a reason, never a checklist. "It will actually be negative if you use stuff just for the sake of it."
- Never answer a quality complaint by doing less; never pad with fluff either.
- Ends on a closing bento (`references/bento.md`) that holds and stays subtly alive.

## Variants

**Exploratory clip** (testing an idea, options for a team, "this is not a demo thing"): framed wide. Whole windows, larger, less narrow than a demo. The tight-crop rule gives way here; readability still holds. Usually silent, several short clips, one per option, plus a post.

**Single cohesive clip** replacing several: reuse approved shots, re-time them, one story arc; say which shots are reused.

**Non-narrated snappy cut** (a named variant, only when asked): built to be watched without a voice. Tighter holds, no gaps left for speech, a little film music, the owner's personality (for example a mascot with a speech bubble in place of some captions), quirks allowed, never cringy. VO remains the default otherwise. Keep any mascot spec (style, outfit, what changed in their look) in the profile.

**Before/after "plus how it changed"** for the team: usually 1/5 (Opus low, `quick-kit.md`), not a Fable build, unless the owner rates it higher.

## Also

- A question meant for the owner must reach them. A sub-agent's "ask the owner" note is a question you ask, not a comment you leave in a file.
- After later PRs merge, check whether finished clips and their scripts went stale; tell the owner the diff rather than re-cutting unasked.
- Never film on a colleague's account, and never make a colleague the protagonist.
