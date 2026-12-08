# Tier: visual answer

The cheapest thing that shows it. No video.

## When

- "Show me", "give it to me visually", "use screenshots or whatever", "something more visual".
- Something is still undecided. A video is made for a result; while the question is open, the answer is a visual.
- A colleague asked "what will it look like for X?" (a screenshot of that case).
- A check that a test can answer better than a picture: a red/green test run.

## Forms, cheapest first

1. **Screenshots** of the real app in the state that matters, cropped on structural edges, one per point.
2. **A red/green test** when the question is "does it work".
3. **Status quo vs proposal**: two columns, the same screen or flow before and after the proposal, with one line under each saying what changes and for whom. Show the risk and the impact, not only the layout: who is affected, what would break, what it costs.
4. **A small markdown table with screenshots** (one row per case: case, before, after, status). Some reviewers prefer this to anything else; the profile may say who.
5. **A canvas of artboards** for proposed UI states (one artboard per state), when the owner asks to see "what these would look like with various states".

## Rules

- Real app, real pipeline, "not in a mock way, but fully faithful". Synthetic but realistic data, never a real client.
- On staging the profile may grant write access to stage a state; locally, reset what you change.
- Crop out what pulls the eye and means nothing (an impersonation bar, dev tools).
- Use the domain words the readers use (the profile lists them), not translations.
- Each image is looked at once, full size, before it is sent.
- Hand the files with full paths, or one page if there are more than four images.
- Do not propose a video as the answer. If the owner later wants one, it is a new ask at a tier they pick.
