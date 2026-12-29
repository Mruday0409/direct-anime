"""Read a local clip with FFmpeg and ffprobe. No uploading or editing."""
import argparse
import csv
import json
import shutil
import subprocess
from fractions import Fraction
from pathlib import Path

def read_clip(path, ffmpeg, probe):
    info = json.loads(subprocess.check_output([
        probe, "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,sample_aspect_ratio,duration,avg_frame_rate:stream_side_data=rotation:frame=best_effort_timestamp_time",
        "-of", "json", str(path)]))
    if not info.get("streams"):
        raise ValueError("No video stream")
    stream = info["streams"][0]
    times = [float(f["best_effort_timestamp_time"]) for f in info["frames"]]
    if not times:
        raise ValueError("No presentation times found")
    times = [t-times[0] for t in times]
    width, height = stream["width"], stream["height"]
    sar = stream.get("sample_aspect_ratio", "1:1").replace(":", "/")
    ratio = Fraction(width, height)
    if sar not in ("N/A", "0/1"):
        ratio *= Fraction(sar)
    angle = next((float(s["rotation"]) for s in stream.get("side_data_list", []) if "rotation" in s), 0)
    if round(angle / 90) % 2:
        ratio = 1 / ratio
    print(f"Encoded {width}x{height} | rotation {angle:g} deg | display aspect {ratio} | {len(times)} frames")
    print("Landscape" if ratio > 1 else "Portrait" if ratio < 1 else "Square",
          "| within 1% of 16:9" if abs(float(ratio)/(16/9)-1)<.01 else "| outside 1% of 16:9")
    rows, prev, n = [], None, 96*54
    with subprocess.Popen([ffmpeg, "-v", "error", "-i", str(path), "-map", "0:v:0", "-an",
                           "-vf", "scale=96:54:flags=area", "-fps_mode", "passthrough",
                           "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE) as proc:
        while True:
            buf = proc.stdout.read(n)
            if not buf:
                break
            if len(buf) != n or len(rows) >= len(times):
                proc.kill()
                raise ValueError("Frame data do not match timestamps")
            delta = sum(abs(a-b) for a,b in zip(buf,prev))/n if prev is not None else 0
            rows.append((len(rows), round(times[len(rows)],6),round(sum(buf)/n,3),round(delta,3)))
            prev = buf
    if proc.returncode or len(rows) != len(times):
        raise ValueError("Decode incomplete")
    return rows

def report(rows, hold):
    print("Large image changes, also possible cuts or camera moves")
    top = []
    for i,t,y,d in sorted(rows[1:], key=lambda r:r[3], reverse=True):
        if all(abs(t-v) > .5 for v in top):
            top.append(t)
            print(f"  f{i} at {t:.3f}s | change {d:.1f} | brightness {y:.1f}")
        if len(top) == 8:
            break
    spikes = [b for a,b,c in zip(rows, rows[1:], rows[2:]) if b[2]-max(a[2],c[2])>60]
    print(f"Isolated bright peaks {len(spikes)} (first 10)")
    for i,t,y,d in spikes[:10]:
        print(f"  f{i} at {t:.3f}s | brightness {y:.1f}")
    start = 0
    holds = []
    for i in range(1,len(rows)+1):
        if i == len(rows) or rows[i][3] > .8:
            if rows[i-1][1]-rows[start][1] >= hold:
                holds.append((rows[start][1],rows[i-1][1]))
            start=i
    print(f"Low change intervals of at least {hold:g}s {len(holds)} (first 10)")
    for x,y in holds[:10]:
        print(f"  {x:.3f}–{y:.3f}s")
    print("Verify each candidate visually. A hold can be intentional. Local motion and hue changes can be missed.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--csv",type=Path,help="Save a new CSV. Existing files are protected.")
    p.add_argument("--hold",type=float,default=.30,help="Minimum duration in seconds")
    p.add_argument("--tools",type=Path,help="Optional directory with ffprobe and ffmpeg")
    a=p.parse_args()
    if not a.file.is_file() or a.hold<=0:
        p.error("Use a local file and a positive duration")
    binaries=[shutil.which(x,path=str(a.tools.resolve()) if a.tools else None) for x in ("ffmpeg","ffprobe")]
    if not all(binaries):
        p.error("FFmpeg and ffprobe are required. Set --tools if needed.")
    try:
        rows=read_clip(a.file.resolve(), *binaries)
        report(rows,a.hold)
        if a.csv:
            with a.csv.open("x",newline="",encoding="utf8") as f:
                out=csv.writer(f)
                out.writerow(("frame_0based","seconds","gray_mean","gray_change"))
                out.writerows(rows)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as e:
        p.error(str(e))

if __name__=="__main__":
    main()
