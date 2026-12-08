# Pipeline: coded deck, shots, timing, recording, sound, sheets

For 3/5 and up. A clip is a small Vite + React app (the deck) built on the stageshow kit: each shot is a `Stage` driven by one `Act` script, recorded frame by frame under a virtual clock. The profile names the owner's deck and their best approved clip. Read that clip's files before writing a new one; they are the reference.

## 1. Deck structure

```
deck/
  src/main.tsx            player: plays a ClipDef shot after shot; ?clip=<n>, ?clip=<n>&shot=<id>, &poster=1, &record=1
  src/shared/types.ts     ShotDef, ClipDef
  src/shared/*.css|tsx    canvas 1920×1080, look tokens, bento frame, Real (seeked video)
  src/clips/<n>/          index.tsx (the ClipDef), one .tsx per shot, one .css, BEATS.md, capture/*.mjs
  public/clips/<n>/       captures and assets for that clip
  kit/                    stageshow kit (Stage, Act, Window, Phone, Camera, Roll, Collapse, Check, Spinner…)
  vendor/stageshow/       golds and scripts/film.mjs (the --gate rehearsal)
  scripts/record.mjs      deterministic recorder
  scripts/contact.sh      contact sheet
```

```ts
export type ShotDef = { id: string; duration: number; fade?: number; render: (p: { preview: boolean }) => ReactNode }
export type ClipDef = { n: number; name: string; shots: ShotDef[] }
```

- A shot mounts at its start and unmounts at its end. Anything still animating at `duration` is cut.
- `fade` is a crossfade from the previous shot, included in the duration. Use it only into the bento. Between two UI shots a crossfade shows two interfaces half-transparent.
- `preview: true` renders the still final state (the poster).
- Few long shots, each one `Stage` with one `Act` script, give better continuity than many short ones.

If no deck exists yet, start one from stageshow's examples with this structure. If `node_modules` is gone, `npm ci` from the lockfile, never a fresh `npm install`.

**Write limits** when several builders share a deck: a clip job writes only in `src/clips/<n>/`, `public/clips/<n>/` and `scripts/clip<n>-*`. Shared files, the kit, vendor, the recorder and `package.json` are read-only; copy a shared component into your folder for a variant. Set `hmr: false` in Vite when several builders run servers on one deck, or edits hot-reload into each other's previews.

## 2. A shot: Stage, Act script, marks

```tsx
type S = { inn: boolean; ringA: boolean; out: boolean }
const initial: S = { inn: false, ringA: false, out: false }

async function script(a: Act<S>) {
  await a.wait(60); await a.set({ inn: true }); await a.wait(750)      // entrance, then wait for it
  a.mark('missing'); await a.set({ ringA: true }); await a.wait(2700)  // reading hold
  await a.set({ out: true }); await a.wait(500); a.mark('end')          // exit, wait >= its transition, then 'end'
}

export function Missing({ preview }: { preview: boolean }) {
  return <section className="shot cN">
    <Stage<S> width={1920} height={1080} initial={initial} poster={{ inn: true, ringA: true, out: false }}
      script={preview ? undefined : script} play="once">
      {s => /* JSX driven by state s; CSS transitions do the motion */}
    </Stage>
  </section>
}
```

- **State drives everything.** The script flips state (`a.set`, or `a.put` without awaiting, inside a drag callback) and waits. Motion is CSS transitions on `data-*` attributes or inline transforms.
- **Act methods:** `set`, `put`, `wait`, `mark`, `enter`, `move`, `click`, `drag(to, onMove, { duration })`, `rect`. Targets are `data-target="name"` elements, addressed as `{ at: 'name', x: 0.5, y: 0.6 }`. `data-cursor="pointer"|"ibeam"` sets the cursor kind. Invisible hit boxes sit over real captures at the real control's measured coordinates.
- **Marks.** `a.mark('name')` sets `data-mark`. `film.mjs --at <mark>` starts filming there; the timing script prints each mark's instant. Always end with `a.mark('end')` after the exit wait.
- **Cursor.** `cursor={{ at: { x: 2000, y }, style: 'large', idle: 500 }}` on desktop, starting off-frame; `style: 'touch'` on phones. Send it out when done, not awaited: `void a.move({ x: 2060, y: 40 }, { duration: 500 })`.
- **Virtual clock.** Under the recorder, CSS transitions and animations and `Act` waits are deterministic. Never use native `Date.now()` or `setTimeout` for staging; use the kit's `clock`.
- **Camera.** `<Camera focus={…} max={2} duration={1100}>` pushes in on a rect. Make the wrapped window taller than the frame, or its bottom edge shows as a band during the zoom.
- **Use the kit part, never a lookalike:** `Window` (with `url`, or titled like Finder or mail), `Phone`, `Camera`, `Roll`, `Collapse reveal="drop"`, `Check`, `Spinner`, `Button`, `Icon`.
- **Per-clip CSS** in one file scoped by a class, with the look tokens from the profile.

Scene patterns worth copying from the reference clip rather than reinventing:

- **Finder drag:** a small titled window with real thumbnails; `a.drag` moves a ghost stack with a count badge; the drop zone lights; the ghost shrinks and fades on drop.
- **Live loading from stills:** real stills of the page (empty, working, done) stacked; live `Spinner`s over rows; each resolved row is a crop of the "done" still fading in at the same coordinates.
- **Value travelling from document to card:** drawn at its landing size, scaled down on the paper, moved to its row, then swapped for the real value at the same place and size. Word boxes computed from the image drive the selection and rings.
- **Camera viewfinder:** a real photo with a framing move, a focus hunt that locks, a slight sway, a flash on shutter. No drawn hand.
- **Row arriving in a list:** `Collapse reveal="drop"`, state out, working, done, `Check pending`, `Roll` to the final label.
- **Same arrival on two sides:** two windows rise together with a 0.1 s stagger; both rows land on the same `set`.

## 3. Preview and filming one shot

```bash
VITE_CACHE=node_modules/.vite-p<N> npx vite --host 127.0.0.1 --port 52<N>0 --strictPort   # background; stop it at the end
# whole clip: http://127.0.0.1:52<N>0/?clip=<N>     one shot: &shot=<id>     final state: &poster=1
node vendor/stageshow/scripts/film.mjs "http://127.0.0.1:52<N>0/?clip=<N>&shot=<id>" \
  --select '#example' --width 1920 --gate --every 1000 --count <seconds> --cols 5 --out <tmp>/gate-<id>.png
```

- `--strictPort`, or a second server silently takes another port and you film the wrong code. One cache dir per server.
- Every shot ends `rehearsal passed`. "Coverage inconclusive" shows on every shot under headless Chrome: note it, never hide elements to make lines go away. Accepted lines and their reason go in the clip's `REHEARSAL.md` (unmodified kit parts flagged as lopsided, near-empty frames at the end of shots that clear to ground).
- `film.mjs --gate` times out past about 70 s of content. Gate per shot.
- `film.mjs` can leave an open Node handle after its report; wrap it in a script that exits with its code.
- Stills at exact instants under the virtual clock, without a render, are the fastest way to check a composition: write a small sample script (`<shot> 0,2,5.5`).

## 4. Timing: measure, then set durations

Never guess a duration. Run a timing script that loads each shot and prints the instant of each mark, ending with `end`. Set `duration` to `end` rounded up a frame or two. Shorter cuts the exit; longer leaves a blank gap (over about 0.3 s feels slow).

Re-measure after any change to a wait, a transition or a script. The absolute instant of an event = the sum of the previous shots' durations + the mark in its shot. That is how sound and VO cues are placed.

## 5. Recording

```bash
df -h /System/Volumes/Data            # at least 8 GB free, else stop
node scripts/record.mjs <n> <out>/name-v1.mp4
```

The recorder starts its own Vite server, opens headless Chrome at 1920×1080 DPR 1, installs the virtual clock before load, then for each frame steps the clock, calls `window.__clipSync()` (seeks every `<video data-want>`), screenshots, and pipes the PNG into ffmpeg (x264, crf 16, preset slow, yuv420p, faststart). No frames touch the disk. About 3–4 minutes for 84 s.

- Read the page errors it prints at the end.
- Output is exactly 30 fps and exactly the sum of durations. A low-fps look can only come from a low-fps source inside a shot.
- Video inside a shot must be all key frames to seek exactly (`ffmpeg … -g 1`). Prefer stills plus live components whenever something animates.
- Do not assemble or encode from a file that is still being rendered ("Invalid NAL unit size").
- Delete the record cache (`node_modules/.vite-record-<n>`) afterwards.
- Version every output: `name-v1.mp4`, `name-v2.mp4`. Never overwrite.

## 6. Sound at an exact frame

Default: silent, or one effect the owner supplies, on the frame of the action (a send click). The profile names any sound file they gave.

```bash
ffmpeg -y -i silent.mp4 -i sound.mp3 -filter_complex "[1:a]adelay=<ms>|<ms>,apad[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest out.mp4
```

- Recompute the instant after every timing change; on the reference clip it moved seven times.
- Check it landed: `ffmpeg -ss <t-0.2> -t 1.6 -i out.mp4 -vn -af volumedetect -f null - 2>&1 | grep max_volume` shows a real level there and silence on a quiet stretch. `astats` or a spectrogram (`showspectrumpic`) for more. Extract the frame at the instant to see the action.
- No agent can hear it. Say so.
- If a VO line crosses that instant, add a stage note in the script.

## 7. Contact sheet, key frames, strips

```bash
scripts/contact.sh clip.mp4 sheet.jpg 2                       # 1 frame every 2 s
ffmpeg -y -loglevel error -ss 36.5 -i clip.mp4 -frames:v 1 -vf scale=1280:-1 -q:v 3 key-02.jpg
strip() { ffmpeg -y -loglevel error -ss $1 -t $2 -i clip.mp4 -vf "fps=$3,scale=384:-1,tile=$4:padding=3" -frames:v 1 $5.jpg; }
strip 34.6 1.6 10 4x4 s5                                      # 16 frames at 10 fps around a transition
ffmpeg -y -loglevel error -ss 59.9 -t 1 -i clip.mp4 -vf "fps=30,crop=760:110:300:180,tile=2x15:padding=4" -frames:v 1 detail.jpg
```

Keep four key frames per clip at 1280 px. Put loops in bash scripts or functions (zsh trips on some). Work in one temp dir; delete it when read.

## 8. Cleanup

At the end of every job, before reporting: stop every dev server and Storybook you started (by your own PID or port, never a broad `pkill -f` pattern another builder's process also matches), delete temp dirs and record caches, reset demo data if any state changed, check `df -h`. Keep the final mp4, its contact sheet, four key frames and the sources. Update the clip folder's plan, script and rehearsal notes so they match the final cut, or mark them stale; the code is the truth.

## 9. Raw footage of the real app

When the deliverable is footage of the real app (a raw check, a 1/5, a film the owner talks over), use `scripts/kit/` (`references/tiers/quick-kit.md`) or the recipe in `references/tiers/raw-check.md`. Never Playwright's own `video: 'on'` for a polished cut ("very snappy and ugly and difficult to understand"); it is fine for a raw check.
