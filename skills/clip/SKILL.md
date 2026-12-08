---
name: clip
description: >-
  The single entry point for any product video or visual an agent makes for the owner. Use it whenever they ask for a demo video, a Slack or team clip, a walkthrough or a loom, or its script, a raw recording "so I can check", a before/after review page, image cards or a storyboard instead of a video, screenshots or a visual to show something, a keynote or demo-day film, a team or leadership demo, a showcase or launch film ("10/10", "go wild"), a dev-facing video, a live deck for a talk, a polish round on an existing clip ("this transition is choppy"), a closing bento, or "our usual playbook" / "like we usually do", even if they only say "a lil video" or "1/5". It rates the ask on the owner's tier scale, then runs that tier's recipe: model, length, review depth, what is forbidden, which skills to load.
metadata:
  version: "0.1.1"
---

# clip

One entry point for every product video or visual: from a screenshot answer to a 10/10 launch film. Rate the ask, then run the recipe for that tier. At a low tier, cut scope but keep what is shown polished. At a high tier, never cut information for looks.

## Step 0. Load the private layer

Read these if they exist, before anything else:

1. `~/.config/clip/profile.md`: the owner's project facts (paths, demo app, accounts, people and the rules about them, brand, audiences, where files go).
2. `~/.config/clip/taste.md`: the owner's dated feedback in their own words, their calibrations per tier, and the state of any series. Read it in full before a 3/5 or higher; skim the calibrations for lower tiers. Their next note is usually already in it.
3. `.claude/clip.md` in the current project: overrides for this project.

Profile facts beat the generic text here. Taste entries beat your own judgement on craft.

If none exists, ask these, one at a time, then offer to save the answers to `~/.config/clip/profile.md`:

1. What product is this, and where does it run (repo, local URL, staging)?
2. Who will watch it (yourself, the team, management, outside)?
3. Where should files go?
4. Who records the voice, if any, and in which language?

Run `scripts/doctor.sh <tier>` the first time, and whenever a tier needs a skill you have not used yet.

## Step 1. Intake: place the ask on the scale

The owner's scale is 1/5 to 5/5, with 10/10 above it for showcase work. Below 1/5 sit the things that are not produced videos at all. Walkthrough and live are formats with their own recipe.

| Tier | Recognise it by |
|---|---|
| visual | "show me", "give it to me visually", "use screenshots or whatever", a red/green test, status quo vs proposal, a question that is still open |
| raw | "raw", "bland", "simple", "so I can check before I approve", "for X to confirm", "very low effort videos, it's fine, but… every little detail", before/after of a fix |
| images | "little images", "a storyboard", "so I don't have to record VO", "each option has a little message" |
| walkthrough | "quick walkthrough", a screen recording to talk over, "status update", "tip of the iceberg", "stand-up", "casual video on Slack" that the owner records over the live app |
| 1/5 | "lil video", "1/5", "quick", same-day team demo, before/after "plus how it changed" for the team |
| 3/5 | "a demo I can share with the team before I deploy", "3/5", "make it actually good… not too marketing-y", exploratory clips for a team channel |
| 4/5 | "amping up", "SOTA video for my colleagues", one cohesive clip replacing several, a dev-facing clip |
| 5/5 | "demo day", the name of a regular team demo, "big demo", "same effort as the past demos", "our usual playbook" |
| 10/10 | "wow", "10 out of 10", "go wild", "from scratch, all out", leadership or an outside audience with a wow bar |
| live | "live demo", "presenter notes", "keynote", "I'll show it live", "no mp4" |

These phrases are examples. The owner's own phrases for each tier are in `taste.md`; read them before this table.

Rules for placing it:

- **If the tier is unclear, ask one line before anything heavy.** For example: "Raw capture for you to check, or a clip for the team?" Use the owner's own rating when they give one.
- **Never move an ask up or down a tier.** A raw check does not become a feature movie; a walkthrough does not become a keynote; a showcase does not become an Opus quick cut to save usage.
- **"Shorter" or the name of a recurring meeting describes the occasion and does not change the tier.** A film for the regular demo gets the full 5/5 playbook, and a short film gets the same care as a long one.
- **Only make a video of a result.** While something is still undecided, answer with a visual (tier visual).
- **Pick the cheapest thing that shows it**, inside the tier the owner meant. A low tier often means "no voice-over to record" rather than "a worse video": offer images when recording is the cost.
- **Match the effort and the wow to what is shown.** A rocket launch can take a big edit; a new button on a dashboard cannot. Say "this is too much" when it is; the owner would rather know.
- **Partners or another team get one video per change they must know about.** Do not merge topics.

## Step 2. Run the tier

Read `references/tiers/<file>.md` for the tier before starting. It has the steps, the review and the hand-back.

| Tier | File | Builder | Length | Review depth | Forbidden | Load |
|---|---|---|---|---|---|---|
| visual | `visual.md` | main session | n/a | each image once, full size | any video; filming an open question | nothing |
| raw | `raw-check.md` | main, or one Opus medium agent | real time, load trimmed | every detail of the behaviour | stage, music, cards, captions, Fable, stageshow, bento | nothing |
| images | `images.md` | main or Opus | 5–6 cards; 2 per option | each card full size | VO, 27-image dumps, crops that hide the flow | stageshow (stills) if drawn |
| walkthrough | `walkthrough.md` | main | 30–40 s status; 2–3 min stand-up | every value visible on the tab | keynote register, intro hype, the clip pipeline | prompter (script mode) |
| 1/5 | `quick-kit.md` | Opus low | 45–60 s, silent | contact sheet, a few frames, one fix pass | Fable; invented scenes, captions, cards or music unless asked | `scripts/kit/` |
| 3/5 | `produced-clip.md` | Fable | what the story needs, often 55–90 s | full frame protocol, instruction checklist | flag tiles, vanity metrics not picked, colleague names, two builders in one folder | stageshow |
| 4/5 | `produced-clip.md`, `dev-video.md` | Fable | 85–130 s | as 3/5 plus a followability pass | powerpoint density, carry gimmicks that hurt following | stageshow |
| 5/5 | `showcase-film.md` | Fable parts in parallel, Opus inventory and assembly | 2–5 min | every part full size, followability, objections pre-checked | an empty "today", AI clichés, projected text under 24 px, dropping a section without approval | stageshow, prompter |
| 10/10 | `wow-showcase.md` | 4 Fable concept builders, then the build | opener ~35 s, then the film | the skills' gates plus the owner's pick | video-game intro, "next iPhone" pathos, cutting information for looks | stageshow, motionmaxxing / onetake under `references/conflicts.md` |
| live | `live-deck.md` | Fable for the look, Opus for mechanics | the talk | click-through at projector size | unreadable type, network dependence | stageshow, prompter (deck mode) |

A non-narrated "snappy cut" (music, a mascot, no VO) is a named variant of 3/5 and 4/5 in `produced-clip.md`. VO stays the default from 3/5 up.

Craft references, read when the tier says so:

- `references/pipeline.md`: the coded deck, recording, timing, sound, contact sheets, versions.
- `references/captures.md`: real screens, capture settings, read-only discipline, Storybook, screen recording of a real browser.
- `references/transitions.md`: easing, durations, exits, the bugs already hit.
- `references/bento.md`: the closing bento.
- `references/copy.md`: on-screen text, the tics list, accuracy, names, logos.
- `references/review.md`: the review protocol by tier and the fault checklist.
- `references/agents-and-models.md`: models by tier, cost anchors, briefs, relaying feedback, limits, long-running agents.
- `references/gotchas.md`: disk, servers, shell, publishing, tooling traps.
- `references/conflicts.md`: where this skill overrides stageshow, motionmaxxing and onetake.

## Standing rules, every tier

1. **Direction first, then run through.** The concept, the opening and the tier are the owner's calls: put a short proposition to them (a sentence, three key frames, or a decision page) before spending tokens. Once agreed, run the whole pipeline without check-ins on craft and come back with a reviewed result. Adding or dropping a section, or anything that changes what the audience is told, goes back to the owner: "don't make the decision alone".
2. **One question at a time.** Never a list of questions in one message.
3. **Present every option.** When the owner names options, show all of them, including the one you think is weak. Never drop one silently.
4. **Turn every owner instruction into a checklist** (one line each, in their words) and verify each line on frames before showing anything. "1 by 1" means 1×1, not 1×2.
5. **Relay the owner's taste feedback to the builder verbatim.** Add only facts (a wrong number, a wrong name, a path). The builder does the design thinking. Your own review findings on a fresh render still go as a numbered fix list.
6. **Honest hand-back.** Say what was captured and what was drawn, what was made up or inferred, what you did not check (real-speed playback, sound), and which versions you rejected without showing.
7. **Version every render; never overwrite.** `name-v1.mp4`, `name-v2.mp4`. Keep the last approved version and say where it is.
8. **Full paths, and one `SCRIPTS.md` beside each video** with the VO script and the post text, updated after the final cut.
9. **Recompute every number** on screen, in the script and in the post. Count before you claim a size.
10. **No unasked features, no fakes that don't work.** No "demo mode", no extra alerts, no hidden toggles nobody asked for.
11. **Keep messages short and always give the why.** When you report something, say what it does and what it is for.
12. **Notify when done, and don't stall.** Ping the owner when a render or page is ready. If something blocks for more than a few minutes, say so and route around it.
13. **Read the history first from 3/5 up**: the taste log, and the previous sessions for this kind of piece (the profile says where they are). The owner expects found methods to be reused.
14. **One video at a time** unless the tier's recipe runs parallel parts in their own folders.
15. **Leave the machine as found**: demo data reset, servers you started stopped, temp files gone, disk checked.

## Dependencies

- Run `scripts/doctor.sh <tier>` first. It finds the skills and tools and prints one install line for anything missing.
- **stageshow** is required from 3/5 up and for live decks. Every produced clip is built on its faux UI and cursor demos.
- **motionmaxxing** and **onetake** are for 10/10 only, and always under `references/conflicts.md`. Loading four heavy skills at once compacts the context within minutes; brief builders to read named files instead.
- The owner may name other skills (a design skill, a copy skill). Load them for the builder, not instead of this one.

## Hand-offs

- **VO script, prompter, walkthrough script, live-deck presenter notes**: the `prompter` skill. It writes the spoken script, serves the teleprompter synced to the film, and takes the owner's comments. If it is not installed, hand the script as a file (`SCRIPTS.md`) and say so.
- **Voice** of everything the owner says or shows under their name (the post, a DM, the VO and walkthrough scripts, on-screen copy): the owner's voice skill if one exists (for example one made with `write-like-me`; the profile names it). This skill keeps the craft (how much text, where, how long, whether it is true). Without a voice skill, write plainly and short, and say it was not checked against their voice.
- **Write the VO only once the picture is settled**, then re-time it to the final cut.

## Hand-back

Keep it short and plain:

```
<what it is>: <full path> (<duration>), version vN. Previous approved: <path>.
- <what changed or what it shows, one line per part>
Captured vs drawn: <one line>. Made up or inferred: <list, or "nothing">.
Not checked: <real-speed playback / sound / projector / …>.
Scripts: <path>/SCRIPTS.md. <prompter URL if served>
```

Don't list what stayed the same. Ask a question only if a decision is the owner's and blocks the next step.

If the owner gave a note in this job that would apply to their next video too, and it is not in `taste.md`, you may end with one line: `Not in taste.md: "<their note>". Say "save it" if you want it kept.` One note at most, never a question, never repeated in a later message.

## Keeping your files current

These files are the owner's. Never write to them unless they ask, in this session, for that edit. When they ask, show the exact lines before saving.

- **`taste.md`**: worth a line when the owner has given the same note on two different videos. One entry per note, their words, unchanged: `2026-12-07 · 3/5 · <piece> · "<the note>"`. If a note stops being true, they delete it. Keep the file short enough to read in full.
- **`profile.md`**: worth an edit when a fact changed (URL, account, reset script, reference clip, brand colour). Replace the old line, don't add a second one.
- **`.claude/clip.md`**: same, for facts true in one project only.
- **Text they rewrote before sending** (the post, the VO): that belongs to their voice skill. They paste the draft and what they sent, and ask the voice skill to add the pair to its corrections.

If the owner asks how to make the next video better, give them this list.
