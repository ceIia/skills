# Changelog

What changed in each version of these skills. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [semver](https://semver.org/). One version covers the whole repo: the plugin and every skill in it.

## [Unreleased]

## [0.1.2] - 2026-12-08

### Changed

- clip: showcase films no longer default to a dark ground and bigger type. Ground and type come from the profile and the taste log, brand colours are accents, and the brand's font stays on its marks.
- clip: the stage kit's dark ground is a neutral black instead of indigo.
- clip: 10/10 openers go to the owner rendered and finished, with generated art rather than art drawn in code.

### Added

- clip: when a tool the result needs is blocked, the agent asks the owner instead of switching to a weaker plan.

## [0.1.1] - 2026-12-08

### Fixed

- clip: `npx skills` skipped it because its description wasn't valid YAML.

## [0.1.0] - 2026-12-08

First public version.

### Added

- clip: product videos at the right effort, from screenshots to a 10/10 launch film, with `scripts/doctor.sh` to check your setup.
- prompter: a script on a teleprompter on your second screen, synced to a video when there is one.
- write-like-me: builds a voice skill from what you actually wrote, then tests it on a real message.
