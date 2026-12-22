"""Place recorded lines on a beat grid. python timeline.py PROJECT [--bpm 120] [--start 0.5] [--pause 0.22]"""
import argparse, csv, json, math, subprocess
from pathlib import Path


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout)


def recording(folder, line):
    for ext in ("wav", "mp3", "m4a"):
        if (folder / f"{line}.{ext}").exists():
            return folder / f"{line}.{ext}"
    raise SystemExit(f"no recording for {line} in {folder}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--bpm", type=float, default=120)
    p.add_argument("--start", type=float, default=0.5)
    p.add_argument("--pause", type=float, default=0.22, help="shortest pause after every line")
    a = p.parse_args()
    if a.bpm <= 0:
        p.error("--bpm must be positive")
    beat = 60 / a.bpm
    lines = json.loads((a.project / "lines.json").read_text(encoding="utf-8"))
    gaps_file = a.project / "gaps.json"
    gaps = json.loads(gaps_file.read_text(encoding="utf-8")) if gaps_file.exists() else {}
    unknown = set(gaps) - {line for _, line, _ in lines}
    if unknown:
        raise SystemExit(f"gaps.json names unknown lines: {sorted(unknown)}")
    grid = lambda t: math.ceil(round(t / beat, 6)) * beat
    t, rows = grid(a.start), []
    for chapter, line, text in lines:
        f = recording(a.project / "vo", line)
        end = t + duration(f)
        rows.append([chapter, line, f"{t:.3f}", f"{end:.3f}", f.relative_to(a.project).as_posix(), text])
        print(f"{chapter:>3} {line:<6} {t:8.2f} {end:8.2f}  {text[:60]}")
        t = grid(end + a.pause + gaps.get(line, 0))
    with open(a.project / "timeline.csv", "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows([["chapter", "id", "start", "end", "file", "text"], *rows])
    print(f"voice ends, next free beat: {t:.2f} s")


if __name__ == "__main__":
    main()
