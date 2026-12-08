# Script format

The prompter reads `script.md`, a plain Markdown file. The same file is the script the speaker edits, so keep it readable as text.

## Timed script (voice-over over a video)

```markdown
# Voice-over · Sprint demo

Video: `demo.mp4` (2 min 18). Timings are indicative: speak at your own pace.

---

**0:00 · Opening (6 s)**
> Hi, a short one this week.

**0:06 · The new service (7 s)**
> Search is now its own service.
> A feature that needs it makes one call, and that's it.
*(the diagram builds on screen)*

**~1:28 · Speed (runs over the next part a little)**
> And no, it isn't slower.
```

- **Block heading:** a line that is only `**m:ss · Title (note)**`.
  - `m:ss` is where the block starts in the video, read from the real cut (not an estimate). `h:mm:ss` also works.
  - A leading `~` is allowed (`~1:28`) for "roughly here".
  - The separator can be `·`, `-`, `–`, `—` or `|`.
  - The note in brackets at the end is optional. Put the slot length there (`(6 s)`, `(1 min 20)`), plus anything for the speaker (`(32 s, the bento stays on screen)`). The first number of seconds in it sets the length of the last block.
  - `## 0:06 · Title` works too.
- **Spoken lines:** lines starting with `>`. Each line is one paragraph on the prompter, so break where the speaker breathes. Wrapping quotes `« »` or `" "` are stripped.
- **Notes for the speaker:** a line that is only `*(note)*`. Shown small and grey: what is on screen, a click cue, an optional detail ("if you want: ..."). Not read aloud.
- Plain text lines inside a block are shown as spoken lines too.
- Anything before the first heading (title, header) is ignored by the prompter. Put the header line there: **"Timings are indicative"**, the video name and its length.
- `---`, blank lines and other `#` headings are ignored.
- `**bold**` and `*italic*` inside a line are rendered.

## Untimed script (walkthrough, stand-up, talk notes, deck)

If no heading has a time, every `##` heading starts a block (the `#` title is skipped):

```markdown
# Stand-up notes

## Yesterday
> Finished the CSV export, it's behind a flag.

## Today (20 s)
> Wiring it to the settings page.
*(open the PR)*
```

Each block lasts its note's seconds if given, otherwise its word count at 2.5 words per second (4 s minimum). Its start shows as `~m:ss`. For a deck, write one `##` block per slide, in slide order.

## What timings drive

- In video mode, the video's clock decides which block is lit. The heading times must match the cut. Re-time after every re-edit of the film.
- In script-only mode, the built-in clock runs from block to block on these timings. The speaker can change speed with `[` `]`, or go by hand with `←` `→`.
- The bar under each heading fills over the block's slot. "Next block in N s" shows during the last 4 s.

## Comments file

`comments.jsonl` next to the prompter, one JSON object per line: `block` (title), `i` (block index), `start`, `line` (the exact line), `text`, `at`. A comment whose block title changed is shown under the block at the same index, marked with its old title.
