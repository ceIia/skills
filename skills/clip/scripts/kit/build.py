#!/usr/bin/env python3
"""Build a quick demo from a recorded take.

frames.json (from demo-helpers.ts Recorder) -> 30 fps segments at 1280x800, joined with
crossfades at each cut, last frame held, optionally framed on a 1920x1080 stage, optional
intro/outro cards and music (both off by default).

  python3 build.py take/frames.json demo-v1.mp4 --stage stage/
  python3 build.py take/frames.json demo-v1.mp4 --stage stage/ --cards --music lofi.wav
"""
import argparse, json, os, subprocess, sys, tempfile

p = argparse.ArgumentParser()
p.add_argument("frames")
p.add_argument("out")
p.add_argument("--stage", help="folder with bg.png and mask.png (and intro.png/outro.png for --cards)")
p.add_argument("--cards", action="store_true", help="add intro/outro cards from the stage folder (off by default)")
p.add_argument("--music", help="wav to lay under the video (off by default)")
p.add_argument("--lead", type=float, default=0.7, help="seconds trimmed from the start of the take")
p.add_argument("--trim-end", type=float, default=0.0, help="seconds trimmed from the end of the take")
p.add_argument("--xfade", type=float, default=0.6, help="crossfade over each cut")
p.add_argument("--hold", type=float, default=1.2, help="hold on the last frame")
p.add_argument("--intro", type=float, default=3.0)
p.add_argument("--outro", type=float, default=3.6)
a = p.parse_args()

FPS = 30
W, H, X, Y = 1280, 800, 320, 144  # hole of the stage window
data = json.load(open(a.frames))
frames = sorted(data["frames"])
cuts = sorted(data.get("cuts", []))
if not frames:
    sys.exit("no frames")
tmp = tempfile.mkdtemp(prefix="kitbuild-")


def ff(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


# 1. Split the take into segments at the cuts.
t0 = frames[0][0] + a.lead
t_end = frames[-1][0] - a.trim_end
bounds, start = [], t0
for c0, c1 in cuts:
    if c1 <= start or c0 >= t_end:
        continue
    bounds.append((start, c0))
    start = c1
bounds.append((start, t_end + 1e-6))
segments = [[f for f in frames if s <= f[0] < e] for s, e in bounds]
segments = [s for s in segments if len(s) >= 2]
if not segments:
    sys.exit("no frames left after lead, cuts and trim")

# 2. Encode each segment at its real timing, 30 fps, 1280x800 (screenshot-mode frames are 2560 wide).
paths = []
for k, seg in enumerate(segments):
    lst = os.path.join(tmp, f"s{k}.txt")
    lines = []
    for i, (ts, name) in enumerate(seg):
        nxt = seg[i + 1][0] if i + 1 < len(seg) else ts + 1 / FPS
        d = max(0.001, nxt - ts)
        lines.append(f"file '{os.path.abspath(name)}'\nduration {d:.4f}")
    lines.append(f"file '{os.path.abspath(seg[-1][1])}'")  # concat ignores the last duration otherwise
    open(lst, "w").write("\n".join(lines) + "\n")
    out = os.path.join(tmp, f"s{k}.mp4")
    hold = f",tpad=stop_mode=clone:stop_duration={a.hold}" if k == len(segments) - 1 and a.hold > 0 else ""
    ff("-f", "concat", "-safe", "0", "-i", lst,
       "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos{hold},format=yuv420p",
       "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", out)
    paths.append(out)
L = [dur(x) for x in paths]

# 3. Join segments with crossfades: offset_k = sum(L[0..k-1]) - k * xfade.
inputs, graph = [], []
for x in paths:
    inputs += ["-i", x]
prev = "[0:v]"
for k in range(1, len(paths)):
    off = sum(L[:k]) - k * a.xfade
    graph.append(f"{prev}[{k}:v]xfade=transition=fade:duration={a.xfade}:offset={off:.3f}[j{k}]")
    prev = f"[j{k}]"
main_len = sum(L) - (len(L) - 1) * a.xfade
n = len(paths)

# 4. Frame it on the stage.
if a.stage:
    bg, mask = os.path.join(a.stage, "bg.png"), os.path.join(a.stage, "mask.png")
    inputs += ["-loop", "1", "-t", f"{main_len:.3f}", "-i", bg, "-loop", "1", "-t", f"{main_len:.3f}", "-i", mask]
    graph.append(f"[{n + 1}:v]crop={W}:{H}:{X}:{Y},format=gray[m]")
    graph.append(f"{prev}format=yuva420p[app]")
    graph.append("[app][m]alphamerge[appm]")
    graph.append(f"[{n}:v]format=yuv420p[bg]")
    graph.append(f"[bg][appm]overlay={X}:{Y}:shortest=1,fps={FPS},format=yuv420p[framed]")
    prev, n = "[framed]", n + 2
total = main_len

# 5. Optional intro and outro cards.
if a.cards:
    if not a.stage:
        sys.exit("--cards needs --stage (intro.png, outro.png)")
    xi, xo = 0.8, 0.9
    inputs += ["-loop", "1", "-t", str(a.intro), "-i", os.path.join(a.stage, "intro.png"),
               "-loop", "1", "-t", str(a.outro), "-i", os.path.join(a.stage, "outro.png")]
    graph.append(f"[{n}:v]fps={FPS},format=yuv420p[ci]")
    graph.append(f"[{n + 1}:v]fps={FPS},format=yuv420p[co]")
    graph.append(f"[ci]{prev}xfade=transition=fade:duration={xi}:offset={a.intro - xi:.3f}[x1]")
    graph.append(f"[x1][co]xfade=transition=fade:duration={xo}:offset={a.intro + main_len - xi - xo:.3f}[carded]")
    prev, n = "[carded]", n + 2
    total = a.intro + main_len + a.outro - xi - xo

graph.append(f"{prev}format=yuv420p[v]")
maps = ["-map", "[v]"]
audio = []

# 6. Optional music.
if a.music:
    inputs += ["-stream_loop", "-1", "-i", a.music]
    graph.append(f"[{n}:a]atrim=0:{total:.3f},highpass=f=35,lowpass=f=4800,loudnorm=I=-21,"
                 f"afade=t=in:d=1.6,afade=t=out:st={max(0, total - 2.8):.3f}:d=2.8[aud]")
    maps += ["-map", "[aud]"]
    audio = ["-c:a", "aac", "-b:a", "192k"]
else:
    audio = ["-an"]

ff(*inputs, "-filter_complex", ";".join(graph), *maps,
   "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p", *audio,
   "-movflags", "+faststart", "-t", f"{total:.3f}", a.out)
print(f"{a.out}: {total:.2f} s, {len(L)} segment(s): " + ", ".join(f"{x:.2f}" for x in L))
subprocess.run(["rm", "-rf", tmp])
