#!/bin/bash
# Set up (or upgrade in place) a prompter folder.
#
#   init.sh <folder> [--script path] [--video path | --no-video] [--deck path] [--port N] [--lang en|fr]
#
# Copies the latest prompter files from this skill into <folder>, links script.md
# (and video.mp4, deck if given), keeps an existing script/video/deck link and
# comments.jsonl, then prints the command to start the server and the URLs.
# Safe to run again. Bash 3.2 compatible.
set -eu

VERSION="2026-12-07"
here="$(cd "$(dirname "$0")/.." && pwd -P)"
assets="$here/assets"

usage() { sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }
die() { echo "init.sh: $*" >&2; exit 1; }

folder=""; script=""; video=""; novideo=0; deck=""; port=8765; lang=""
while [ $# -gt 0 ]; do
  case "$1" in
    -h|--help) usage 0 ;;
    --script) [ $# -ge 2 ] || die "--script needs a path"; script="$2"; shift 2 ;;
    --video) [ $# -ge 2 ] || die "--video needs a path"; video="$2"; shift 2 ;;
    --no-video) novideo=1; shift ;;
    --deck) [ $# -ge 2 ] || die "--deck needs a path"; deck="$2"; shift 2 ;;
    --port) [ $# -ge 2 ] || die "--port needs a number"; port="$2"; shift 2 ;;
    --lang) [ $# -ge 2 ] || die "--lang needs en or fr"; lang="$2"; shift 2 ;;
    -*) die "unknown option $1 (see --help)" ;;
    *) [ -z "$folder" ] || die "one folder only"; folder="$1"; shift ;;
  esac
done
[ -n "$folder" ] || usage 1
case "$port" in ''|*[!0-9]*) die "--port must be a number" ;; esac
case "$lang" in ''|en|fr) ;; *) die "--lang must be en or fr" ;; esac
command -v python3 >/dev/null 2>&1 || die "python3 is required (it runs the server)"

abspath() { # abspath <existing path>
  if [ -d "$1" ]; then (cd "$1" && pwd -P); else
    printf '%s/%s\n' "$(cd "$(dirname "$1")" && pwd -P)" "$(basename "$1")"; fi
}
relpath() { # relative link when the target is close by (the folder can move with it), absolute otherwise
  python3 -I -c 'import os,sys;r=os.path.relpath(sys.argv[1],sys.argv[2]);print(sys.argv[1] if r.count("..")>2 else r)' "$1" "$2"; }
link() { # link <target> <name>: symlink folder/name -> target (relative), backing up a real file
  local target dest
  target="$(abspath "$1")"; dest="$folder/$2"
  if [ -e "$dest" ] && [ ! -L "$dest" ]; then
    mv "$dest" "$dest.bak-$(date +%Y%m%d-%H%M%S)"; echo "  kept your old $2 as $2.bak-*"
  fi
  ln -sfn "$(relpath "$target" "$folder")" "$dest"
}

mkdir -p "$folder"
folder="$(abspath "$folder")"
[ -n "$script" ] && { [ -f "$script" ] || die "no such script: $script"; }
[ -n "$video" ] && { [ -f "$video" ] || die "no such video: $video"; }
[ -n "$deck" ] && { [ -e "$deck" ] || die "no such deck: $deck"; }

old=""
if [ -f "$folder/.prompter-version" ]; then old="$(cat "$folder/.prompter-version")"
elif [ -f "$folder/index.html" ]; then old="an older copy"; fi

for f in index.html player.html serve.py; do cp "$assets/$f" "$folder/$f"; done
echo "$VERSION" > "$folder/.prompter-version"
[ -f "$folder/comments.jsonl" ] || : > "$folder/comments.jsonl"

if [ -n "$script" ]; then link "$script" script.md
elif [ ! -e "$folder/script.md" ]; then
  if [ "$lang" = fr ]; then
    cat > "$folder/script.md" <<'EOF'
# Titre du script

Les temps sont indicatifs.

---

**0:00 · Ouverture (10 s)**
> Hello, petit point rapide sur ce qu'on a fait cette semaine.

**0:10 · Ce qui a changé (20 s)**
> Une idée par bloc, deux ou trois phrases au plus.
*(à l'écran : la page qui montre le changement)*

**0:30 · Fin (8 s)**
> Voilà, merci, et si vous avez des questions, allez-y.
EOF
  else
    cat > "$folder/script.md" <<'EOF'
# Script title

Timings are indicative.

---

**0:00 · Opening (10 s)**
> Hi, a quick update on what we did this week.

**0:10 · What changed (20 s)**
> One idea per block, two or three sentences at most.
*(on screen: the page that shows the change)*

**0:30 · End (8 s)**
> That's it, thanks. Any questions?
EOF
  fi
  echo "  wrote a starter script.md (edit it, or rerun with --script)"
fi

if [ "$novideo" = 1 ]; then
  if [ -L "$folder/video.mp4" ]; then rm "$folder/video.mp4"; echo "  removed the video link (script-only mode)"; fi
elif [ -n "$video" ]; then link "$video" video.mp4
  case "$video" in *.mp4|*.MP4|*.m4v|*.mov|*.webm) ;; *) echo "  warning: $video may not play in a browser (mp4 H.264 is safest)";; esac
fi

if [ -n "$deck" ]; then
  if [ -d "$deck" ]; then link "$deck" deck; deckurl="deck/"; else link "$deck" deck.html; deckurl="deck.html"; fi
elif [ -e "$folder/deck" ]; then deckurl="deck/"
elif [ -e "$folder/deck.html" ]; then deckurl="deck.html"
else deckurl=""; fi

# First free port from $port (serve.py does the same check and prints the port it really got).
free="$(python3 -I - "$port" <<'EOF'
import socket, sys
p = int(sys.argv[1])
for q in range(p, p + 50):
    s = socket.socket(); s.settimeout(0.3)
    busy = s.connect_ex(('127.0.0.1', q)) == 0
    s.close()
    if not busy:
        print(q); break
EOF
)"
[ -n "$free" ] || free="$port"

q=""; [ -n "$lang" ] && q="?lang=$lang"
langarg=""; [ -n "$lang" ] && langarg=" --lang $lang"
if [ -e "$folder/video.mp4" ]; then m="video (player synced to the prompter)"
elif [ -L "$folder/video.mp4" ]; then m="BROKEN video link: rerun with --video or --no-video"
else m="script only (Space counts down, then blocks advance on their timings)"; fi

echo
if [ -n "$old" ]; then echo "Prompter upgraded in $folder (was: $old, now: $VERSION)"
else echo "Prompter ready in $folder"; fi
echo "  script.md -> $(readlink "$folder/script.md" 2>/dev/null || echo 'local file')"
echo "  mode:     $m"
[ -n "$deckurl" ] && echo "  deck:     $deckurl (served by the same server, so it can talk to the prompter)"
echo "  comments: $folder/comments.jsonl"
echo
echo "Start the server in a terminal (it stays up while that terminal is open):"
echo
echo "  python3 -I '$folder/serve.py' '$folder' --port $free$langarg"
echo
echo "Then open, in one browser:"
echo "  prompter  http://127.0.0.1:$free/$q"
[ -e "$folder/video.mp4" ] && echo "  player    press O in the prompter (or http://127.0.0.1:$free/player.html$q)"
[ -n "$deckurl" ] && echo "  deck      http://127.0.0.1:$free/$deckurl"
[ "$free" != "$port" ] && echo "(port $port is taken, so $free was picked)"
exit 0
