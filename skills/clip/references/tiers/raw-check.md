# Tier: raw check and before/after review page

Plain recordings of the real app at real speed, so the owner (or a reviewer they name) can check a behaviour. Low effort in look, full rigour in checking. Minutes, not hours.

## When

- "Just a raw recording so I can check", "I was too lazy to go into the browser", "film the scenarios so X can confirm", "very bland, simple, raw videos".
- "Before and after, ideally videos… very low effort videos, it's fine, but I want to review everything and see every little detail."
- A per-PR review video for the team (A to Z, with short annotations only if asked).

If unsure between this and a clip: ask one line ("raw capture for you to check, or a clip for the team?").

## Forbidden

Stage, pastel ground, music, intro or outro cards, captions pipeline, stageshow, a Fable builder, a bento. Escalating this into a produced film is the most common failure of this skill.

## Builder

The main session, or one Opus agent at medium effort for a before/after page (about 20 minutes).

## A. Raw check (one scenario or a few)

1. Record the real flow with Playwright `recordVideo` (or `video: 'on'`) at 1280×800, one continuous take per scenario, real speed. Raw Playwright video is right here; it is wrong for a demo.
2. Take a screenshot at each state that matters.
3. Trim the page-load seconds at the start of each take.
4. Disclose every fake: stubbed services, invented data, anything that differs from production ("Two differences from the real thing: …").
5. Hand the files with full paths and one line per scenario. Nothing else to read.

Rules:

- Film after the change is merged, or from the branch under review; the journey on screen must be the current one.
- Never on a colleague's account. Synthetic, realistic data (the profile has the fictional clients).
- The recording often exposes a scope problem in the code (a path no longer tested, a case the fix missed). Report it as a finding.
- It runs alongside the PR, not before it: the owner may say "in the meantime, open the PR".

## B. Before/after review page

The recipe that was accepted, about 20 minutes on Opus medium.

1. **Reproduce first.** Real app, real processing pipeline, real database, no mocks of the product's own code. Generate synthetic but realistic input files. Take stills of each failing case.
2. **Two worktrees.** "Before" from the merge-base, "after" from the branch. Same input files, same database, same cache (for example a cache of any paid API call, so replays cost nothing).
3. **One continuous take per case and per side**, 1280×800, Playwright `recordVideo`. If the take needs another user (a user, then an admin), swap cookies mid-take rather than cutting. Have the recorder log the timestamp of each key moment; those become the chapter links.
4. **Trim the load time** at the start of each take.
5. **Encode** each take small and seekable, with a poster frame:
   ```bash
   ffmpeg -y -i take.webm -c:v libx264 -crf 28 -preset veryfast -pix_fmt yuv420p -movflags +faststart N.mp4
   ffmpeg -y -ss 2 -i N.mp4 -frames:v 1 -q:v 3 N.jpg
   ```
6. **Build the page** from `templates/before-after/`: tabs per case plus an overview, a three-box story per case (what was seen, why, what the change does), two players side by side with "Play both", "Pause both" and 1.5×, timestamp links under each player, then still pairs per screen with click-to-zoom. Fill `cases.js`; the page itself does not change.
7. **Restore the database** (reset script or `reset.sql`) after the takes. Leave nothing in the "before" state.
8. **Publish so the reader can open it.** Ask which account or audience before publishing: a page published on the wrong account cannot be opened by the colleague it is for. If publishing is not possible from here, hand the folder and let the owner publish.
9. **Hand back** the page path, one line per case, the findings the recordings exposed, and what the page does not show.

## Review

Every detail of the behaviour, not the look: each case shows the bug before and its absence after, on every screen the case touches; the chapter links land on the right second; nothing in the takes is stale.
