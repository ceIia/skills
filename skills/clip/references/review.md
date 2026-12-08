# Review protocol

Nothing reaches the owner before the main session has looked at the render. Two failures made this rule: slides shown unreviewed ("it feels like a CSS bug", and the owner's own diagnosis, "the lack of review"), and clips whose builders reported every point validated on renders that had obvious faults. A builder's self-check and a passing `--gate` are inputs to the review, not the review. A contact sheet at one frame every 2–6 s is not a review either.

## 1. Depth by tier

| Tier | Review |
|---|---|
| visual, images | each image once, full size |
| raw | the behaviour: every detail the owner must check is visible and correct; load trimmed |
| walkthrough | every value visible on the tab the owner will show |
| 1/5 | contact sheet, a few frames at 1280 px, the instruction checklist, one fix pass |
| 3/5 | the full protocol below |
| 4/5, dev | full protocol plus the followability pass |
| 5/5 | full protocol on every part, followability on the assembly, objections pre-checked |
| 10/10 | the heavy skills' gates, then this protocol on the picked concept |
| live | click-through of every screen at projector size, strips of each screen |

## 2. The protocol

1. **Instruction checklist.** Turn every instruction the owner gave for this piece into one line, in their words. Verify each line on frames. "1 by 1" means 1×1. "I said to stop doing that" is what happens when this step is skipped.
2. **Contact sheet** (1 frame every 2 s): does the story run in a sensible order, do two consecutive parts share a layout, is any frame mostly empty, grey or veiled, is the bento full? Structure, not polish.
3. **About ten frames at 1280 px**, one or two per shot, at the moments the viewer reads. As someone who has never seen the product: where does the eye land, and is it the point? Can every word be read in a ~700 px player (or at projector size)? Anything cut, floating, washed out, misaligned?
4. **Strips around every transition and animated detail**, 1.2–1.6 s at 10 fps, or 30 fps on a crop (`transitions.md` §9). This is the step that finds what the owner finds.
5. **The fault checklist** below, line by line.
6. **Sound**, if any: level at the instant, silence elsewhere, the frame shows the action. Say you cannot hear it.
7. **Followability pass** (4/5 up): for each beat, play a strip at real speed (or step it at 10 fps with the real hold durations in mind) and ask what a first-time viewer understands in the time given, and how much effort it costs. Frame-by-frame review passed a dev clip that was "very hard to follow".
8. **Decide.** Faults go back to the builder as a numbered fix list (§4). Re-run the protocol on the new render. Show the owner only a render on which the checklist is clean.

## 3. Fault checklist

Every line reached a render once.

**Framing and composition**
- A device, window or card cut by the frame edge at any moment, including during a camera move or an exit.
- A small element floating in a large empty frame.
- Bare UI fragments on a flat ground with no window, sheet, card or shadow.
- A whole screenshot shrunk with air on four sides, or full frame with unreadable text.
- A real capture washed out by a veil; a caption on veiled text.
- A hole where content was erased to hide something.
- Two consecutive parts with the same layout (the recipe).
- A crop through a row, word or icon; a drawer's background; a neighbour's stray border.
- A capture enlarged beyond native (check one frame per shot at 100 %).
- An overlay duplicated or misaligned on the real capture.
- A pill or badge floating over a button instead of in place.
- Windows flush against each other; a satellite hiding text.
- Labels and values not aligned; paired boxes of different size.
- A shadow spilling onto the next card; a glow or ring outside its shape or with the wrong radius.
- URL bar text tiny next to the content.
- A ground that competes with the app, or not the one the profile names.
- Faux UI that does not look like the real platform it imitates.

**Content**
- Placeholder bars, dashes or lorem where the eye lands.
- An idle cursor after its job; a mouse cursor on a touch screen.
- A stand-in that no longer looks like the real screen (header, title, structure gone).
- Names, amounts, counts or domains changing between shots without reason.
- Local-only values on screen (a dev domain, the logo typed as text, "QA" or "Demo" in names).
- A control whose state contradicts its caption.
- A visible field nobody explains that pulls the eye.
- A third party without its logo, or with an invented mark.
- A teammate named or framed; a persona or profile picture invented.
- Anything that reads as a backlog or failure in front of management.

**Copy** (`copy.md`)
- Meta captions, shot titles, numbered side lists, title or outro cards.
- "Label. Fragment." captions or tiles; colon punchlines; any tic.
- Text that does not match the owner's voice skill (register, pronoun, punctuation).
- A caption that generalises one case, or a number without a source; a derived number not recomputed.
- A caption where the image already explains itself.
- Projected text under 24 px on the 1920 canvas; Slack text under 22 px.

**Motion** (`transitions.md`)
- Two different UIs half-transparent at once.
- An exit cut before it finishes; an object half out of frame.
- A band or edge appearing for a frame during a zoom.
- Text ghosting over text.
- Bare gaps over about 0.3 s.
- Motion elsewhere while the viewer reads.
- Dense text held under 0.4 s per word plus 1 s; mechanical time held too long.
- Low-fps animation (a recording inside the shot).
- A click with no visible effect on what it changes.
- A later part replaying what an earlier part resolved.
- One idea played as a sequence.
- A spinner or icon animating the wrong way.

**Bento** (`bento.md`)
- No hero; a big tile for a minor thing; 1×2 where 1×1 was asked; a feature-flag tile; title-plus-paragraph tiles; empty tiles; redundant tiles; plain backgrounds; a stat without its subject.
- Fully static at the end, or alive too loudly; a cursor over it; the owner's signature rule removed.

## 4. The fix list

```
[One line on what is good now, so it stays.] I went through it frame by frame. Fix these, change nothing else:
1. [Shot or moment] (~[t1]–[t2] s): [what the frames show]. [Outcome wanted.] [Optional: "for example …"]
2. …
Then re-render as v[N+1], rebuild the contact sheet and key frames, report in 5 lines. Same limits and cleanup.
```

Example item: "Camera viewfinder (~34–39 s): the phone moves up so its status bar leaves the frame; at ~37 s only the feed shows. The device must stay whole in frame the whole time."

**The owner's taste feedback goes to the builder verbatim.** Quote their verdict and their points in their order and words. Add only facts (a path, a wrong number, a probable technical cause, where the thing they liked lives). Do not translate their taste into your design: "I'd rather you just pass on my feedback so Fable can do the thinking." Your own review findings on a fresh render still go as the numbered list above.

Do not "fix" things that belong to the style (a signature rule on the bento). Compare with the reference first.

## 5. Versions

- Version every render (`-v1`, `-v2`). Never overwrite: earlier versions were lost that way.
- Do not silently drop a version the owner might want to see. If you rejected one, say so in the hand-back and where it is.
- Keep the last approved version until the owner accepts the new one, and say where it is.

## 6. After a small change

Re-measure the shot, re-render the whole piece, strip the changed moment and the boundaries of the changed shot, recompute and check the sound instant, rebuild the contact sheet, spot-check two unrelated moments (durations shift everything after them).

## 7. Saying what was not checked

No agent here watches real-speed playback in a real player, hears sound, or sees the piece in Slack's player or on a projector. Every hand-back lists what was not checked, plainly: "I checked the frames around this stretch and the sound level. I haven't watched it at real speed."

What the automatic checks miss: `--gate` passed every rejected shot and cannot judge empty, ugly, confusing or slow; a builder's yes/no list comes back all yes; type checks mean nothing visual; frame counts are not evidence anyone looked. Use them, then look.
