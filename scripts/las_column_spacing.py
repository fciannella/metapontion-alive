"""Count the column shafts in each standing row of the Tavole Palatine point cloud.

Usage: python3 -I las_column_spacing.py <file.las> [axis_grid_azimuth_deg] [centre_E] [centre_N]

Takes points at mid-shaft height (61.5-63.5 m ellipsoidal), projects them onto the
temple's long axis, and histograms each row in 0.5 m bins. Peaks are shaft positions.
Defaults are the axis and centre found by las_temple_axes.py. Standard library only.
"""
import math
import struct
import sys
from collections import Counter


def main():
    path = sys.argv[1]
    az = float(sys.argv[2]) if len(sys.argv) > 2 else 95.9
    ce = float(sys.argv[3]) if len(sys.argv) > 3 else 654137.2
    cn = float(sys.argv[4]) if len(sys.argv) > 4 else 4475521.5
    with open(path, "rb") as f:
        head = f.read(227)
        offset = struct.unpack_from("<I", head, 96)[0]
        rec_len = struct.unpack_from("<H", head, 105)[0]
        count = struct.unpack_from("<I", head, 107)[0]
        sx, sy, sz, ox, oy, oz = struct.unpack_from("<6d", head, 131)
        f.seek(offset)
        buf = f.read()
    th = math.radians(90.0 - az)
    ux, uy = math.cos(th), math.sin(th)
    rows = {"north": Counter(), "south": Counter()}
    for j in range(count):
        x, y, z = struct.unpack_from("<iii", buf, j * rec_len)
        zz = z * sz + oz
        if not 61.5 <= zz <= 63.5:
            continue
        dx, dy = x * sx + ox - ce, y * sy + oy - cn
        along = dx * ux + dy * uy
        across = -dx * uy + dy * ux
        b = round(along * 2) / 2
        if 5.5 < across < 9.5:
            rows["north"][b] += 1
        elif -9.5 < across < -5.5:
            rows["south"][b] += 1
    for name, c in rows.items():
        ks = sorted(c)
        top = max(c.values())
        peaks = [k for k in ks if c[k] > 0.5 * top
                 and c[k] >= c.get(k - 0.5, 0) and c[k] >= c.get(k + 0.5, 0)]
        print("%s row: points along axis from %.1f to %.1f m" % (name, ks[0], ks[-1]))
        print("  clear shaft peaks at %s (%d)" % (peaks, len(peaks)))
        if len(peaks) > 1:
            print("  mean spacing %.2f m" % ((peaks[-1] - peaks[0]) / (len(peaks) - 1)))


if __name__ == "__main__":
    main()
