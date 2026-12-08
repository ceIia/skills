# Real captures

A clip is believable because the screens are the real product. Real captures for what exists on screen; drawn scenes for what no screen shows (what the server computes, how two records are matched); and a list of which is which in the hand-back. Never pass a replay off as the real thing.

The profile names the demo app (URLs, ports, accounts file, start and reset scripts), the staging host, the repo and any production connector. Read the accounts file there; never copy a password into a script, a brief or a note.

## 1. Where screens come from, in order of preference

1. **The local demo app** with the profile's demo accounts. Check which commit it runs: anything merged after it is not there. Fetch the main branch first and compare.
2. **Staging**, when the profile allows it. Crop any impersonation or debug bar.
3. **The product's own Storybook stories**, for states the demo data cannot reach (an empty start screen, an error, a missing piece). Real components, demo-kind data.
4. **Production, read-only**, only through what the profile allows (for example a read-only connector), never a write action.

Say in the hand-back which screen came from where. Prefer the demo app when both it and a story can show a state: its names match the rest of the clip.

## 2. Capture settings

Use your own headless browser (playwright-core with the installed Chrome), never a browser another tool or the owner is using.

- Desktop: viewport 1920×1080, `deviceScaleFactor: 2`, the product's locale.
- A panel or card that will be enlarged: DPR 4, so it can be shown up to 4× its CSS size and stay native.
- Mobile: DPR 3, `isMobile: true, hasTouch: true`, a viewport the size of the kit `Phone`'s usable screen, so it fits with no stretch.
- Hide dev overlays before every screenshot (`page.addStyleTag`).
- Prefer element screenshots by test id for cards and panels; the edges are structural by construction.
- Store measured facts beside the images (`facts.json`: bounding boxes, visible texts) so scene code uses real coordinates, never eyeballed ones.
- For fonts and images in stills taken outside the recorder, wait for `document.fonts.ready` and image decode.
- For something that moves (a real drop, a job in progress), capture stills of each state and animate with live components. A screen recording played inside a 30 fps clip looks low-fps.

## 3. Read-only discipline and reset

Default is read-only: navigate, open panels, screenshot. No click that saves.

A write (drop a file, generate a link, soft-delete rows to stage an earlier state) is allowed only in the local demo app, only when the shot needs it, and then:

1. Take a lock if other agents may be capturing (`mkdir <tmp>/demo.lock`; wait if it exists).
2. Capture.
3. Run the profile's reset script in a `finally`, so it runs on failure too.
4. Release the lock. Verify the data is back to its documented state.

A reset closes sessions: log in again. Never run the repo's general reset, seed or replay commands. Never touch production or another database. Do not regenerate demo files: new files can mean paid reprocessing. Prefer files already processed (cached); state the cost of any real paid run before running it.

If hiding and restoring data leaves a page stuck in a state, do not redraw the page with placeholders: capture the real parts separately and compose.

## 4. A visible value that is configuration

When something on screen is an environment value (a domain, a feature flag, a logo URL), change the config for the capture, recapture, reset. Never paint over pixels.

## 5. Storybook

```bash
git -C <repo> status --short | head -3              # must stay untouched
(<env vars the profile lists> nohup bunx storybook dev -p <port> --ci --no-open > <tmp>/sb.log 2>&1 &)
for i in $(seq 1 60); do sleep 3; curl -s -o /dev/null -w "%{http_code}" http://localhost:<port>/iframe.html | grep -q 200 && break; done
```

- Some Storybooks refuse to start without a server URL variable; the profile notes it.
- Storybook serves whatever branch is checked out. Check it is main.
- One story, no chrome: `/iframe.html?id=<story-id>&viewMode=story`. The id is the story `title` lowercased, slashes to dashes, other punctuation dropped, then `--`, then the export name in kebab case. Find titles with `git show origin/main:<file>.stories.tsx | grep -nE "title:|export const"`.
- Open every screenshot before using it: a wrong id renders an error page.
- Capture at 1920×1080 DPR 2, `waitUntil: 'networkidle'` plus about 2 s. Stop Storybook when done.

## 6. Documents and photos

- Real demo documents (fictional, from the profile). Render a PDF page: `pdftoppm -r 300 -png -f 1 -l 1 file.pdf out`. Show it at half its pixel size or less.
- Word boxes for a selection, OCR frames or a ring on a value are computed from the image; say so.
- Values shown as "read" are the values the product really read from that file.
- Generated footage of an official document gets refused by video models and garbles small print anyway. Use a real photo with motion applied. Leave out what cannot be made believable (a hand).

## 7. Cutting real captures (the Crop rule)

Show a piece of a capture with a `Crop` component: `size` (the capture's CSS size), `x y w h` (the cut), `dpr` (capture density), `scale` (on-screen enlargement). Make it throw when `scale > dpr`, so "never upscale" is a build error, not a review note.

Slice a tall panel into horizontal crops cut on the gaps between rows: a row can then enter, a counter roll, a region swap to its "after" capture, all on real pixels.

Cutting rules, each from a fault that reached a render:

- Cut on a structural edge: a whole card, a whole row, the gap between blocks. Never through a row, a word or an icon.
- Never show a drawer's or modal's background, or the dimmed page behind it.
- No stray border of a neighbouring card. If a ring would touch the card's edge, add a margin of the card's background colour.
- A fragment that stands alone gets its own rounded card and shadow, at the radius of what it shows.
- Native scale only. If text is too small, capture at a higher DPR or show less.
- Pale UI is shown larger, not darkened.
- Sample colours from the capture when you must match one (`ffmpeg -i f.png -vf "crop=1:1:X:Y" -f rawvideo -pix_fmt rgb24 - | xxd -p`).
- A field nobody mentions that pulls the eye is cropped out or explained by the voice.
- Ring radius = the element's CSS radius × scale + the ring's padding, same padding on all sides.

## 8. Screen recording a real app or a chat UI

For footage of a real desktop app or a web chat (for example claude.ai using the product's connector):

- Record in the browser the owner actually uses for it (the profile names it). Another browser may be stuck at a bot check or lack their sign-in.
- If the agent's tab opens behind theirs, bring it forward with AppleScript (`set active tab index`); that needs an Automation grant from the owner.
- `ffmpeg -f avfoundation -capture_cursor 1 -framerate 30 -i "<screen>:none"` then crop; or `screencapture -v`. macOS asks for screen-recording permission the first time. Do a 3 s test take first.
- **Clean the frame:** password-manager "save login?" popups, extension borders, a second cursor or pill from automation, zoom not at 100 %, dark mode when the rest is light. Crop or hide them. Restore the owner's windows afterwards.
- **Tool-permission cards** interrupt takes. Ask the owner to pre-approve the tools themselves before recording. An agent never clicks Allow for them.
- **Chat answers vary between takes.** Keep a transcription per take; pick the take whose answer is right. Report the test chats left in their history.
- Production connectors: read-only tools only, sidebar closed, never re-film without asking.
- Laptop on battery can shut down mid-take: ask the owner to plug in, or keep the machine awake.

## 9. The drawn list

Keep a list per clip of what was drawn instead of captured, and give it to the owner: drawn windows (Finder, mail composer), drawn device chrome, redrawn text, shortened waits (with the real duration), replayed events (for example a locally replayed email rather than a real one), anything simplified to match the story (two files shown where the record has three).
