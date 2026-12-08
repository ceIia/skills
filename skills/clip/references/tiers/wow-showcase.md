# Tier 10/10: the showcase bakeoff

For "go wild", "10 out of 10", "re-go from scratch… use all we have at our disposal". Not a polish of the previous film: a new thing that is better. "Never answer 'make it better' with an iteration of the same film."

## When

The owner says 10/10, "wow", "fully unshackled", or a 5/5 film was judged "5/10… bare minimum corpo slop". Usually leadership or an outside audience.

## Builder and cost

Four Fable builders, one concept each, in parallel, each in its own folder. Tens of dollars and about half an hour for four openers of ~35 s each. Orchestration costs about as much as the builders; keep the main session lean.

## Steps

1. **Concepts first.** Write four concept prompts (A–D) with different ideas, including one carte blanche. Lift any genre lock if the owner said "go wild" and relay that to all four.
2. **Brief** each builder with the reading order (named files, not whole skills): stageshow first (the base), then the motionmaxxing files on idea, world, judgement, transitions, UI demo and slop, then onetake's rhythm and composition, then the taste log. Brand capture from the profile, not from a site scraper (see `references/conflicts.md`).
3. **Build openers** with the heavy skills' runtime and gates (for motionmaxxing: idea, storyboard, render, `look.py`, `lint.mjs`, gates G0–G5), under this skill's precedence rules: reading holds, ground, no clichés, no fluff.
   - An opener is rendered, in motion and finished. Stills, key frames or a concept that "will work once animated" are a draft, and drafts don't go to the owner at this tier.
   - Fewer things, finished. The 5/5 habit of showing volume doesn't apply to an opener: pick what earns the wow and make it look done.
   - Paintings, illustrations and textures come from an image model when one is available. Art drawn in code reads as a draft. If image generation is blocked, the builder says so and the main session asks the owner (see `agents-and-models.md` §7); it never switches to code-drawn art on its own.
4. **Blind review page**: the four openers side by side, unlabeled, plus your ranking with one line of reasoning each. Give it to the owner and wait for the pick.
5. **Build out** the picked concept to the full film using `showcase-film.md` for structure, script and prompter.

## Judge every beat for proportion

Is this corny? Is the wow proportionate to what it shows? "If you want to demo a rocket launching… a crazy edit is fitting. If you have a dashboard where you added a button and you do a crazy thing, it's not." Tell the owner when it is too much: "I would rather say something is too much than not know."

## Forbidden

A video-game intro ("felt as fluff"), "next iPhone" pathos, a smiling stock person, departure boards and other AI-video clichés, 3D or generated hero moments that carry no information, cutting information, real screens or impact for looks, synthesized sound design under a VO film.

## Parallel builder hygiene

Each builder kills only its own process or port: a `pkill -f "render.mjs…"` matched other builders' renders and killed one. Machine load above about 100 silently forces some renderers to drop motion blur (`--shutter 0`); render in turns when the load is high, and say when a part was rendered without it.
