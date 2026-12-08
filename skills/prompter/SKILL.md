---
name: prompter
description: Turn any script into a working teleprompter on a second screen, synced to a video when there is one, and help write the script so it sounds spoken. Use when someone asks for a prompter, teleprompter or prompteur, says "set up the recording", is recording a voice-over over a video, needs a walkthrough, loom or stand-up script, talk notes or presenter notes, is rehearsing a demo or a live talk, or wants to review a script by leaving comments on it.
metadata:
  version: "0.1.2"
---

# prompter

A small local web app that shows the script on one screen, like a teleprompter. With a video, a player window plays the film and the prompter follows its real timecode. Without one, the prompter runs on its own clock. The speaker can click any line to leave a comment, and the agent reads and resolves those comments.

Files: `assets/` (`index.html` prompter, `player.html` video window, `serve.py` server), `scripts/init.sh` (setup and upgrade), `references/` (script format, oral writing, live talks).

## When to use

- A voice-over to record over a finished video. Set the prompter up by default whenever someone will record a VO; don't wait to be asked.
- A walkthrough (a screen recording you talk over), a stand-up or a casual update: script only, no video.
- A live talk with an HTML deck: presenter notes that follow the slides.
- Reviewing a script: the speaker reads it at speaking size and comments line by line.

## The three modes

| Mode | When | How it runs |
|---|---|---|
| Video | `video.mp4` is linked | `O` opens the player. Space counts 3-2-1 and plays the film; the prompter follows its timecode. |
| Script only | no video | Space counts 3-2-1, then blocks advance on their own timings. `←` `→` to go by hand, `[` `]` for speed, `A` to stop at the end of each block. |
| Deck | a deck page sends `{slide:n}` | The prompter shows block n. One `##` block per slide, in order. |

Deck snippet (the deck must be served by the same server, so use `--deck`; `file://` pages can't reach it):

```html
<script>
const prompter = new BroadcastChannel('prompteur');
function tellPrompter(n) { prompter.postMessage({ slide: n }); } // call on every slide change, 1 = first slide
</script>
```

## Setup

```bash
<skill>/scripts/init.sh <folder> --script SCRIPT.md [--video film.mp4] [--deck deck/] [--port 8765]
```

- Copies the latest prompter into `<folder>`, links `script.md` (and `video.mp4`, `deck`), creates `comments.jsonl`, writes a starter script if there is none.
- Run it again on an existing prompter folder, even an old hand-made copy, to upgrade it in place. Links and comments are kept. Always set up from this skill, never by copying an older prompter folder: that is how comments and the quiet bar got lost once.
- `--no-video` removes the video link (script-only mode).
- It prints the exact server command and URLs. "Set it up" means: run it, start the server, open the prompter in their browser with script and video loaded. Also give them the command for their own terminal: a background process started by the agent dies after about 2 hours. `serve.py` picks the next free port if the default is taken and prints the one it got. Never stop a server you didn't start.
- If you can't drive their browser, `open <url>`.

## Language

Everything is in English: the prompter UI, the starter script and these docs. For any other language, ask your agent. It translates the script and, if the speaker wants it, the UI strings (`STR` in `assets/index.html`, `S` in `assets/player.html`, and the `--lang` option of `init.sh` and `serve.py` that picks them).

## How the speaker records

1. Open the prompter URL. Press `O` to open the player. Both windows must be in the same browser (they talk over BroadcastChannel).
2. Drag the player to the screen being recorded, click it, press `F` for full screen.
3. Put the prompter on the other screen. Start the recorder (Screen Studio, QuickTime) on the player screen.
4. Press Space: 3-2-1, then the film plays. Space again pauses both. The player is muted; the voice is recorded on its own.
5. Retakes: `A` stops at the end of each block, `r` redoes the current block from just before it, `1`-`9` jump to a block.

Other keys: `Shift+R` start, `↑` `↓` scroll, `+` `−` text size (44 px default), `M` mirror, `L` reload, `?` help. The script reloads every 5 s while paused, so edits show up live.

## Comments

Clicking a line opens an inline box (Enter saves, Shift+Enter new line, Esc cancels). Each comment is one JSON line in `<folder>/comments.jsonl`:

```json
{"block":"Opening","i":0,"start":"0:00","line":"the exact line","text":"the comment","at":"2026-12-07T14:02:11"}
```

To resolve: edit the script (the file `script.md` links to), move the handled lines from `comments.jsonl` to `comments-done.jsonl`, and tell the speaker, comment by comment, what changed. The prompter shows only what is left in `comments.jsonl`.

## Writing the script

Format: `references/script-format.md`. How to make it sound spoken, and the record-transcribe-diff loop: `references/oral-script.md`. Live talks, rehearsal and projector rules: `references/live-talk.md`. Send the whole script again after every round of edits, not a diff.

The speaker's edits to `script.md` and the take diff show how they really talk. Show them the diff and stop there. If they want the next script to start closer, they ask their voice skill to add the lines they changed to its spoken notes (`oral.md`). Don't write to the voice skill from here.

## Hand-over checklist

- [ ] Script blocks timed against the final cut, every block within ~70 % of its slot (re-time after the last edit).
- [ ] Set up with `init.sh` from this skill; it printed the right mode (video or script only).
- [ ] The person has the terminal command and the URL; the port was free.
- [ ] Prompter opened in their browser: blocks show, the player plays and seeks, a test comment saved (then removed).
- [ ] Told them the keys they need: `O`, `F`, Space, `A`, `r`, `?`.
- [ ] Claims about colleagues cleared with them before recording.
- [ ] After recording: stop only the server you started, resolve the comments.
