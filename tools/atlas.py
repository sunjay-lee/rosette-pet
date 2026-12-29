#!/usr/bin/env python3
"""Portable, independent sprite atlas utility; does not register pets."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

ROWS = ("idle", "running-right", "running-left", "waving", "jumping",
        "failed", "waiting", "running", "review", "look-row-9", "look-row-10")
COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
W, H = 192, 208

def used(r, c, rows):
    return c < COUNTS[r] or (rows == 11 and r == 0 and c == 6)

def box(r, c):
    return c*W, r*H, (c+1)*W, (r+1)*H

def inspect(path):
    with Image.open(path) as raw:
        if raw.format != "PNG" or raw.mode != "RGBA" or raw.width != W*8 or raw.height not in (H*9, H*11):
            raise ValueError("Expected RGBA PNG, 1536×1872 or 1536×2288.")
        im = raw.copy()
    rows = im.height // H
    errors = []
    for r in range(rows):
        for c in range(8):
            alpha = im.crop(box(r,c)).getchannel("A")
            if bool(alpha.getbbox()) != used(r,c,rows):
                errors.append(f"Unexpected alpha occupancy at row {r}, column {c}")
    if any(px[3] == 0 and any(px[:3]) for px in (im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata())):
        errors.append("Nonzero RGB in fully transparent pixels.")
    return im, {"file": path.name, "dimensions": list(im.size), "rows": rows,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "nonempty_cells": sum(used(r,c,rows) for r in range(rows) for c in range(8)),
                "errors": errors, "ok": not errors}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate"); v.add_argument("atlas", type=Path)
    e = sub.add_parser("extract"); e.add_argument("atlas", type=Path); e.add_argument("directory", type=Path)
    a = sub.add_parser("assemble"); a.add_argument("directory", type=Path); a.add_argument("output", type=Path); a.add_argument("--rows", type=int, choices=(9,11), default=11)
    args = p.parse_args()
    if args.cmd in ("validate", "extract"):
        im, report = inspect(args.atlas)
        print(json.dumps(report, indent=2))
        if not report["ok"]:
            raise SystemExit(1)
        if args.cmd == "extract":
            for r in range(report["rows"]):
                for c in range(8):
                    if used(r,c,report["rows"]):
                        path = args.directory / ROWS[r] / f"{c:02}.png"
                        path.parent.mkdir(parents=True, exist_ok=True)
                        im.crop(box(r,c)).save(path)
    else:
        im = Image.new("RGBA", (8*W,args.rows*H))
        for r in range(args.rows):
            for c in range(8):
                if used(r,c,args.rows):
                    path = args.directory / ROWS[r] / f"{c:02}.png"
                    with Image.open(path) as f:
                        if f.size != (W,H) or f.mode != "RGBA":
                            raise ValueError(f"Invalid frame {path}")
                        im.paste(f, (c*W,r*H))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        im.save(args.output)
        _, report = inspect(args.output)
        print(json.dumps(report, indent=2))
        if not report["ok"]:
            raise SystemExit(1)

if __name__ == "__main__":
    main()
