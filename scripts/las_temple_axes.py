"""Measure the standing colonnades of the Tavole Palatine temple from the LAS point cloud.

Usage: python3 -I las_temple_axes.py <file.las> [min_height_m]

Takes every point above min_height_m (ellipsoidal; default 65.0, which isolates the
architrave tops), fits the long axis by principal component analysis, splits the
points into the north and south colonnade, and reports for each: grid azimuth of the
axis, length along the axis, mean top height. Also reports the spacing between the two
colonnade centre-lines and the modal ground height. Standard library only.
"""
import math
import struct
import sys
from collections import Counter


def read_points(path):
    with open(path, "rb") as f:
        head = f.read(227)
        header_size = struct.unpack_from("<H", head, 94)[0]
        offset_to_points = struct.unpack_from("<I", head, 96)[0]
        rec_len = struct.unpack_from("<H", head, 105)[0]
        count = struct.unpack_from("<I", head, 107)[0]
        sx, sy, sz, ox, oy, oz = struct.unpack_from("<6d", head, 131)
        f.seek(offset_to_points)
        done = 0
        while done < count:
            buf = f.read(rec_len * min(200000, count - done))
            if not buf:
                break
            got = len(buf) // rec_len
            for j in range(got):
                x, y, z = struct.unpack_from("<iii", buf, j * rec_len)
                yield x * sx + ox, y * sy + oy, z * sz + oz
            done += got


def pca_angle(pts):
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts) / n
    syy = sum((p[1] - my) ** 2 for p in pts) / n
    sxy = sum((p[0] - mx) * (p[1] - my) for p in pts) / n
    theta = 0.5 * math.atan2(2 * sxy, sxx - syy)  # angle of major axis from +X (east)
    return mx, my, theta


def main():
    path = sys.argv[1]
    zmin = float(sys.argv[2]) if len(sys.argv) > 2 else 65.0
    top = []
    ground = Counter()
    zmax = -1e9
    for x, y, z in read_points(path):
        ground[round(z, 1)] += 1
        zmax = max(zmax, z)
        if z >= zmin:
            top.append((x, y, z))
    gz = ground.most_common(1)[0][0]
    print("points above %.1f m      : %d" % (zmin, len(top)))
    print("modal ground height      : %.1f m (ellipsoidal)" % gz)
    print("highest point            : %.2f m  -> %.2f m above modal ground" % (zmax, zmax - gz))

    # Two colonnades: start from a north/south split about the mean northing, fit a
    # line to each half, then reassign every point to its nearer line and repeat.
    mx, my, _ = pca_angle(top)
    groups = {"A": [p for p in top if p[1] < my], "B": [p for p in top if p[1] >= my]}
    for _ in range(8):
        fits = {k: pca_angle(v) for k, v in groups.items()}
        new = {"A": [], "B": []}
        for p in top:
            best, bestd = None, None
            for k, (gx, gy, gth) in fits.items():
                d = abs(-(p[0] - gx) * math.sin(gth) + (p[1] - gy) * math.cos(gth))
                if bestd is None or d < bestd:
                    best, bestd = k, d
            new[best].append(p)
        if not new["A"] or not new["B"]:
            break
        groups = new
    th = sum(pca_angle(v)[2] * len(v) for v in groups.values()) / len(top)
    vx, vy = -math.sin(th), math.cos(th)     # across the long axis

    centres = {}
    for name, pts in groups.items():
        gx, gy, gth = pca_angle(pts)
        gux, guy = math.cos(gth), math.sin(gth)
        along = sorted((p[0] - gx) * gux + (p[1] - gy) * guy for p in pts)
        lo = along[int(0.001 * len(along))]
        hi = along[int(0.999 * len(along)) - 1]
        az = (90.0 - math.degrees(gth)) % 180.0   # grid azimuth of the axis, 0..180
        side = "north" if gy > my else "south"
        centres[name] = (gx, gy)
        tops = sorted(p[2] for p in pts)
        print("%s colonnade: %6d pts | centre E %.2f N %.2f | grid azimuth %.2f deg | "
              "length %.2f m | top height median %.2f m, max %.2f m"
              % (side, len(pts), gx, gy, az, hi - lo, tops[len(tops) // 2], tops[-1]))
    (ax, ay), (bx, by) = centres["A"], centres["B"]
    sep = abs((bx - ax) * vx + (by - ay) * vy)
    print("centre-line spacing      : %.2f m (perpendicular to the long axis)" % sep)
    print("overall long-axis azimuth: %.2f deg from grid north (UTM 33N)" % ((90.0 - math.degrees(th)) % 180.0))
    print("note: grid convergence here is about +1.18 deg; true azimuth = grid azimuth + 1.18")


if __name__ == "__main__":
    main()
