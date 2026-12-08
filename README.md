# skills

Three agent skills I use every week. They work in Claude Code, and in any agent that reads `SKILL.md` folders.

| skill | what it does |
|---|---|
| [clip](skills/clip) | Makes product videos at the right effort. You rate the ask (screenshots, a raw check, a walkthrough, 1/5 up to a 10/10 launch film) and it picks the recipe, the model, the length and how deep the review goes. |
| [prompter](skills/prompter) | Turns a script into a teleprompter on your second screen, synced to the video if there is one. You can comment on the script from the prompter, and it helps you write lines that sound spoken. |
| [write-like-me](skills/write-like-me) | Builds a voice skill from what you actually wrote, then tests it on a real message and keeps it up to date. |

There's a page for each skill at [celiabourial.com/skills](https://celiabourial.com/skills), and the story behind them in [Skill Issue](https://celiabourial.com/blog/skill-issue).

Everything is in English. Ask your agent if you want another language, it translates the scripts and the prompter's UI text too.

## install

Skills only:

```bash
npx skills@latest add ceIia/skills
```

As a Claude Code plugin, which also installs the skills clip builds on (stageshow, motionmaxxing, onetake), pinned:

```bash
claude plugin marketplace add ceIia/skills
claude plugin install celia-skills@celia-skills
```

The first time clip runs, it checks what you have:

```bash
bash skills/clip/scripts/doctor.sh 5
```

## updating

The whole repo has one version. What changed is in [CHANGELOG.md](CHANGELOG.md). Nothing updates on its own.

Skills only:

```bash
npx skills check
npx skills update        # -g for skills you installed with -g
```

Claude Code plugin:

```bash
claude plugin marketplace update celia-skills
claude plugin update celia-skills@celia-skills
```

A prompter folder you already set up keeps its own copy of the files. Run `skills/prompter/scripts/init.sh` on it again to upgrade it, your script, video and comments stay.

## your own files

clip and write-like-me are generic. Your project facts and your taste go in files that the skills read when they exist:

- `~/.config/clip/profile.md`: paths, demo app, accounts, people, brand.
- `~/.config/clip/taste.md`: your feedback, dated, in your words.
- `.claude/clip.md`: per-project overrides.

## third-party skills

- [stageshow](https://github.com/benjitaylor/skills) (MIT): faux UI and cursor demos, the base for every produced clip.
- [motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) (Apache-2.0): only for 10/10 films.
- [onetake](https://github.com/feitangyuan/onetake) (PolyForm Noncommercial): only for 10/10 films.
