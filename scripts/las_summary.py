"""Summarise a LAS file using only the standard library.

Usage: python3 -I las_summary.py <file.las> [sample_step]

Prints the public header, any VLRs (including CRS records), and statistics
from a strided sample of the point records: bounds, height histogram and
classification counts.
"""
import struct
import sys
from collections import Counter


def main():
    path = sys.argv[1]
    step = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    with open(path, "rb") as f:
        head = f.read(375)
        sig = head[0:4]
        ver_major, ver_minor = head[24], head[25]
        sys_id = head[26:58].rstrip(b"\0").decode("latin1")
        software = head[58:90].rstrip(b"\0").decode("latin1")
        doy, year, header_size = struct.unpack_from("<HHH", head, 90)
        offset_to_points, n_vlr = struct.unpack_from("<II", head, 96)
        fmt, rec_len = struct.unpack_from("<BH", head, 104)
        legacy_count = struct.unpack_from("<I", head, 107)[0]
        sx, sy, sz, ox, oy, oz = struct.unpack_from("<6d", head, 131)
        maxx, minx, maxy, miny, maxz, minz = struct.unpack_from("<6d", head, 179)
        count = legacy_count
        if ver_minor >= 4 and header_size >= 375:
            count = struct.unpack_from("<Q", head, 247)[0] or legacy_count

        print("signature      :", sig)
        print("version        : %d.%d" % (ver_major, ver_minor))
        print("system id      :", sys_id)
        print("software       :", software)
        print("created        : day %d of %d" % (doy, year))
        print("point format   :", fmt, "record length", rec_len)
        print("point count    :", count)
        print("scale          :", sx, sy, sz)
        print("offset         :", ox, oy, oz)
        print("header X range : %.3f .. %.3f  (%.2f m)" % (minx, maxx, maxx - minx))
        print("header Y range : %.3f .. %.3f  (%.2f m)" % (miny, maxy, maxy - miny))
        print("header Z range : %.3f .. %.3f  (%.2f m)" % (minz, maxz, maxz - minz))

        f.seek(header_size)
        for i in range(n_vlr):
            vh = f.read(54)
            user = vh[2:18].rstrip(b"\0").decode("latin1")
            rec_id, length = struct.unpack_from("<HH", vh, 18)
            desc = vh[22:54].rstrip(b"\0").decode("latin1")
            body = f.read(length)
            print("VLR %d: user=%r id=%d len=%d desc=%r" % (i, user, rec_id, length, desc))
            if rec_id in (2112, 34737):
                print("   ", body.rstrip(b"\0").decode("latin1")[:600])
            if rec_id == 34735:
                keys = struct.unpack_from("<%dH" % (length // 2), body)
                print("    geokeys:", keys)

        f.seek(offset_to_points)
        base = fmt & 0x7F
        has_rgb = base in (2, 3, 5, 7, 8, 10)
        rgb_off = {2: 20, 3: 28, 5: 28, 7: 30, 8: 30, 10: 30}.get(base)
        cls_off = 16 if base >= 6 else 15
        classes = Counter()
        zhist = Counter()
        n = 0
        rgb_max = 0
        chunk = 100000
        idx = 0
        while idx < count:
            buf = f.read(rec_len * min(chunk, count - idx))
            if not buf:
                break
            got = len(buf) // rec_len
            for j in range(0, got, step):
                o = j * rec_len
                x, y, z = struct.unpack_from("<iii", buf, o)
                zz = z * sz + oz
                c = buf[o + cls_off]
                if base < 6:
                    c &= 0x1F
                classes[c] += 1
                zhist[int(zz)] += 1
                if has_rgb:
                    r = struct.unpack_from("<H", buf, o + rgb_off)[0]
                    rgb_max = max(rgb_max, r)
                n += 1
            idx += got
        print("sampled points :", n, "(every %d)" % step)
        print("classes        :", dict(sorted(classes.items())))
        print("has RGB        :", has_rgb, "max red sample", rgb_max)
        print("height histogram (1 m bins, ellipsoidal):")
        for k in sorted(zhist):
            print("   %4d m : %d" % (k, zhist[k]))


if __name__ == "__main__":
    main()
