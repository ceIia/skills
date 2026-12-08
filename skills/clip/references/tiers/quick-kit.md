# Tier 1/5: quick produced demo (the kit)

A short, silent, good-looking walkthrough of the real app: CDP frames, an eased fake cursor, deliberate pauses, the app framed in a window on a stage. The kit is in `scripts/kit/` (README there).

## When

"Lil video", "1/5", "quick demo", a same-day team demo, a before/after "plus how it changed" for the team.

## Builder and cost

Opus at low effort, one agent or the main session. About 15–40 minutes and a few dollars. Fable is not used at this tier; if the owner asked for a quick clip, a Fable start is waste.

## Length and shape

45–60 s (up to ~90 s for a before/after with "how it changed"), 1920×1080, 30 fps, silent.

## Defaults (off unless the owner asks)

- Intro and outro cards: off.
- Lo-fi music (`lofi.ts`): off.
- Captions: off. If a screen cannot explain itself, say so in the hand-back and offer a caption or images instead.

## Steps

1. **Strict brief.** One paragraph on what to show, then the steps with their holds. Add: "Do not invent scenes, captions, titles, intro or outro cards, music or copy. Do exactly what is below. Report any step that did not work as written. No self-assessment of quality."
2. **Data.** The real app with synthetic, realistic data, or the page on a stub with invented data (say so). Never a colleague's account.
3. **Drive with Playwright, film with CDP.** Viewport 1280×800. CDP `Page.startScreencast` frames come out at 1280 px whatever the device scale factor, so place them 1:1 in the 1920 stage. For sharper frames, loop `Page.captureScreenshot` at DPR 2 instead and downscale to 1280. Never raw Playwright `video: 'on'` for a demo: "very snappy and ugly and difficult to understand".
4. **Cursor and pace.** Eased glide (cubic in-out), a press that shrinks the cursor, pauses of 1.4–2.2 s between actions, 4–9 s on the screen that shows the result. Typing at about 120–160 ms per key.
5. **If the product has an upload, drag the file** from a small Finder-style window under the cursor into the drop zone. The dragged thumbnail fades in from a visible spot and is never clipped by the window.
6. **Cut dead time** (server waits, redirects) with cut marks; the build crossfades over each cut.
7. **Build** with `scripts/kit/build.py`. Cut idle cursor at the end.
8. **Review**: the contact sheet, 4 frames at 1280, the ending; one fix pass. Then hand back.

## Hand-back

Path, duration, the steps shown, what is stubbed or invented, what is small or hard to read (a full 1280 page with no zoom has small text), what was not watched at real speed. If the owner might post it, offer a VO script via `prompter` or image cards as the alternative to recording.
