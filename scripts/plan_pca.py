"""Orientation and size of a dark feature inside a box of an upright plan.

Usage: pca_box.py <in.jpg> <rot_ccw_deg> <threshold> name:x0:y0:x1:y1 [...]
Prints centre, long-axis angle (degrees counter-clockwise from page-right) and the
extent of the dark pixels along and across that axis.
"""
import sys
import numpy as np
from PIL import Image

src, rot, thr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
g = np.asarray(Image.open(src).convert("L").rotate(rot, expand=True)).astype(float)
for spec in sys.argv[4:]:
    name, x0, y0, x1, y1 = spec.split(":"); x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
    ys, xs = np.nonzero(g[y0:y1, x0:x1] < thr)
    pts = np.c_[xs + x0, -(ys + y0)].astype(float)      # y up
    c = pts.mean(axis=0)
    w, v = np.linalg.eigh(np.cov((pts - c).T))
    major = v[:, 1]
    if major[0] < 0: major = -major
    ang = np.degrees(np.arctan2(major[1], major[0]))
    minor = np.array([-major[1], major[0]])
    a = (pts - c) @ major; b = (pts - c) @ minor
    mid = c + major * (a.max() + a.min()) / 2 + minor * (b.max() + b.min()) / 2
    print("%-12s centre %.1f, %.1f | long axis %+.1f deg from page-right | %.1f x %.1f px (n=%d)"
          % (name, mid[0], -mid[1], ang, a.max() - a.min() + 1, b.max() - b.min() + 1, len(pts)))
