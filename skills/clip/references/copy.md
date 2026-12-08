# Copy: on-screen text, VO scripts, the post

Three kinds of text. When the owner has a voice skill (the profile names it), it owns the voice of all three: register, pronouns, punctuation, quotes. Defer to it; do not restate its rules here or in briefs. This file owns the craft: how much text, where, how long, and whether it is true.

| Text | Voice | Craft and mechanics |
|---|---|---|
| On-screen text (captions, bento tiles, drawn UI) | the owner's voice skill | this file |
| VO, walkthrough and prompter scripts | the owner's voice skill | `prompter`, with §5 here |
| Post with the video | the owner's voice skill | §6 here |

Without a voice skill, write plain, short sentences in the language the profile gives, and say the text was not checked against their voice.

## 1. On-screen text

- **As little as needed.** A caption exists only where the image cannot explain itself with the sound off. Most words on screen are the product's own.
- **And enough to stand alone.** Slides that obeyed "seven words at most" to the letter "felt like a CSS bug… missing context". A number has its unit and what it measures; a diagram has its ends named. Minimalist in style, not in information. Never cut a second sentence to make type bigger: resize the layout.
- **Full plain sentences**, the way a colleague would say it.
- **No meta text:** never "real screen", "demo data", "client side", "real conversation (excerpt)". No shot titles, chapter badges, numbered side lists, intro or outro cards.
- **One place for captions** through a clip, on a still image, held at least 0.4 s per word plus 1 s.
- **Don't state the obvious, don't hype.** "Exports are kept 7 days. They only include PDFs." says nothing the viewer needs.
- **Typography:** thin spaces before units and currency on screen; quotes and apostrophes as the voice skill says; a font-specific fix where the font needs one (the profile notes it).
- **Drawn UI gets real words too.** A forwarded email has a plausible body, not lorem.
- **No hover-word jargon translated badly:** use the word the product's users actually use.

## 2. The tics list

None of these in anything the owner will read or show, in any language, including your messages to them:

- Negation-first reveal: "It's not X, it's Y."
- Significance designation: "This is the key point."
- Abstraction agency: "The table shows…"
- Deferred noun: "Five of six form a group. The sixth, no."
- Coy or thesis-shaped headers.
- Aphoristic closer.
- Straw-man knockdown.
- Fragment cadence: "Simple. Fast. Safe."
- Dressed metaphor.
- Label-first framing, including colon-led punchlines: "Other file: the totals match."

Run every visible string through a copy skill and a humanizer if the owner has them, and say whether you ran them as tools or applied them by hand.

## 3. Accuracy

- Every number comes from the merged code, a real screen, the demo data file or a research file the profile names. When sources disagree, take the most conservative.
- A caption is true for every case it seems to cover. "Every import is instant" was wrong: large files queue. "Most imports are instant" fixed it.
- Check the product's real behaviour before drawing it (if the button opens the native share sheet, the clip shows the native share sheet).
- Recompute every derived number. Count before you claim a size.
- Check a live status (in production, behind a flag, open to whom) on the day, before the post or VO claims it.
- If the clip compresses a wait or draws something, the post or the hand-back says so.
- Don't sanitise product decisions out: "Don't censor importance of the product features or the decisions… I'm not telling you to simplify."

## 4. Names, logos, domains

- Third parties named on screen carry their official mark. "If you mention a third party, try to use their logos."
- The product's real logo, never its name typed as text in a header.
- Production values on screen (domains, addresses), never local-only renderings; the profile lists them.
- Seed and demo data use real-looking names: "Stop using like QA or Demo or weird key names."
- No teammates' first names on screen. Credit goes in the voice or the post, and only after a pre-clear if it is a claim about them.

## 5. VO script: the method that worked

The owner plays the finished video and records themselves over it, pausing between parts, then edits. So the script is a prompt for their own speech, not a text to read word for word. Write it once the picture is settled, then re-time it to the final cut.

- **Blocks per part**, not one line per screen: a heading with start time and approximate duration (about 10–30 s), then two to four sentences. An 84 s clip had six blocks. A ten-row table describing each screen was rejected: "this is just not it".
- **Their spoken register**, from their voice skill; sentences they can say in one breath. Do not write their fillers for them; leave room.
- **Before, then now.** What the user did before, what they do now.
- **Why it was built**, the intent behind the feature.
- **It adds what the picture cannot say**: the decision, the status, the ask ("if you see something weird, tell me"). It does not describe what is visible.
- **Stage notes only for cues**, in italics: a sound to leave room for, a window to switch to.
- Times are indicative; say so at the top.
- Items from the "what the clip leaves out" audit that the owner assigned to the voice go here.

**Learn how they speak** from their own recordings (the profile lists them): transcribe with `whisper-cli` (find the model with `mdfind -name "ggml-"`; convert to 16 kHz mono WAV first), then compare what they said to the script they had. They keep the structure and facts, and add the why. Transcripts mishear product names; correct them.

Hand the script to `prompter` to serve the teleprompter synced to the film. Without it, put the script in `SCRIPTS.md` beside the mp4.

## 6. The post

Two lines, posted with the video: what it is about in plain words, the real status, an invitation to reply in thread. No hype, no feature bullet list. Things that belong in the post or its thread, not in the clip: what is drawn or replayed, that waits are shortened, limits, a call to action, credit to the colleague whose idea it was.

Write it with the owner's voice skill. Hand it over in chat or `SCRIPTS.md`. Never post it.

## 7. Process

1. Picture first. Script only when the owner says the video is good.
2. Re-read their recorded speech and the taste log before writing.
3. Compute block start times from the final cut's durations and marks.
4. Read each block aloud at a normal pace against its window; it must fit with room to breathe.
5. Check for the tics. Check every claim against §3.
6. Save to `SCRIPTS.md` beside the mp4, with the post. Re-time both after any re-cut.
