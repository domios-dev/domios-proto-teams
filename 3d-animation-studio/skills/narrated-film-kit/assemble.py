"""Assemble a narrated film. python assemble.py PROJECT OUT.mp4 [--height 540] [--audio mix.wav] [--end SECONDS]"""
import argparse, csv, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

FPS, HANDLE, LIMIT = 24, 6, 42


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{cmd[0]} failed: {r.stderr[-600:]}")
    return r.stdout


def newest(folder, name):
    found = sorted(folder.rglob(name), key=lambda f: f.stat().st_mtime) if folder.exists() else []
    return found[-1] if found else None


def shot_list(project, end):
    text = (project / "SHOTLIST.md").read_text(encoding="utf-8")
    rows = [(m[1], float(m[2]), float(m[3])) for m in re.finditer(r"^\|\s*(\w+)\s*\|\s*([\d.]+)\s*-\s*([\d.]+)\s*\|", text, re.M)]
    rows.sort(key=lambda r: r[1])
    if not rows or rows[0][1] != 0:
        raise SystemExit("SHOTLIST.md needs rows like | 1a | 0-8 | ... |, and the first shot must start at 0")
    if len({r[0] for r in rows}) != len(rows):
        raise SystemExit("a shot ID appears twice in SHOTLIST.md")
    end = end or rows[-1][2]
    starts = [r[1] for r in rows] + [end]
    if any(b <= a for a, b in zip(starts, starts[1:])):
        raise SystemExit("shots must start at different times, and the film must end after the last start")
    return [(rows[k][0], round(starts[k] * FPS), round(starts[k + 1] * FPS)) for k in range(len(rows))], end


def segment(project, tmp, height, shot):
    name, a, b = shot
    n, w = b - a, height * 16 // 9
    clip, still = newest(project / "shots", f"{name}.mp4"), newest(project / "stills", f"{name}.png")
    fit = f"scale={w}:{height}:force_original_aspect_ratio=decrease:flags=lanczos,pad={w}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1"
    out, note = tmp / f"{name}.mp4", ""
    if clip:
        info = run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                    "stream=width,height,nb_read_packets", "-of", "csv=p=0", clip]).strip().split(",")
        cw, ch, frames = map(int, info[:3])
        if cw * 9 != ch * 16:
            note += f" size {cw}x{ch}, padded;"
        if frames < n + HANDLE:
            note += f" too short: {frames} frames, needs {n + 2 * HANDLE};"
        src = ["-i", clip]
        vf = f"trim=start_frame={HANDLE},setpts=PTS-STARTPTS,{fit},tpad=stop_mode=clone:stop=-1"
    elif still:
        note, src, vf = " still only", ["-loop", "1", "-framerate", FPS, "-i", still], fit
    else:
        note, src, vf = " no picture yet", ["-f", "lavfi", "-i", f"color=0x10141c:s={w}x{height}:r={FPS}"], "null"
    run(["ffmpeg", "-v", "error", "-y", *src, "-vf", vf + ",format=yuv420p", "-frames:v", n, "-r", FPS, "-an", "-threads", 4,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", 14, "-video_track_timescale", 12288, out])
    return name, note, out


def words_with_times(row, project):
    f, start, end = project / row["file"], float(row["start"]), float(row["end"])
    times = f.with_suffix(".json")
    if times.exists():
        al = json.loads(times.read_text(encoding="utf-8"))
        chars, st, en = (al[k] for k in ("characters", "character_start_times_seconds", "character_end_times_seconds"))
    else:
        chars = list(row["text"])
        step = (end - start) / max(1, len(chars))
        st, en = [k * step for k in range(len(chars))], [(k + 1) * step for k in range(len(chars))]
    words, cur, b, e, tag = [], "", 0, 0, False
    for c, s, t in zip([*chars, " "], [*st, 0], [*en, 0]):
        if c == "[":            # delivery tags such as [calm] are not spoken
            tag = True
        if not tag and not c.isspace():
            b, cur, e = (s if not cur else b), cur + c, t
        elif cur:
            words.append((cur, start + b, start + e))
            cur = ""
        if c == "]":
            tag = False
    return words


def split_sentence(words):
    """Even parts of at most LIMIT characters, preferably at a comma, no lone word at the end."""
    size = lambda i, j: sum(len(w[0]) + 1 for w in words[i:j]) - 1

    @lru_cache(None)
    def best(i):
        if i == len(words):
            return 0, ()
        options = []
        for j in range(i + 1, len(words) + 1):
            n = size(i, j)
            if n > LIMIT and j > i + 1:
                break
            cost = (n - 30) ** 2 + 60 + (400 if j - i == 1 and len(words) > 1 else 0) - (150 if words[j - 1][0][-1] == "," else 0)
            rest, cuts = best(j)
            options.append((cost + rest, (j, *cuts)))
        return min(options)

    i, parts = 0, []
    for j in best(0)[1]:
        parts.append(words[i:j])
        i = j
    return parts


def subtitles(rows, project, path):
    subs = []
    for row in rows:
        sentence = []
        words = words_with_times(row, project)
        for k, w in enumerate(words):
            sentence.append(w)
            if w[0][-1] in ".?!:" or k == len(words) - 1:
                subs += [[p[0][1], p[-1][2], " ".join(x[0] for x in p)] for p in split_sentence(sentence)]
                sentence = []
    for x, y in zip(subs, subs[1:]):
        x[1] = max(x[0] + 0.1, min(x[1] + 0.25, y[0]))
    stamp = lambda t: f"{int(t // 3600)}:{int(t // 60) % 60:02}:{t % 60:05.2f}"
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\n"
            "Style: S,Arial,46,&H00F2F2F2,&H90000000,&H90000000,-1,1,2.2,1.2,2,120,120,70\n\n[Events]\nFormat: Layer,Start,End,Style,Text\n")
    path.write_text(head + "".join(f"Dialogue: 0,{stamp(a)},{stamp(b)},S,{t}\n" for a, b, t in subs), encoding="utf-8")
    return len(subs)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--height", type=int, default=540)
    p.add_argument("--audio", type=Path)
    p.add_argument("--end", type=float, help="film length, default: end of the last shot")
    a = p.parse_args()
    if a.out.exists():
        raise SystemExit(f"{a.out} exists; choose a new name")
    if a.height % 18:
        raise SystemExit("--height must be a multiple of 18, for example 540, 720 or 1080")
    project, out = a.project.resolve(), a.out.resolve()
    audio = a.audio.resolve() if a.audio else None
    tmp = project / "_tmp" / str(a.height)
    tmp.mkdir(parents=True, exist_ok=True)
    shots, end = shot_list(project, a.end)
    with ThreadPoolExecutor(4) as pool:
        parts = list(pool.map(lambda s: segment(project, tmp, a.height, s), shots))
    for name, note, _ in parts:
        if note:
            print(f"{name}:{note}")
    (tmp / "list.txt").write_text("".join(f"file '{f.name}'\n" for _, _, f in parts), encoding="utf-8")
    with open(project / "timeline.csv", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))
    count = subtitles(rows, project, tmp / "subs.ass")
    if not audio:
        audio = tmp / "voice.wav"
        chain = "".join(f"[{k}]aresample=48000,adelay={round(float(r['start']) * 1000)}:all=1[a{k}];" for k, r in enumerate(rows))
        inputs = [x for r in rows for x in ("-i", project / r["file"])]
        run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
             chain + "".join(f"[a{k}]" for k in range(len(rows))) + f"amix={len(rows)}:normalize=0,apad=whole_dur={end}[o]",
             "-map", "[o]", "-t", end, "-ar", 48000, "-ac", 2, audio])
    # the ass filter cannot read drive letters without escaping, so run it inside the folder
    r = subprocess.run([str(c) for c in ["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", 0, "-i", "list.txt", "-i", audio,
                        "-vf", "ass=subs.ass", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", 16,
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-t", end, "-movflags", "+faststart", out]],
                       cwd=tmp, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-600:])
    print(f"{out.name}: {end} s, {len(shots)} shots, {count} subtitles")


if __name__ == "__main__":
    main()
