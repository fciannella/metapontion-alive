"""Print dark runs along scan lines of an upright plan, and fit a circle.

Usage: runs.py <in.jpg> <rot_ccw_deg> <threshold> <spec> [<spec> ...]
spec: row:Y:X0:X1  | col:X:Y0:Y1 | circle:CX:CY:RMIN:RMAX
For row/col, averages a 3-pixel band and lists runs darker than threshold as start-end(len).
"""
import sys
import numpy as np
from PIL import Image

src, rot, thr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
g = np.asarray(Image.open(src).convert("L").rotate(rot, expand=True)).astype(float)

def runs(v, off):
    dark = v < thr
    out, start = [], None
    for i, d in enumerate(dark):
        if d and start is None: start = i
        if not d and start is not None:
            out.append((start + off, i - 1 + off)); start = None
    if start is not None: out.append((start + off, len(dark) - 1 + off))
    return out

def edge(v, off):
    """sub-pixel positions where the profile crosses the threshold"""
    xs = []
    for i in range(len(v) - 1):
        a, b = v[i], v[i + 1]
        if (a - thr) * (b - thr) < 0:
            xs.append(off + i + (thr - a) / (b - a))
    return xs

for spec in sys.argv[4:]:
    p = spec.split(":")
    if p[0] == "row":
        y, x0, x1 = int(p[1]), int(p[2]), int(p[3])
        v = g[y - 1:y + 2, x0:x1].mean(axis=0)
        print(spec, " ".join("%d-%d(%d)" % (a, b, b - a + 1) for a, b in runs(v, x0)))
        print("   edges:", " ".join("%.1f" % e for e in edge(v, x0)))
    elif p[0] == "col":
        x, y0, y1 = int(p[1]), int(p[2]), int(p[3])
        v = g[y0:y1, x - 1:x + 2].mean(axis=1)
        print(spec, " ".join("%d-%d(%d)" % (a, b, b - a + 1) for a, b in runs(v, y0)))
        print("   edges:", " ".join("%.1f" % e for e in edge(v, y0)))
    elif p[0] == "circle":
        cx, cy, rmin, rmax = map(float, p[1:5])
        pts = []
        for ang in np.linspace(0, 2 * np.pi, 720, endpoint=False):
            # walk inward from rmax and take the first dark pixel: the outer ring
            for r in np.arange(rmax, rmin, -0.5):
                x, y = cx + r * np.cos(ang), cy + r * np.sin(ang)
                xi, yi = int(round(x)), int(round(y))
                if 0 <= yi < g.shape[0] and 0 <= xi < g.shape[1] and g[yi, xi] < thr:
                    pts.append((x, y)); break
        pts = np.array(pts)
        for _ in range(4):  # algebraic fit with outlier rejection
            A = np.c_[2 * pts[:, 0], 2 * pts[:, 1], np.ones(len(pts))]
            b = (pts ** 2).sum(axis=1)
            sol = np.linalg.lstsq(A, b, rcond=None)[0]
            fx, fy = sol[0], sol[1]; fr = np.sqrt(sol[2] + fx ** 2 + fy ** 2)
            res = np.hypot(pts[:, 0] - fx, pts[:, 1] - fy) - fr
            keep = np.abs(res) < max(1.5, 2 * res.std())
            if keep.all(): break
            pts = pts[keep]
        print(spec, "centre %.1f, %.1f radius %.2f diameter %.2f  (n=%d, rms %.2f px)" % (fx, fy, fr, 2 * fr, len(pts), res[keep].std() if not keep.all() else res.std()))
