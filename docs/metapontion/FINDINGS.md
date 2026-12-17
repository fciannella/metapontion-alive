# Metapontion: the facts gathered so far

**Compiled:** 17 December 2026 · **Design snapshot:** c. 500 BCE (working window c. 510–490 BCE)
**Scope:** everything a builder needs to know before blocking out the city. No geometry has been built yet.

This dossier pulls together three things:

1. an open UAV survey of the Temple of Hera at Tavole Palatine (Mendeley Data, CC BY 4.0), described in [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md);
2. the production brief, [METAPONTION-BRIEF.md](../../METAPONTION-BRIEF.md);
3. the open-access sources that brief cites, read for dimensions, dates and phase assignments;
4. Dieter Mertens, *Städte und Bauten der Westgriechen* (2006), the standard publication of the site, read directly from a scan (`[MERTENS]`).

Source IDs in square brackets (for example `[CONTE]`) are defined in [SOURCES.md](SOURCES.md). Every number below carries the source it came from. Where sources disagree, both values are given and the disagreement is listed in section 12. Nothing here has been averaged.

**Paths under `Research/` and `data/`** are local working folders. They hold third-party papers, page renders and the 3.4 GB survey, and they are not committed to this repository. `scripts/fetch_sources.sh` and `scripts/render_figures.sh` recreate the `Research/` folders; the survey document says how to get the data.

**How far to trust this.** The urban measurements were first taken from `[CONTE]`, a Ca' Foscari master's thesis (academic year 2020/2021) that compiles Mertens 2006, De Stefano 2020 and Carter–Prieto 2011. It is a convenient open copy, but it contains slips (section 12). Mertens 2006 has now been read directly. Its figures are marked `[MERTENS]` with the printed page of the German edition, and where it confirms, corrects or contradicts the thesis, that is said. De Stefano 2020 and Carter–Prieto 2011 have still not been read, so the phase dates that rest on them, above all the crisis of 510–480, remain working values. Heights marked "as drawn" were scaled here off Mertens's reconstruction drawings in a photographed copy of the book. They are good to about 5% and are not published figures.

---

## 1. What stood at c. 500 BCE

| Element | State at c. 500 BCE | Default scene | Basis |
|---|---|---|---|
| Plateia A (east–west) | A route used since c. 600 and fixed by the West Gate; the plan was laid out on it 560–510. As a built street it is attested by excavation only from the 4th century. | Include | `[CONTE]` p. 37, `[MERTENS]` p. 157 |
| Plateia III (north–south) | Laid out 560–510. By excavation one of the oldest arteries, and the axis from which the plan starts. | Include | `[CONTE]` p. 37, `[MERTENS]` p. 159 |
| Plateia IV, Plateia B | Plateia IV belongs to the original plan by excavation. Plateia B was in use from the mid-6th century. | Include | `[MERTENS]` pp. 159–160 (`[CONTE]` p. 37 says "possibly") |
| Plateiai I and II | Only 4th-century levels found so far. Mertens thinks an Archaic origin possible. | Switchable, off by default | `[MERTENS]` p. 159 |
| Minor streets (stenopoi), full block grid | What is visible is the rebuilding of the late 4th century. How the big fields were divided in the Archaic period is unknown. | Block volumes only, low detail | `[CONTE]` p. 49, `[MERTENS]` p. 160 |
| Temple A II | Built from c. 540, standing | Include | `[CONTE]` p. 39, `[PERSEUS-A]` |
| Temple B II | Built from c. 530, standing | Include | `[CONTE]` p. 38, `[PERSEUS-B]` |
| Temple C I (small oikos) | Standing since 580–570 | Include | `[CONTE]` p. 32 |
| Temple C II (marble roof) | From c. 480 (or 500–475); "by the second quarter of the 5th century at the latest" | Switchable, off by default | `[CONTE]` p. 44, `[PERSEUS-C]`, `[MERTENS]` p. 278 |
| Temple D (Ionic) | c. 470 | Exclude | `[MERTENS]` p. 296, `[CONTE]` p. 45, `[PERSEUS-D]` |
| Large Ionic votive column by the altar of A | First half of the 5th century | Exclude | `[MERTENS]` p. 304 |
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
| Rural land-division lines (c. 200–215 m apart) | Begun in the last quarter of the 6th century and carried out mainly in the first half of the 5th (`[MERTENS]`); from the mid-5th century (`[CONTE]`) | Switchable, off by default | `[MERTENS]` pp. 160, 332; `[CONTE]` p. 47 |
| Tavole Palatine temple | Built c. 530–510 with its first roof | Include | `[CONTE]` pp. 42–43, `[QUACMA2]` p. 193 |

**The mood of the moment.** The decades 510–480 were a crisis. The water table rose and the urban centre became waterlogged. Farm sites in the countryside fell from 64 (c. 550) to 14, and the rural population probably moved into the city (`[CONTE]` p. 43; the thesis notes only about 5% of the residential area has been excavated, so this is a hypothesis). A c. 500 scene should therefore show standing water, drainage ditches beside the main streets, and a dense, busy town in a thinned-out countryside. The city's monumental recovery belongs to the next generation.

**A second reading.** `[MERTENS]` does not describe a crisis in these decades. He notes a partial collapse of the assembly building in the early 5th century and work on streets and drains during the 5th (pp. 162, 332), calls the first half of the 5th century the countryside's time of greatest prosperity, and places the "deep and long-lasting crisis" from about the middle of the 5th century: erosion after centuries of felling upriver, floods and silt on the plain, farming pushed onto the hills, and every drainage ditch in the city enlarged and re-laid at a higher level (pp. 334, 436). The farm counts behind the 510–480 crisis come from the survey published in 2011, five years after his book, so the later reading may simply supersede his. It has not been checked in the survey volume itself. Treat the flooded, crowded town as one defensible mood for c. 500 and keep the standing water switchable.

---

## 2. Location and georeferencing anchors

| Anchor | Latitude, longitude (WGS84) | Source and quality |
|---|---|---|
| Tavole Palatine temple, centre between the colonnades | 40.416054 N, 16.816764 E (UTM 33N 654137.3 E, 4475521.5 N) | Computed from the survey point cloud. Survey grade. |
| Urban Temple A, centre of the mapped outline | 40.383734 N, 16.823596 E | OpenStreetMap, traced from aerial imagery. Good to a few metres. (Italian Wikipedia gives 40.38398 N, 16.82371 E, about 30 m off.) |
| Metapontum (site) | 40.3833 N, 16.8244 E | English Wikipedia coordinate. Approximate. |
| National Archaeological Museum of Metaponto | 40.37358 N, 16.80748 E | Italian Wikipedia coordinate. |

From these anchors the Tavole Palatine temple lies about 3.6 km north-north-west of Temple A. Published figures say "c. 3 km" (`[PERSEUS-TP]`) and "c. 3.5 km" (`[CONTE]` p. 31).

**Street-grid bearing.** Plateia A runs at about 125° from true north (and 305° the other way); Plateia III at about 35°, parallel to the coast. This comes from the mapped outlines of temples A and B in OpenStreetMap (125.0° and 124.6°) and agrees with the north arrows on the two plans in `[CONTE]` (124° and 129°). It is map-tracing grade, good to a degree or two. The older buildings, loosely called "east–west" in the literature, sit at roughly 110–118°, some 7–15° off the grid. Details and a table of building positions are in [PLAN-REGISTRATION.md](PLAN-REGISTRATION.md).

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

`[MERTENS]` gives the same sequence with slightly different labels: Temple C I in the first quarter of the 6th century; A I begun c. 570/560 and B I shortly after; the plan of streets in the second half of the century; A II c. 540 and B II c. 530, both finished "in a comparatively short time" as one initiative of the city; the assembly building soon after the middle of the century; the Tavole Palatine temple in the last two decades; new roofs in the early 5th century; Temple D c. 470; C II by the second quarter of the 5th century (pp. 92–93, 136–137, 149–151, 157–162, 217, 278, 296, 333). He ties the building programme of the third quarter of the 6th century, tentatively, to a tyrant: monumental chamber tombs at Crucinia are dated c. 530, and the inscription on the architrave of Temple A II asks protection "for himself and his family" (p. 163).

Outside events that frame the snapshot: Sybaris destroyed in 510; Pythagoras received at Metapontum "shortly after" (`[CONTE]` p. 13). See section 11.

---

## 5. City frame: wall, streets, blocks

**Size.** About 1,200 m east–west (wall to the coast) by 1,600 m north–south (`[CONTE]` p. 32, after De Stefano 2020). About 150 hectares, staked out at that size from the beginning and filled with buildings only in the 4th century (`[MERTENS]` pp. 88, 332).

**Wall.**
- First wall, late 7th – early 6th century: a single course of sandstone slabs and conglomerate, dry-laid, preserved 0.80 m high and at most 0.90 m thick, with an earth bank behind and a wide ditch in front. It marked the boundary on the west and north only. It was too slight to be defensive (`[CONTE]` p. 26).
- Second wall, 580–560: two parallel faces of squared blocks with an earth-and-stone-chip fill, partly on the earlier line (`[CONTE]` pp. 31–32).
- The ditch normally runs 12 m from the wall. At the south-west corner (Favale) it bends outward around a probable suburban shrine (`[CONTE]` p. 32).
- The north wall followed the modern Santa Pelagina canal (`[CONTE]` p. 26).
- The wall enclosed the city on every side only by the end of the 4th century (`[CONTE]` p. 48).
- `[MERTENS]` describes the first wall as a simple barrier of unworked field stones between the two rivers, built by the start of the 6th century at the latest. No graves lie inside it, so it defined the town from the start (pp. 47, 49). The West Gate may have served as a festival gate for processions to the sanctuaries outside (p. 209).

**Streets.**

| Street | Direction | Width | Position | Source |
|---|---|---|---|---|
| Plateia A | east–west | 18.10 m (`[CONTE]`). `[MERTENS]` gives no figure; his 1:2000 plan scales to roughly 16–18 m. | From the West Gate across the agora toward the shore; southern edge of the sanctuary | `[CONTE]` p. 37; `[MERTENS]` p. 157, Abb. 270 |
| Plateia III | north–south, parallel to the coast | 22 m | Divides sanctuary from agora. Its west edge is the boundary line, later marked by a row of stones. The street ran into the agora and probably on northward. | `[CONTE]` p. 37; `[MERTENS]` pp. 159, 212 |
| Plateia IV | north–south | 13 m | About 263 m east of Plateia III; east edge of the agora | `[MERTENS]` p. 159; `[CONTE]` p. 37 |
| Plateia B | east–west | 15.20 m | About 385 m south of Plateia A | `[MERTENS]` p. 160; `[CONTE]` p. 37 |
| Plateiai I and II | north–south | 13 m | Plateia II is 103 m west of Plateia III; Plateia I about 400 m further west. The second-order north–south streets sit about 400 m apart. | `[MERTENS]` p. 159 |
| Stenopoi | east–west | 5.50–6 m (late 4th century) | Divide the fields into long strips 35 m wide | `[MERTENS]` p. 160; `[CONTE]` pp. 22, 49 |

The north–south streets are the main arteries; the east–west ones define the housing lots (`[CONTE]` p. 37). Drainage channels ran beside the main streets from the mid-6th century (`[CONTE]` p. 43).

**What is Archaic and what is later.** The frame of wide streets is Archaic. The blocks and lanes that can be seen today, and that show so clearly in air photographs and the geomagnetic survey, are the rebuilding of the whole city in the late 4th century. "Of the inner division of the large fields in the Archaic period we have as yet no idea" (`[MERTENS]` p. 160). Mertens assumes the long 35 m strips go back to an older scheme, because the same module recurs at Poseidonia and Kroton (pp. 170, 208). Before any street, a wide-meshed net of drainage ditches had to be dug along the natural fall of the ground, and the later streets followed those lines (pp. 49, 214). Much of the area was at first marshy hollows, with only some sandy rises fit to build on (p. 49).

**Satellite evidence.** QuickBird imagery shows crop-marks south and south-east of the archaeological park that "could" continue the known street grid. The authors say this needs geophysics and trial trenches to confirm (`[LASAPONARA]` fig. 16). Map these as survey indications only.

**Population.** One estimate puts the town at 12,500–15,000 people (`[CONTE]` p. 40 n. 195, reporting Gallo and Greco 2010).

---

## 6. Urban sanctuary

General plan: `Research/figures/mertens-p156-abb270-sanctuary-agora-plan.png` (Mertens's 1:2000 plan, multi-period, scale bar 100 m; `sassu-fig1-…` is a reduced copy of it). Temple plans and elevations: `mertens-p151-abb260-plans-a2-b2.png` and `mertens-p152-abb262-263-a2-elevations.png`. Phase plans with a 50 m scale bar: `conte-fig5-plan-560-510-destefano.png` (the baseline for c. 500) and `conte-fig7-plan-510-460-destefano.png`.

**Two orientations.** The oldest buildings, C I and A I, face roughly east, though not exactly parallel to each other. Temple B I was the first to take the direction of the street plan, and A II was then laid out exactly parallel to it. The two altars were rebuilt side by side on a common line, but not parallel to the temple fronts: they keep the old "sacred" direction, or more exactly sit between the old and the new, so each altar is skewed to its temple. Two generations later Temple D, its altar and the small buildings in the north of the sanctuary went back to the old direction, and C II stayed on the line of C I (`[MERTENS]` pp. 157–158, 278; `[CONTE]` pp. 37–39, 44–45).

**Enclosure and votives.** Stone barrier slabs with a lattice pattern are known from the enclosure walls at Metapontum, as at Paestum (`[MERTENS]` pp. 167, 329; no date given). Plain capitals of votive stelai, in great numbers, shaped the look of the sanctuary (p. 135). The rough votive stones range from field stones to stelai and votive columns, with or without the giver's name, and include stone anchors. They cluster in front of and behind Temple B, and many were deposited inside its colonnade when it was rebuilt (pp. 47, 153–154).

### Temple A

| Item | Value | Source |
|---|---|---|
| A I, begun c. 570/560, abandoned c. 540 | c. 23.20 × 46.40 m at the outer edges of the foundation trenches (exactly 1:2); peripteral; only the sand beddings of the trenches survive | `[MERTENS]` p. 136, `[CONTE]` p. 33, `[PERSEUS-A]` |
| A II, begun c. 540 | Stylobate 20.55 × 49.82 m | `[MERTENS]` p. 151, `[CONTE]` p. 39 |
| A II foundations overall | 52.50 × 22.60–22.80 m | `[PERSEUS-A]` |
| A II stylobate, older calculation | c. 50.00 × 20.50 m | `[PERSEUS-A]` |
| Exterior columns | 8 × 17, Doric | `[MERTENS]` p. 151, `[SASSU]` p. 5, `[PERSEUS-A]` |
| Column spacing, centre to centre | 2.64 m on the fronts (c. 2.62 m in `[PERSEUS-A]`), 3.02 m on the flanks | `[MERTENS]` p. 151, `[PERSEUS-A]` |
| Column diameter | 1.36 m at the base; 0.98–1.00 m at the top | `[PERSEUS-A]` |
| East front | Double row of columns; the second row lines up with the third flank column | `[MERTENS]` p. 151 and Abb. 260 a, `[PERSEUS-A]`, `[SASSU]` p. 5 |
| Porch (pronaos) | Antae, no columns; a large doorway between spur walls | `[PERSEUS-A]`, `[MERTENS]` pp. 217, 220 |
| Main room (cella) | Long and narrow, with no central row. Two rows of columns stand close against the side walls, seven in each row on the plan. | `[MERTENS]` p. 150 and Abb. 260 a, `[PERSEUS-A]` |
| Rear room | None (no adyton, no opisthodomos) | `[PERSEUS-A]`, `[MERTENS]` Abb. 260 a |
| Entablature | The "Achaean" mixed order: a triglyph frieze framed by plain mouldings, without the regulae and mutules of canonical Doric and without a projecting stone cornice. The frieze is laid out largely independently of the columns. | `[MERTENS]` p. 149, Abb. 259 a |
| Inscription | On the architrave of the east front, in large letters: "…for himself and his family" (*autoi kai genei*) | `[MERTENS]` p. 163, `[SASSU]` p. 5 |
| Altar | 4.75 × 20.30 m at its stepped base. A long table altar wrapped in a small Doric entablature that repeats the temple's, with a cornice imitating rafter ends in stone and gabled end walls. | `[MERTENS]` p. 155, `[CONTE]` p. 39 n. 191, `[SASSU]` p. 5 |
| Destruction | Last quarter of the 4th century | `[PERSEUS-A]` |

**Heights, as drawn.** No source in hand prints the heights of Temple A II. The values below were scaled off Mertens's reconstruction of the front (Abb. 262, 1:150), calibrated on the 2.64 m column spacing. They are his reconstruction read at second hand. As a measure of the error, the stylobate comes out about 20.0 m wide on the drawing against the 20.55 m printed.

| Item | As drawn | Note |
|---|---|---|
| Column height with capital | c. 6.3–6.6 m | About 4.7–4.8 lower diameters. The range comes from two ways of setting the scale (column spacing or column diameter). |
| Capital | c. 0.6 m high; abacus c. 1.9 m wide | Wide, flat, bulging echinus |
| Entablature | c. 2.2–2.3 m | Architrave with its crowning moulding c. 1.1 m; frieze c. 1.0 m; crowning profile c. 0.2 m |
| Frieze | 15 triglyphs across the front, one unit about every 1.3 m | Two units per front bay. On the flanks that unit cannot match the 3.02 m column spacing, which is what "independent of the columns" means in practice. |
| Roof pitch | c. 14–15° | Ridge about 12.0–12.4 m above the stylobate |
| Steps | Four risers of c. 0.35–0.40 m; treads c. 0.34 m | |
| Pediment | Plain tympanum; akroteria indicated in outline only | No pediment sculpture is recorded |

Check: 16 flank spacings × 3.02 m + one column diameter = 49.7 m, and 7 front spacings × 2.62 m + one diameter = 19.7 m. Both sit inside the 50.00 × 20.50 m stylobate, so the Perseus figures are internally consistent. With Mertens's 2.64 m the front comes to 19.84 m, inside his 20.55 m stylobate.

### Temple B

| Item | Value | Source |
|---|---|---|
| B I, begun shortly after A I (c. 560; pottery: first third of the 6th century) | Stylobate c. 19.85 × 38.30 m; 18.25 × 37.70 m between the corner column axes, close to 1:2. (`[PERSEUS-B]` gives 19.85 × 38.40 m for the foundations.) | `[MERTENS]` p. 137, `[PERSEUS-B]`, `[CONTE]` p. 38 n. 187 |
| B I intended columns | 9 × 17, so 8 by 16 bays; spacing c. 2.28 m (fronts), 2.295 m (flanks). A row of columns down the middle of the main room, and a row of columns standing free in front of it. | `[MERTENS]` p. 137 and Abb. 232, `[PERSEUS-B]` |
| B I state when abandoned | Foundations several courses high, perhaps with the levelling course laid. Many monolithic shafts, 4 m tall, delivered in the rough but never raised or fluted. | `[MERTENS]` p. 137, `[CONTE]` p. 38, `[SASSU]` p. 5 |
| B II, begun c. 530 | Foundations 19.85 × 41.60 m: lengthened eastward by 3.30 m, from 38.30 m, to make room for a porch in front of the main room | `[MERTENS]` p. 151, `[CONTE]` p. 38, `[PERSEUS-B]` |
| B II columns | 7 × 15 | `[MERTENS]` p. 152, `[SASSU]` p. 6 (`[PERSEUS-B]` adds a question mark) |
| B II outer wall | Rear and both flanks closed by walls with true Doric half-columns, designed together with the wall: "the first real half-column walls in the history of classical architecture". Only the front is open. On the plan the first three columns of each flank, counting the corner, stand free. | `[MERTENS]` p. 152, Abb. 260 b and 265; `[CONTE]` p. 38, `[SASSU]` p. 6 |
| B II interior | A porch of columns in front of the main room; a shallow anteroom; a main room with a row of columns down its middle; a closed rear room. The porch is "tetrastyle" in the text but drawn with five columns across and one more behind each end (see section 12). | `[MERTENS]` p. 151 and Abb. 260 b |
| B II altar | Known only from a long robbing trench | `[MERTENS]` pp. 153, 155 |
| Reuse | B I monolithic shafts built into the foundations of B II, and of A II as well, which shows the two rebuildings were one project | `[MERTENS]` p. 158, `[PERSEUS-B]` |
| Wells east of the temple | In use from the later 6th to the early 5th century; probably for purification | `[CONTE]` p. 39 |

### Temple C

| Item | Value | Source |
|---|---|---|
| C I | One-room oikos at the south-west corner of the sanctuary, facing roughly east. A wall base of finely worked small sandstone blocks on a rough footing of large conglomerate blocks; the walls above were probably mud brick. A cube-shaped stone altar stands in front on its axis. | `[MERTENS]` pp. 92–93, 157; `[CONTE]` p. 32 |
| C I size | c. 9.30 × 7.30 m, or 9.30 × 6.40 m. (Not stated in the passages of `[MERTENS]` read.) | `[CONTE]` p. 32; `[PERSEUS-C]` |
| C I date | First quarter of the 6th century, from the excavation and the style of the frieze; 580–570 (after Aversa and Rescigno); or c. 600 | `[MERTENS]` p. 93; `[CONTE]` p. 33 n. 168; `[PERSEUS-C]` |
| C I decoration | Terracotta frieze of a ritual procession, of which many good pieces survive (colour reconstruction: Abb. 118). Above it the roof edge was plain eaves tiles, their joints covered by five-sided "house-shaped" antefixes. Plaques from the same mould were found at Sybaris and Siris. | `[MERTENS]` pp. 51, 93; `[CONTE]` p. 33, `[SASSU]` fig. 4 |
| C II | A temple with antae at one or both ends, on a solid platform, built around C I "like a shrine" and keeping its place and direction. Known from the platform, a few pieces of a canonical Doric cornice and fragments of a marble roof with lion-head spouts. New altar. | `[MERTENS]` p. 278; `[CONTE]` pp. 44–45, `[PERSEUS-C]` |
| C II date | By the second quarter of the 5th century at the latest; from 480; or 500–475 | `[MERTENS]` p. 278; `[CONTE]` p. 44; `[SASSU]` n. 25; `[PERSEUS-C]` |

### Temple D (not in the default scene)

Ionic, 8 × 20 columns, on the old east–west axis, at the north edge of the sanctuary, built c. 470 with its altar. Sizes given: stylobate 15.70 × 39.26 m (`[MERTENS]` p. 297, `[CONTE]` p. 45); 14 × 38 m (`[SASSU]` p. 6); axial 14.75 × 38.40 m within foundations of 17.90 × 41.60 m (`[PERSEUS-D]`). Column height estimated 5.97–6.25 m, base diameter 0.676–0.708 m (`[PERSEUS-D]`). Dates given: 480–470, c. 470, not later than 475, or third quarter of the 5th century (Rocco 2003, reported in `[SASSU]` n. 28).

### Roofs and colour

In the early 5th century the temples were re-roofed and given new brightly painted architectural terracottas (`[CONTE]` p. 45). The c. 500 scene should show the roofs before that renewal. `[MERTENS]` describes both generations.

**First roofs: the ones for c. 500** (`[MERTENS]` pp. 149–150, 250–252).

- **Temple A II.** The roof edge is one terracotta piece: a box that clads the ends of the wooden rafters, also from below, with an upright gutter wall (sima) rising from it. The sima carries a lotus-and-palmette band in relief. Rainwater is thrown clear through large projecting "water noses" shaped like a Doric leaf moulding, not through tubular spouts (Abb. 255).
- **Temple B II.** A slightly later development of the same idea. The eaves tile is pushed outward into a true drip-plate with the leaf moulding bent under it, so the terracotta forms a small cornice of its own; below it the stone has only a very reduced cornice (Abb. 258, 259 b). The colour reconstruction shows black, red and cream: a large lotus-and-palmette band above a meander, a leaf moulding and a broad double guilloche, with tongue patterns at top and bottom.
- **Akroteria of B II.** A palmette rising between volutes stood over each corner (Abb. 454). One multi-figure group of horsemen, or perhaps two, is attributed to the temple as the central akroterion. Its reconstruction had not been published in 2006 (p. 251).
- **No terracotta on horizontal cornices.** In southern Italy, unlike Sicily, the cladding runs along the flanks and up the slopes of the gables only (p. 250).
- **Colour.** South Italian roofs were strongly coloured, where Sicilian ones keep to black or brown, red and white. A late Archaic sima from San Biagio has white-and-red lotus-and-palmette bands on a black ground, with lion heads whose manes are alternately bright red and blue. Yellow and gold tones arrive only with the roofs of the early 5th century (pp. 251–252).

**Second roofs: after the snapshot** (`[MERTENS]` pp. 302–304, 333). First the Apollo temple (B) received "roof B", then the Hera temple (A) "roof A": a box cladding with a painted double meander framed by Ionic mouldings, a wavy sima with lotus and palmette tendrils, and large lion-head spouts. The Tavole Palatine temple was re-roofed with pieces from the same moulds as roof A, and the shrine at San Biagio followed. These belong in a c. 470 scene, not c. 500.

What is still missing is the piece-by-piece dimensions of the first roofs. They are in Mertens's 1993 study of the old Hera temple at Paestum, which has not been obtained.

### Who the temples belonged to

Use the letters A, B, C, D as identifiers. The dedications are disputed:

- Official park labels: A = Hera, B = Apollo, C = Athena, D = "Ionic temple" (`[MAN]`).
- `[MERTENS]` p. 153: from votives and inscriptions, "contrary to the naming usual until now, which was the reverse", Temple B belonged to Apollo and Temple A to Hera. He calls A the main temple of the city on account of its size (p. 155).
- Perseus (reflecting the older naming): A = Apollo, B = "probably Hera".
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
| Circular building, earth banks | Soon after the middle of the 6th century | Earth banks heaped in a circle around a roughly rectangular open centre of c. 12–14 × 18–20 m, held all round by a well-built ashlar wall. The wall is an exact circle 62 m across and about 2 m high, enough to block the view from outside. Banks sloped about 4°, of rammed earth with no stone seats. Two entrance passages about 7.50 m wide on the long axis of the centre. | `[MERTENS]` pp. 161–162, 335; `[CONTE]` pp. 39–40, `[PERSEUS-EKK]` |
| Circular building, stone seats | First half of the 5th century, after a partial collapse | Same size and foundations; everything else rebuilt. Centre raised and framed by three steps as a rectangle of 12.80 × 19.05 m. Banks steepened to 7° with concentric stone benches, reached by three stone ramps on each side. Ring wall raised to 3 m. Passage about 8 m wide. The rows of seats change gradually from oval at the centre to circular at the wall, set out with cords as joined arcs. Chalk lines found on the floor of the centre suggest choral dances. | `[MERTENS]` pp. 334–337, Abb. 598; `[CONTE]` p. 46, `[PERSEUS-EKK]` |
| Dismantling | First half of the 4th century | Destroyed and partly taken apart for its stone; seat blocks reused in tombs on the road to Taranto | `[MERTENS]` p. 436 |
| Theatre | Late 4th century | Not in the snapshot | `[CONTE]` p. 51 |

Capacity: about 7,500 for the first circular building (`[MERTENS]` p. 162); 7,500–8,000 calculated for the stone one (p. 336; `[CONTE]` p. 40). Mertens reads it as a meeting place for the whole population of city and countryside, for contests of music and athletics as much as for politics; the two passages suggest processions entering from both ends (pp. 162, 211–212). Plan drawings: `Research/figures/mertens-p163-abb282-ekklesiasterion-1.png` (first building, with north arrow and scale) and `mertens-p335-abb598-ekklesiasterion-2.png` (stone building with section); also the site panel `Research/sources/arcait-ekklesiasterion-phases.jpg`.

**Orientation.** Measured here on Mertens's plan of the first building (Abb. 282), the entrance passages run at about 53° from true north (and 233°), good to about 5°. That is some 18° off Plateia III, so the building does not follow the street grid.

For c. 500 the earth-bank circular building is the right phase. Its retaining wall partly collapsed "at the start of the century" (`[CONTE]` p. 46; "in the early 5th century", `[MERTENS]` p. 162), so a visibly strained or damaged wall would be defensible, but the exact year is unknown.

**Zeus Agoraios.** On the west side of the assembly building: an altar 2.55 × 2.88 m inside an enclosure wall, with an inscribed stone marker naming Zeus Agoraios (`[CONTE]` p. 40). `[MERTENS]` p. 162 places it immediately outside the ring wall, probably built at the same time, and not lined up with the entrances. On his plan (Abb. 282) the enclosure is a square of about 9 m whose centre lies about 39 m north-west of the centre of the circle, so some 8 m outside the wall. The enlarged enclosure (wall about 33 m from the altar) and the second marker for Zeus Aglaos are first half of the 5th century (`[CONTE]` pp. 46–47).

**Dune platform.** East of the assembly building: a broad sand dune enclosed by a wall of cobbles and stones with internal buttresses, reached by a ramp or stair at the south-west corner. In the later 6th century the stair was reshaped as a trapezoid to match the new street orientation. Probably a sanctuary inside the public space; the date is not confirmed (`[CONTE]` pp. 33–34, 40). Marked "f" on the De Stefano plans.

**Open space.** The agora runs from Plateia III east to Plateia IV, about 263 m (`[CONTE]` p. 37; `[MERTENS]` p. 159). Sanctuary and agora form one continuous public zone near the northern edge of the town. The line between them is the west edge of Plateia III; the row of boundary stones that marks it today is 4th century (`[MERTENS]` p. 212). Small walled precincts stood on the agora itself. The oracle precinct ("Manteion"), drawn on his plan in the angle between Plateia A and Plateia III, is early 5th century and later than the snapshot (pp. 154, 212; Abb. 270).

---

## 8. Housing, workshops, cemetery

- **Housing.** Occupation of the central residential area begins in the late 7th century (`[CONTE]` p. 28). Almost nothing is published in the sources in hand about house plans of c. 500. The excavated house interiors are later. `[MERTENS]` confirms the gap: these wide plans filled with houses only slowly, and knowledge of the housing in detail "is still slight" (p. 208). Any c. 500 house is illustrative.
- **Potters' quarter.** North-west of the city against the west wall. The excavated area measures 30 × 15–20 m and held kilns and locally made pottery. Active from the mid-6th to the early 3rd century (`[CONTE]` p. 41). An existing visualization: `Research/figures/desiena-gabellone-p8-4thc-model.png` (4th-century interpretation).
- **Crucinia cemetery.** North-west of the city outside the ditch, where the coast-parallel road to Tavole Palatine met the road leaving the city for the countryside. Tombs line that north-east–south-west road. 625 burials were excavated in 1991–1993. Elite chamber tombs of the first half of the 6th century; then a gap; then reuse from the late 6th to early 5th century (`[CONTE]` pp. 28, 34, 47). `[MERTENS]` p. 163 dates a group of monumental chamber tombs here, with parade weapons, to c. 530 by stratigraphy. That is later than the thesis has them, and it has not been reconciled.

---

## 9. Tavole Palatine (extra-urban sanctuary of Hera)

### Published

| Item | Value | Source |
|---|---|---|
| Date of the temple | Last two decades of the 6th century, from the triglyphs and roof terracottas; c. 520 (built in one phase, c. 520–510); or third quarter of the 6th century | `[MERTENS]` p. 217; `[PERSEUS-TP]`; `[CONTE]` p. 42 |
| Plan | Doric, 6 × 12 widely spaced, slender columns. The inner building sits exactly central and symmetrical in the colonnade, with three rooms one behind the other (porch, main room, inner room) and a plain front without columns. | `[MERTENS]` p. 217 and Abb. 362; `[CONTE]` p. 43, `[PERSEUS-TP]` |
| Overall | 18.46 × 35.69 m | `[PERSEUS-TP]` |
| Stylobate | 16.13 × 33.24 m; or 16.06 × 33.30 m | `[MERTENS]` p. 217, `[CONTE]` p. 43; `[PERSEUS-TP]` |
| Between the corner column axes | 14.78 × 31.895 m | `[MERTENS]` p. 217 |
| Column diameter | 1.06 m at the base, 0.785 m at the top | `[PERSEUS-TP]` |
| Column height with capital | 5.21 m; five lower diameters | `[PERSEUS-TP]`; `[MERTENS]` p. 217 |
| Column spacing, centre to centre | 2.957 m on the fronts, which is exactly 9 feet (a foot of 0.3286 m), and 2.90 m on the flanks; 2.96 m and 2.90–2.94 m in Perseus | `[MERTENS]` p. 217; `[PERSEUS-TP]` |
| Order | "Achaean" entablature, attested by a few pieces: triglyphs with deeply hollowed faces. Capitals with a bulging echinus, very like those of Temple A II. | `[MERTENS]` p. 217, Abb. 360–361 |
| Inner building, outside | 23.82 × 8.20 m | `[PERSEUS-TP]` |
| Porch / main room / inner room | 3.45 × 5.67 m / 10.30 × 5.67 m / 4.00 × 5.67 m | `[PERSEUS-TP]` |
| Standing today | 10 columns of the north flank and 5 of the south, with architrave | `[CONTE]` p. 43; UAV images |
| Altar | 3 × 4 m, about 26 m east of the east front; now reburied behind a hedge | `[CONTE]` pp. 31, 42; `[QUACMA2]` p. 192 |
| First roof | Terracotta, taking over directly the "canopy roof" of the so-called Basilica at Paestum | `[MERTENS]` p. 217; `[QUACMA2]` p. 193 |
| Second roof | Cornices with lion-head spouts, made in the same moulds as "roof A" of urban Temple A, installed in the first decades of the 5th century without adjusting them to the smaller building | `[MERTENS]` p. 303; `[QUACMA2]` p. 193 |
| Sanctuary | Cult attested from the early 6th century; the altar was in use through the whole century; roof terracottas of several Archaic buildings. Of the boundaries only the north enclosure wall is known. | `[MERTENS]` pp. 49, 163 |
| First enclosure wall | North of the temple; exposed for about 17 m; a rough block footing for a post-and-mud-brick wall; older than the temple; out of use shortly after the end of the 6th century | `[QUACMA2]` pp. 191, 194 |
| Votive area south of the temple | Used from the late 7th to the mid-6th century, then cut by votive pits | `[QUACMA2]` p. 191 |
| Other buildings | Small shrines suspected on the slope north of the wall from air photographs; antefixes of Classical and Hellenistic date; an important building c. 470 | `[QUACMA2]` p. 193; `[GIACCONE]` abstract |
| Setting | A low rise by the Bradano on the Metaponto–Taranto road; a landmark for travellers by land and perhaps by sea | `[QUACMA2]` p. 192 |

For c. 500 use the **first roof** (canopy simas). The lion-spout roof is a few decades later. The first enclosure wall is at the very end of its life.

**Heights, as drawn.** Scaled here off Mertens's reconstruction of the front (Abb. 364, 1:150), calibrated on the 14.78 m between the corner column axes. The drawing checks out against published figures: it gives a column height of 5.22 m (published 5.21 m), a lower diameter of 1.09 m (1.06 m) and a stylobate width of 16.11 m (16.13 m).

| Item | As drawn | Note |
|---|---|---|
| Entablature | c. 2.05 m | Architrave c. 0.85 m; frieze with its crowning profile c. 1.2 m |
| Frieze | 11 triglyphs across the front | Two units per bay, c. 1.48 m each; triglyphs c. 0.63 m wide |
| Capital | c. 0.55 m high; abacus c. 1.42 m wide | |
| Roof pitch | c. 15° | Ridge about 10.1 m above the stylobate |
| Steps | Three steps of c. 0.35 m; treads c. 0.37 m | |
| Roof edge | Upright ornaments along the sloping gable edges and a tall decorated gutter wall along the flanks | The "canopy" roof; see `Research/figures/mertens-p218-abb362-365-tavole-palatine.png` |

Plan and both elevations are on one page of the book, which makes this temple the best-documented building of the project.

### Measured here from the survey data

Run with `scripts/las_summary.py`, `scripts/las_temple_axes.py` and `scripts/las_column_spacing.py`. Details in [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md).

| Measurement | Value | Compare |
|---|---|---|
| Long axis bearing | 95.6–95.9° from grid north, about 97° from true north | The temple faces about 7° south of due east. `[QUACMA2]` calls it "perfectly oriented east–west", which is looser. |
| Flank column spacing, north row | 2.93 m (mean over eight clear shafts) | Published 2.90–2.94 m. Agrees. |
| Distance between the two architrave centre-lines | 14.7 m | `[MERTENS]` gives 14.78 m between the column axes. Agrees to under 0.1 m. |
| Top of architrave | c. 66.0 m ellipsoidal; highest point 66.35 m | About 6.3–6.65 m above the surrounding ground (59.7 m). The drawing gives 6.1 m from stylobate to top of architrave (5.22 m column plus c. 0.85 m), so today's ground at the survey's low points lies a little below the stylobate, as expected with the steps exposed. |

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

**Land division.** Parallel division lines, first seen in air photographs, lie 195–240 m apart and can be followed up to about 14 km inland. Several systems with slightly different bearings overlie one another. Excavation shows that they are drainage canals cut deep into the ground, 3.50–4 m wide and 200–215 m apart, most of them running down the slope; they both drained the land and marked the plots, which measure 13–26 hectares in the best-studied sector. `[MERTENS]` has the division begin in the last quarter of the 6th century, about twenty years after the city's own layout, and be carried out mainly in the first half of the 5th; a firm link between roads and graves at Pantanello is secure only from about 475 (pp. 160–161, 332–333). `[CONTE]` p. 47 dates it from the mid-5th century. For c. 500 a few first lines near the city are defensible; a full grid is not.

**More on the sanctuaries from `[MERTENS]`.** San Biagio is the oldest rural sanctuary, going back to the foundation of the city, sacred to Zeus Aglaios and Artemis; its first small temple, of c. 630, carried the earliest figured architectural frieze in southern Italy; roof terracottas show building work in the later 6th century; a large column fragment from the Venella valley hints at a bigger temple inland (pp. 47, 92, 163).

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
| 1 | Temple C I size | 9.30 × 7.30 m `[CONTE]`; 9.30 × 6.40 m `[PERSEUS-C]`; "2.60 × 3 m" `[SASSU]` | The Sassu figure cannot be a 9 m building and is probably a slip. **Still open:** `[MERTENS]` pp. 92–93 describes the building but prints no dimensions. |
| 2 | Temple C I date | 580–570 `[CONTE]`; c. 600 `[PERSEUS-C]`; park label "610–470" `[MAN]` | Either way it stands in 500. No effect on the scene. |
| 3 | Temple C II date | from 480; second quarter of the 5th; 500–475 | Keep switchable, as the brief says. |
| 4 | Temple A II size | 20.55 × 49.82 m `[CONTE]`; stylobate c. 20.50 × 50.00 m `[PERSEUS-A]`; "23 × 46 m" `[SASSU]` | Sassu repeats the A I figure. **Settled:** `[MERTENS]` p. 151 gives the stylobate as 20.55 × 49.82 m. |
| 5 | Temple A II start date | c. 540 everywhere, but the Perseus history text says "middle of the fifth century" | A typo for sixth. |
| 6 | Temple B II interior | Perseus: deep porch with five columns across and two on the flanks, three columns between antae, an inner room behind a row of four columns. Sassu: four-column porch, main room with a central row of columns, rear porch. | **Mostly settled** by `[MERTENS]` p. 151 and Abb. 260 b: a porch of free-standing columns, a shallow anteroom, a main room with a central row of columns, a closed rear room. Sassu's "rear porch" is the closed rear room. One point is left: the text calls the porch tetrastyle (four columns), the drawing shows five across with one more behind each end, which is what Perseus describes. Model the drawing and label the porch inferred. |
| 7 | Temple B II column count | 7 × 15 `[SASSU]`; "7 × 15?" `[PERSEUS-B]` | `[MERTENS]` p. 152 states 7 × 15 without a question mark. It is still a reconstruction from foundations. |
| 8 | Temple D size and date | Three sizes and four dates (section 6) | Not in the default scene. |
| 9 | Dedications of A and B | Hera/Apollo `[MAN]`, `[MERTENS]` p. 153; Apollo/Hera `[PERSEUS]`; Apollo as the primary cult of the whole sanctuary `[SASSU]` | Mertens in 2006 reverses the older naming on the evidence of votives and inscriptions, so A = Hera and B = Apollo is the excavator's current view. Keep the letters as identifiers and give that attribution in the labels. |
| 10 | Ekklesiasterion central rectangle | 12.80 × 19.05 m `[PERSEUS-EKK]`; 12.80 × 19.50 m `[CONTE]`; "12–14 × 18–20 m" for the earlier phase | **Settled:** 12.80 × 19.05 m (`[MERTENS]` p. 334). The thesis transposed two digits. |
| 11 | Ekklesiasterion phase names | `[CONTE]` calls the mid-6th building phase I and the stone one phase II. `[PERSEUS-EKK]` calls them II and III, with Ia for the earlier bank. | Name phases by date in the asset register, not by number. |
| 12 | Tavole Palatine stylobate | 16.06 × 33.30 m `[PERSEUS-TP]`; 16.13 × 33.24 m `[CONTE]`, `[MERTENS]` p. 217 | Use 16.13 × 33.24 m, Mertens's own figure, which fits his axis dimensions of 14.78 × 31.895 m. |
| 13 | Tavole Palatine rear room | Inner room (adyton) in `[CONTE]`, `[PERSEUS-TP]`, `[QUACMA2]`. The on-site panel drawing labels an "opistodomo" open to the rear. | **Settled:** `[MERTENS]` p. 217 describes three rooms one behind the other, and his plan (Abb. 362) draws the rear room closed to the west. |
| 14 | Tavole Palatine distance | "c. 3 km", "c. 3.5 km"; 3.6 km between the coordinate anchors | Use the coordinates. |
| 15 | Harbour | Santa Pelagina (north); Basento mouth; "Porto" at the south-east on Mertens's plan | Uncertainty zone. |
| 16 | Plateia A width | 18.10 m in the text of `[CONTE]`; 14.2 m as drawn on the 560–510 plan (16.6 m if measured from the sanctuary wall) | The text and the drawing measure different edges, or the drawing is schematic. `[MERTENS]` prints no width for Plateia A, but his 1:2000 plan (Abb. 270) scales to roughly 16–18 m, read by eye from a photographed page. That favours 18.10 m. Use 18.10 m. |
| 17 | Orientation of the older buildings | "East–west" in the written sources; 110–118° from true north as mapped and as drawn | Model them at the measured bearing, not due east. |
| 18 | Whole-city plan scale | The 500 m scale bar on Mertens's plan as reproduced gives distances 4–7% longer than the street offsets stated in the text | The bar is complete in the original (`[MERTENS]` Abb. 276, 1:15,000), yet distances read against it in the photographed copy still come out 3–9% longer than the stated offsets. The plan is small and schematic. Keep calibrating it on the stated offsets. |
| 19 | Was c. 500 a crisis? | Crisis 510–480, with farms falling from 64 to 14 (`[CONTE]`, after Carter–Prieto 2011 and De Stefano 2020). `[MERTENS]`: prosperity through the first half of the 5th century, crisis from about 450. | Not settled here; the survey volume has not been read. The later publications probably supersede Mertens on this. Keep the flooding switchable (section 1). |
| 20 | Date of the rural land division | Begun in the last quarter of the 6th century, mainly first half of the 5th `[MERTENS]`; from the mid-5th century `[CONTE]` | Off by default at c. 500. |
| 21 | Temple A II front column spacing | 2.64 m `[MERTENS]`; c. 2.62 m `[PERSEUS-A]` | Use 2.64 m with Mertens's stylobate. |
| 22 | Temple B I dimensions | Stylobate c. 19.85 × 38.30 m `[MERTENS]`; foundations 19.85 × 38.40 m `[PERSEUS-B]` | The same footprint named two ways, 10 cm apart. Mertens's sentence on B II also prints "width" for the 38.30 m length. Use 19.85 × 38.30 m and call it the stylobate. |
| 23 | Monumental chamber tombs at Crucinia | First half of the 6th century `[CONTE]`; c. 530 `[MERTENS]` p. 163 | Possibly two groups of tombs. Does not affect the c. 500 scene. |
| 24 | Oracle precinct on the agora | Early 5th century `[MERTENS]` p. 154; mid-5th century `[CONTE]` p. 47 | After the snapshot either way. |
| 25 | Assembly-building seat access | Six radiating stairways `[CONTE]`; three stone ramps on each side `[MERTENS]` p. 335 | The same six, described two ways. Stone phase only. |
| 26 | Position of Plateia II | 103 m west of Plateia III `[MERTENS]` p. 159; about 118 m on the whole-city plan; a street 131–136 m west of Plateia III on the 560–510 plan | If the 103 m is measured between the facing edges of the two streets, the centres are 120.5 m apart, which agrees with the whole-city plan. The 560–510 plan then draws its street about 10 m too far west, or draws a different lane. Use 120.5 m; off by default. |

**Slips noticed in `[CONTE]`** (reasons to check it against its sources): terrace heights given as "20–25 km"; the Crucinia excavation area as "5, 180 ettari"; San Biagio placed "south-west" and Cozzo Presepe "north-east" of the city, which do not match their positions inland up the river valleys; one Pausanias reference printed two ways.

---

## 13. What is still missing

Ordered by how much each one blocks the build.

1. **The detailed excavation reports behind Mertens 2006.** The book is now in hand and has been read (see `[MERTENS]` in [SOURCES.md](SOURCES.md)). It is a synthesis: it prints plans and reconstructed elevations but few member dimensions. Those are in *Metaponto I* (1980) for temples A and B, in Mertens's 1993 study of the old Hera temple at Paestum for the roofs, and in his 1982 and 1985 articles for the assembly building and the plan of the civic centre.
2. **De Stefano 2020**, *Archeologia Classica* 71, pp. 1–40. The Sapienza repository copy is access-restricted and the Academia.edu copy needs a login. The figures 4–7 are the phase plans reproduced at small size in `[CONTE]`.
3. **An orthophoto of the urban park.** The street-grid bearing and a first registration of the 560–510 plan are now in [PLAN-REGISTRATION.md](PLAN-REGISTRATION.md), at map-tracing accuracy. An orthophoto would tighten them.
4. **Elevations.** Partly filled. Temple A II and the Tavole Palatine temple now have heights scaled off Mertens's reconstruction drawings (sections 6 and 9), good to about 5%. Temple B II has a drawing of how its half-column wall was built up (Abb. 265) and an entablature section (Abb. 259 b), but no full elevation and no column height. Temple C I has no elevation at all. Printed heights are still wanted for every urban temple.
5. **Roof terracottas** of the urban temples before the early-5th-century renewal. The types, their colours and the akroteria of Temple B are now described (section 6). Sizes of the pieces are not. `[GIACCONE]` covers Tavole Palatine and has been downloaded but only its abstract was read.
6. **Mertens and De Siena 1982**, the assembly-building excavation report (*Bollettino d'Arte*), for sections of the banks and retaining wall.
7. **Carter and Prieto 2011**, *The Chora of Metaponto 3*, for site-by-site countryside data, and the 1:28,000 main map that accompanies `[GIOIA]` (a supplement that was not in the repository copy).
8. **House plans** of the late Archaic period. Nothing usable is in hand.
9. **Terrain.** No elevation model has been collected. The Tavole Palatine point cloud gives one height datum (ground at 59.7 m ellipsoidal).
10. **Ancient texts** in section 11 marked "from memory".

---

## 14. Related documents

| Document | Contents |
|---|---|
| [MASTERPLAN.md](MASTERPLAN.md) | The master plan of the civic centre and the 3D blockout built from it |
| [TEMPLE-A2.md](TEMPLE-A2.md) | Temple A II modelled in detail, with the basis of each part |
| [RECONSTRUCTION.md](RECONSTRUCTION.md) | What this material is enough to reconstruct, area by area, and what blocks the rest |
| [PLAN-REGISTRATION.md](PLAN-REGISTRATION.md) | Measurements taken off the two plans in `[CONTE]`: street-grid bearing, building positions in metres and coordinates, and how well the plans hold up |
| [SOURCES.md](SOURCES.md) | Source register: IDs, citations, links, how much of each was read, reuse terms, and what could not be obtained |
| [TAVOLE-PALATINE-SURVEY.md](TAVOLE-PALATINE-SURVEY.md) | The UAV survey: contents, coordinate system, measurements, limits |
| [measurements.csv](measurements.csv) | Every dimension above as one row per value, with source and confidence |
| [METAPONTION-BRIEF.md](../../METAPONTION-BRIEF.md) | The production brief |
