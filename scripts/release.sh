#!/usr/bin/env bash
# Set the version everywhere and date the changelog, for one release.
#
#   scripts/release.sh <X.Y.Z>
#
# - .claude-plugin/plugin.json "version" (the one Claude Code reads; the marketplace
#   entry has no version on purpose, the docs say not to set both)
# - metadata.version in every skills/*/SKILL.md (what `npx skills` installs carry)
# - CHANGELOG.md: what is under "## [Unreleased]" goes under "## [X.Y.Z] - <today>"
#
# Plugin users only get a new copy when this version changes, so run it for every
# release you push. It runs no git: it prints the commands, you run them.
# Safe to run again with the same version. Works with macOS (BSD) and GNU tools.
set -eu

root="$(cd "$(dirname "$0")/.." && pwd -P)"
die() { echo "release.sh: $*" >&2; exit 1; }

new="${1:-}"
case "$new" in -h|--help|'') sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'; [ -n "$new" ]; exit $? ;; esac
echo "$new" | grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+$' || die "version must look like 1.2.3, got: $new"

plugin="$root/.claude-plugin/plugin.json"
changelog="$root/CHANGELOG.md"
[ -f "$plugin" ] || die "no $plugin"
[ -f "$changelog" ] || die "no $changelog"

old="$(sed -n 's/^ *"version": *"\([^"]*\)".*/\1/p' "$plugin" | head -1)"
[ -n "$old" ] || die "no \"version\" in $plugin"

# Refuse to go backwards: compare X.Y.Z field by field.
older() { # older a b: true when a < b
  awk -v a="$1" -v b="$2" 'BEGIN { split(a, x, "."); split(b, y, ".");
    for (i = 1; i <= 3; i++) { if (x[i] + 0 < y[i] + 0) exit 0; if (x[i] + 0 > y[i] + 0) exit 1 } exit 1 }'
}
older "$new" "$old" && die "$new is older than the current $old"

replace() { # replace <file> <tmp>: move tmp over file only when it changed
  if cmp -s "$1" "$2"; then rm -f "$2"; return 1; fi
  mv "$2" "$1"
}

# 1. SKILL.md frontmatter: metadata.version, added when the skill has no metadata yet.
#    Every skill is checked before anything is written.
for skill in "$root"/skills/*/SKILL.md; do
  awk -v v="$new" '
    NR == 1 && $0 != "---" { bad = 1 }
    /^---$/ && fm < 2 { fm++
      if (fm == 2 && !done) { if (hadmeta) { bad = 2 } else { print "metadata:"; print "  version: \"" v "\"" } done = 1 }
      print; next }
    fm == 1 && /^metadata:/ { meta = 1; hadmeta = 1; print; next }
    fm == 1 && meta && /^  version:/ { print "  version: \"" v "\""; done = 1; next }
    fm == 1 && meta && /^[^ ]/ { meta = 0 }
    { print }
    END { exit bad }
  ' "$skill" > "$skill.tmp" || {
    rm -f "$root"/skills/*/SKILL.md.tmp
    die "$(basename "$(dirname "$skill")")/SKILL.md: needs frontmatter, and \"  version:\" under its metadata: block"; }
done

# 2. plugin.json
tmp="$plugin.tmp"
sed "s/^\( *\"version\": *\"\)[^\"]*\"/\1$new\"/" "$plugin" > "$tmp"
replace "$plugin" "$tmp" && echo "  plugin.json      $old -> $new" || echo "  plugin.json      already $new"
for skill in "$root"/skills/*/SKILL.md; do
  name="$(basename "$(dirname "$skill")")"
  replace "$skill" "$skill.tmp" && printf '  %-16s metadata.version %s\n' "$name" "$new" || printf '  %-16s already %s\n' "$name" "$new"
done

# 3. CHANGELOG.md
if grep -q "^## \[$new\]" "$changelog"; then
  echo "  CHANGELOG.md     already has $new"
else
  grep -q '^## \[Unreleased\]' "$changelog" || die "CHANGELOG.md has no \"## [Unreleased]\" heading"
  # Warn when nothing was written under Unreleased.
  awk '/^## \[Unreleased\]/ { on = 1; next } on && /^## / { exit } on && NF { found = 1 } END { exit !found }' "$changelog" \
    || echo "  warning: nothing under [Unreleased] in CHANGELOG.md"
  tmp="$changelog.tmp"
  awk -v v="$new" -v d="$(date +%Y-%m-%d)" '
    /^## \[Unreleased\]/ && !done { print; print ""; print "## [" v "] - " d; done = 1; next }
    { print }' "$changelog" > "$tmp"
  mv "$tmp" "$changelog"
  echo "  CHANGELOG.md     added ## [$new] - $(date +%Y-%m-%d)"
fi

echo
echo "Check the diff, then run:"
echo
echo "  git add -A && git commit -m \"Release $new\""
echo "  git tag v$new"
echo "  git push origin main v$new"
