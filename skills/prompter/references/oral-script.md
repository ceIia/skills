# Writing a script that sounds spoken

A script written to be read on screen fails when spoken. The speaker stumbles, adds fillers, drops the numbers and runs long. What works is a loop: write, cut it down to spoken, record a take, compare the take with the script, fix the script.

## 1. Write, then cut to spoken

First write what each block must say. Then rewrite every block as the speaker would say it, out loud, and keep cutting until it is that.

- **One idea per block**, two or three sentences at most. If the picture runs longer than the words, don't fill: add one sentence and a note `*(let the picture run)*`.
- **Fill about 70 % of the slot** at about 2.5 words per second. A 20 s block holds about 35 words. The last block ends before the film does. Check the sum.
- **At most 3 items in a list**, never a list in a list. Extras go in a note: `*(if you want: ...)*`.
- **At most one number per block**, and only if it changes what the listener takes away. Round it ("about 1,200", "nine seconds"). Other numbers go on screen or in the message that goes with the video.
- **Soft opening.** One sentence of context first, then one fact at a time. Never three announcements in the first 15 s.
- **Keep what shipped apart from what is in progress.** For work in progress, say where it stands in the speaker's own careful words ("we're still working on it"), in the first person when it is their exploration.
- **Say the why, not the mechanics.** "We realised that ..., so we decided to ...". Speakers add the why on their own when the script lacks it; give it to them.
- **Short end, then questions.** A three-point recap without numbers, then an invitation to ask. No dated anecdotes, no names that don't serve the idea.
- **Link blocks the way the speaker does.** Learn their connectors from a take. One speaker used "On the X side", "Then", "In parallel", "And finally"; no title sentences, no colons.
- **Full spoken sentences**, the way they talk: their anglicisms, their "we" or "on". No noun phrases, no written turns. Don't write their fillers ("so", "like"): they add them anyway.
- **Pre-clear claims about colleagues.** If the script says what someone did or thinks, the speaker checks with that person before recording ("I'm going to say this in my video, is that OK with you?").

Example of a cut:

- Written: "Settings: one notification toggle; frequency inferred from usage."
- Spoken: "In settings there's just one notification toggle now, and we work out how often to send from how you use the app."

## 2. Record a take, transcribe it

Ask for a first take early: a phone memo or the first recording over the film. Recording costs the speaker time, so every take must teach the next script.

Transcribe locally:

```bash
ffmpeg -i take.mp4 -ar 16000 -ac 1 -c:a pcm_s16le take.wav
mdfind -name 'ggml-' | grep -i '\.bin$'          # find a whisper model already on disk
whisper-cli -m <model.bin> -l en -f take.wav -osrt -of take   # -l: the take's language
```

- `whisper-cli` comes from Homebrew `whisper-cpp`. large-v3-turbo is a good model. Don't download one without asking.
- If whisper is not available, macOS 26 has SpeechAnalyzer: a short Swift script with `SpeechTranscriber` transcribes a file on device.
- Fix obvious mistakes in brackets (product and people names are often misheard) and keep the timestamps.

## 3. Diff the take against the script

Put the take next to the script, block by block, with timings:

| Block | Planned | Said | Gap |
|---|---|---|---|

Then list:

- what they **cut** (numbers, long lists, whole blocks): cut it from the script too;
- what they **added** (the why, context, a call for questions): write it in;
- what they **simplified**: use their wording;
- **their words**: openers, connectors, anglicisms, sentence length, how careful they are about unfinished work;
- **where they ran early or late** against the picture: move or shorten blocks.

In one case a five-minute film took almost six to narrate. The speaker dropped every number and every long list, and improvised on one block. The fixes were the rules in section 1.

Show the speaker the diff every time. What to keep from it is their call: if they want it kept, they ask their voice skill to add it to `oral.md`.

## 4. Re-time after the final cut

When the film changes, the script's heading times must change with it. Re-check every block's slot and the 70 % fill, and re-check facts against anything that shipped since the script was written. Same for the message posted with the video.
