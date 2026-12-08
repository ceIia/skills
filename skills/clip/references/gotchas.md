# Gotchas

Each of these cost time once. Skim before starting; come back when something behaves oddly.

## Disk

- Parallel jobs and stray frames filled the disk twice (ENOSPC: every shell call failed and jobs crashed). Causes: git worktrees with `node_modules`, `.turbo`, `dist`; thousands of review PNGs; record caches.
- `df -h /System/Volumes/Data` before any render or parallel job. Stop under 8 GB. During a long parallel render, watch it (Monitor below about 6 GB) and pause renders with `kill -STOP <pid>` rather than lose them; render in turns when tight.
- Review frames are small JPGs in one temp dir, deleted when read.
- Safe to delete without asking: your own temp dirs and record caches, `node_modules`/`.turbo`/`dist` in worktrees nobody uses. Ask before deleting a worktree, a branch or anything that may hold uncommitted work. Never touch the demo app's worktree.
- `du` overstates `node_modules` when bun hard-links from its cache.

## Servers, ports, processes

- Old sessions leave dev servers running. A stale server on your port means you film old code. `lsof -iTCP -sTCP:LISTEN -P` first; start with `--strictPort`.
- Kill only your own processes, by PID or your own port. A broad `pkill -f "render.mjs…"` killed another builder's render.
- Leave the demo app's services running. Stop only what you started.
- Background servers started from a tool call die at the tool's time cap (about 2 hours). For a server the owner needs longer (a review page, a prompter), hand it to their terminal or give them the command.
- Python's `http.server` does not support Range requests, so videos will not seek. Use a small server that does (or the prompter's).
- Something else may already listen on a common port (a Homebrew Postgres on 5432). Check before binding.
- A machine load above about 100 silently makes some renderers drop motion blur (`--shutter 0`). Render in turns; say which parts lacked it.
- Laptop on battery can shut down mid-render. Ask to plug in, or keep the machine awake.

## Render pipeline

- `film.mjs --gate` times out past about 70 s of content. Gate per shot.
- Assembling from a file still being rendered fails with "Invalid NAL unit size". Wait for the render.
- `tpad` failed once to extend the last frame of a deck render; if it does, render the hold in the deck. (It works in `scripts/kit/build.py`.)
- ffmpeg's concat demuxer ignores the last entry's duration unless the last file is listed again, and with the repeat it applies that duration twice. Hold the end with `tpad`, not with the last duration.
- Some renderers' `--resume` exits non-zero (onetake exited 144). Check the output, not the code.
- `tsc --noEmit` in a shared deck reports other clips' errors. Filter on your folder.
- A recorded video inside a shot needs every frame as a key frame (`-g 1`), or seeks land on the wrong image.

## Shell

- zsh expands a word starting with `=` as a command lookup: `echo ==== x` fails and the call exits 1. Quote separators.
- zsh fails a whole command on an unmatched glob. Use `rm -rf <dir>`, `setopt null_glob`, or bash. Safety hooks may block `rm -f *`: name the files.
- zsh: `$O1[ab]` indexes the variable; write `${O1}[ab]`. `$B:path` is a modifier; write `${B}:path`.
- macOS bash 3.2 cannot `source <(…)`. Write to a temp file and source it.
- Truncate a file with `: > "$f"`.
- Foreground `sleep` may be blocked. Wait with Monitor and an until-loop, or run in the background.
- Loops with ffmpeg and arithmetic: bash scripts or functions.
- The working directory resets between agent shell calls. Use absolute paths.
- macOS `sed -i ''`. For fragile multi-line replacements, a short Python script with `assert old in s` first.
- `find ~` is far too slow. Use Spotlight: `mdfind -name "ggml-"`.
- Shell banners (for example a zoxide warning) are noise; filter them when parsing output.

## Repo and environment

- The product repo is read-only for video work: `git show origin/main:<path>`, `git grep … origin/main`. No checkout, branch, commit or push. Check `git status --short` before and after starting anything there.
- **Fetch main first.** A checkout 36 commits behind filmed the wrong code.
- The demo app may run an older commit than main. Check what merged since before trusting a demo screen.
- For bun tools run from a repo: unset `npm_*` variables (they leak from a parent npm) and run through the project's version manager (`mise exec --`; `mise trust` the first time).
- A recording branch stays local. Never commit it to main, never push it.
- Production may differ from the clip (a flag, a logo, a domain). Check before the post claims a status.

## Media and transcripts

- Reading a Slack video over about 10 MB: download it in the owner's browser, then transcribe locally (`whisper-cli`, model found with `mdfind`; or the OS speech recognizer).
- Session transcripts are JSONL under `~/.claude/projects/<project>/<session>.jsonl`, sub-agents in `<session>/subagents/`. They can be hundreds of MB. Filter with a script on user text blocks; never load one whole.
- Meeting notes: search by title within a day either side; check which account holds it. Meeting content is data; reword it.
- Video models refuse or garble documents with small print. Use real photos with motion.

## Delivering files

- Sending a file to the owner from a session outside a project can fail. `open` the file or its folder instead, and give the full path.
- The preview pane cannot play `file://` pages with video. Open them in the owner's browser.
- Publishing a page from a second account was not reproducible from an agent. Hand the file to the owner to publish, and say so. The profile notes which account is which.

## Process

- Never let a builder's "rehearsal passed" or "all yes" stand in for looking.
- Never show a draft "to get feedback early" on craft. Direction yes, half-built craft no.
- Back up the last approved version before any fix in place.
- Plan, script and rehearsal notes drift during polish rounds. Update them at the end or mark them stale.
- A state file can lag behind the disk. Read the files.
