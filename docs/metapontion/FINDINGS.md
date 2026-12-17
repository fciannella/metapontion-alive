# Metapontion: the facts gathered so far

**Compiled:** 17 December 2026 · **Design snapshot:** c. 500 BCE (working window c. 510–490 BCE)
**Scope:** everything a builder needs to know before blocking out the city. No geometry has been built yet.

This dossier pulls together three things:

1. an open UAV survey of the Temple of Hera at Tavole Palatine (Mendeley Data, CC BY 4.0), described in [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md);
2. the production brief, [METAPONTION-BRIEF.md](../../METAPONTION-BRIEF.md);
3. the open-access sources that brief cites, read for dimensions, dates and phase assignments.

Source IDs in square brackets (for example `[CONTE]`) are defined in [SOURCES.md](SOURCES.md). Every number below carries the source it came from. Where sources disagree, both values are given and the disagreement is listed in section 12. Nothing here has been averaged.

**Paths under `Research/` and `data/`** are local working folders. They hold third-party papers, page renders and the 3.4 GB survey, and they are not committed to this repository. `scripts/fetch_sources.sh` and `scripts/render_figures.sh` recreate the `Research/` folders; the survey document says how to get the data.

**How far to trust this.** Most urban measurements come from `[CONTE]`, a Ca' Foscari master's thesis (academic year 2020/2021) that compiles Mertens 2006, De Stefano 2020 and Carter–Prieto 2011. It is a convenient open copy, but it contains slips (section 12). The two primary publications it rests on, Mertens 2006 and De Stefano 2020, are not open access and have not been read directly. Treat every urban dimension as a working value until checked against them.

---

## 1. What stood at c. 500 BCE

| Element | State at c. 500 BCE | Default scene | Basis |
|---|---|---|---|
| Plateia A (east–west) | Laid out 560–510 on a route used since c. 600 | Include | `[CONTE]` p. 37 |
| Plateia III (north–south) | Laid out 560–510 | Include | `[CONTE]` p. 37 |
| Plateia IV, Plateia B | "Possibly" of the same phase | Include as inferred | `[CONTE]` p. 37 |
| Minor streets (stenopoi), full block grid | Residential area fully built out only in the later 4th century | Block volumes only, low detail | `[CONTE]` p. 49 |
| Temple A II | Built from c. 540, standing | Include | `[CONTE]` p. 39, `[PERSEUS-A]` |
| Temple B II | Built from c. 530, standing | Include | `[CONTE]` p. 38, `[PERSEUS-B]` |
| Temple C I (small oikos) | Standing since 580–570 | Include | `[CONTE]` p. 32 |
| Temple C II (marble roof) | From c. 480 (or 500–475) | Switchable, off by default | `[CONTE]` p. 44, `[PERSEUS-C]` |
| Temple D (Ionic) | 480–470 at the earliest | Exclude | `[CONTE]` p. 45, `[PERSEUS-D]` |
| Altars of A and B | Built with the temples, on the older east–west axis | Include | `[CONTE]` p. 39 |
| Argoi lithoi (rough votive stones) | Set up from the foundation onward, mostly between and beside A and B | Include | `[CONTE]` p. 27, `[SASSU]` fig. 6 |
| Sanctuary temenos wall | First wall 560–510; rebuilt c. 1 m thick in the early 5th century | Include first wall | `[CONTE]` pp. 37, 45 |
| Great drain west of the sanctuary | Dug from the mid-6th century; stone-lined early 5th | Include as open channel | `[CONTE]` p. 43 |
| Ekklesiasterion, earth-bank phase | Built mid-6th century; retaining wall partly collapsed "at the start of the 5th century" | Include | `[CONTE]` pp. 39–40, 46 |
| Ekklesiasterion, stone-seat phase | First half of the 5th century | Switchable, off by default | `[CONTE]` p. 46 |
| Altar and precinct of Zeus Agoraios | Second half of the 6th century | Include | `[CONTE]` p. 40 |
| Walled sand-dune platform east of the ekklesiasterion | 6th century; date not confirmed | Include as inferred | `[CONTE]` pp. 33–34, 40 |
| Precinct of Apollo and Aristeas (manteion) | Mid-5th century | Exclude | `[CONTE]` p. 47 |
| Potters' quarter (kerameikos) | Active from the mid-6th century | Include as a zone | `[CONTE]` p. 41 |
| City wall | West and north sides only; full circuit by the end of the 4th century | West and north only | `[CONTE]` pp. 26, 31–32, 48 |
| West Gate (Porta Settembrini) | Mid-6th century gate; twin towers are 4th century | Gate without towers | `[CONTE]` pp. 31, 48 |
| Theatre | Late 4th century | Exclude | `[CONTE]` p. 51 |
| Stoas on the east side of the agora | Hellenistic | Exclude | `[CONTE]` p. 52 |
| Roman castrum | 3rd century | Exclude | `[CONTE]` p. 52 |
| Temple E, shrines F and G | Late 4th to 3rd century | Exclude | `[CONTE]` pp. 49–51 |
| Rural land-division lines (c. 210 m apart) | From the mid-5th century | Exclude | `[CONTE]` p. 47 |
| Tavole Palatine temple | Built c. 530–510 with its first roof | Include | `[CONTE]` pp. 42–43, `[QUACMA2]` p. 193 |

**The mood of the moment.** The decades 510–480 were a crisis. The water table rose and the urban centre became waterlogged. Farm sites in the countryside fell from 64 (c. 550) to 14, and the rural population probably moved into the city (`[CONTE]` p. 43; the thesis notes only about 5% of the residential area has been excavated, so this is a hypothesis). A c. 500 scene should therefore show standing water, drainage ditches beside the main streets, and a dense, busy town in a thinned-out countryside. The city's monumental recovery belongs to the next generation.

---

## 2. Location and georeferencing anchors

| Anchor | Latitude, longitude (WGS84) | Source and quality |
|---|---|---|
| Tavole Palatine temple, centre between the colonnades | 40.416054 N, 16.816764 E (UTM 33N 654137.3 E, 4475521.5 N) | Computed from the survey point cloud. Survey grade. |
| Urban Temple A | 40.38398 N, 16.82371 E | Italian Wikipedia coordinate. Encyclopedia grade; refine on an orthophoto. |
| Metapontum (site) | 40.3833 N, 16.8244 E | English Wikipedia coordinate. Approximate. |
| National Archaeological Museum of Metaponto | 40.37358 N, 16.80748 E | Italian Wikipedia coordinate. |

From these anchors the Tavole Palatine temple lies about 3.6 km north-north-west of Temple A. Published figures say "c. 3 km" (`[PERSEUS-TP]`) and "c. 3.5 km" (`[CONTE]` p. 31).

**Not yet known:** the true-north bearing of the street grid. The plans in hand carry a rotated north arrow but no stated azimuth. It has to be measured from an orthophoto of the excavated Plateia A or taken from Mertens 2006.

---

## 3. Landscape

- **Setting.** Flat ground between the Bradano (north) and the Basento (south), with the Ionian Sea to the east. There is no acropolis because there is no hill (`[CONTE]` p. 20).
- **Shoreline.** The coast has moved seaward by about 500 m since the 8th–7th century BCE. Sixteenth-century coastal watch-towers now stand about 1 km inland (`[GIOIA]` p. 122).
- **Harbour.** `[GIOIA]` places the early port "likely" in the Santa Pelagina area, beside a reclaimed coastal pond about 1.5 km from today's shore. `[CONTE]` p. 20 (after Osanna 1992) puts the first harbour works on the Basento, which then ran slightly further north. Mertens's city plan (`[CONTE]` fig. 4) labels a "Porto" at the south-east corner by the Basento. These are three different statements. Show the harbour as an uncertainty zone, with no stone quays.
- **Rivers.** Bradano, Basento and Cavone meander across wide alluvial valleys cut into marine terraces. Abandoned channels are mapped on the coastal plain (`[GIOIA]`). Satellite imagery shows buried palaeochannels linked to the Bradano (`[LASAPONARA]` section 3.5.4).
- **Coast.** A low sandy beach backed by dune ridges several metres thick, parallel to the shore, with marshy deposits between successive ridges (`[GIOIA]`).
- **Vegetation.** Gallery forest along the rivers and dense pine and oak woodland not far from the farmland, from pollen and animal-bone evidence at San Biagio and Pantanello. Fields and pasture near the woods (`[CONTE]` p. 20, after Carter 2010 and Carter–Prieto 2011).
- **Terraces.** Marine terraces reach 16–20 km inland. Their slopes held many more springs than today, which fixed where farms and rural sanctuaries were placed (`[CONTE]` p. 19).
- **Building stone.** A conglomerate quarry at Pizzica supplied the city's monuments. A stretch of road with cart ruts survives beside it (`[CONTE]` p. 41).

---

## 4. Chronology

| Phase | Date BCE | What happens | Source |
|---|---|---|---|
| Before the colony | 650–600 | Huts on the future city site (Andrisani and Lazazzera properties, castrum area) | `[CONTE]` p. 25 n. 128 |
| 1. Foundation | late 7th – early 6th | First boundary wall and ditch on the west and north. First route on the line of Plateia A. Burnt layers under later temples A, B, D. Timber grandstand (ikria) in the agora, destroyed c. 600. First burials at Crucinia. | `[CONTE]` pp. 25–31 |
| 2. First monuments | 580–560 | Proper wall of two ashlar faces. Temple C I (580–570). Temple A I begun (570–560). | `[CONTE]` pp. 31–36 |
| 3. Second monumental phase | 560–510 | Street grid. Temple B I (c. 560, abandoned), B II (c. 530). Temple A II (c. 540). Altars. Circular ekklesiasterion. Zeus Agoraios. Kerameikos. Tavole Palatine temple. 64 farms by 550. | `[CONTE]` pp. 36–43 |
| 4a. Crisis | 510–c. 480 | Rising water table, flooding, farms fall to 14. Drains stone-lined early 5th century. | `[CONTE]` pp. 43–44 |
| 4b. Recovery | c. 480–450 | Temple C II. Temple D. Roofs renewed on all temples. Ekklesiasterion rebuilt in stone. Apollo and Aristeas precinct. 76 farms. Land division. | `[CONTE]` pp. 44–48 |
| 5. Later | late 5th – 3rd | Ekklesiasterion abandoned (early 4th). Full wall circuit and theatre (late 4th). Stoas. Castrum after the war with Pyrrhus. Decline. | `[CONTE]` pp. 48–53 |

Outside events that frame the snapshot: Sybaris destroyed in 510; Pythagoras received at Metapontum "shortly after" (`[CONTE]` p. 13). See section 11.

---

## 5. City frame: wall, streets, blocks

**Size.** About 1,200 m east–west (wall to the coast) by 1,600 m north–south (`[CONTE]` p. 32, after De Stefano 2020).

**Wall.**
- First wall, late 7th – early 6th century: a single course of sandstone slabs and conglomerate, dry-laid, preserved 0.80 m high and at most 0.90 m thick, with an earth bank behind and a wide ditch in front. It marked the boundary on the west and north only. It was too slight to be defensive (`[CONTE]` p. 26).
- Second wall, 580–560: two parallel faces of squared blocks with an earth-and-stone-chip fill, partly on the earlier line (`[CONTE]` pp. 31–32).
- The ditch normally runs 12 m from the wall. At the south-west corner (Favale) it bends outward around a probable suburban shrine (`[CONTE]` p. 32).
- The north wall followed the modern Santa Pelagina canal (`[CONTE]` p. 26).
- The wall enclosed the city on every side only by the end of the 4th century (`[CONTE]` p. 48).

**Streets.**

| Street | Direction | Width | Position | Source |
|---|---|---|---|---|
| Plateia A | east–west | 18.10 m | From the West Gate to the agora; southern edge of the sanctuary | `[CONTE]` p. 37 |
| Plateia III | north–south, parallel to the coast | 22 m | Divides sanctuary from agora | `[CONTE]` p. 37 |
| Plateia IV | north–south | not given | About 263 m east of Plateia III; east edge of the agora | `[CONTE]` p. 37 |
| Plateia B | east–west | not given | 385 m south of Plateia A | `[CONTE]` p. 37 |
| Plateiai I and II | north–south | not given | Shown west of III on Mertens's plan | `[CONTE]` fig. 4, `[SASSU]` fig. 1 |
| Stenopoi | east–west | not given | Divide the city into lots about 35 m wide | `[CONTE]` pp. 22, 49 |

The north–south streets are the main arteries; the east–west ones define the housing lots (`[CONTE]` p. 37). Drainage channels ran beside the main streets from the mid-6th century (`[CONTE]` p. 43).

**Satellite evidence.** QuickBird imagery shows crop-marks south and south-east of the archaeological park that "could" continue the known street grid. The authors say this needs geophysics and trial trenches to confirm (`[LASAPONARA]` fig. 16). Map these as survey indications only.

**Population.** One estimate puts the town at 12,500–15,000 people (`[CONTE]` p. 40 n. 195, reporting Gallo and Greco 2010).

---

## 6. Urban sanctuary

General plan: `Research/figures/sassu-fig1-sanctuary-plan-mertens2006.png` (multi-period, scale bar 100 m). Phase plans with a 50 m scale bar: `conte-fig5-plan-560-510-destefano.png` (the baseline for c. 500) and `conte-fig7-plan-510-460-destefano.png`.

**Two orientations.** The oldest buildings (C I, A I) face due east–west. Temple B and then A II were turned to match the street grid. The altars of A and B kept the older east–west axis, so each altar sits skewed to its temple. Temple C II and Temple D later returned to the old axis (`[CONTE]` pp. 37–39, 44–45).

### Temple A

| Item | Value | Source |
|---|---|---|
| A I, begun 570–560, abandoned c. 540 | 23.20 × 46.40 m, peripteral, foundation trenches only | `[CONTE]` p. 33, `[PERSEUS-A]` |
| A II, begun c. 540 | Plan 20.55 × 49.82 m | `[CONTE]` p. 39 |
| A II foundations overall | 52.50 × 22.60–22.80 m | `[PERSEUS-A]` |
| A II stylobate (calculated; not preserved) | c. 50.00 × 20.50 m | `[PERSEUS-A]` |
| Exterior columns | 8 × 17, Doric | `[SASSU]` p. 5, `[PERSEUS-A]` |
| Column spacing, centre to centre | c. 2.62 m on the fronts, c. 3.02 m on the flanks | `[PERSEUS-A]` |
| Column diameter | 1.36 m at the base; 0.98–1.00 m at the top | `[PERSEUS-A]` |
| East front | Double row of columns; the second row lines up with the third flank column | `[PERSEUS-A]`, `[SASSU]` p. 5 |
| Porch (pronaos) | Antae, no columns | `[PERSEUS-A]` |
| Main room (cella) | Long and narrow; a row of seven columns along each side wall | `[PERSEUS-A]` |
| Rear room | None (no adyton, no opisthodomos) | `[PERSEUS-A]` |
| Inscription on the front | Lower part of an Archaic text: "…for himself and his family" | `[SASSU]` p. 5 |
| Altar | 4.75 × 20.30 m, table type, with a triglyph-and-metope frieze repeating the temple's | `[CONTE]` p. 39 n. 191, `[SASSU]` p. 5 |
| Destruction | Last quarter of the 4th century | `[PERSEUS-A]` |

Check: 16 flank spacings × 3.02 m + one column diameter = 49.7 m, and 7 front spacings × 2.62 m + one diameter = 19.7 m. Both sit inside the 50.00 × 20.50 m stylobate, so the Perseus figures are internally consistent.

### Temple B

| Item | Value | Source |
|---|---|---|
| B I, begun c. 560 (pottery: first third of the 6th century) | Foundations 19.85 × 38.40 m (38.30 in `[CONTE]`) | `[PERSEUS-B]`, `[CONTE]` p. 38 n. 187 |
| B I intended columns | 9 × 17; spacing c. 2.28 m (fronts), 2.295 m (flanks) | `[PERSEUS-B]` |
| B I state when abandoned | Foundations nearly done, levelling course laid, monolithic shafts 4 m tall cut but never fluted or raised | `[CONTE]` p. 38, `[SASSU]` p. 5 |
| B II, begun c. 530 | Foundations 19.85 × 41.60 m; extended 3.30 m to the east | `[CONTE]` p. 38, `[PERSEUS-B]` |
| B II columns | 7 × 15 (Perseus marks this with a question mark) | `[SASSU]` p. 6, `[PERSEUS-B]` |
| B II outer wall | Rear and both flanks closed by a continuous wall with Doric half-columns on the outside, from the third column back. Only the front has free-standing columns. | `[CONTE]` p. 38, `[SASSU]` p. 6 |
| B II interior | Sources differ; see section 12 | |
| Reuse | B I monolithic columns built into the south, north and west foundations of B II | `[PERSEUS-B]` |
| Wells east of the temple | In use from the later 6th to the early 5th century; probably for purification | `[CONTE]` p. 39 |

### Temple C

| Item | Value | Source |
|---|---|---|
| C I | Small oikos of mud brick on a stone footing, facing east–west, south-west corner of the sanctuary | `[CONTE]` p. 32 |
| C I size | c. 9.30 × 7.30 m, or 9.30 × 6.40 m | `[CONTE]` p. 32; `[PERSEUS-C]` |
| C I date | 580–570 (after Aversa and Rescigno), or c. 600 | `[CONTE]` p. 33 n. 168; `[PERSEUS-C]` |
| C I decoration | Terracotta frieze of a ritual procession | `[CONTE]` p. 33, `[SASSU]` fig. 4 |
| C II | Larger temple enclosing C I; two columns between antae; marble roof and pediment; same east–west axis | `[CONTE]` pp. 44–45, `[PERSEUS-C]` |
| C II date | From 480; or second quarter of the 5th century (Mertens 2001); or 500–475 | `[CONTE]` p. 44; `[SASSU]` n. 25; `[PERSEUS-C]` |

### Temple D (not in the default scene)

Ionic, 8 × 20 columns, on the old east–west axis, at the north edge of the sanctuary. Sizes given: 15.70 × 39.26 m (`[CONTE]` p. 45); 14 × 38 m (`[SASSU]` p. 6); axial 14.75 × 38.40 m within foundations of 17.90 × 41.60 m (`[PERSEUS-D]`). Column height estimated 5.97–6.25 m, base diameter 0.676–0.708 m (`[PERSEUS-D]`). Dates given: 480–470, c. 470, not later than 475, or third quarter of the 5th century (Rocco 2003, reported in `[SASSU]` n. 28).

### Roofs and colour

In the early 5th century the temples were re-roofed and given new brightly painted architectural terracottas (`[CONTE]` p. 45). The c. 500 scene should show the roofs before that renewal. The specific terracotta series for each temple have not been collected yet. This is a gap.

### Who the temples belonged to

Use the letters A, B, C, D as identifiers. The dedications are disputed:

- Official park labels: A = Hera, B = Apollo, C = Athena, D = "Ionic temple" (`[MAN]`).
- Perseus (reflecting Mertens 1985): A = Apollo, B = "probably Hera".
- `[SASSU]` argues the sanctuary's primary cult was Apollo and questions Hera's presence in it.
- Temple D "probably" Artemis, from votive figurines, "not a secure attribution" (`[CONTE]` p. 45 n. 214).
- Inscribed stones naming Apollo Lykeios were found in the area between and beside A and B (`[CONTE]` p. 33).

---

## 7. Agora

**Assembly building (ekklesiasterion).** North-east part of the agora.

| Phase | Date | Form | Source |
|---|---|---|---|
| Timber grandstand (ikria) | Late 7th century; burnt c. 600 | Charred timber spread over 20–30 m. About a thousand places. Benches stepping down from east to west, facing the sanctuary. | `[CONTE]` p. 28 |
| Earth bank | First half of the 6th century | Embankment reinforced with river boulders; shape and extent unclear | `[CONTE]` p. 33, `[PERSEUS-EKK]` |
| Circular building, earth banks | Mid-6th century | Two semicircular banks facing each other across a central rectangle. Outside diameter 62 m. Banks sloped about 4°. Retaining wall of squared masonry 2 m high. Two entrance passages 7.50 m wide. Central rectangle c. 12–14 × 18–20 m. Probably wooden seating. | `[CONTE]` pp. 39–40, `[PERSEUS-EKK]` |
| Circular building, stone seats | First half of the 5th century | Same foundations. Central rectangle framed by three steps, 12.80 × 19.50 m (12.80 × 19.05 m in Perseus). Banks steepened to 7° with stone tiers, divided by six radiating stairways. Retaining wall raised to 3 m. Passages 8 m wide with stone ramps. | `[CONTE]` p. 46, `[PERSEUS-EKK]` |
| Theatre | Late 4th century | Not in the snapshot | `[CONTE]` p. 51 |

Capacity of the circular building: 7,500–8,000 (`[CONTE]` p. 40). The seating forms an ellipse inside a circular outer wall, because the central area is a rectangle (`[PERSEUS-EKK]`). Plan drawings: `Research/sources/arcait-ekklesiasterion-phases.jpg` (site panel, three drawings).

For c. 500 the earth-bank circular building is the right phase. Its retaining wall partly collapsed "at the start of the century" (`[CONTE]` p. 46), so a visibly strained or damaged wall would be defensible, but the exact year is unknown.

**Zeus Agoraios.** On the west side of the assembly building: an altar 2.55 × 2.88 m inside an enclosure wall, with an inscribed stone marker naming Zeus Agoraios (`[CONTE]` p. 40). The enlarged enclosure (wall about 33 m from the altar) and the second marker for Zeus Aglaos are first half of the 5th century (`[CONTE]` pp. 46–47).

**Dune platform.** East of the assembly building: a broad sand dune enclosed by a wall of cobbles and stones with internal buttresses, reached by a ramp or stair at the south-west corner. In the later 6th century the stair was reshaped as a trapezoid to match the new street orientation. Probably a sanctuary inside the public space; the date is not confirmed (`[CONTE]` pp. 33–34, 40). Marked "f" on the De Stefano plans.

**Open space.** The agora runs from Plateia III east to Plateia IV, about 263 m (`[CONTE]` p. 37).

---

## 8. Housing, workshops, cemetery

- **Housing.** Occupation of the central residential area begins in the late 7th century (`[CONTE]` p. 28). Almost nothing is published in the sources in hand about house plans of c. 500. The excavated house interiors are later. Any c. 500 house is illustrative.
- **Potters' quarter.** North-west of the city against the west wall. The excavated area measures 30 × 15–20 m and held kilns and locally made pottery. Active from the mid-6th to the early 3rd century (`[CONTE]` p. 41). An existing visualization: `Research/figures/desiena-gabellone-p8-4thc-model.png` (4th-century interpretation).
- **Crucinia cemetery.** North-west of the city outside the ditch, where the coast-parallel road to Tavole Palatine met the road leaving the city for the countryside. Tombs line that north-east–south-west road. 625 burials were excavated in 1991–1993. Elite chamber tombs of the first half of the 6th century; then a gap; then reuse from the late 6th to early 5th century (`[CONTE]` pp. 28, 34, 47).

---

## 9. Tavole Palatine (extra-urban sanctuary of Hera)

### Published

| Item | Value | Source |
|---|---|---|
| Date of the temple | c. 520 (built in one phase, c. 520–510); or third quarter of the 6th century | `[PERSEUS-TP]`; `[CONTE]` p. 42 |
| Plan | Doric, 6 × 12 columns; closed porch, main room, inner room (adyton) | `[CONTE]` p. 43, `[PERSEUS-TP]` |
| Overall | 18.46 × 35.69 m | `[PERSEUS-TP]` |
| Stylobate | 16.06 × 33.30 m; or 16.13 × 33.24 m | `[PERSEUS-TP]`; `[CONTE]` p. 43 |
| Column diameter | 1.06 m at the base, 0.785 m at the top | `[PERSEUS-TP]` |
| Column height with capital | 5.21 m | `[PERSEUS-TP]` |
| Column spacing, centre to centre | 2.96 m on the fronts; 2.90–2.94 m on the flanks | `[PERSEUS-TP]` |
| Inner building, outside | 23.82 × 8.20 m | `[PERSEUS-TP]` |
| Porch / main room / inner room | 3.45 × 5.67 m / 10.30 × 5.67 m / 4.00 × 5.67 m | `[PERSEUS-TP]` |
| Standing today | 10 columns of the north flank and 5 of the south, with architrave | `[CONTE]` p. 43; UAV images |
| Altar | 3 × 4 m, about 26 m east of the east front; now reburied behind a hedge | `[CONTE]` pp. 31, 42; `[QUACMA2]` p. 192 |
| First roof | Terracotta, with "canopy" simas like those at Paestum | `[QUACMA2]` p. 193 |
| Second roof | Cornices with lion-head spouts, same models as urban temples A and B, installed in the first decades of the 5th century | `[QUACMA2]` p. 193 |
| First enclosure wall | North of the temple; exposed for about 17 m; a rough block footing for a post-and-mud-brick wall; older than the temple; out of use shortly after the end of the 6th century | `[QUACMA2]` pp. 191, 194 |
| Votive area south of the temple | Used from the late 7th to the mid-6th century, then cut by votive pits | `[QUACMA2]` p. 191 |
| Other buildings | Small shrines suspected on the slope north of the wall from air photographs; antefixes of Classical and Hellenistic date; an important building c. 470 | `[QUACMA2]` p. 193; `[GIACCONE]` abstract |
| Setting | A low rise by the Bradano on the Metaponto–Taranto road; a landmark for travellers by land and perhaps by sea | `[QUACMA2]` p. 192 |

For c. 500 use the **first roof** (canopy simas). The lion-spout roof is a few decades later. The first enclosure wall is at the very end of its life.

### Measured here from the survey data

Run with `scripts/las_summary.py`, `scripts/las_temple_axes.py` and `scripts/las_column_spacing.py`. Details in [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md).

| Measurement | Value | Compare |
|---|---|---|
| Long axis bearing | 95.6–95.9° from grid north, about 97° from true north | The temple faces about 7° south of due east. `[QUACMA2]` calls it "perfectly oriented east–west", which is looser. |
| Flank column spacing, north row | 2.93 m (mean over eight clear shafts) | Published 2.90–2.94 m. Agrees. |
| Distance between the two architrave centre-lines | 14.7 m | Stylobate width 16.06 m less one column diameter 1.06 m = 15.0 m. Agrees to about 0.3 m. |
| Top of architrave | c. 66.0 m ellipsoidal; highest point 66.35 m | About 6.3–6.65 m above the surrounding ground (59.7 m). |

**Limit of the point cloud.** It is cropped to a 31 × 31 m box and captures only nine of the ten north columns, so it is not a complete scan of the temple. The 57 full-resolution UAV photographs cover the whole monument and could be reprocessed into a complete mesh. That has not been done.

---

## 10. Countryside (chora)

**Farm sites over time** (`[CONTE]`, after Carter–Prieto 2011):

| Date BCE | Farm sites | Note |
|---|---|---|
| 625–575 | 2 secure | Sant'Angelo on the Basento; Venella valley |
| c. 550 | 64 | Plus 13 cemeteries and 4 sanctuaries |
| Late 6th – early 5th | 14 | Crisis. Cemeteries stay at 12. |
| Mid-5th | c. 76 | |
| Late 5th | 86 | |
| 400–350 | 109 | |
| 350–300 | 142 | Peak |
| Early 3rd | 84 | |
| 2nd–1st | 25 | |

In the mid-6th century farms in the long-settled sectors stood 300–400 m apart, about 7–8 hectares each (`[CONTE]` p. 41).

**Rural sanctuaries and outposts.**

| Place | Distance from the city | State around 500 BCE | Source |
|---|---|---|---|
| San Biagio alla Venella | c. 6 km | Spring sanctuary. Being monumentalized c. 500: a stone basin-shrine over the spring, base 6.5 × 3 m. A second building 40–50 m to the south on a base of large blocks. | `[CONTE]` pp. 29–30, 42, 44; `[DESTEFANO-SB]` |
| Pantanello | c. 3 km, Basento valley | Spring, enclosure walls 10–15 m long, two cobbled areas (one 12 × 12 m), a temple on the rise, a stoa. Around 500 the site was buried by a thick flood clay. | `[CONTE]` pp. 30, 36, 43–44 |
| Tavole Palatine | c. 3–3.6 km | See section 9 | |
| San Teodoro | not given | Small spring sanctuary with square water basins, founded before 550 | `[CONTE]` pp. 35–36 |
| Incoronata | Wikipedia coordinate 40.3712 N, 16.7376 E | Cult place with a timber-and-clay building, first half of the 6th century | `[CONTE]` p. 36 |
| Pantano (Ginosa) | Left bank of the Bradano | Possible sanctuary; rural settlement from the early 6th century | `[CONTE]` pp. 30–31 |
| Cozzo Presepe | c. 13 km from the city, c. 15 km from the coast | Hilltop outpost with a stone defensive wall, held by Metapontines from c. 600 | `[CONTE]` p. 29 |

**Roads.** A principal line through the countryside between Basento and Bradano (called L 15) may already exist in the 6th century. Farms were probably linked by earth tracks (`[CONTE]` p. 41).

**Poetry.** Bacchylides' eleventh victory ode, for a Metapontine boy wrestler, has been used to identify Artemis at San Biagio. The thesis notes the poem does not describe that sanctuary explicitly (`[CONTE]` ch. 4).

---

## 11. Written sources and Pythagoras

| Topic | Ancient reference, as cited in `[CONTE]` |
|---|---|
| Foundation stories (Nestor and the Pylians; Achaeans invited by Sybaris, per Antiochus) | Strabo 6.1.15 |
| War against Siris with Sybaris and Croton | Justin's Epitome, book 20. Herodotus 6.126–131 (the suitors of Agariste) shows Siris still existing c. 575–571. |
| Metapontine treasury at Olympia | Pausanias 6.19 (the thesis prints "VI, 9, 11" in one note and "VI, 19" in another) |
| Pythagoras received at Metapontum and dying there | Iamblichus, *Life of Pythagoras* 35.255; Justin 20.4.17; Cicero, *De finibus* 5.2.4 |
| Aid to Athens in 413: 300 javelin-men and two triremes | Thucydides 7.33.5 and 7.57.11 |
| Bronze laurel tree in the agora; the priests and the dancer Pharsalia | Athenaeus 13.83 (Theopompus fr. 248) |
| Side with Hannibal | Livy 22.61.12 |
| By the 2nd century CE only the theatre and the wall circuit remained | Pausanias 6.19 |

**Pythagoras.** The archaeology identifies no building as his house, school or tomb. The local name "Cattedra di Pitagora" for Tavole Palatine is folklore attached to the standing columns (`[QUACMA2]` p. 192). The brief's rule stands: no location is to be labelled as Pythagorean in Evidence mode.

From memory, not yet checked against the texts: Herodotus 4.15 describes the altar of Apollo, the statue of Aristeas and laurels in the agora; later writers say the Metapontines turned Pythagoras's house into a shrine of Demeter. Both need verifying before use, and the Aristeas precinct is mid-5th century in any case.

---

## 12. Where the sources disagree

| # | Subject | Values | What to do |
|---|---|---|---|
| 1 | Temple C I size | 9.30 × 7.30 m `[CONTE]`; 9.30 × 6.40 m `[PERSEUS-C]`; "2.60 × 3 m" `[SASSU]` | The Sassu figure cannot be a 9 m building and is probably a slip. Resolve the width in Mertens 2006 pp. 92–93. |
| 2 | Temple C I date | 580–570 `[CONTE]`; c. 600 `[PERSEUS-C]`; park label "610–470" `[MAN]` | Either way it stands in 500. No effect on the scene. |
| 3 | Temple C II date | from 480; second quarter of the 5th; 500–475 | Keep switchable, as the brief says. |
| 4 | Temple A II size | 20.55 × 49.82 m `[CONTE]`; stylobate c. 20.50 × 50.00 m `[PERSEUS-A]`; "23 × 46 m" `[SASSU]` | Sassu repeats the A I figure. Use the first two; name the boundary measured. |
| 5 | Temple A II start date | c. 540 everywhere, but the Perseus history text says "middle of the fifth century" | A typo for sixth. |
| 6 | Temple B II interior | Perseus: deep porch with five columns across and two on the flanks, three columns between antae, an inner room behind a row of four columns. Sassu: four-column porch, main room with a central row of columns, rear porch. | Unresolved. Needs Mertens 2006 p. 151 and the drawing. |
| 7 | Temple B II column count | 7 × 15 `[SASSU]`; "7 × 15?" `[PERSEUS-B]` | Treat as inferred. |
| 8 | Temple D size and date | Three sizes and four dates (section 6) | Not in the default scene. |
| 9 | Dedications of A and B | Hera/Apollo `[MAN]` against Apollo/Hera `[PERSEUS]` | Use letters only. |
| 10 | Ekklesiasterion central rectangle | 12.80 × 19.05 m `[PERSEUS-EKK]`; 12.80 × 19.50 m `[CONTE]`; "12–14 × 18–20 m" for the earlier phase | One of the two is a digit transposition. Check Mertens–De Siena 1982. |
| 11 | Ekklesiasterion phase names | `[CONTE]` calls the mid-6th building phase I and the stone one phase II. `[PERSEUS-EKK]` calls them II and III, with Ia for the earlier bank. | Name phases by date in the asset register, not by number. |
| 12 | Tavole Palatine stylobate | 16.06 × 33.30 m `[PERSEUS-TP]`; 16.13 × 33.24 m `[CONTE]` | 7 cm and 6 cm apart. Check Mertens in Lazzarini 2010. |
| 13 | Tavole Palatine rear room | Inner room (adyton) in `[CONTE]`, `[PERSEUS-TP]`, `[QUACMA2]`. The on-site panel drawing labels an "opistodomo" open to the rear. | Follow the three written sources; the panel is a simplified drawing. |
| 14 | Tavole Palatine distance | "c. 3 km", "c. 3.5 km"; 3.6 km between the coordinate anchors | Use the coordinates. |
| 15 | Harbour | Santa Pelagina (north); Basento mouth; "Porto" at the south-east on Mertens's plan | Uncertainty zone. |

**Slips noticed in `[CONTE]`** (reasons to check it against its sources): terrace heights given as "20–25 km"; the Crucinia excavation area as "5, 180 ettari"; San Biagio placed "south-west" and Cozzo Presepe "north-east" of the city, which do not match their positions inland up the river valleys; one Pausanias reference printed two ways.

---

## 13. What is still missing

Ordered by how much each one blocks the build.

1. **Mertens 2006**, *Städte und Bauten der Westgriechen* (Italian edition: *Città e monumenti dei greci d'occidente*). Pages 149–163 (monuments), 216–219 (Tavole Palatine), 267–270 (assembly building), 315–323 (street grid). Original-scale drawings, sections and elevations. Library copy needed.
2. **De Stefano 2020**, *Archeologia Classica* 71, pp. 1–40. The Sapienza repository copy is access-restricted and the Academia.edu copy needs a login. The figures 4–7 are the phase plans reproduced at small size in `[CONTE]`.
3. **Street-grid bearing** and an orthophoto of the urban park, to register the plans.
4. **Elevations.** No source in hand gives column heights, entablature heights or roof pitch for urban temples A and B. The official AR pages (`[MAN]`) and the park panels (`[ARCAIT]`) show reconstructions but were not harvested for numbers.
5. **Roof terracottas** of the urban temples before the early-5th-century renewal. `[GIACCONE]` covers Tavole Palatine and has been downloaded but only its abstract was read.
6. **Mertens and De Siena 1982**, the assembly-building excavation report (*Bollettino d'Arte*), for sections of the banks and retaining wall.
7. **Carter and Prieto 2011**, *The Chora of Metaponto 3*, for site-by-site countryside data, and the 1:28,000 main map that accompanies `[GIOIA]` (a supplement that was not in the repository copy).
8. **House plans** of the late Archaic period. Nothing usable is in hand.
9. **Terrain.** No elevation model has been collected. The Tavole Palatine point cloud gives one height datum (ground at 59.7 m ellipsoidal).
10. **Ancient texts** in section 11 marked "from memory".

---

## 14. Related documents

| Document | Contents |
|---|---|
| [RECONSTRUCTION.md](RECONSTRUCTION.md) | What this material is enough to reconstruct, area by area, and what blocks the rest |
| [SOURCES.md](SOURCES.md) | Source register: IDs, citations, links, how much of each was read, reuse terms, and what could not be obtained |
| [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md) | The UAV survey: contents, coordinate system, measurements, limits |
| [measurements.csv](measurements.csv) | Every dimension above as one row per value, with source and confidence |
| [METAPONTION-BRIEF.md](../../METAPONTION-BRIEF.md) | The production brief |
