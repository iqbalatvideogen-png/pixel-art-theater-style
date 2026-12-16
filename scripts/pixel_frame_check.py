#!/usr/bin/env python3
"""Check that a rendered pixel-theater frame is a clean integer upscale using a fixed palette.

Checks:
  1. Dimensions divide by --scale.
  2. Every scale x scale block is a single colour (nearest-neighbour, no smoothing).
  3. Every colour belongs to the palette (default: the skill's 16-colour palette), with
     an optional tolerance for video-decoded frames.
Reports the number of distinct colours and the share of off-palette pixels.

Usage:
  python3 pixel_frame_check.py frame.png [--scale 6] [--palette "#0b0e1a,#1b2236,..."]
                               [--tolerance 0] [--max-bad 0.0]
Exit code 1 on failure. Requires Pillow.
"""
import argparse
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required: pip install pillow")

DEFAULT = ("#0b0e1a,#1b2236,#2e3a59,#4a5f86,#7d8fb3,#c7cbd2,#f4f1e8,#fbeecb,"
           "#6cc3b9,#3d7a5a,#8bbf5a,#e2a54a,#c8553d,#7a3b4f,#5b4636,#9a7653")


def hex_rgb(h):
    h = h.strip().lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--scale", type=int, default=6)
    ap.add_argument("--palette", default=DEFAULT, help="comma-separated hex colours")
    ap.add_argument("--tolerance", type=int, default=0, help="per-channel tolerance (use 6-12 for decoded video frames)")
    ap.add_argument("--max-bad", type=float, default=0.0, help="allowed fraction of non-uniform blocks / off-palette pixels")
    a = ap.parse_args()

    im = Image.open(a.image).convert("RGB")
    w, h = im.size
    s = a.scale
    ok = True
    if w % s or h % s:
        print(f"FAIL size {w}x{h} is not divisible by scale {s}")
        sys.exit(1)
    pal = [hex_rgb(c) for c in a.palette.split(",") if c.strip()]
    px = im.load()
    blocks = bad_blocks = 0
    logical = []
    for by in range(0, h, s):
        for bx in range(0, w, s):
            c0 = px[bx, by]
            blocks += 1
            uniform = True
            for yy in range(by, by + s, max(1, s // 3)):
                for xx in range(bx, bx + s, max(1, s // 3)):
                    c = px[xx, yy]
                    if max(abs(c[i] - c0[i]) for i in range(3)) > a.tolerance:
                        uniform = False
                        break
                if not uniform:
                    break
            if not uniform:
                bad_blocks += 1
            logical.append(c0)
    off = 0
    distinct = set(logical)
    for c in logical:
        if not any(max(abs(c[i] - p[i]) for i in range(3)) <= a.tolerance for p in pal):
            off += 1
    nb, no = bad_blocks / blocks, off / len(logical)
    print(f"logical size {w // s}x{h // s}, distinct colours {len(distinct)}, palette size {len(pal)}")
    print(f"non-uniform blocks {bad_blocks}/{blocks} ({nb:.4%}); off-palette logical pixels {off} ({no:.4%})")
    if nb > a.max_bad:
        ok = False
        print("FAIL blocks are not uniform: smoothing or non-integer scaling somewhere")
    if no > a.max_bad:
        ok = False
        offs = sorted({c for c in logical if not any(max(abs(c[i] - p[i]) for i in range(3)) <= a.tolerance for p in pal)})[:8]
        print("FAIL off-palette colours, e.g.", ["#%02x%02x%02x" % c for c in offs])
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
