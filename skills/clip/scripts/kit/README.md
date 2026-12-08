# Quick demo kit (tier 1/5)

A short, silent walkthrough of the real app that looks deliberate: Playwright drives the page, Chrome's own frames are kept with their real timestamps, a fake cursor glides with easing, dead time is cut, and the app sits in a window on a 1920×1080 stage. Never Playwright's own `video: 'on'` for this: it comes out "very snappy and ugly and difficult to understand".

| File | What it does |
|---|---|
| `demo-helpers.ts` | `Recorder`: cursor, `glide`, `tap`, `type`, `pause`, `cut`, `park`, `finish`. Writes `frames/` and `frames.json`. |
| `example.spec.ts` | A take to copy next to your app's Playwright tests. |
| `stage.html`, `stage.ts` | Render `bg.png` and `mask.png` (and intro/outro cards if you pass titles). |
| `build.py` | Frames to a 30 fps mp4: segments, crossfades over cuts, final hold, stage, optional cards and music. |
| `lofi.ts` | An original lo-fi loop. Optional. |

## Run

Copy the kit into a folder where `playwright` resolves (the app's e2e folder, or a scratch folder with `npm i playwright`). Never download browsers into someone's repo unasked.

```bash
# 1. stage images (once per product)
npx tsx stage.ts --out stage --url app.example.com            # --ground dark for a dark ground
# 2. a take (one folder per take; the recorder refuses to overwrite)
OUT=/abs/path/take-1 npx playwright test example.spec.ts --reporter=line
# 3. build, versioned
python3 build.py /abs/path/take-1/frames.json demo-v1.mp4 --stage stage
```

`stage.ts` uses Playwright's Chromium if installed, else the system Chrome. `bun stage.ts` works too.

## Frame resolution

- `Recorder(page, dir, "screencast")` (default): CDP `Page.startScreencast`. Frames come out at the CSS size, 1280×800, whatever `deviceScaleFactor` says. build.py places them 1:1 in the 1920 stage. Smooth and light.
- `Recorder(page, dir, "screenshot")`: loops `Page.captureScreenshot` with a clip scaled to the page's DPR, so frames are 2560×1600 at DPR 2 (about 28 fps on a laptop). build.py downscales to 1280 with lanczos. Use it when small text must stay sharp.

Screencast only sends a frame when something changes. The recorder adds a final frame at `finish()` so a still hold at the end is kept.

## Pace

- Pauses of 1.4–2.2 s between actions; 4–9 s on the screen that shows the result.
- Typing at 120–160 ms per key.
- `cut(async () => …)` around server waits and redirects: those frames are dropped and build.py crossfades 0.6 s over the gap.
- `park()` at the end: the cursor glides away and fades out.
- Uploads: drag from a small Finder-style window under the cursor into the drop zone. The dragged thumbnail fades in from a visible spot and is never clipped by the window.

## build.py options

| Option | Default | |
|---|---|---|
| `--stage DIR` | none | frame the app on the stage (bg.png, mask.png). Without it the output is the bare 1280×800 app. |
| `--lead` | 0.7 | seconds trimmed at the start |
| `--trim-end` | 0 | seconds trimmed at the end (an idle tail) |
| `--xfade` | 0.6 | crossfade over each cut |
| `--hold` | 1.2 | hold on the last frame |
| `--cards` | off | intro and outro cards from the stage folder (render them with `--title`, `--outro`) |
| `--music WAV` | off | music under the video: high-pass 35 Hz, low-pass 4.8 kHz, loudnorm −21 LUFS, fades |

Cards, music and captions are off at 1/5 unless the owner asks for them. Final encode: x264 crf 18 slow, yuv420p, `+faststart`.

## Check before handing back

Contact sheet, four frames at 1280, the last two seconds. Small text in a full 1280 page with no zoom is a known limit; say so, or record in screenshot mode.
