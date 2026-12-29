#!/usr/bin/env python3
"""Validate local SRT timings and combine consecutive, untrimmed scenes."""
import argparse
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re

STAMP = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
INTERVAL = re.compile(STAMP + r"\s+-->\s+" + STAMP)

def timecode(ms):
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def millis(fields):
    h,m,s,ms = map(int, fields)
    return ((60*h+m)*60+s)*1000+ms

def combine(items):
    cursor, out = 0, []
    for duration, src in items:
        n = Decimal(duration)
        if not n.is_finite() or n < Decimal("0.001"):
            raise ValueError(f"Invalid duration {duration}")
        limit = int(round(n*1000))
        body = Path(src).read_text(encoding="utf-8-sig").strip()
        last = 0
        for seq, block in enumerate(re.split(r"\n[ \t]*\n+",body) if body else [],1):
            lines = block.splitlines()
            if lines and lines[0].strip().isdigit():
                lines = lines[1:]
            match = INTERVAL.fullmatch(lines[0].strip()) if lines else None
            if not match or len(lines)<2:
                raise ValueError(f"{src} cue {seq} needs a valid interval and text")
            a,b = millis(match.groups()[:4]), millis(match.groups()[4:])
            if not last <= a < b <= limit:
                raise ValueError(f"{src} cue {seq} overlaps, reverses or exceeds clip")
            out.append(f"{len(out)+1}\n{timecode(cursor+a)} --> {timecode(cursor+b)}\n"+"\n".join(lines[1:]))
            last=b
        cursor += limit
    return "\n\n".join(out) + ("\n" if out else "")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output",type=Path)
    ap.add_argument("pairs",nargs="+",metavar="DURATION_AND_FILE")
    args = ap.parse_args()
    if len(args.pairs)%2:
        ap.error("Repeat the pair seconds file.srt for each clip")
    try:
        data = combine(zip(args.pairs[::2],args.pairs[1::2]))
        with args.output.open("x",encoding="utf-8") as f:
            f.write(data)
    except (ValueError,OSError,InvalidOperation) as err:
        ap.error(str(err))
