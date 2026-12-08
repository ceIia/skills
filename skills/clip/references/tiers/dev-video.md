# Variant: the dev-facing video (usually 4/5)

A clip for the engineering team. Fully technical, and it must look top-tier: "fully dev/technical oriented (which doesn't mean it should not look mega good)". Same pipeline and builder as `produced-clip.md`.

## The message

Lead with what a developer can now do easily (the capability as payoff), not with the guardrails. Guardrails come later, as "why it stays easy". Check the core message with the owner in one line before building; it is often not the one you would pick.

## Material

Code, queues, tables, logs and terminal output, no client screens. Real runs beat mock-ups:

- Run the real thing locally on a test database with a synthetic fixture: real logs, real rows, real counts.
- State the cost of any paid run before running it.
- Capture a real failure (a lint or check error) by making the mistake, then reverting.
- Keep any recording branch local: never commit it to main, never push it.
- Fetch the main branch first; a stale checkout films the wrong code.

## What worked and what did not

- Successive full windows of code with one lit band read as "a very good looking powerpoint", too dense, however polished.
- A continuous camera carrying one object through a space was "worse… very hard to follow… not really clean". Do not prescribe a carry or continuous camera; frame-by-frame review did not catch that it was hard to follow.
- **What was approved:** one scrolling page, one block at a time, each block small enough to read in its hold. "It does lack a little amount of… magic", so push the craft, not the concept.
- A timing diagram must show its point at a glance. A wait bar reads as lost time unless the picture says what it saves; check the real run first.

## Openings

Show three openings as a decision page (strips of frames drawn with the real code), with your pick, and wait for the owner's. Then run through without check-ins.

## Bento

Ask the owner the tile list (a multi-select of real facts from the PR). A cost tile is fine when they pick it. Every tile names what it measures ("replayed on 40" what?). Merge tiles that say the same thing.

## Review

Full protocol, plus the followability pass in `references/review.md`. Say plainly that real-speed reading was not checked.
