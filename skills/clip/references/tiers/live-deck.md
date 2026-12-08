# Format: live deck and talk

The owner presents live. The deliverable is an offline HTML deck (and presenter notes when asked), not an mp4. "We won't need an mp4 output… nor the prompter notes" is a valid ask; so is a full talk kit.

## Builder

Fable for the look, Opus (main session) for the mechanics and the review. Load stageshow. For the notes and rehearsal, the `prompter` skill in deck mode.

## Typical shape

1. An intro that is "mega cool, pretty, not corny", 15–30 s, holding on its last frame. Offer three intros switchable by URL (`?intro=a|b|c`) and recommend one.
2. A holding screen while the owner switches window and demos live ("Live demo…" with animated dots, a seamless loop).
3. Back on the deck, next: the bento (wow, dense, diagonal entry, alive).
4. Next steps (ranked by size; unbuilt things drawn as unbuilt).
5. The small details worth knowing, as a designed screen, not a list.

## Mechanics

- Works offline over `file://`: local fonts, local logos, no network, no server.
- Keys: click, →, Space, Enter = next; ← or right-click = back; F = fullscreen; R = replay the screen; Home = intro. Cursor hidden.
- The screen number lives in the URL hash, so a reload resumes on the same screen.
- Seek-safe: `?slide=<n>&t=<ms>` renders any instant, so a script can film strips for review.
- Presenter notes in a local markdown file when asked; presenter view (P) if the deck has one.
- Run-of-show: what to click when, what to do after the last slide ("when I'm done with the slides, what do I do then?").

## Readability

At projector size: at least 24 px on the 1920 canvas, 26–28 px for a room. Check font-specific glitches at large sizes (one display font's apostrophe gap needed `-0.085em`). Unreadable type is the main failure of projected decks.

## Talk coaching to bake in

For a live talk the owner may be anxious and may freeze. Help them with structure, not volume:

- Record risky demos in advance; keep a recorded fallback for any live part.
- Say why, then the gains, then what's next. Product before tech.
- Rehearse once against the run-of-show; be ready an hour before.
- Low-key slides for internal talks; no QR codes unless asked.
- The owner may ask to show the setup itself (the prompter, the deck); open it, do not re-serve or rebuild it.

## Review

Click through every screen at projector size. Film each screen's strip at 10 fps and read it. Say what was not checked: real-speed playback in the browser, fullscreen, the projector itself.
