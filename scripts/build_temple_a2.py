"""Temple A II at Metapontion, modelled in detail. Run with Blender:

    Blender --background --python scripts/build_temple_a2.py

Metres, Z up. The temple sits at the origin with its front toward +X, which is the
layout's own frame, so the result drops into the blockout without being moved.
Writes ArtSource/Metapontion/TempleA2.blend and .fbx, and review renders into
docs/metapontion/temple-a2/. Set METAPONTION_RENDER=0 to skip the renders.

What each number rests on (see docs/metapontion/FINDINGS.md, section 6):
  published    stylobate, 8 x 17 columns, column spacings and diameters, double front
               row, inner building without a rear room, the mixed "Achaean" order
  as drawn     everything in Config/MetapontionLayout.json under "as_drawn": heights,
               frieze rhythm, roof pitch, steps, the inner building's plan. Scaled off
               Mertens 2006, Abb. 260 a and 262, in a photographed page.
  assumed      the ASSUMED table below
"""
import json
import math
import os
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
LAYOUT = json.loads((ROOT / "Config/MetapontionLayout.json").read_text())
A = LAYOUT["detail"]["temple_a2"]
D = A["as_drawn"]
OUT = ROOT / "ArtSource/Metapontion"
SHOTS = ROOT / "docs/metapontion/temple-a2"
OUT.mkdir(parents=True, exist_ok=True)
SHOTS.mkdir(parents=True, exist_ok=True)

ASSUMED = {
    "flutes": 20,                 # the usual Doric number; not stated for A II in the sources read
    "flute_depth": 0.035,
    "entasis": 0.03,              # outward swelling of the shaft at mid-height
    "abacus_height": 0.27,
    "architrave_band": 0.22,      # plain moulding that crowns the architrave
    "architrave_width": 1.05,
    "triglyph_width": 0.62,       # triglyph and metope read about equal on the drawing
    "eaves_projection": 0.55,     # terracotta box beyond the frieze face
    "eaves_box_height": 0.28,
    "sima_height": 0.22,
    "tile_width": 0.62,
    "door": (3.2, 5.4),
    "interior_column_diameter": 0.80,
}

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"

COLOURS = {
    "stone": ((0.80, 0.74, 0.62), 0.8),         # stuccoed local stone
    "tile": ((0.62, 0.31, 0.19), 0.8),
    "terracotta_edge": ((0.74, 0.62, 0.42), 0.7),  # roof edge; its painted pattern is not modelled yet
    "wood": ((0.33, 0.22, 0.13), 0.7),
    "dark": ((0.05, 0.04, 0.03), 0.9),
    "ground": ((0.42, 0.37, 0.27), 0.95),
}
MATS = {}
for name, (rgb, rough) in COLOURS.items():
    mat = bpy.data.materials.new("MP_" + name)
    rgb = tuple(c ** 2.2 for c in rgb)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Roughness"].default_value = rough
    MATS[name] = mat

BOX_FACES = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]


class Mesh:
    def __init__(self):
        self.v, self.f, self.smooth = [], [], []

    def add(self, verts, faces, smooth=False):
        start = len(self.v)
        self.v.extend(verts)
        self.f.extend(tuple(start + i for i in face) for face in faces)
        self.smooth.extend([smooth] * len(faces))

    def box(self, x0, x1, y0, y1, z0, z1):
        self.add([(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)], BOX_FACES)

    def rings(self, cx, cy, sections, smooth=True):
        """Loft a stack of closed cross-sections. Each section is (z, [(dx, dy), ...])."""
        n = len(sections[0][1])
        verts = [(cx + dx, cy + dy, z) for z, pts in sections for dx, dy in pts]
        faces = []
        for k in range(len(sections) - 1):
            a, b = k * n, (k + 1) * n
            faces += [(a + i, a + (i + 1) % n, b + (i + 1) % n, b + i) for i in range(n)]
        self.add(verts, faces, smooth)
        last = (len(sections) - 1) * n
        self.add(verts, [tuple(reversed(range(n))), tuple(range(last, last + n))])

    def lathe(self, cx, cy, profile, n=40):
        self.rings(cx, cy, [(z, [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n))
                                 for i in range(n)]) for r, z in profile])

    def extrude_x(self, x0, x1, outline):
        """Extrude a convex outline given as (y, z) points along X."""
        n = len(outline)
        verts = [(x, y, z) for x in (x0, x1) for y, z in outline]
        self.add(verts, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
                 + [tuple(reversed(range(n))), tuple(range(n, 2 * n))])


def emit(name, mesh, material):
    data = bpy.data.meshes.new(name)
    data.from_pydata(mesh.v, [], mesh.f)
    data.polygons.foreach_set("use_smooth", mesh.smooth)
    data.materials.append(MATS[material])
    bm = bmesh.new()
    bm.from_mesh(data)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(data)
    bm.free()
    data.update()
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj["feature"] = "temple_a2"
    return obj


# --------------------------------------------------------------------------- dimensions
L, W = A["stylobate"]
NF, NL = A["columns_front"], A["columns_flank"]
BF, BL = A["interaxial_front"], A["interaxial_flank"]
AU, AV = (NL - 1) * BL / 2, (NF - 1) * BF / 2       # half the axial rectangle
RISE, TREAD, STEPS = D["riser"], D["tread"], D["krepis_risers"]
Z0 = STEPS * RISE                                    # stylobate
H = D["column_height"]
ZA = Z0 + H                                          # underside of the architrave
ZF = ZA + D["architrave_height"]                     # underside of the frieze
ZC = ZF + D["frieze_height"]                         # underside of the crowning profile
ZT = ZC + D["crown_height"]                          # top of the stone entablature
HW = ASSUMED["architrave_width"] / 2
FACE_U, FACE_V = AU + HW, AV + HW                    # outer face of the entablature
SLOPE = math.tan(math.radians(D["roof_pitch_deg"]))
EAVE_V = FACE_V + ASSUMED["eaves_projection"]
GABLE_U = FACE_U + 0.45
ROOF_Z = ZT + ASSUMED["eaves_box_height"]


def roof_z(y):
    return ROOF_Z + (EAVE_V - abs(y)) * SLOPE


stone, tile, edge, wood, dark = Mesh(), Mesh(), Mesh(), Mesh(), Mesh()

# --------------------------------------------------------------------------- steps
for i in range(STEPS):
    g = (STEPS - 1 - i) * TREAD
    stone.box(-L / 2 - g, L / 2 + g, -W / 2 - g, W / 2 + g, i * RISE, (i + 1) * RISE)

# --------------------------------------------------------------------------- columns
FLUTES, STEPS_PER_FLUTE = ASSUMED["flutes"], 6


def fluted_section(radius, depth):
    pts = []
    for f in range(FLUTES):
        for s in range(STEPS_PER_FLUTE):
            t = s / STEPS_PER_FLUTE
            a = 2 * math.pi * (f + t) / FLUTES
            r = radius - depth * math.sin(math.pi * t)
            pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


def doric_column(mesh, cx, cy, z0, height, d_low, d_up, cap_h, abacus, fluted=True):
    shaft = height - cap_h
    r0, r1 = d_low / 2, d_up / 2
    levels = 9 if fluted else 5
    sections = []
    for k in range(levels):
        t = k / (levels - 1)
        r = r0 + (r1 - r0) * t + ASSUMED["entasis"] * (d_low / 1.36) * math.sin(math.pi * t)
        depth = ASSUMED["flute_depth"] * r / r0 if fluted else 0.0
        sections.append((z0 + shaft * t, fluted_section(r, depth)))
    mesh.rings(cx, cy, sections)
    # capital: a hollow throat, then a wide flat echinus, then the abacus
    zc = z0 + shaft
    ab = ASSUMED["abacus_height"] * cap_h / 0.6
    e = cap_h - ab
    re = abacus * 0.49
    mesh.lathe(cx, cy, [(r1, zc), (r1 * 0.95, zc + e * 0.12), (r1 * 1.06, zc + e * 0.26),
                        (r1 + (re - r1) * 0.55, zc + e * 0.50), (r1 + (re - r1) * 0.86, zc + e * 0.72),
                        (re, zc + e * 0.90), (re, zc + e)])
    mesh.box(cx - abacus / 2, cx + abacus / 2, cy - abacus / 2, cy + abacus / 2, zc + e - 0.01, z0 + height)


COLUMN = (H, A["column_lower_diameter"], A["column_upper_diameter"], D["capital_height"], D["abacus_width"])
INNER = NL - 1 - A["inner_front_row_bays_back"]
for k in range(NL):
    for j in range(NF):
        if k in (0, NL - 1) or j in (0, NF - 1) or k == INNER:
            doric_column(stone, -AU + k * BL, -AV + j * BF, Z0, *COLUMN)

# --------------------------------------------------------------------------- entablature
BAND = ASSUMED["architrave_band"]


def ring(mesh, hu, hv, t_in, t_out, z0, z1):
    """Rectangular ring around the axial rectangle; t_in and t_out are measured from the axis."""
    mesh.box(-hu - t_out, hu + t_out, -hv - t_out, -hv + t_in, z0, z1)
    mesh.box(-hu - t_out, hu + t_out, hv - t_in, hv + t_out, z0, z1)
    mesh.box(-hu - t_out, -hu + t_in, -hv + t_in, hv - t_in, z0, z1)
    mesh.box(hu - t_in, hu + t_out, -hv + t_in, hv - t_in, z0, z1)


ring(stone, AU, AV, HW, HW, ZA, ZF - BAND)                 # architrave
ring(stone, AU, AV, HW, HW + 0.07, ZF - BAND, ZF)          # its plain crowning band
ring(stone, AU, AV, HW, HW - 0.03, ZF, ZC)                 # frieze ground (the metopes)
ring(stone, AU, AV, HW, HW + 0.09, ZC, ZT)                 # crowning profile
UI = -AU + INNER * BL
stone.box(UI - HW, UI + HW, -AV + HW, AV - HW, ZA, ZC)     # beam over the inner front row

TW = ASSUMED["triglyph_width"]


def triglyphs(length, count, place):
    unit = (length - TW) / (count - 1)
    for i in range(count):
        c = -length / 2 + TW / 2 + i * unit
        bar = TW * 0.27
        for b in (-1, 0, 1):                                      # three uprights; the grooves show the frieze ground
            place(c + b * (TW - bar) / 2 - bar / 2, c + b * (TW - bar) / 2 + bar / 2, 0.10)
    return unit


FRONT_N = D["triglyphs_front"]
unit_front = triglyphs(2 * FACE_V, FRONT_N,
                       lambda a, b, p: [stone.box(s * (FACE_U - 0.03) if s > 0 else -FACE_U - p + 0.03 - 0.03,
                                                  s * (FACE_U - 0.03) + p if s > 0 else -FACE_U + 0.03,
                                                  a, b, ZF + 0.02, ZC - 0.02) for s in (-1, 1)])
FLANK_N = round((2 * FACE_U - TW) / unit_front) + 1
unit_flank = triglyphs(2 * FACE_U, FLANK_N,
                       lambda a, b, p: [stone.box(a, b,
                                                  s * (FACE_V - 0.03) if s > 0 else -FACE_V - p + 0.03 - 0.03,
                                                  s * (FACE_V - 0.03) + p if s > 0 else -FACE_V + 0.03,
                                                  ZF + 0.02, ZC - 0.02) for s in (-1, 1)])

# --------------------------------------------------------------------------- inner building
C0, C1 = D["cella_x"]
CW, CT, DOOR_X = D["cella_width"] / 2, D["cella_wall"], D["door_wall_x"]
DOOR_W, DOOR_H = ASSUMED["door"]
FLOOR = Z0 + 0.2
stone.box(C0 - 0.25, C1 + 0.25, -CW - 0.25, CW + 0.25, Z0, FLOOR)       # one step up
for s in (-1, 1):
    stone.box(C0, C1, min(s * CW, s * (CW - CT)), max(s * CW, s * (CW - CT)), FLOOR, ZC)
    # anta: the wall end thickened, with a plain capital block
    stone.box(C1 - 1.0, C1 + 0.05, min(s * (CW + 0.08), s * (CW - CT - 0.08)),
              max(s * (CW + 0.08), s * (CW - CT - 0.08)), FLOOR, ZA - 0.4)
    stone.box(C1 - 1.1, C1 + 0.15, min(s * (CW + 0.18), s * (CW - CT - 0.18)),
              max(s * (CW + 0.18), s * (CW - CT - 0.18)), ZA - 0.4, ZA)
    stone.box(DOOR_X - CT / 2, DOOR_X + CT / 2, min(s * DOOR_W / 2, s * (CW - CT)),
              max(s * DOOR_W / 2, s * (CW - CT)), FLOOR, ZC)
stone.box(C0, C0 + CT, -CW + CT, CW - CT, FLOOR, ZC)
stone.box(DOOR_X - CT / 2, DOOR_X + CT / 2, -DOOR_W / 2, DOOR_W / 2, FLOOR + DOOR_H, ZC)
stone.box(C1 - CT, C1, -CW + CT, CW - CT, ZA, ZC)                      # beam across the porch
for s in (-1, 1):                                                      # door leaves, closed
    wood.box(DOOR_X - 0.06, DOOR_X + 0.06, min(0.02 * s, s * DOOR_W / 2), max(0.02 * s, s * DOOR_W / 2),
             FLOOR, FLOOR + DOOR_H)
I0, I1 = D["interior_columns_x"]
IN = D["interior_columns_per_side"]
IDIA = ASSUMED["interior_column_diameter"]
for i in range(IN):
    for s in (-1, 1):
        doric_column(stone, I0 + i * (I1 - I0) / (IN - 1), s * D["interior_columns_offset"], FLOOR,
                     ZA - FLOOR, IDIA, IDIA * 0.76, 0.4, IDIA * 1.45, fluted=False)
    wood.box(I0 + i * (I1 - I0) / (IN - 1) - 0.2, I0 + i * (I1 - I0) / (IN - 1) + 0.2,
             -CW + CT, CW - CT, ZA, ZA + 0.4)                           # ceiling beams
wood.box(-FACE_U + 0.1, FACE_U - 0.1, -FACE_V + 0.1, FACE_V - 0.1, ZC - 0.12, ZC)   # ceiling

# --------------------------------------------------------------------------- pediments and roof
for s in (-1, 1):
    x_out = s * (FACE_U + 0.35)
    x_in = s * (FACE_U - 0.6)
    stone.box(min(x_in, x_out), max(x_in, x_out), -FACE_V + 0.03, FACE_V - 0.03, ZT, ZT + 0.2)
    tx = s * (FACE_U - 0.45)                                           # tympanum, set back
    stone.extrude_x(min(tx, tx - s * 0.5), max(tx, tx - s * 0.5),
                    [(-FACE_V, ZT + 0.2), (FACE_V, ZT + 0.2), (FACE_V, roof_z(FACE_V)),
                     (0.0, roof_z(0.0)), (-FACE_V, roof_z(FACE_V))])


def sloped(mesh, x0, x1, y_eave, lift, thick):
    """A strip lying on one roof slope, from the eaves at y_eave up to the ridge."""
    pts = [(x, y, roof_z(y) + lift + dz) for dz in (0.0, thick) for y in (y_eave, 0.0) for x in (x0, x1)]
    mesh.add(pts, BOX_FACES)


TILE = ASSUMED["tile_width"]
RAKE = 0.32                      # width of the raking edge on each gable
END = GABLE_U - RAKE + 0.02      # where tiles and eaves stop, just inside it
n_tiles = round(2 * GABLE_U / TILE)
tile_unit = 2 * GABLE_U / n_tiles
for s in (-1, 1):
    sloped(tile, -END, END, s * EAVE_V, 0.0, 0.07)                      # pan tiles
    for i in range(1, n_tiles):
        x = -GABLE_U + i * tile_unit
        sloped(tile, x - 0.09, x + 0.09, s * (EAVE_V - 0.05), 0.07, 0.08)       # cover tiles
    # eaves: the terracotta box that clads the rafter ends, with its upright gutter wall
    y0, y1 = s * (FACE_V - 0.02), s * EAVE_V
    edge.box(-END, END, min(y0, y1), max(y0, y1), ZT, ROOF_Z)
    y2 = s * (EAVE_V - 0.07)
    edge.box(-END, END, min(y1, y2), max(y1, y2), ROOF_Z, ROOF_Z + ASSUMED["sima_height"] - 0.01)
    for i in range(n_tiles):                                                   # water noses
        x = -GABLE_U + (i + 0.5) * tile_unit
        y3 = s * (EAVE_V + 0.16)
        edge.box(x - 0.11, x + 0.11, min(y1, y3), max(y1, y3), ROOF_Z + 0.02, ROOF_Z + 0.11)
    for g in (-1, 1):                                                          # raking edge on the gables
        x0, x1 = g * (GABLE_U - RAKE), g * GABLE_U
        sloped(edge, min(x0, x1), max(x0, x1), s * EAVE_V, -ASSUMED["eaves_box_height"],
               ASSUMED["eaves_box_height"] + ASSUMED["sima_height"])
tile.box(-END, END, -0.14, 0.14, roof_z(0.0) + 0.05, roof_z(0.0) + 0.21)      # ridge tiles

parts = [emit("SM_TempleA2_Stone", stone, "stone"), emit("SM_TempleA2_RoofTiles", tile, "tile"),
         emit("SM_TempleA2_RoofEdge", edge, "terracotta_edge"), emit("SM_TempleA2_Wood", wood, "wood")]
for obj in parts:
    obj["status"] = "inferred"
    obj["source"] = "MERTENS pp. 149-151, Abb. 260 a, 262; PERSEUS-A"
tris = sum(len(p.vertices) - 2 for o in parts for p in o.data.polygons)
print(f"TEMPLE A II: {tris} triangles; stylobate at {Z0:.2f} m, entablature top {ZT:.2f} m, "
      f"ridge {roof_z(0) + 0.22:.2f} m; frieze unit {unit_front:.3f} m front ({FRONT_N} triglyphs), "
      f"{unit_flank:.3f} m flank ({FLANK_N} triglyphs)")

bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "TempleA2.blend"), compress=True)
for obj in parts:
    obj.select_set(True)
bpy.ops.export_scene.fbx(filepath=str(OUT / "TempleA2.fbx"), use_selection=True, object_types={"MESH"},
                         apply_unit_scale=True, axis_forward="-Y", axis_up="Z", mesh_smooth_type="FACE",
                         use_mesh_modifiers=True, add_leaf_bones=False, bake_anim=False)

# --------------------------------------------------------------------------- review renders
if os.environ.get("METAPONTION_RENDER", "all") != "0":
    ground = Mesh()
    ground.box(-400, 400, -400, 400, -1.0, 0.0)
    emit("Ground", ground, "ground")
    figure = Mesh()
    for x, y in ((30.5, -4.0), (27.2, 6.5), (10, -14.5)):
        figure.lathe(x, y, [(0.22, 0.0), (0.17, 1.45), (0.11, 1.45), (0.11, 1.7)], 10)
    emit("ScaleFigures", figure, "dark")
    world = bpy.data.worlds.new("MP_Sky")
    world.use_nodes = True
    nodes, links = world.node_tree.nodes, world.node_tree.links
    nodes["Background"].inputs["Color"].default_value = (0.55, 0.70, 0.90, 1)
    nodes["Background"].inputs["Strength"].default_value = 0.45
    seen = nodes.new("ShaderNodeBackground")
    seen.inputs["Color"].default_value = (0.50, 0.68, 0.90, 1)
    mix = nodes.new("ShaderNodeMixShader")
    path = nodes.new("ShaderNodeLightPath")
    links.new(path.outputs["Is Camera Ray"], mix.inputs["Fac"])
    links.new(nodes["Background"].outputs["Background"], mix.inputs[1])
    links.new(seen.outputs["Background"], mix.inputs[2])
    links.new(mix.outputs["Shader"], nodes["World Output"].inputs["Surface"])
    scene.world = world
    az, el = math.radians(LAYOUT["frame"]["x_bearing_deg"] - 150.0), math.radians(40.0)
    to_sun = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    sun = bpy.data.objects.new("MP_Sun", bpy.data.lights.new("MP_Sun", "SUN"))
    sun.data.energy = 4.0
    sun.data.angle = 0.02
    sun.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(sun)
    views = {
        "01-three-quarter": ((54, -36, 8), (4, -1, 6.5), 32, None, 900),
        "02-front-elevation": ((450, 0, 7.3), (0, 0, 7.3), 50, 27.0, 900),
        "03-corner": ((34.5, -19.5, 6.0), (24.5, -9.0, 9.6), 45, None, 900),
        "04-flank-elevation": ((0, -450, 7.3), (0, 0, 7.3), 50, 58.0, 540),
        "05-porch": ((29.5, 2.5, 3.2), (6.8, 0, 5.0), 24, None, 900),
    }
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 64
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1600, 900
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 88
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    for name, (loc, target, lens, ortho, height) in views.items():
        scene.render.resolution_y = height
        cam = bpy.data.objects.new("Cam_" + name, bpy.data.cameras.new("Cam_" + name))
        cam.location = loc
        cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lens
        cam.data.clip_end = 2000
        if ortho:
            cam.data.type = "ORTHO"
            cam.data.ortho_scale = ortho
        scene.collection.objects.link(cam)
        scene.camera = cam
        scene.render.filepath = str(SHOTS / (name + ".jpg"))
        bpy.ops.render.render(write_still=True)
        print("TEMPLE A II RENDER", name)
