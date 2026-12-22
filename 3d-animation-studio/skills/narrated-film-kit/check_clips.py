"""Check clips: size, frame count, repeated frames, largest jump. python check_clips.py CLIP... [--strip out.jpg]"""
import argparse, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-400:])
    return r.stdout


def check(clip):
    info = run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                "stream=width,height,nb_read_packets", "-of", "csv=p=0", clip]).strip().split(",")
    w, h, n = map(int, info[:3])
    log = run(["ffmpeg", "-v", "error", "-i", clip, "-an", "-vf",
               "scale=480:-2,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-", "-f", "null", "-"])
    # tblend starts with the second frame, so the first value compares frames 0 and 1
    diff = [float(x.split("=")[1]) for x in log.splitlines() if "YAVG=" in x][-(n - 1):] if n > 1 else []
    same = [k + 1 for k, d in enumerate(diff) if d < 0.004]
    jump = max(range(len(diff)), key=diff.__getitem__) + 1 if diff else 0
    text = f"{Path(clip).name}: {w}x{h}, {n} frames, repeated {len(same)}"
    if same:
        text += f" (first at frame {same[0]})"
    return text + (f", largest change {diff[jump - 1]:.1f} at frame {jump}" if diff else ""), n


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clips", nargs="+", type=Path)
    p.add_argument("--strip", type=Path, help="save eight evenly spread frames per clip")
    a = p.parse_args()
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(check, a.clips))
    print("\n".join(text for text, _ in results))
    if a.strip:
        with tempfile.TemporaryDirectory() as d:
            rows = []
            for k, (clip, (_, n)) in enumerate(zip(a.clips, results)):
                rows.append(Path(d) / f"{k}.png")
                run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-vf",
                     f"select='not(mod(n,{max(1, -(-n // 8))}))',scale=240:136:force_original_aspect_ratio=decrease,pad=240:136:(ow-iw)/2:(oh-ih)/2,tile=8x1",
                     "-frames:v", 1, rows[-1]])
            stack = ["-filter_complex", f"vstack=inputs={len(rows)}"] if len(rows) > 1 else []
            run(["ffmpeg", "-v", "error", "-y", *(x for r in rows for x in ("-i", r)), *stack, "-frames:v", 1, a.strip])


if __name__ == "__main__":
    main()
