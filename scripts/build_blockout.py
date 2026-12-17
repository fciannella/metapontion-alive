"""Blockout of Metapontion c. 500 BCE, built from Config/MetapontionLayout.json.

Run with Blender:
    Blender --background --python scripts/build_blockout.py

Metres, Z up, in the layout's local frame (+x along Plateia A toward the agora,
+y toward the Bradano). Writes ArtSource/Metapontion/MetapontionBlockout.blend and
.fbx, and review renders into docs/metapontion/blockout/.

Set METAPONTION_RENDER=0 to skip the renders, or to a comma-separated list of view
names to render only those.

This is massing, not finished architecture. Plan sizes come from the layout file.
Heights marked "as drawn" there are read off published reconstruction drawings;
everything the layout marks illustrative is an assumption made to fill the scene.
"""
import json
import math
import os
import random
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = json.loads((ROOT / "Config/MetapontionLayout.json").read_text())
FEATURES = {f["id"]: f for f in LAYOUT["features"]}
DETAIL = LAYOUT["detail"]
GRID = LAYOUT["frame"]["x_bearing_deg"]
OUT = ROOT / "ArtSource/Metapontion"
SHOTS = ROOT / "docs/metapontion/blockout"
OUT.mkdir(parents=True, exist_ok=True)
SHOTS.mkdir(parents=True, exist_ok=True)
rng = random.Random(500)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1

# --------------------------------------------------------------------------- materials
COLOURS = {
    "ground": ((0.42, 0.37, 0.27), 0.95),
    "street": ((0.55, 0.49, 0.38), 0.95),
    "agora": ((0.50, 0.45, 0.34), 0.95),
    "lot": ((0.40, 0.38, 0.26), 0.95),
    "stone": ((0.78, 0.72, 0.60), 0.8),       # stuccoed local conglomerate and sandstone
    "rough_stone": ((0.55, 0.50, 0.42), 0.9),
    "mudbrick": ((0.66, 0.56, 0.42), 0.9),
    "tile": ((0.60, 0.30, 0.18), 0.8),
    "earth_bank": ((0.47, 0.42, 0.28), 0.95),
    "sand": ((0.74, 0.66, 0.47), 0.95),
    "water": ((0.20, 0.30, 0.33), 0.25),
    "dark": ((0.05, 0.04, 0.03), 0.9),
    "figure": ((0.75, 0.20, 0.15), 0.8),
    "evidence": ((0.9, 0.1, 0.6), 0.8),
}
MATS = {}
for name, (rgb, rough) in COLOURS.items():
    rgb = tuple(c ** 2.2 for c in rgb)  # written as sRGB; the shader wants linear
    mat = bpy.data.materials.new("MP_" + name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    MATS[name] = mat

COLLECTIONS = {}
for layer in ("scene", "switchable", "evidence", "context"):
    col = bpy.data.collections.new("Metapontion_" + layer.capitalize())
    scene.collection.children.link(col)
    COLLECTIONS[layer] = col
COLLECTIONS["evidence"].hide_render = True
COLLECTIONS["switchable"].hide_render = True

# --------------------------------------------------------------------------- mesh helpers


def frame(cx=0.0, cy=0.0, bearing=GRID):
    """Map building coordinates (u along the given bearing, v to its left, z) to the scene."""
    t = math.radians(GRID - bearing)
    c, s = math.cos(t), math.sin(t)
    return lambda u, v, z=0.0: (cx + u * c - v * s, cy + u * s + v * c, z)


WORLD = frame()
BOX_FACES = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]


class Mesh:
    def __init__(self):
        self.v, self.f, self.smooth = [], [], []

    def add(self, verts, faces, smooth=False):
        start = len(self.v)
        self.v.extend(verts)
        self.f.extend(tuple(start + i for i in face) for face in faces)
        self.smooth.extend([smooth] * len(faces))

    def box(self, T, u0, u1, v0, v1, z0, z1):
        self.add([T(u, v, z) for z in (z0, z1) for v in (v0, v1) for u in (u0, u1)], BOX_FACES)

    def frustum(self, T, u, v, r0, r1, z0, z1, n=16):
        ring0 = [T(u + r0 * math.cos(2 * math.pi * i / n), v + r0 * math.sin(2 * math.pi * i / n), z0)
                 for i in range(n)]
        ring1 = [T(u + r1 * math.cos(2 * math.pi * i / n), v + r1 * math.sin(2 * math.pi * i / n), z1)
                 for i in range(n)]
        self.add(ring0 + ring1, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], True)
        self.add(ring0 + ring1, [tuple(reversed(range(n))), tuple(range(n, 2 * n))])

    def prism(self, pts, z0, z1):
        """Extrude a simple polygon given in scene coordinates."""
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))
        if area < 0:
            pts = pts[::-1]
        n = len(pts)
        verts = [(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts]
        self.add(verts, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
                 + [tuple(reversed(range(n))), tuple(range(n, 2 * n))])

    def gable(self, T, u0, u1, half, z0, rise, slab=0.0):
        """Pitched roof with its ridge along u. slab lifts the whole roof surface."""
        pts = [(-half, z0), (half, z0), (half, z0 + slab), (0.0, z0 + slab + rise), (-half, z0 + slab)]
        verts = [T(u, v, z) for u in (u0, u1) for v, z in pts]
        faces = [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]
        self.add(verts, faces + [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)])

    def roof(self, T, u0, u1, half, z0, rise, thickness=0.3):
        """Two tiled slopes meeting at a ridge along u. z0 is the underside at the eaves."""
        pts = [(-half, z0), (0.0, z0 + rise), (half, z0), (half, z0 + thickness),
               (0.0, z0 + rise + thickness), (-half, z0 + thickness)]
        verts = [T(u, v, z) for u in (u0, u1) for v, z in pts]
        sides = [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)]
        self.add(verts, sides + [(0, 1, 4, 5), (1, 2, 3, 4), (6, 11, 10, 7), (7, 10, 9, 8)])

    def pitched(self, body, T, u0, u1, half, z0, pitch_deg, over_u, over_v, thickness=0.3):
        """A gable: the pediment mass goes into `body`, the tiled slopes into this mesh."""
        slope = math.tan(math.radians(pitch_deg))
        body.gable(T, u0, u1, half, z0, slope * half, 0.02)
        self.roof(T, u0 - over_u, u1 + over_u, half + over_v, z0 + 0.04 - slope * over_v,
                  slope * (half + over_v), thickness)

    def ring(self, T, u0, u1, v0, v1, t, z0, z1):
        """Rectangular ring whose centre-line is the given rectangle."""
        h = t / 2
        self.box(T, u0 - h, u1 + h, v0 - h, v0 + h, z0, z1)
        self.box(T, u0 - h, u1 + h, v1 - h, v1 + h, z0, z1)
        self.box(T, u0 - h, u0 + h, v0 + h, v1 - h, z0, z1)
        self.box(T, u1 - h, u1 + h, v0 + h, v1 - h, z0, z1)

    def wall(self, pts, thickness, z0, z1, closed=False):
        """Wall along a line, mitred at the corners so the pieces meet without overlapping."""
        pts = [p for i, p in enumerate(pts) if i == 0 or math.dist(p, pts[i - 1]) > 0.01]
        n = len(pts)

        def normal(a, b):
            d = math.dist(a, b)
            return (-(b[1] - a[1]) / d, (b[0] - a[0]) / d)

        left, right = [], []
        for i, p in enumerate(pts):
            ns = []
            if closed or i > 0:
                ns.append(normal(pts[i - 1], p))
            if closed or i < n - 1:
                ns.append(normal(p, pts[(i + 1) % n]))
            mx, my = sum(q[0] for q in ns), sum(q[1] for q in ns)
            length = math.hypot(mx, my)
            mx, my = mx / length, my / length
            off = thickness / 2 / max(mx * ns[0][0] + my * ns[0][1], 0.35)
            left.append((p[0] + mx * off, p[1] + my * off))
            right.append((p[0] - mx * off, p[1] - my * off))
        for i in range(n if closed else n - 1):
            j = (i + 1) % n
            quad = [right[i], right[j], left[j], left[i]]
            self.add([(x, y, z0) for x, y in quad] + [(x, y, z1) for x, y in quad],
                     [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0), (4, 5, 6, 7)])

    def ribbon(self, pts, width, z):
        left, right = [], []
        for i, p in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
            d = math.dist(a, b)
            nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
            left.append((p[0] + nx * width / 2, p[1] + ny * width / 2, z))
            right.append((p[0] - nx * width / 2, p[1] - ny * width / 2, z))
        n = len(pts)
        self.add(left + right, [(n + i, n + i + 1, i + 1, i) for i in range(n - 1)])

    def column(self, T, u, v, z0, height, d_low, d_up, cap_h, abacus):
        shaft = height - cap_h
        self.frustum(T, u, v, d_low / 2, d_up / 2, z0, z0 + shaft)
        self.frustum(T, u, v, d_up / 2, abacus * 0.48, z0 + shaft, z0 + shaft + cap_h * 0.6)
        h = abacus / 2
        self.box(T, u - h, u + h, v - h, v + h, z0 + shaft + cap_h * 0.6, z0 + height)


def emit(name, mesh, material, feature=None, layer=None, sheet=False):
    """Turn a Mesh into an object. sheet=True keeps the winding as built (open surfaces)."""
    if not mesh.v:
        return None
    data = bpy.data.meshes.new(name)
    data.from_pydata(mesh.v, [], mesh.f)
    data.polygons.foreach_set("use_smooth", mesh.smooth)
    data.materials.append(MATS[material])
    if not sheet:
        bm = bmesh.new()
        bm.from_mesh(data)
        bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
        bm.to_mesh(data)
        bm.free()
    data.update()
    obj = bpy.data.objects.new(name, data)
    f = FEATURES.get(feature) if feature else None
    COLLECTIONS[layer or (f["layer"] if f else "scene")].objects.link(obj)
    if f:
        obj["feature"] = f["id"]
        obj["status"] = f["status"]
        obj["source"] = f["source"]
        obj["date_bce"] = f["date_bce"]
    return obj


def slab(name, fid, material, z0, z1):
    m = Mesh()
    m.prism([tuple(p) for p in FEATURES[fid]["coords"]], z0, z1)
    return emit(name, m, material, fid)


# --------------------------------------------------------------------------- ground and streets
ground = Mesh()
ground.box(WORLD, -1400, 1100, -1500, 900, -1.0, 0.0)
emit("SM_Ground", ground, "ground", layer="context")

for fid in ("plateia_a", "plateia_iii", "plateia_iv", "plateia_b", "plateia_i", "plateia_ii"):
    top = 0.06 if fid in ("plateia_a", "plateia_b") else 0.05
    slab("SM_Street_" + fid.split("_")[1].upper(), fid, "street", 0.0, top)
slab("SM_Agora", "agora", "agora", 0.0, 0.03)

river = Mesh()
river.ribbon([tuple(p) for p in FEATURES["bradano"]["coords"]], 45.0, 0.04)
emit("SM_Bradano", river, "water", "bradano", sheet=True)

drain = Mesh()
drain.ribbon([tuple(p) for p in FEATURES["great_drain"]["coords"]], FEATURES["great_drain"]["width"], 0.04)
emit("SM_GreatDrain", drain, "water", "great_drain", sheet=True)

# --------------------------------------------------------------------------- houses (illustrative)
lots, walls, roofs = Mesh(), Mesh(), Mesh()
for f in LAYOUT["features"]:
    if f["kind"] != "block":
        continue
    xs = [p[0] for p in f["coords"]]
    ys = [p[1] for p in f["coords"]]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    lots.box(WORLD, x0, x1, y0, y1, 0.0, 0.04)
    for row in (0, 1):  # one row of houses on each lane frontage
        x = x0 + rng.uniform(0.5, 4.0)
        while x < x1 - 14:
            w, d, h = rng.uniform(9, 13), rng.uniform(7, 9.5), rng.uniform(2.7, 3.3)
            if rng.random() < 0.6:
                ya = y1 - 0.6 - d if row == 0 else y0 + 0.6
                walls.box(WORLD, x, x + w, ya, ya + d, 0.0, h)
                T = frame(x + w / 2, ya + d / 2, GRID)
                roofs.pitched(walls, T, -w / 2, w / 2, d / 2, h, 14.0, 0.3, 0.35, 0.12)
            x += w + rng.uniform(0.8, 5.0)
emit("SM_HouseLots", lots, "lot")
emit("SM_HouseWalls", walls, "mudbrick")
emit("SM_HouseRoofs", roofs, "tile")
for o in ("SM_HouseLots", "SM_HouseWalls", "SM_HouseRoofs"):
    bpy.data.objects[o]["status"] = "illustrative"
    bpy.data.objects[o]["source"] = "MERTENS p. 160; no Archaic house plan is published"

# --------------------------------------------------------------------------- Temple A II
A = DETAIL["temple_a2"]
AD = A["as_drawn"]


def temple_a2():
    f = FEATURES["temple_a2"]
    T = frame(*f["center"], f["bearing"])
    L, W = A["stylobate"]
    stone, roof, dark = Mesh(), Mesh(), Mesh()
    n, rise, tread = AD["krepis_risers"], AD["riser"], AD["tread"]
    for i in range(n):
        g = (n - 1 - i) * tread
        stone.box(T, -L / 2 - g, L / 2 + g, -W / 2 - g, W / 2 + g, i * rise, (i + 1) * rise)
    z0 = n * rise
    nf, nl = A["columns_front"], A["columns_flank"]
    bf, bl = A["interaxial_front"], A["interaxial_flank"]
    au, av = (nl - 1) * bl / 2, (nf - 1) * bf / 2
    H = AD["column_height"]
    col = (H, A["column_lower_diameter"], A["column_upper_diameter"], AD["capital_height"], AD["abacus_width"])
    inner = nl - 1 - A["inner_front_row_bays_back"]
    for k in range(nl):
        for j in range(nf):
            edge = k in (0, nl - 1) or j in (0, nf - 1)
            if edge or k == inner:
                stone.column(T, -au + k * bl, -av + j * bf, z0, *col)
    za = z0 + H
    zf = za + AD["architrave_height"]
    zc = zf + AD["frieze_height"]
    zt = zc + AD["crown_height"]
    stone.ring(T, -au, au, -av, av, 1.05, za, zc)
    stone.ring(T, -au, au, -av, av, 1.65, zc, zt)
    ui = -au + inner * bl
    stone.box(T, ui - 0.5, ui + 0.5, -av, av, za, zc)
    # cella: long and narrow, antae porch, no rear room
    c0, c1 = AD["cella_x"]
    hw, t, door = AD["cella_width"] / 2, AD["cella_wall"], AD["door_wall_x"]
    for side in (-1, 1):
        stone.box(T, c0, c1, side * hw - (t if side > 0 else 0), side * hw + (t if side < 0 else 0), z0, zc)
    stone.box(T, c0, c0 + t, -hw + t, hw - t, z0, zc)
    for side in (-1, 1):
        stone.box(T, door - t / 2, door + t / 2, side * 1.6 if side > 0 else -hw + t,
                  hw - t if side > 0 else -1.6, z0, zc)
    stone.box(T, door - t / 2, door + t / 2, -1.6, 1.6, z0 + 5.2, zc)
    dark.box(T, door - 0.1, door + 0.1, -1.6, 1.6, z0, z0 + 5.2)
    stone.box(T, c0, c1, -hw, hw, zc - 0.3, zc)  # ceiling
    i0, i1 = AD["interior_columns_x"]
    m = AD["interior_columns_per_side"]
    for i in range(m):
        for side in (-1, 1):
            stone.column(T, i0 + i * (i1 - i0) / (m - 1), side * AD["interior_columns_offset"],
                         z0, zc - 0.3 - z0, 0.8, 0.62, 0.35, 1.0)
    roof.pitched(stone, T, -au - 0.525, au + 0.525, av + 0.825, zt, AD["roof_pitch_deg"], 0.8, 0.5)
    emit("SM_TempleA2_Stone", stone, "stone", "temple_a2")
    emit("SM_TempleA2_Roof", roof, "tile", "temple_a2")
    emit("SM_TempleA2_Door", dark, "dark", "temple_a2")


def temple_a2_detailed():
    """Use the detailed temple from scripts/build_temple_a2.py when it has been built."""
    path = OUT / "TempleA2.blend"
    if not path.exists() or os.environ.get("METAPONTION_DETAIL") == "0":
        return False
    with bpy.data.libraries.load(str(path)) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith("SM_TempleA2_")]
    f = FEATURES["temple_a2"]
    for obj in dst.objects:
        COLLECTIONS["scene"].objects.link(obj)
        obj.location = (f["center"][0], f["center"][1], 0.0)
        obj.rotation_euler[2] = math.radians(GRID - f["bearing"])
        obj["feature"], obj["date_bce"] = f["id"], f["date_bce"]
    return bool(dst.objects)


# --------------------------------------------------------------------------- Temple B II
def temple_b2():
    f = FEATURES["temple_b2"]
    B = DETAIL["temple_b2"]
    D = B["as_drawn"]
    T = frame(*f["center"], f["bearing"])
    L, W = B["foundations"]
    stone, roof, dark = Mesh(), Mesh(), Mesh()
    n, rise, tread = D["krepis_risers"], D["riser"], D["tread"]
    for i in range(n):
        g = i * tread
        stone.box(T, -L / 2 + g, L / 2 - g, -W / 2 + g, W / 2 - g, i * rise, (i + 1) * rise)
    z0 = n * rise
    nf, nl, bay = B["columns_front"], B["columns_flank"], D["interaxial"]
    ue = D["colonnade_x"]          # east front axis
    uw = ue - (nl - 1) * bay       # rear axis
    av = (nf - 1) * bay / 2
    H, dl = D["column_height"], D["column_lower_diameter"]
    col = (H, dl, dl * 0.73, 0.55, dl * 1.4)
    free = B["free_flank_columns"]
    for k in range(nl):
        for j in range(nf):
            if k in (0, nl - 1) or j in (0, nf - 1):
                stone.column(T, uw + k * bay, -av + j * bay, z0, *col)
    # closed walls on the flanks and rear; the columns standing in them read as half-columns
    wall_end = uw + (nl - 1 - free) * bay
    for side in (-1, 1):
        stone.box(T, uw - 0.1, wall_end, side * av - (1.0 if side > 0 else 0),
                  side * av + (1.0 if side < 0 else 0), z0, z0 + H)
    stone.box(T, uw, uw + 1.0, -av, av, z0, z0 + H)
    za = z0 + H
    zc = za + D["entablature_height"] - 0.2
    zt = zc + 0.2
    stone.ring(T, uw, ue, -av, av, 1.0, za, zc)
    stone.ring(T, uw, ue, -av, av, 1.6, zc, zt)
    c0, c1 = D["cella_x"]
    hw, t = D["cella_width"] / 2, 0.8
    for side in (-1, 1):
        stone.box(T, c0, c1, side * hw - (t if side > 0 else 0), side * hw + (t if side < 0 else 0), z0, zc)
    stone.box(T, c0, c0 + t, -hw + t, hw - t, z0, zc)
    for side in (-1, 1):
        stone.box(T, c1 - t, c1, side * 1.5 if side > 0 else -hw + t, hw - t if side > 0 else -1.5, z0, zc)
    stone.box(T, c1 - t, c1, -1.5, 1.5, z0 + 4.8, zc)
    dark.box(T, c1 - t / 2 - 0.1, c1 - t / 2 + 0.1, -1.5, 1.5, z0, z0 + 4.8)
    stone.box(T, c0, c1, -hw, hw, zc - 0.3, zc)
    pu, pn = D["porch_columns_x"], D["porch_columns"]
    for i in range(pn):
        stone.column(T, pu, (i - (pn - 1) / 2) * 2.25, z0, *col)
    for side in (-1, 1):
        stone.column(T, pu - 1.4, side * (pn - 1) / 2 * 2.25, z0, *col)
    stone.box(T, pu - 0.5, pu + 0.5, -hw, hw, za, zc)
    roof.pitched(stone, T, uw - 0.5, ue + 0.5, av + 0.8, zt, D["roof_pitch_deg"], 0.8, 0.5)
    emit("SM_TempleB2_Stone", stone, "stone", "temple_b2")
    emit("SM_TempleB2_Roof", roof, "tile", "temple_b2")
    emit("SM_TempleB2_Door", dark, "dark", "temple_b2")


# --------------------------------------------------------------------------- small buildings
def temple_c1():
    f = FEATURES["temple_c1"]
    I = DETAIL["temple_c1"]["illustrative"]
    T = frame(*f["center"], f["bearing"])
    L, W = f["size"]
    socle, wall, roof, dark = Mesh(), Mesh(), Mesh(), Mesh()
    socle.box(T, -L / 2, L / 2, -W / 2, W / 2, 0, I["socle_height"])
    wall.box(T, -L / 2 + 0.05, L / 2 - 0.05, -W / 2 + 0.05, W / 2 - 0.05, I["socle_height"], I["wall_height"])
    dark.box(T, L / 2 - 0.06, L / 2 - 0.02, -0.8, 0.8, I["socle_height"], 2.9)
    roof.pitched(wall, T, -L / 2 + 0.05, L / 2 - 0.05, W / 2 - 0.05, I["wall_height"],
                 I["roof_pitch_deg"], 0.55, 0.55, 0.15)
    emit("SM_TempleC1_Socle", socle, "stone", "temple_c1")
    emit("SM_TempleC1_Walls", wall, "mudbrick", "temple_c1")
    emit("SM_TempleC1_Roof", roof, "tile", "temple_c1")
    emit("SM_TempleC1_Door", dark, "dark", "temple_c1")


def altar(name, fid, height, steps):
    f = FEATURES[fid]
    T = frame(*f["center"], f["bearing"])
    L, W = f["size"]
    m = Mesh()
    for i in range(steps):
        g = i * 0.35
        m.box(T, -L / 2 + g, L / 2 - g, -W / 2 + g, W / 2 - g, i * 0.25, (i + 1) * 0.25)
    g = steps * 0.35
    z = steps * 0.25
    m.box(T, -L / 2 + g, L / 2 - g, -W / 2 + g, W / 2 - g, z, z + height)
    m.box(T, -L / 2 + g - 0.12, L / 2 - g + 0.12, -W / 2 + g - 0.12, W / 2 - g + 0.12, z + height, z + height + 0.25)
    emit(name, m, "stone", fid)


def assembly_building():
    E = DETAIL["ekklesiasterion"]
    f = FEATURES["ekklesiasterion"]
    cx, cy = f["center"]
    T = frame(cx, cy, E["dromos_bearing"])
    R = E["diameter"] / 2
    t = E["illustrative"]["ring_wall_thickness"]
    hu, hv = E["centre"][0] / 2, E["centre"][1] / 2
    pass_half = E["dromos_width"] / 2
    slope = math.tan(math.radians(E["bank_slope_deg"]))
    # ring wall, open at the two passages
    wall = Mesh()
    n = 180
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        am = (a0 + a1) / 2
        if abs(R * math.sin(am)) < pass_half:
            continue
        quad = [(R * math.cos(a), R * math.sin(a)) for a in (a0, a1)]
        inner = [((R - t) * math.cos(a), (R - t) * math.sin(a)) for a in (a1, a0)]
        pts = quad + inner
        wall.add([T(u, v, 0.0) for u, v in pts] + [T(u, v, E["ring_wall_height"]) for u, v in pts],
                 [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0), (4, 5, 6, 7)])
    emit("SM_Ekklesiasterion_RingWall", wall, "stone", "ekklesiasterion")
    # earth banks: a height field that rises from the open centre to the wall
    bank = Mesh()
    step = 0.5
    cells = int(2 * R / step)
    index = {}

    def height(u, v):
        if abs(v) <= pass_half or (abs(u) <= hu and abs(v) <= hv):
            return 0.0
        du, dv = max(abs(u) - hu, 0.0), max(abs(v) - hv, 0.0)
        return min(slope * math.hypot(du, dv), E["ring_wall_height"] - 0.25)

    for i in range(cells + 1):
        for j in range(cells + 1):
            u, v = -R + i * step, -R + j * step
            if math.hypot(u, v) <= R - t + step:
                index[i, j] = len(bank.v)
                bank.v.append(T(u, v, height(u, v) + 0.02))
    for i in range(cells):
        for j in range(cells):
            keys = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            if all(k in index for k in keys):
                bank.f.append(tuple(index[k] for k in keys))
                bank.smooth.append(False)
    emit("SM_Ekklesiasterion_Banks", bank, "earth_bank", "ekklesiasterion", sheet=True)
    floor = Mesh()
    floor.box(T, -hu, hu, -hv, hv, 0.0, 0.05)
    floor.box(T, -R, R, -pass_half, pass_half, 0.0, 0.04)
    emit("SM_Ekklesiasterion_Floor", floor, "street", "ekklesiasterion_centre")


def zeus_agoraios():
    f = FEATURES["zeus_agoraios_enclosure"]
    T = frame(*f["center"], f["bearing"])
    h = f["size"][0] / 2
    m = Mesh()
    m.ring(T, -h, h, -h, h, 0.45, 0.0, 1.2)
    emit("SM_ZeusAgoraios_Enclosure", m, "stone", "zeus_agoraios_enclosure")
    a = FEATURES["zeus_agoraios_altar"]
    Ta = frame(*a["center"], a["bearing"])
    m = Mesh()
    m.box(Ta, -a["size"][0] / 2, a["size"][0] / 2, -a["size"][1] / 2, a["size"][1] / 2, 0.0, 1.1)
    m.box(Ta, -2.3, -1.9, -0.25, 0.25, 0.0, 1.5)  # inscribed marker stone
    emit("SM_ZeusAgoraios_Altar", m, "stone", "zeus_agoraios_altar")


def dune_platform():
    pts = [tuple(p) for p in FEATURES["dune_platform"]["coords"]]
    m = Mesh()
    m.prism(pts, 0.0, 1.8)
    emit("SM_DunePlatform_Sand", m, "sand", "dune_platform")
    w = Mesh()
    w.wall(pts, 0.8, 0.0, 2.3, closed=True)
    emit("SM_DunePlatform_Wall", w, "rough_stone", "dune_platform")
    s = FEATURES["dune_platform_stair"]["coords"]
    st = Mesh()
    st.prism([tuple(p) for p in s], 0.0, 0.9)
    emit("SM_DunePlatform_Stair", st, "rough_stone", "dune_platform_stair")


def walls():
    W = DETAIL["walls"]
    for fid in ("temenos_west", "temenos_west_north", "temenos_south", "temenos_south_east"):
        m = Mesh()
        m.wall([tuple(p) for p in FEATURES[fid]["coords"]], W["temenos_thickness"], 0.0, W["temenos_height"])
        emit("SM_" + fid.title().replace("_", ""), m, "stone", fid)
    gate = tuple(FEATURES["west_gate"]["coords"])
    for fid in ("wall_west", "wall_north_west", "wall_north"):
        pts = [tuple(p) for p in FEATURES[fid]["coords"]]
        m = Mesh()
        if gate in pts:  # leave the gate open: stop the wall 6 m short on each side
            i = pts.index(gate)

            def short_of_gate(toward):
                d = math.dist(gate, toward)
                return (gate[0] + (toward[0] - gate[0]) * 6 / d, gate[1] + (toward[1] - gate[1]) * 6 / d)

            m.wall(pts[:i] + [short_of_gate(pts[i - 1])], W["city_wall_thickness"], 0.0, W["city_wall_height"])
            m.wall([short_of_gate(pts[i + 1])] + pts[i + 1:], W["city_wall_thickness"], 0.0, W["city_wall_height"])
        else:
            m.wall(pts, W["city_wall_thickness"], 0.0, W["city_wall_height"])
        emit("SM_" + fid.title().replace("_", ""), m, "rough_stone", fid)


def votive_stones():
    m = Mesh()
    for f in LAYOUT["features"]:
        if f["kind"] != "votive_zone":
            continue
        cx, cy = f["center"]
        for _ in range(int(6 * f["radius"])):
            r, a = f["radius"] * math.sqrt(rng.random()), rng.uniform(0, 2 * math.pi)
            T = frame(cx + r * math.cos(a), cy + r * math.sin(a), rng.uniform(0, 180))
            w, d = rng.uniform(0.25, 0.6), rng.uniform(0.2, 0.45)
            m.box(T, -w / 2, w / 2, -d / 2, d / 2, 0.0, rng.choice((0.4, 0.6, 0.9, 1.2, 1.6)))
    emit("SM_ArgoiLithoi", m, "rough_stone", "argoi_lithoi_between")


def potters_quarter():
    f = FEATURES["kerameikos"]
    T = frame(*f["center"], f["bearing"])
    m = Mesh()
    for i in range(4):
        m.frustum(T, -11 + i * 7.3, rng.uniform(-3, 3), 1.6, 1.0, 0.0, 1.8, 12)
    m.box(T, -14, 14, 6.0, 8.5, 0.0, 2.6)
    emit("SM_Kerameikos", m, "mudbrick", "kerameikos")


def evidence():
    m = Mesh()
    pts = [tuple(p) for p in FEATURES["temple_a1_trenches"]["coords"]]
    m.wall(pts, 1.5, 0.0, 0.08, closed=True)
    emit("SM_TempleA1_Trenches", m, "evidence", "temple_a1_trenches")


def figures():
    """People for scale: 1.7 m."""
    m = Mesh()
    spots = [(136, -40), (133, -52), (120, -56), (100, -50), (75, -8), (70, 4), (68, 24), (40, -6),
             (36, 12), (150, 20), (165, 55), (170, 88), (230, 60), (205, 40), (20, -52), (-20, -57)]
    for x, y in spots:
        m.frustum(WORLD, x, y, 0.22, 0.17, 0.0, 1.45, 8)
        m.frustum(WORLD, x, y, 0.11, 0.11, 1.45, 1.7, 8)
    emit("SM_ScaleFigures", m, "figure", layer="context")


if not temple_a2_detailed():
    temple_a2()
temple_b2()
temple_c1()
altar("SM_AltarA", "altar_a", DETAIL["altar_a"]["illustrative"]["height"], 3)
altar("SM_AltarB", "altar_b", DETAIL["altar_a"]["illustrative"]["height"], 3)
altar("SM_AltarC1", "temple_c1_altar", 1.0, 1)
assembly_building()
zeus_agoraios()
dune_platform()
walls()
votive_stones()
potters_quarter()
evidence()
figures()

tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p in o.data.polygons)
print(f"METAPONTION BLOCKOUT: {sum(1 for o in bpy.data.objects if o.type == 'MESH')} objects, {tris} triangles")

# --------------------------------------------------------------------------- light and cameras
world = bpy.data.worlds.new("MP_Sky")
world.use_nodes = True
nodes, links = world.node_tree.nodes, world.node_tree.links
light = nodes["Background"]
light.inputs["Color"].default_value = (0.55, 0.70, 0.90, 1)
light.inputs["Strength"].default_value = 0.45
seen = nodes.new("ShaderNodeBackground")
seen.inputs["Color"].default_value = (0.50, 0.68, 0.90, 1)
seen.inputs["Strength"].default_value = 1.0
mix = nodes.new("ShaderNodeMixShader")
path = nodes.new("ShaderNodeLightPath")
links.new(path.outputs["Is Camera Ray"], mix.inputs["Fac"])
links.new(light.outputs["Background"], mix.inputs[1])
links.new(seen.outputs["Background"], mix.inputs[2])
links.new(mix.outputs["Shader"], nodes["World Output"].inputs["Surface"])
scene.world = world

# Mid-morning sun from the south-east (azimuth 150 deg true, 40 deg high) lights the east fronts.
az = math.radians(GRID - 150.0)
el = math.radians(40.0)
to_sun = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
sun = bpy.data.objects.new("MP_Sun", bpy.data.lights.new("MP_Sun", "SUN"))
sun.data.energy = 4.0
sun.data.angle = 0.02
sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
scene.collection.objects.link(sun)

VIEWS = {
    "01-civic-centre-aerial": ((330, -250, 170), (95, 30, 0), 32),
    "02-sanctuary-from-plateia-iii": ((128, -22, 1.65), (0, 12, 5), 38),
    "03-temple-a2": ((62, -40, 7), (0, -1, 6.5), 30),
    "04-agora": ((275, -25, 38), (190, 95, 0), 30),
    "05-plateia-a-walk": ((-62, -57, 1.65), (130, -40, 5), 26),
    "06-city-frame": ((500, -1150, 900), (-120, -180, 0), 35),
}
cameras = {}
for name, (loc, target, lens) in VIEWS.items():
    cam = bpy.data.objects.new("Cam_" + name, bpy.data.cameras.new("Cam_" + name))
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    cam.data.clip_start = 0.3
    cam.data.clip_end = 6000
    scene.collection.objects.link(cam)
    cameras[name] = cam
scene.camera = cameras["01-civic-centre-aerial"]

bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "MetapontionBlockout.blend"), compress=True)
bpy.ops.export_scene.fbx(
    filepath=str(OUT / "MetapontionBlockout.fbx"),
    use_selection=False,
    object_types={"MESH"},
    apply_unit_scale=True,
    axis_forward="-Y",
    axis_up="Z",
    mesh_smooth_type="FACE",
    use_mesh_modifiers=True,
    add_leaf_bones=False,
    bake_anim=False,
)

wanted = os.environ.get("METAPONTION_RENDER", "all")
if wanted != "0":
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 88
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    for name, cam in cameras.items():
        if wanted != "all" and name not in wanted.split(","):
            continue
        scene.camera = cam
        scene.render.filepath = str(SHOTS / (name + ".jpg"))
        bpy.ops.render.render(write_still=True)
        print("METAPONTION RENDER", name)
