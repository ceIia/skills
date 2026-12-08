# Live talks

For a talk in a room or on a call: a deck, a live demo, or a film played while the speaker talks over it.

## Run of show

Write it before the slides. One line per step, with who does what and how long:

```markdown
1. 0:00  Intro screen, I say why we built it (30 s)
2. 0:30  "Live demo..." holding screen, I switch to the browser tab (2 min)
3. 2:30  Back to the deck, next: results (45 s)
4. 3:15  Next steps, then "questions?"
```

Answer "when I'm done with the slides, what do I do?" in it: the last line says what is on screen at the end and who speaks next.

## Presenter notes

- Keep them in a local Markdown file, one `##` block per slide, and show them with the prompter in deck mode (`init.sh <folder> --script notes.md --deck <deck folder>`).
- The deck sends `{slide:n}` on every slide change (snippet in `SKILL.md`). It must be served by the same server as the prompter.
- Notes are cues, not a script to read: one or two short lines per slide, plus the one number to remember.
- A film narrated live works like a voice-over: the prompter in video mode, the film on the projector.

## Deck controls to provide

- `→` / Space / click: next. `←`: back. `F`: full screen. `Home`: first slide.
- The slide number in the URL (`#3` or `?slide=3`) so a reload or a crash resumes where it was.
- A holding screen for live demo switches ("Live demo..."), so the room doesn't watch a frozen slide.
- Works offline. No network, local fonts and images.

## Projector rules

- Text at least 20 to 24 px at 1920 wide; 26 to 28 px for anything that must be read from the back of a room. Browser chrome, URLs and labels too.
- Windows about 1700 px wide, not edge to edge.
- Light mode, browser zoom at 100 %, no password manager pop-ups, notifications off.
- Check it full screen on the real screen or projector, at real speed, before the day.

## Rehearse

- Rehearse out loud at least once with the timer, the deck and the demo, then fix the notes. Record that run if possible and use `oral-script.md` on it.
- Ready at least an hour before: deck open, demo account logged in, tabs in order, server running, fallback ready.
- **Record a fallback in advance.** A short video of the demo working. If the live demo fails, play it and move on.

## Coaching

These come from talks that went badly and the advice that followed:

- **Why, then gains, then what's next.** Open with the problem and why it matters. The first question a room asks is "OK, and why are we doing this?".
- **Product before tech.** Show what changes for the user first. The stack comes after, if asked.
- **One idea per slide**, one number per slide at most.
- **Loud and clear**, slower than feels natural. Pauses are fine.
- **Short end, then questions.** Have two or three likely questions ready.
- Nerves are normal. A recorded fallback, a rehearsed opening and notes in front of you take most of the risk out.
