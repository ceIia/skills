# Tier: image cards and storyboards

Stills instead of a voiced clip. Often the right answer when the cost for the owner is recording a voice-over, not the look of a video.

## When

- "Nice little images that show and explain the various stuff, so I can still communicate on Slack and not have to record VO."
- "Just give me a little image-based storyboard. That will make it much simpler."
- Options for a decision: "a bunch of images… each option has a little message".
- The same treatment for a clip that already exists ("do the same for that clip").

## Forms

**Cards (5–6).** Each card: a title, one plain sentence in the owner's voice (their voice skill), a real crop of the product, invented but realistic data. One card per thing the viewer must take away. Render at 1920 wide.

**Storyboard.** One frame per step of a flow, in order, with the state that changes highlighted. A flag on/off pair when the point is the difference. Publish as one page.

**Option boards for a decision.** Two images per option, each with one short message. Prefer an end-to-end flow per option over tight crops: tight, shrunk crops make it "hard to project yourself in a flow". If a flow cannot be read from stills, say that a short silent end-to-end clip per option would serve better, and let the owner choose.

## Forbidden

VO; 27-image dumps ("a little overwhelming"); crops so tight the reader loses where they are; a card per minor detail.

## Making cards

- Playwright screenshots of the real screens at DPR 2, then a small HTML card template rendered with a separate browser context at DPR 2 and a height cap. A 4× context once made 6400 px cards.
- Re-crop any card whose text is unreadable at Slack size (about 700 px wide).
- Real crops follow `references/captures.md` (structural edges, native scale or smaller).
- Copy follows `references/copy.md`. The post that goes with the cards goes through the owner's voice skill.

## Review

Every card at full size, once, then the set in order as a reader would scroll it. Hand back the folder path, the card order, and the post text.
