# The closing bento

Clips and demo films end on a bento: one dense frame that holds what was shown, with real wow. It is the frame people screenshot and the one the owner judges hardest. The profile names the bar (their best bento) and the approved clip-level example. Look at both before designing, and read stageshow's bento reference and its `bento`, `hero-grid`, `staggered-bento` golds.

"No outro" means no outro *card* (a logo, a title, a thank-you). A closing bento that carries real content is expected on clips and demo films, unless the owner turns it down for that piece (a short film can find it "annoying"; ask when unsure).

## 1. Ask the tile list

Before designing, list every real fact the piece established and ask the owner which become tiles (AskUserQuestion multi-select, or a decision page). Preselect your pick. A cost tile is allowed when they pick it; never add a vanity metric they did not pick.

## 2. Rank and size

- Rank by real importance to the audience. Size follows importance: the hero (2×2) is the main thing the feature does, with real UI in it.
- Minor items get 1×1. "1 by 1" means 1×1, never 1×2.
- Never a feature-flag tile. Never a tile for a toast, a tooltip, a link lifetime or other plumbing.
- Two layers of one feature are one tile (import from a file and import from a link are one "imports anything" tile).
- No redundant tiles: two tiles that say the same thing merge.
- When there is more to show, make it denser: add a row or a column. Rank tiles A and B big, then "and also C, D" small. "I like showing off that we've done a million things."
- Ask of each tile: would a colleague say "nice" or "so what"? "So what" is not a tile.

## 3. Design each tile for its one thing

- Vary the kinds across the grid: real UI with a satellite, a stat, a real component, a small diagram, an object (a phone, a stack of pages), a conversation. No two neighbours of the same kind. Never title plus paragraph.
- Real fragments: crops of real captures at native scale, real values, real file names.
- Every stat names its subject and unit ("2 s to load a report, most of the time"; "replayed on 40 *what*?").
- Fill the tile. Too much air means the tile is too big or its content too thin.
- Faux UI looks like the real platform it imitates (avatars, role colours, the real send button).
- No first names of teammates. Fictional customer names are fine.

## 4. Grounds and texture

- Tile backgrounds are never plain flat grey across the board ("backgrounds is boring… every single time"). Vary grounds and put texture inside cards: soft gradients, faint dots, light, paper grain.
- One dark tile at most, usually the AI one, with two soft radial glows that drift slowly.
- Depth from shadows on objects inside tiles, objects hung off an edge, a slight rotation on paper.
- The ground never competes with the app; the profile names the ground. Showcase films use the dark world of WORLD.md.

## 5. Entrance and life

- Default entrance: diagonal, top left to bottom right (the profile can name another): `--order = row + col - 2`, about 120 ms apart, 550 ms each, rising about 24 px. It can combine with a slide-in.
- A thin rule that draws in at the top is part of the owner's style if their reference has it. Do not remove it as a bug.
- One to three tiles play a small action once, at their own instant after assembly: a bar fills, a chip pops, a sweep, a list resolves.
- **Then the grid stays subtly alive to the end.** A fully static bento felt like a waste. Two quiet gestures are enough: a glow sliding slowly along a tile's edge, a thin light travelling around a border. A heavier push "isn't very pretty/subtle". Nothing that competes with reading.
- At least 9–10 s on screen. Cursor out of frame before it starts. It is the only shot that takes a crossfade in.

## 6. Copy

- A bold lead and a grey continuation that read as one plain sentence. Never "Label. Fragment." ("QR code. No password."), no repeated strings, no meta ("excerpt", "real"), none of the tics in `copy.md`.
- If a fact already has a tile in an earlier bento (the profile's reference), reuse its wording so the two match.
- Sizes: Slack player (~700 px wide): leads and details 22 px on the 1920 canvas, hero 28 px. Projected: at least 24 px, 26–28 px for a room.
- Numbers, currency and units in the product's locale (the profile names it), with a thin space before units where the locale uses one.

## 7. Logos

Third parties carry their official marks next to the lead (the AI vendor, a payment provider, an integration). No sparkles, no letter in a coloured square. The AI chat tile uses the real logo and the real send button.

## 8. Review a bento

At full size, the last frame and a 10 fps strip of the assembly:

1. Where does the eye land first? Is it the hero, and is the hero the main point?
2. Cover the copy: can each tile still be told apart by its picture?
3. Read only the copy: is each tile a true plain sentence about something the product does?
4. Any tile bigger than its importance, mostly empty, or redundant?
5. Logos on third parties? Every number labelled?
6. Is it alive at the end, subtly?
7. Hold it next to the profile's reference bento. If yours is flatter or emptier, it is not done.

Redo the bento from scratch for each piece. Do not reskin the last one.
