# Transitions, easing and pace

The owner watches at real speed and sees single bad frames: a grey bar "for like a frame or two", the last frames of a slide "all chopped", a field change "still glitched a little bit". Motion is where a clip that looks right on a contact sheet still fails. Every transition is designed, then checked on a frame strip. "Don't be afraid to polish the animation, the easing and the transitions."

## 1. Rules

- **Entrances ease out.** Things arrive fast and settle. A panel that starts slowly reads as lag.
- **Moves of something already on screen ease in-out** (pans, a panel shifting aside, a slot roll).
- **Exits are a fade plus a short lift or drop**, quick, and finish inside the shot.
- **The wait after an exit state is at least the exit's duration.** Then the shot ends.
- **Never crossfade two different UIs.** Opacity crossfades are for the same object changing state in place. Between two screens, go through bare ground or move solid objects.
- **Solid pans beat opacity.** Something sliding stays fully opaque unless it is leaving.
- **Bare ground between two parts stays under about 0.3 s.**
- **One thing moves where the viewer must read.** Parallel motion is fine when it is one idea.
- **Text appears streamed or faded**, never popped raw.
- **Every animated detail is checked at 10–30 fps**, not at 2 fps.

## 2. House curves and durations

| Use | Curve | Duration |
|---|---|---|
| Entrance of a panel, window, card (rise) | `cubic-bezier(.22,1,.36,1)` | 0.75–0.85 s large, 0.5–0.55 s small card or chip |
| Softer entrance (rows, sections, toasts) | `cubic-bezier(.25,.8,.25,1)` | 0.45–0.7 s |
| Pan, shift, slot roll | `cubic-bezier(.65,0,.35,1)` | 0.45 s (a field) to 0.8 s (a sheet) |
| Camera push, large rig move | `cubic-bezier(.45,0,.1,1)` | 0.8–1.1 s |
| Exit of a shot's content | opacity `.4s ease` + transform `.5s cubic-bezier(.4,0,.2,1)`, lift 30 px or drop 60 px | wait 0.5–0.65 s after |
| Quick exit on an action (mail sent) | transform `.3s cubic-bezier(.4,0,.8,.4)`, opacity `.24s ease .04s`, `translate(30px,-70px) scale(.9)` | about 0.3 s |
| Opacity swaps of stills, labels | `ease` | 0.2–0.45 s |
| Small pop (icon to check, a chip) | `cubic-bezier(.3,1.5,.5,1)` | 0.3–0.45 s |
| Ring or highlight appearing | opacity `.4s ease`, transform `.55s cubic-bezier(.22,1,.36,1)` from `scale(1.015)` | |
| Glow pulse on a changed field | opacity 0, 1 at 25 %, 1 at 60 %, 0 | 1.6 s ease-out |

Entrance offsets: a full panel from well below the frame (1100–1800 px); a card rises 60–70 px with a fade; a chip 16 px; a section settles 8–14 px.

## 3. Exits

```ts
await a.set({ out: true, toast: 0 }); await a.wait(500); a.mark('end')
```

- The wait covers the longest exit transition. Then set `duration` from the measured `end`.
- Reset staggers on exit (`transition-delay: 0s`): everything leaves together.
- A group leaves as a group.
- Clear overlays in the same `set` as the exit, or a toast outlives its panel.
- The cursor leaves before the exit, not with it.

## 4. Between two shots

Shots are hard cuts unless `fade` is set, so the handover is designed inside the shots: A ends on bare ground, B starts on the same ground and its content rises. Keep the gap under about 0.3 s ("we have nothing, then… it feels a little slow").

When the next part is the consequence of the last action, overlap: the mail window leaves while the receiving windows rise in the same `set`. The old panel must be gone (opacity to 0 in about 0.25 s) before the new windows cover it.

**Parts built separately** (a 5/5 film): agree a shared cut point in WORLD.md (for example the same bare line for 10 frames at each end) and dissolve 0.4 s on those identical frames. That hides small glow or tone mismatches between builders.

## 5. Overlap and stagger

- Two things arriving together: 0.09–0.14 s between cards, 0.1 s between windows, about 120 ms per step for bento tiles in diagonal.
- Rows resolve one by one, 250–320 ms apart. Sections fill about 550 ms apart.
- Two parallel processes overlap (a text selection, then 1.4 s later a second process on another panel). Played one after the other they were "three separate animations and it's slow".
- A caption arrives on a still image, 0.3 s after the scene settles, never during a move.

## 6. Bugs already hit, with cause and fix

- **Exit chopped in its last frames.** The shot ended before the exit transition did. Wait at least the transition, re-measure, set duration to `end`. Check every shot each time a wait changes.
- **Band at the frame edge for a frame or two during a zoom.** The window inside `Camera` was exactly frame-height. Make anything inside a camera extend past every edge the move can reveal.
- **Text ghosting during a change** (a value that regenerates). Old and new crossfaded over the capture. Put the field in a clipped box with an opaque background sampled from the capture; old and new stay fully opaque and only translate (`.45s cubic-bezier(.65,0,.35,1)`), no delay; glow on the pill's own edge with its real radius. Text never crossfades with text: roll it in an opaque slot, or use the kit's `Roll`.
- **Two panels half-transparent on top of each other.** A crossfade, or new windows rising before the old panel left. Slide out to ground, then rise; or fade the old one in 0.25 s as the new ones start below frame.
- **Window caught half out of frame** on a fly-away exit. Leave in place: about 0.3 s, slight lift and shrink with a fade.
- **Device leaving the frame** during a move. Scale the whole rig so both objects stay whole.
- **Low-fps loading.** A 10 fps recording played inside the shot. Stills plus live spinners.
- **Entrances that start slowly.** An in-out curve on an entrance. Use ease-out.
- **Content snapping away** when a scene closes. Fade as it drops.
- **A row arriving late in an empty list** (0.7 s of empty list). 0.45 s.
- **Carousel of two screenshots in a big empty space**, 8.3 s. One shot, two tight fragments rising together in diagonal, rings 0.6 s apart, 4.85 s.
- **Placeholder dash behind a landed value.** Fade the dash when its value takes off.
- **A spinner turning backwards.** Check the direction on a 30 fps crop; "Did you check what you actually made?"

## 7. Specific moves

- **Switching between two records of the same screen:** no pull-back to a tiny page, no empty window between. Pan both windows as solid objects at the same readable scale, ease in-out about 0.75 s. The differing header carries the change.
- **Scrolling a long real page:** plain ease-in-out glide, 0.7–0.9 s. No motion blur on scrolling UI: it smears rows into grey bars.
- **Sticky header over a scroll area:** stop on a row boundary, or a 14 px fade under the header, so no orphan line shows.
- **A real popover** held for its word count can still feel long: about 8 s with the key sentence highlighted, then close in 0.1 s.
- **Establishing shots:** a whole real page at a scale where its text cannot be read is a fault even for a second. Enter on the part that matters, in its window with URL bar.
- **No carry, no continuous camera** as a prescription. Carrying one object through a space made a dev clip "very hard to follow". Hard cuts and a scrolling page were clearer.

## 8. Pace

Not "faster". Dense things get their reading time: 0.4 s per word plus 1 s, enough to read twice. Mechanical time (waiting, travelling, an empty frame, a repeated animation) gets cut hard.

Both complaints are real: "it goes by super fast for hyper detailed/dense elements… by the time I finish any thought, it's already moved on" and "it looks beautiful… but it's a little slow maybe". The fixes that worked: show both sides of an arrival at once, keep one panel and update it in place, overlap parallel readings, merge two fragments into one shot.

## 9. Checking a transition

For every shot boundary and every animated detail:

1. Compute its instant (sum of previous durations + mark).
2. Strip 1.2–1.6 s around it at 10 fps for a whole-frame move; 30 fps on a crop for a small detail (`pipeline.md` §7).
3. Read every frame: a half-transparent second UI, text over text, an object cut by an edge, an empty frame, motion unfinished on the last frame, a band that was not there before, a glow outside its shape.
4. Fix, re-measure, re-render, extract the same strip again.

When the owner reports a glitch you did not see, believe them and go to 30 fps on that region. They have been right every time.
