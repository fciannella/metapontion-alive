#!/usr/bin/env python3
"""Build the master plan of Metapontion c. 500 BCE from published dimensions.

Standard library only. Writes three files:

  Config/MetapontionLayout.json          local metres; what Blender and the engine read
  docs/metapontion/masterplan.geojson    the same features in WGS84 (GitHub shows it on a map)
  docs/metapontion/masterplan.svg        review drawing: civic centre and whole city

Every number below is either printed in a source, measured off a published plan
(docs/metapontion/PLAN-REGISTRATION.md), or marked as an assumption. The geometry is
generated from those numbers. Nothing here is traced from anyone's drawing.

Local frame (right-handed, metres):
  origin  centre of Temple A II (OpenStreetMap: 40.383734 N, 16.823596 E)
  +x      along Plateia A toward the agora and the sea, bearing 125 deg true
  +y      across, toward the Bradano, bearing 35 deg true
  +z      up
"""
import json
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAT0, LON0 = 40.383734, 16.823596
GRID = 125.0  # bearing of +x

# --------------------------------------------------------------------------- frame


def to_enu(x, y):
    a, b = math.radians(GRID), math.radians(GRID - 90)
    return x * math.sin(a) + y * math.sin(b), x * math.cos(a) + y * math.cos(b)


def to_lonlat(x, y):
    e, n = to_enu(x, y)
    p = math.radians(LAT0)
    m_lat = 111132.92 - 559.82 * math.cos(2 * p) + 1.175 * math.cos(4 * p)
    m_lon = 111412.84 * math.cos(p) - 93.5 * math.cos(3 * p) + 0.118 * math.cos(5 * p)
    return round(LON0 + e / m_lon, 7), round(LAT0 + n / m_lat, 7)


def fig5(px, py):
    """Pixel on the 560-510 phase plan (CONTE fig. 5, upright, 200 ppi) to local metres."""
    return round((px - 192.0) * 0.369, 1), round(-(py - 372.6) * 0.369, 1)


def rect(cx, cy, length, width, bearing=GRID):
    """Corners of a rectangle whose length runs along the given true bearing."""
    t = math.radians(GRID - bearing)
    ux, uy = math.cos(t), math.sin(t)
    vx, vy = -uy, ux
    h, w = length / 2, width / 2
    return [[round(cx + sx * h * ux + sy * w * vx, 2), round(cy + sx * h * uy + sy * w * vy, 2)]
            for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def circle(cx, cy, r, n=72):
    return [[round(cx + r * math.cos(2 * math.pi * i / n), 2),
             round(cy + r * math.sin(2 * math.pi * i / n), 2)] for i in range(n)]


# --------------------------------------------------------------------------- streets
# Plateia A. On the 560-510 plan the sanctuary's south wall lies at y = -45.0 and the
# street is drawn 14.2 m wide; the text gives 18.10 m. Taken here: north edge on the
# sanctuary wall, 18.10 m wide.
A_NORTH = -45.0
A_WIDTH = 18.10
A_SOUTH = A_NORTH - A_WIDTH
A_MID = (A_NORTH + A_SOUTH) / 2
# Plateia III. West edge measured on the plan; 22 m wide (text and plan agree).
III_WEST = 125.6
III_WIDTH = 22.0
III_EAST = III_WEST + III_WIDTH
III_MID = III_WEST + III_WIDTH / 2
# Plateia IV: c. 263 m east of III, 13 m wide. Taken centre to centre.
IV_MID = III_MID + 263.0
IV_WIDTH = 13.0
# Plateia B: c. 385 m south of A, 15.20 m wide. Taken centre to centre.
B_MID = A_MID - 385.0
B_WIDTH = 15.20
# Plateia II: 103 m west of III, 13 m wide. Taken between facing edges, which gives
# 120.5 m centre to centre and matches the c. 118 m read off the whole-city plan.
II_WIDTH = 13.0
II_MID = III_WEST - 103.0 - II_WIDTH / 2
# Plateia I: the second-order streets sit c. 400 m apart; II to IV is 383.5 m here,
# and the same distance is used for I to II. The whole-city plan draws c. 350 m.
I_MID = II_MID - (IV_MID - II_MID)
# Whole-city plan (CONTE fig. 4), calibrated on the two stated offsets: 1.9 m per pixel.
WEST_GATE_X = III_MID - 700.0
NORTH_END = 112.0   # where the plan's northern line crosses Plateia III
CITY_EAST = IV_MID + 30.0
SOUTH_END = B_MID - B_WIDTH / 2


def fig4(px, py):
    """Pixel on the whole-city plan (CONTE fig. 4, upright) to local metres. Good to 10%."""
    return round((px - 445) * 1.9 + III_MID, 0), round(-(py - 572) * 1.9 + A_MID, 0)


F = []  # features


def add(fid, name, kind, geometry, coords, status, layer, date, source, note="", **extra):
    f = {"id": fid, "name": name, "kind": kind, "geometry": geometry, "coords": coords,
         "status": status, "layer": layer, "date_bce": date, "source": source, "note": note}
    f.update(extra)
    F.append(f)


def street(fid, name, x0, x1, y0, y1, width, status, layer, date, source, note, err):
    x0, x1, y0, y1 = (round(v, 2) for v in (x0, x1, y0, y1))
    add(fid, name, "street", "polygon", [[x0, y0], [x1, y0], [x1, y1], [x0, y1]],
        status, layer, date, source, note, width=width, position_error_m=err)


street("plateia_a", "Plateia A", WEST_GATE_X, CITY_EAST, A_SOUTH, A_NORTH, A_WIDTH,
       "inferred", "scene", "route since c. 600; plan 560-510",
       "CONTE p. 37; MERTENS p. 157; CONTE fig. 5",
       "Width 18.10 m from the text; drawn 14.2 m. North edge set on the sanctuary's south "
       "wall. As a built street it is attested only from the 4th century. Runs on east to the shore.", 3)
street("plateia_iii", "Plateia III", III_WEST, III_EAST, SOUTH_END, NORTH_END, III_WIDTH,
       "documented", "scene", "560-510", "CONTE p. 37; MERTENS pp. 159, 212; CONTE fig. 5",
       "West edge is the line between sanctuary and agora. Northern end not known.", 2)
street("plateia_iv", "Plateia IV", IV_MID - IV_WIDTH / 2, IV_MID + IV_WIDTH / 2, SOUTH_END,
       NORTH_END, IV_WIDTH, "documented", "scene", "second half of 6th c.", "MERTENS p. 159",
       "c. 263 m east of Plateia III, taken centre to centre. East edge of the agora.", 10)
street("plateia_b", "Plateia B", WEST_GATE_X, CITY_EAST, B_MID - B_WIDTH / 2,
       B_MID + B_WIDTH / 2, B_WIDTH, "documented", "scene", "from mid-6th c.",
       "MERTENS p. 160", "c. 385 m south of Plateia A, taken centre to centre.", 10)
street("plateia_ii", "Plateia II", II_MID - II_WIDTH / 2, II_MID + II_WIDTH / 2, SOUTH_END,
       A_SOUTH, II_WIDTH, "inferred", "switchable", "4th c. levels only; Archaic origin possible",
       "MERTENS p. 159; CONTE figs. 4, 5",
       "103 m west of Plateia III, taken between facing edges. The 560-510 plan draws a "
       "street about 10 m further west. Cuts the house strips when switched on.", 12)
street("plateia_i", "Plateia I", I_MID - II_WIDTH / 2, I_MID + II_WIDTH / 2, SOUTH_END,
       A_SOUTH, II_WIDTH, "inferred", "switchable", "4th c. levels only; Archaic origin possible",
       "MERTENS p. 159; CONTE fig. 4",
       "Placed as far west of II as IV is east of it (c. 400 m rule). The whole-city plan "
       "draws it about 25 m further east.", 30)

# House strips between Plateia A and B: illustrative. Strips 35 m deep; the lane width is
# whatever fills the distance (published: 5.50-6 m, late 4th century).
N_STRIPS = 9
LANE = ((A_SOUTH - (B_MID + B_WIDTH / 2)) - N_STRIPS * 35.0) / (N_STRIPS - 1)
for field, (x0, x1) in {"west": (I_MID + II_WIDTH / 2, III_WEST),
                        "east": (III_EAST, IV_MID - IV_WIDTH / 2)}.items():
    for i in range(N_STRIPS):
        top = A_SOUTH - i * (35.0 + LANE)
        add(f"strip_{field}_{i + 1}", f"House strip {field} {i + 1}", "block", "polygon",
            [[round(x0, 2), round(top - 35.0, 2)], [round(x1, 2), round(top - 35.0, 2)],
             [round(x1, 2), round(top, 2)], [round(x0, 2), round(top, 2)]],
            "illustrative", "scene", "strip module probably Archaic; built up slowly",
            "MERTENS p. 160; CONTE pp. 22, 49",
            "35 m strips with lanes between. What is visible on site is the late 4th-century "
            "rebuilding; the Archaic subdivision is unknown. Lots, not solid building.",
            position_error_m=15)

# --------------------------------------------------------------------------- sanctuary
add("temple_a2", "Temple A II", "temple", "polygon", rect(0, 0, 49.82, 20.55),
    "documented", "scene", "from c. 540", "MERTENS p. 151; CONTE p. 39; OSM",
    "Stylobate 20.55 x 49.82 m. Front faces +x. Bearing from the mapped outline (125.0).",
    center=[0, 0], size=[49.82, 20.55], bearing=125.0, position_error_m=3, detail="temple_a2")
add("temple_a2_foundations", "Temple A II, foundations", "foundation", "polygon",
    rect(0, 0, 52.50, 22.70), "documented", "scene", "from c. 540", "PERSEUS-A",
    "52.50 x 22.60-22.80 m overall.", center=[0, 0], size=[52.50, 22.70], bearing=125.0,
    position_error_m=3)
add("temple_b2", "Temple B II", "temple", "polygon", rect(3.3, 28.7, 41.60, 19.85),
    "documented", "scene", "from c. 530", "MERTENS pp. 151-152; CONTE p. 38, fig. 5; OSM",
    "Foundations 19.85 x 41.60 m (no stylobate size is printed). Position off the 560-510 "
    "plan; agrees with the mapped outline to 1.3 m.",
    center=[3.3, 28.7], size=[41.60, 19.85], bearing=125.0, position_error_m=2,
    detail="temple_b2")
add("temple_c1", "Temple C I", "temple", "polygon", rect(-7.4, -27.4, 9.30, 7.30, 119.0),
    "documented", "scene", "580-570", "CONTE p. 32, fig. 5; MERTENS pp. 92-93",
    "One-room oikos, 9.30 x 7.30 m (PERSEUS-C: 9.30 x 6.40 m). Faces about 119 deg as drawn.",
    center=[-7.4, -27.4], size=[9.30, 7.30], bearing=119.0, position_error_m=2,
    detail="temple_c1")
add("temple_c1_altar", "Altar of C I", "altar", "polygon", rect(11.1, -23.7, 3.0, 5.5, 119.0),
    "inferred", "scene", "with C I", "CONTE fig. 5; MERTENS pp. 92-93, 157",
    "Unlabelled rectangle on the plan, about 3 x 5.5 m as drawn. Mertens describes a small "
    "cube-shaped altar on the axis of C I.",
    center=[11.1, -23.7], size=[3.0, 5.5], bearing=119.0, position_error_m=2)
add("altar_a", "Altar of Temple A", "altar", "polygon", rect(60.9, 0.4, 4.75, 20.30, 114.0),
    "documented", "scene", "with A II", "MERTENS p. 155; CONTE p. 39 n. 191, fig. 5",
    "4.75 x 20.30 m at the stepped base. Faces about 114 deg, so it is skewed 11 deg to its temple.",
    center=[60.9, 0.4], size=[4.75, 20.30], bearing=114.0, position_error_m=2, detail="altar_a")
add("altar_b", "Altar of Temple B", "altar", "polygon", rect(55.9, 31.3, 4.75, 19.8, 113.0),
    "inferred", "scene", "with B II", "CONTE fig. 5; MERTENS pp. 153, 155",
    "Known only from a robbing trench. Length 19.8 m as drawn; depth assumed equal to the altar of A.",
    center=[55.9, 31.3], size=[4.75, 19.8], bearing=113.0, position_error_m=2)
add("temple_a1_trenches", "Temple A I, foundation trenches", "ghost", "polygon",
    rect(6.0, -5.0, 46.40, 23.20, 120.0), "inferred", "evidence", "c. 570/560-540",
    "MERTENS p. 136; CONTE fig. 5",
    "c. 23.20 x 46.40 m. Abandoned and built over by A II; not visible at c. 500. Position "
    "and bearing read by eye from the dashed outline.",
    center=[6.0, -5.0], size=[46.40, 23.20], bearing=120.0, position_error_m=4)

W_TOP, W_MID, W_CORNER = fig5(92, 208), fig5(95.4, 272), fig5(107, 494)
S_SOLID, S_DOTTED = fig5(205, 494), fig5(283, 494)
add("temenos_west", "Sanctuary wall, west side", "wall", "line", [list(W_MID), list(W_CORNER)],
    "documented", "scene", "first wall 560-510", "CONTE pp. 37, 45, fig. 5",
    "As drawn, about 3 deg off the street grid.", position_error_m=2)
add("temenos_west_north", "Sanctuary wall, west side, northern stretch", "wall", "line",
    [list(W_TOP), list(W_MID)], "inferred", "scene", "first wall 560-510", "CONTE fig. 5",
    "Drawn dotted on the plan.", position_error_m=2)
add("temenos_south", "Sanctuary wall, south side", "wall", "line",
    [list(W_CORNER), list(S_SOLID)], "documented", "scene", "first wall 560-510",
    "CONTE pp. 37, 45, fig. 5", "", position_error_m=2)
add("temenos_south_east", "Sanctuary wall, south side, continuation", "wall", "line",
    [list(S_SOLID), list(S_DOTTED), [III_WEST, A_NORTH]], "inferred", "scene",
    "first wall 560-510", "CONTE fig. 5",
    "Drawn dotted for 29 m, then not drawn. Carried on here to Plateia III along the street edge.",
    position_error_m=3)
add("sanctuary_east_line", "Boundary between sanctuary and agora", "boundary", "line",
    [[III_WEST, A_NORTH], [III_WEST, NORTH_END]], "inferred", "scene", "560-510",
    "MERTENS p. 212", "The west edge of Plateia III. The row of boundary stones is 4th century; "
    "no wall is recorded here.", position_error_m=2)
add("great_drain", "Great drain west of the sanctuary", "drain", "line",
    [[W_TOP[0] - 5, W_TOP[1]], [W_CORNER[0] - 5, W_CORNER[1] - 0.2]],
    "illustrative", "scene", "dug from mid-6th c.; stone-lined early 5th", "CONTE p. 43",
    "Existence documented; its line has not been measured. Drawn 5 m outside the west wall "
    "as an open earth channel.", width=2.0, position_error_m=10)
for fid, name, c, r, note in (
        ("argoi_lithoi_west", "Rough votive stones, behind Temple B", fig5(115, 298), 7.0,
         "Marked by a star on the plan."),
        ("argoi_lithoi_east", "Rough votive stones, in front of Temple B", fig5(371, 289), 7.0,
         "Marked by a star on the plan."),
        ("argoi_lithoi_between", "Rough votive stones, between A and B", (0.0, 15.0), 3.5,
         "From the text only: 'mostly between and beside A and B'.")):
    add(fid, name, "votive_zone", "polygon", circle(c[0], c[1], r, 24), "illustrative", "scene",
        "from the foundation onward", "CONTE p. 27, fig. 5; MERTENS pp. 47, 153-154",
        note + " The extent of the zone is a guess.", center=list(c), radius=r,
        position_error_m=5)

# --------------------------------------------------------------------------- agora
EKK = (193.5, 100.3)
DROMOS = 53.0
add("ekklesiasterion", "Assembly building (ekklesiasterion), earth-bank phase", "assembly",
    "polygon", circle(*EKK, 31.0), "documented", "scene", "soon after mid-6th c.",
    "MERTENS pp. 161-162, Abb. 282; CONTE pp. 39-40, fig. 5",
    "Ring wall an exact circle 62 m across. Position off the 560-510 plan.",
    center=list(EKK), radius=31.0, position_error_m=3, detail="ekklesiasterion")
add("ekklesiasterion_centre", "Assembly building, open centre", "floor", "polygon",
    rect(*EKK, 19.0, 13.0, DROMOS), "documented", "scene", "soon after mid-6th c.",
    "MERTENS pp. 161-162", "c. 12-14 x 18-20 m; mid values used. Long axis on the passages.",
    center=list(EKK), size=[19.0, 13.0], bearing=DROMOS, position_error_m=3)
add("ekklesiasterion_dromos", "Assembly building, entrance passages", "passage", "polygon",
    rect(*EKK, 62.0, 7.5, DROMOS), "documented", "scene", "soon after mid-6th c.",
    "MERTENS pp. 161-162, Abb. 282", "Two passages c. 7.50 m wide on one line, at about 53 deg "
    "true (measured off the plan, good to 5 deg; the 560-510 plan gives about 49 deg).",
    center=list(EKK), size=[62.0, 7.5], bearing=DROMOS, position_error_m=3)
ZEUS = (156.2, 102.4)
add("zeus_agoraios_enclosure", "Zeus Agoraios, enclosure", "enclosure", "polygon",
    rect(*ZEUS, 9.0, 9.0, 116.0), "inferred", "scene", "second half of 6th c.",
    "MERTENS p. 162, Abb. 282; CONTE p. 40", "About 9 m square and turned to about 116 deg, "
    "both read off Mertens's plan. Just outside the ring wall.",
    center=list(ZEUS), size=[9.0, 9.0], bearing=116.0, position_error_m=3)
add("zeus_agoraios_altar", "Zeus Agoraios, altar", "altar", "polygon",
    rect(ZEUS[0] + 1.5, ZEUS[1] - 0.5, 2.55, 2.88, 116.0), "documented", "scene",
    "second half of 6th c.", "CONTE p. 40, fig. 5",
    "2.55 x 2.88 m, with an inscribed marker. Drawn off-centre in the enclosure, toward the circle.",
    center=[ZEUS[0] + 1.5, ZEUS[1] - 0.5], size=[2.55, 2.88], bearing=116.0, position_error_m=3)
DUNE = [list(fig5(858, 224)), list(fig5(946, 203)), list(fig5(912, 80)), list(fig5(838, 95))]
add("dune_platform", "Walled sand-dune platform", "platform", "polygon", DUNE,
    "inferred", "scene", "6th c.; date not confirmed", "CONTE pp. 33-34, 40, fig. 5",
    "About 28 x 49 m as drawn, turned to the older axis (about 113 deg). Corners read by eye. "
    "Probably a sanctuary.", position_error_m=5)
add("dune_platform_stair", "Dune platform, stair or ramp", "stair", "polygon",
    rect(*fig5(839, 219), 15.5, 6.6, 35.0), "inferred", "scene", "later 6th c.",
    "CONTE pp. 33-34, fig. 5", "At the south-west corner; reshaped to the new street direction.",
    position_error_m=5)
add("agora", "Agora, open ground", "open_space", "polygon",
    [[III_EAST, A_NORTH], [IV_MID - IV_WIDTH / 2, A_NORTH],
     [IV_MID - IV_WIDTH / 2, NORTH_END], [III_EAST, NORTH_END]],
    "inferred", "scene", "from the foundation", "MERTENS pp. 159, 212; CONTE p. 37",
    "From Plateia III to Plateia IV. Northern limit not known; drawn to the line of the wall.",
    position_error_m=10)

# --------------------------------------------------------------------------- city
NORTH_LINE = [fig5(0, 133), fig5(465, 85), fig5(540, 68), fig5(600, 5)]
WALL_WEST = [fig4(68, 968), fig4(45, 905), fig4(60, 840), fig4(58, 740), fig4(72, 640),
             (WEST_GATE_X, A_MID), fig4(76, 520), fig4(90, 443)]
WALL_NORTH = [fig4(90, 443), fig4(140, 470), fig4(190, 503), fig4(250, 518), fig4(290, 505)]
add("wall_west", "Boundary wall, west side", "city_wall", "line", [list(p) for p in WALL_WEST],
    "inferred", "scene", "second wall 580-560", "CONTE pp. 26, 31-32, fig. 4",
    "Line read off the small whole-city plan, good to about 10 percent. Ditch 12 m outside.",
    position_error_m=60)
add("wall_north_west", "Boundary wall, north side, western stretch", "city_wall", "line",
    [list(p) for p in WALL_NORTH + NORTH_LINE[:1]], "inferred", "scene", "second wall 580-560",
    "CONTE pp. 26, 31-32, fig. 4", "Read off the whole-city plan, good to about 10 percent.",
    position_error_m=60)
add("wall_north", "Northern limit beside the sanctuary and agora", "city_wall", "line",
    [list(p) for p in NORTH_LINE], "inferred", "scene", "second wall 580-560",
    "CONTE fig. 5, fig. 4",
    "A double line on the 560-510 plan, not labelled there. It has the place and shape of the "
    "north wall on the whole-city plan, so it is taken as the wall line.", position_error_m=4)
add("west_gate", "West Gate", "gate", "point", [WEST_GATE_X, A_MID], "inferred", "scene",
    "mid-6th c.; towers are 4th c.", "CONTE pp. 31, 48, fig. 4",
    "About 700 m from Plateia III along Plateia A. Model without towers.", position_error_m=70)
KER = fig4(215, 512)
add("kerameikos", "Potters' quarter (kerameikos)", "workshop_zone", "polygon",
    rect(KER[0], KER[1], 30.0, 17.5), "inferred", "scene", "from mid-6th c.",
    "CONTE p. 41, fig. 4", "Excavated area 30 x 15-20 m, against the wall. Position good to "
    "about 10 percent.", center=list(KER), size=[30.0, 17.5], bearing=125.0, position_error_m=45)
BRADANO = [fig4(*p) for p in ((0, 305), (50, 345), (120, 385), (200, 420), (250, 442),
                              (300, 443), (340, 430), (380, 400), (410, 360), (428, 300),
                              (435, 230), (445, 150), (465, 95), (500, 60), (550, 30), (600, 0))]
add("bradano", "Bradano, course as reconstructed", "river", "line", [list(p) for p in BRADANO],
    "illustrative", "context", "n/a", "CONTE fig. 4 (after Mertens 2006)",
    "The river as drawn on the whole-city plan. A reconstruction, read by eye.",
    position_error_m=80)

# --------------------------------------------------------------------------- building detail
DETAIL = {
    "temple_a2": {
        "stylobate": [49.82, 20.55], "foundations": [52.50, 22.70],
        "columns_front": 8, "columns_flank": 17,
        "interaxial_front": 2.64, "interaxial_flank": 3.02,
        "column_lower_diameter": 1.36, "column_upper_diameter": 0.99,
        "inner_front_row_bays_back": 2,
        "as_drawn": {
            "note": "Scaled off Mertens's drawings in a photographed page (Abb. 260 a, 262). "
                    "His reconstruction at second hand, good to about 5 percent.",
            "column_height": 6.45, "capital_height": 0.6, "abacus_width": 1.9,
            "architrave_height": 1.1, "frieze_height": 1.0, "crown_height": 0.2,
            "triglyphs_front": 15, "roof_pitch_deg": 14.5,
            "krepis_risers": 4, "riser": 0.375, "tread": 0.34,
            "cella_x": [-19.2, 12.7], "cella_width": 9.8, "cella_wall": 0.8,
            "door_wall_x": 6.8, "interior_columns_per_side": 7,
            "interior_columns_x": [-14.85, 3.4], "interior_columns_offset": 2.9,
        },
    },
    "temple_b2": {
        "foundations": [41.60, 19.85], "columns_front": 7, "columns_flank": 15,
        "free_flank_columns": 3,
        "as_drawn": {
            "note": "Scaled off Mertens's plan (Abb. 260 b). No heights are published; the "
                    "heights below are borrowed from Temple A II in proportion and are illustrative.",
            "interaxial": 2.77, "colonnade_x": 19.3, "cella_x": [-14.6, 9.7],
            "cella_width": 10.3, "porch_columns_x": 13.8, "porch_columns": 5,
            "column_lower_diameter": 1.25, "column_height": 6.0, "entablature_height": 2.1,
            "roof_pitch_deg": 14.5, "krepis_risers": 3, "riser": 0.375, "tread": 0.34,
        },
    },
    "temple_c1": {
        "size": [9.30, 7.30],
        "illustrative": {"wall_height": 3.6, "socle_height": 0.6, "roof_pitch_deg": 18.0,
                         "note": "Sandstone socle, mud-brick walls, tiled roof with a terracotta "
                                 "frieze. All heights assumed."},
    },
    "altar_a": {"base": [4.75, 20.30],
                "illustrative": {"height": 2.2, "steps": 3,
                                 "note": "Table altar with a small Doric entablature and gabled "
                                         "end walls. Height assumed."}},
    "ekklesiasterion": {
        "diameter": 62.0, "ring_wall_height": 2.0, "bank_slope_deg": 4.0,
        "dromos_width": 7.5, "dromos_bearing": DROMOS, "centre": [19.0, 13.0],
        "capacity": 7500,
        "illustrative": {"ring_wall_thickness": 0.9,
                         "note": "Rammed-earth banks, no stone seats. The wall partly collapsed "
                                 "in the early 5th century."},
    },
    "walls": {"temenos_height": 1.6, "temenos_thickness": 0.6, "city_wall_height": 3.0,
              "city_wall_thickness": 2.2, "ditch_offset": 12.0,
              "note": "Only the ditch offset is published (CONTE p. 32). The rest is assumed."},
}

# --------------------------------------------------------------------------- outputs


def ring(points):
    r = [list(to_lonlat(*p)) for p in points]
    return r + [r[0]]


def write_layout():
    layout = {
        "title": "Metapontion, civic centre and city frame",
        "phase": "c. 500 BCE (working window 510-490)",
        "generated_by": "scripts/build_masterplan.py; edit the script, not this file",
        "units": "metres",
        "frame": {
            "origin": "centre of Temple A II", "origin_lat": LAT0, "origin_lon": LON0,
            "x_bearing_deg": GRID, "y_bearing_deg": GRID - 90, "handedness": "right, z up",
            "to_east_north": "east = x sin125 + y sin35; north = x cos125 + y cos35",
            "accuracy": "bearing good to 1-2 deg; origin good to a few metres",
        },
        "status_values": {
            "documented": "existence, size and place rest on excavation or a published figure",
            "inferred": "reconstructed by a named source, or measured here off a published plan",
            "illustrative": "needed for the scene; form or place is assumed",
        },
        "layers": {
            "scene": "in the default c. 500 scene",
            "switchable": "off by default",
            "evidence": "shown only in evidence mode",
            "context": "landscape, for orientation",
        },
        "derived": {"plateia_a_centre_y": round(A_MID, 2), "plateia_iii_centre_x": round(III_MID, 2),
                    "plateia_iv_centre_x": round(IV_MID, 2), "plateia_b_centre_y": round(B_MID, 2),
                    "house_strip_depth": 35.0, "house_lane_width": round(LANE, 2)},
        "features": F,
        "detail": DETAIL,
    }
    out = ROOT / "Config/MetapontionLayout.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(layout, indent=1, ensure_ascii=False) + "\n")
    return out


def write_geojson():
    feats = []
    for f in F:
        if f["geometry"] == "polygon":
            geom = {"type": "Polygon", "coordinates": [ring(f["coords"])]}
        elif f["geometry"] == "line":
            geom = {"type": "LineString", "coordinates": [list(to_lonlat(*p)) for p in f["coords"]]}
        else:
            geom = {"type": "Point", "coordinates": list(to_lonlat(*f["coords"]))}
        props = {k: f[k] for k in ("id", "name", "kind", "status", "layer", "date_bce", "source",
                                   "note", "position_error_m") if k in f}
        feats.append({"type": "Feature", "properties": props, "geometry": geom})
    out = ROOT / "docs/metapontion/masterplan.geojson"
    out.write_text(json.dumps({"type": "FeatureCollection", "features": feats},
                              ensure_ascii=False, separators=(",", ":")) + "\n")
    return out


# ---- drawing
INK, MUTED, PAPER = "#2b2a26", "#77726a", "#f6f3ec"
FILL = {"street": "#e3dccb", "block": "#efe9dc", "temple": "#b9763f", "foundation": "none",
        "altar": "#8c4f2a", "assembly": "#d9c9a3", "floor": "#f6f3ec", "passage": "#f6f3ec",
        "enclosure": "none", "platform": "#e2d3ae", "stair": "#c9b88e", "open_space": "#f1ecdf",
        "workshop_zone": "#c98f5a", "votive_zone": "#d8d2c4", "ghost": "none"}
DASH = {"documented": "", "inferred": "5 3", "illustrative": "1.5 3"}


class Panel:
    def __init__(self, ox, oy, scale, x0, y1, w, h, clip_id):
        self.ox, self.oy, self.s, self.x0, self.y1 = ox, oy, scale, x0, y1
        self.w, self.h, self.clip = w, h, clip_id
        self.out = [f'<clipPath id="{clip_id}"><rect x="{ox}" y="{oy}" width="{w}" height="{h}"/></clipPath>',
                    f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="#fbf9f4" stroke="{MUTED}" stroke-width="0.6"/>',
                    f'<g clip-path="url(#{clip_id})">']

    def pt(self, x, y):
        return self.ox + (x - self.x0) * self.s, self.oy + (self.y1 - y) * self.s

    def path(self, pts, closed):
        d = " ".join(f"{'M' if i == 0 else 'L'}{self.pt(*p)[0]:.1f},{self.pt(*p)[1]:.1f}"
                     for i, p in enumerate(pts))
        return d + (" Z" if closed else "")

    def feature(self, f, lw=1.0):
        dash = DASH[f["status"]]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = ' opacity="0.55"' if f["layer"] in ("switchable", "evidence") else ""
        k = f["kind"]
        if f["geometry"] == "polygon":
            stroke = INK if k not in ("block", "open_space", "street", "votive_zone") else MUTED
            sw = lw if k not in ("block", "open_space", "street") else lw * 0.5
            self.out.append(f'<path d="{self.path(f["coords"], True)}" fill="{FILL.get(k, "none")}" '
                            f'stroke="{stroke}" stroke-width="{sw}"{da}{op}/>')
        elif f["geometry"] == "line":
            colour = {"river": "#5b8aa6", "drain": "#5b8aa6", "city_wall": "#5a4632"}.get(k, INK)
            width = {"river": 3 * lw, "city_wall": 2.2 * lw, "wall": 1.6 * lw}.get(k, lw)
            self.out.append(f'<path d="{self.path(f["coords"], False)}" fill="none" '
                            f'stroke="{colour}" stroke-width="{width}"{da}{op}/>')
        else:
            x, y = self.pt(*f["coords"])
            self.out.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{INK}"/>')

    def label(self, x, y, text, size=11, anchor="middle", colour=INK, italic=False):
        px, py = self.pt(x, y)
        st = ' font-style="italic"' if italic else ""
        self.out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" text-anchor="{anchor}" '
                        f'fill="{colour}"{st}>{escape(text)}</text>')

    def close(self):
        self.out.append("</g>")
        return "\n".join(self.out)

    def furniture(self, bar_m):
        """Scale bar and north arrow, drawn outside the clip."""
        x, y = self.ox + 16, self.oy + self.h - 16
        L = bar_m * self.s
        o = [f'<path d="M{x},{y - 4} V{y} H{x + L:.1f} V{y - 4}" fill="none" stroke="{INK}" stroke-width="1.2"/>',
             f'<text x="{x + L / 2:.1f}" y="{y - 7}" font-size="11" text-anchor="middle" fill="{INK}">{bar_m} m</text>']
        # north: bearing 0 is 125 deg counter-clockwise from +x
        cx, cy, r = self.ox + self.w - 34, self.oy + 38, 20
        a = math.radians(GRID)
        dx, dy = r * math.cos(a), -r * math.sin(a)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="#fbf9f4" stroke="{MUTED}" stroke-width="0.6"/>')
        o.append(f'<path d="M{cx - dx:.1f},{cy - dy:.1f} L{cx + dx:.1f},{cy + dy:.1f}" stroke="{INK}" stroke-width="1.4"/>')
        o.append(f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="3" fill="{INK}"/>')
        o.append(f'<text x="{cx + dx * 1.45:.1f}" y="{cy + dy * 1.45 + 4:.1f}" font-size="11" text-anchor="middle" fill="{INK}">N</text>')
        return "\n".join(o)


def write_svg():
    W, H = 1400, 1590
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif">',
         f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
         f'<text x="40" y="52" font-size="28" fill="{INK}">Metapontion c. 500 BCE · master plan</text>',
         f'<text x="40" y="78" font-size="14" fill="{MUTED}">Generated from published dimensions and from positions '
         'measured off published plans. Local metres from the centre of Temple A II; Plateia A runs left to right.</text>']
    by_id = {f["id"]: f for f in F}

    # panel 1: civic centre, 2.9 px per metre
    p = Panel(40, 100, 2.9, -75, 168, 1320, 810, "c1")
    order = ("open_space", "street", "block", "votive_zone", "platform", "stair", "assembly",
             "passage", "floor", "foundation", "temple", "altar", "enclosure", "ghost",
             "drain", "boundary", "wall", "city_wall", "river", "gate", "workshop_zone")
    for kind in order:
        for f in F:
            if f["kind"] == kind:
                p.feature(f, 1.1)
    p.label(0, -2.5, "Temple A II", 13, colour="#fff")
    p.label(3.3, 26.5, "Temple B II", 13, colour="#fff")
    p.label(-7.4, -38, "C I", 11)
    p.label(72, -4, "altar of A", 10, "start")
    p.label(67, 43, "altar of B", 10, "start")
    p.label(193.5, 57, "Assembly building", 13)
    p.label(193.5, 48, "62 m across · earth banks", 10, colour=MUTED)
    p.label(161, 88, "Zeus Agoraios", 10, "end")
    p.label(257, 86, "dune", 11)
    p.label(257, 75, "platform", 11)
    p.label(300, 10, "AGORA", 15, colour=MUTED)
    p.label(45, 75, "SANCTUARY", 15, colour=MUTED)
    p.label(250, A_MID - 4, "PLATEIA A · 18.10 m", 12, colour=MUTED)
    px, py = p.pt(III_MID + 4, -25)
    p.out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="12" fill="{MUTED}" text-anchor="middle" '
                 f'transform="rotate(-90 {px:.1f} {py:.1f})">PLATEIA III · 22 m</text>')
    p.label(-22, 97, "north boundary wall", 10, "start", MUTED, True)
    p.label(-44, 50, "drain", 10, "end", "#5b8aa6", True)
    p.label(70, -83, "house strips, 35 m deep (illustrative)", 10, colour=MUTED, italic=True)
    p.label(II_MID, -70, "Plateia II?", 9, colour=MUTED, italic=True)
    p.label(40, -13, "A I trenches", 9, "start", MUTED, True)
    o += [p.close(), p.furniture(50)]

    # panel 2: whole city frame
    q = Panel(40, 960, 0.62, -700, 320, 860, 590, "c2")
    for kind in order:
        for f in F:
            if f["kind"] == kind and f["kind"] not in ("votive_zone", "ghost", "enclosure", "stair",
                                                        "floor", "passage", "foundation", "drain"):
                q.feature(f, 0.8)
    q.label(WEST_GATE_X - 12, A_MID - 6, "West Gate", 11, "end")
    q.label(by_id["kerameikos"]["center"][0], by_id["kerameikos"]["center"][1] + 22, "potters' quarter", 11)
    q.label(-250, A_MID + 12, "Plateia A", 11, colour=MUTED)
    q.label(-250, B_MID + 14, "Plateia B", 11, colour=MUTED)
    q.label(I_MID, -250, "I?", 11, colour=MUTED)
    q.label(II_MID, -250, "II?", 11, colour=MUTED)
    q.label(III_MID, -250, "III", 11, colour=MUTED)
    q.label(IV_MID, -250, "IV", 11, colour=MUTED)
    q.label(-330, 235, "Bradano", 12, colour="#5b8aa6", italic=True)
    q.label(-640, -300, "wall", 11, "start", "#5a4632", True)
    o += [q.close(), q.furniture(200)]
    o.append(f'<text x="40" y="1572" font-size="12" fill="{MUTED}">City frame. Outside the civic centre, positions '
             'come from a small schematic plan and are good to about 10 percent.</text>')

    # legend
    lx, ly = 940, 980
    o.append(f'<text x="{lx}" y="{ly}" font-size="15" fill="{INK}">How to read it</text>')
    rows = [("documented", "Documented: excavated or printed in a source"),
            ("inferred", "Inferred: a source's reconstruction, or measured off a plan"),
            ("illustrative", "Illustrative: form or place assumed")]
    for i, (st, text) in enumerate(rows):
        y = ly + 28 + i * 24
        da = f' stroke-dasharray="{DASH[st]}"' if DASH[st] else ""
        o.append(f'<path d="M{lx},{y - 4} H{lx + 44}" stroke="{INK}" stroke-width="1.6"{da}/>')
        o.append(f'<text x="{lx + 56}" y="{y}" font-size="12" fill="{INK}">{text}</text>')
    y = ly + 28 + 3 * 24
    o.append(f'<rect x="{lx}" y="{y - 11}" width="44" height="12" fill="{FILL["temple"]}" opacity="0.55" stroke="{INK}" stroke-width="0.8"/>')
    o.append(f'<text x="{lx + 56}" y="{y}" font-size="12" fill="{INK}">Faded: off by default, or evidence only</text>')
    counts = {s: sum(1 for f in F if f["status"] == s) for s in DASH}
    notes = ["Frame: x along Plateia A (125° true), y toward the Bradano (35° true).",
             "Origin: centre of Temple A II, 40.383734 N, 16.823596 E.",
             f"{len(F)} features: {counts['documented']} documented, {counts['inferred']} inferred, "
             f"{counts['illustrative']} illustrative.",
             "Sanctuary and agora positions are good to 2–3 m.",
             "Sources: Mertens 2006; Conte 2022 (plans after De Stefano 2020",
             "and Mertens 2006); Perseus site catalogue; OpenStreetMap."]
    for i, t in enumerate(notes):
        o.append(f'<text x="{lx}" y="{ly + 150 + i * 20}" font-size="12" fill="{MUTED}">{escape(t)}</text>')
    o.append("</svg>")
    out = ROOT / "docs/metapontion/masterplan.svg"
    out.write_text("\n".join(o) + "\n")
    return out


def check():
    """The frame must reproduce the coordinates in PLAN-REGISTRATION.md."""
    for (x, y), (lat, lon) in {(3.3, 28.7): (40.383929, 16.823822),
                               (193.5, 100.3): (40.383475, 16.826144),
                               (60.9, 0.4): (40.383422, 16.824187)}.items():
        lo, la = to_lonlat(x, y)
        assert abs(la - lat) < 5e-6 and abs(lo - lon) < 5e-6, (x, y, la, lo)
    ids = [f["id"] for f in F]
    assert len(ids) == len(set(ids)), "duplicate feature id"
    for f in F:
        assert f["status"] in DASH and f["layer"] in ("scene", "switchable", "evidence", "context"), f["id"]


if __name__ == "__main__":
    check()
    for path in (write_layout(), write_geojson(), write_svg()):
        print("wrote", path.relative_to(ROOT))
    print(f"{len(F)} features; house lane width comes out at {LANE:.2f} m")
