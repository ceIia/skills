#!/usr/bin/env bash
# clip doctor: finds the skills and tools clip builds on, prints one install line for what is missing.
# Usage: doctor.sh [tier]   tier: visual|raw|images|walkthrough|1|3|4|5|10|live (default: 5)
#        "loom" is accepted as an alias for walkthrough.
# It also makes one request to GitHub (3 s timeout, silent offline) to say when a newer
# celia-skills is out, with the command to update. CLIP_NO_UPDATE_CHECK=1 skips it.
tier="${1:-5}"
[ "$tier" = loom ] && tier=walkthrough
missing=0

find_skill() { # $1 = skill name; prints the path if found
  local n="$1" d
  for d in "./.claude/skills/$n" "./.agents/skills/$n" "$HOME/.claude/skills/$n" "$HOME/.agents/skills/$n"; do
    [ -f "$d/SKILL.md" ] && { echo "$d"; return 0; }
  done
  d=$(find "$HOME/.claude/plugins/cache" -path "*/$n/SKILL.md" -maxdepth 7 2>/dev/null | head -1)
  [ -z "$d" ] && d=$(find "$HOME/.claude/plugins/cache" -path "*$n*/SKILL.md" -maxdepth 7 2>/dev/null | head -1)
  [ -n "$d" ] && { dirname "$d"; return 0; }
  return 1
}

check_skill() { # $1 name, $2 required|optional, $3 install line, $4 note
  local p
  if p=$(find_skill "$1"); then printf '  ok       %-14s %s\n' "$1" "$p"
  else
    printf '  %-8s %-14s %s\n' "$( [ "$2" = required ] && echo MISSING || echo optional)" "$1" "$3"
    [ -n "$4" ] && printf '           %-14s %s\n' "" "$4"
    [ "$2" = required ] && missing=1
  fi
}

check_tool() { # $1 cmd, $2 required|optional, $3 hint
  if command -v "$1" >/dev/null 2>&1; then printf '  ok       %-14s %s\n' "$1" "$(command -v "$1")"
  else printf '  %-8s %-14s %s\n' "$( [ "$2" = required ] && echo MISSING || echo optional)" "$1" "$3"; [ "$2" = required ] && missing=1; fi
}

need_stage=optional; need_motion=skip
case "$tier" in 3|4|5|live) need_stage=required ;; 10) need_stage=required; need_motion=optional ;; esac

echo "clip doctor (tier $tier)"
echo "skills:"
for s in prompter; do check_skill "$s" optional "npx skills add ceIia/skills --skill prompter" "VO scripts, walkthroughs and live talks use it; without it the script is handed as a file."; done
check_skill stageshow "$need_stage" "npx skills add benjitaylor/skills --skill stageshow"
if [ "$need_motion" != skip ]; then
  check_skill motionmaxxing optional "npx skills add Tejashmakwana/motionmaxxing" "10/10 only, and always under references/conflicts.md."
  check_skill onetake optional "npx skills add feitangyuan/onetake" "10/10 only, and always under references/conflicts.md."
fi
echo "tools:"
check_tool ffmpeg required "brew install ffmpeg"
check_tool node required "brew install node"
check_tool python3 required "xcode-select --install"
check_tool whisper-cli optional "brew install whisper-cpp   (to transcribe voice-over takes)"
if node -e "require.resolve('playwright')" >/dev/null 2>&1 || node -e "require.resolve('playwright-core')" >/dev/null 2>&1 || [ -d "$HOME/Library/Caches/ms-playwright" ]; then
  echo "  ok       playwright"
else
  echo "  optional playwright     npm i -D playwright && npx playwright install chromium   (captures and raw recordings)"
fi
echo "private layer:"
for f in "$HOME/.config/clip/profile.md" "$HOME/.config/clip/taste.md" "./.claude/clip.md"; do
  [ -f "$f" ] && echo "  ok       $f" || echo "  none     $f"
done

# Newer version out? Prints one line when behind, nothing otherwise. Never updates anything.
update_check() {
  local skill_dir root here_v latest how
  [ -n "${CLIP_NO_UPDATE_CHECK:-}" ] && return 0
  command -v curl >/dev/null 2>&1 || return 0
  skill_dir="$(cd "$(dirname "$0")/.." && pwd -P)" || return 0
  here_v="$(awk '/^---$/ { if (++n == 2) exit; next } n == 1 && /^  version:/ { gsub(/[" ]|version:/, ""); print; exit }' "$skill_dir/SKILL.md")"
  [ -n "$here_v" ] || return 0
  latest="$(curl -fsSL --max-time 3 https://raw.githubusercontent.com/ceIia/skills/main/.claude-plugin/plugin.json 2>/dev/null \
    | sed -n 's/^ *"version": *"\([0-9.]*\)".*/\1/p' | head -1)"
  [ -n "$latest" ] || return 0
  awk -v a="$here_v" -v b="$latest" 'BEGIN { split(a, x, "."); split(b, y, ".");
    for (i = 1; i <= 3; i++) { if (x[i] + 0 < y[i] + 0) exit 0; if (x[i] + 0 > y[i] + 0) exit 1 } exit 1 }' || return 0
  root="$(dirname "$(dirname "$skill_dir")")"
  case "$skill_dir" in
    */plugins/cache/*|*/plugins/marketplaces/*) how="claude plugin marketplace update celia-skills && claude plugin update celia-skills@celia-skills" ;;
    *) if [ -d "$root/.git" ] && [ -f "$root/.claude-plugin/plugin.json" ]; then how="git -C '$root' pull"
       elif [ "$(dirname "$root")" = "$HOME" ]; then how="npx skills update -g"   # ~/.agents/skills/clip and the like
       else how="npx skills update -p   (from the project the skills are in)"; fi ;;
  esac
  echo "celia-skills $here_v installed, $latest available: $how"
}
update_check

[ "$missing" = 1 ] && { echo "Install the MISSING lines above, then run again."; exit 1; }
echo "ready."
