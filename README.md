# Metapontion Alive

A project to build a walkable, historically defensible 3D model of the Greek colony of Metapontion (Latin Metapontum; modern Metaponto, Basilicata) as it stood around 500 BCE. It follows [Lagina Alive](https://github.com/fciannella/lagina-alive), which did the same for the sanctuary of Hekate at Lagina.

**Status, 17 December 2026: first geometry.** The repository holds the facts gathered so far, a master plan of the civic centre generated from them, a 3D blockout generated from the plan, and a first detailed model of Temple A II. No archaeologist has reviewed any of it.

![Blockout of the civic centre, c. 500 BCE](docs/metapontion/blockout/01-civic-centre-aerial.jpg)

*The sanctuary (left), Plateia III and the agora with the assembly building (right), seen from the south-east. Massing only, apart from Temple A II; the houses are illustrative.*

## Start here

| Document | What it answers |
|---|---|
| [docs/metapontion/FINDINGS.md](docs/metapontion/FINDINGS.md) | What stood at c. 500 BCE, how big it was, and which source says so. Includes the 26 places where sources disagree, with the ones now settled marked, and the list of what is still missing. |
| [docs/metapontion/MASTERPLAN.md](docs/metapontion/MASTERPLAN.md) | The master plan and the 3D blockout: what is in them, how each part is placed, which choices were made, and how to rebuild them. |
| [docs/metapontion/TEMPLE-A2.md](docs/metapontion/TEMPLE-A2.md) | Temple A II modelled in detail: what it shows, what each part rests on, what is assumed. |
| [docs/metapontion/RECONSTRUCTION.md](docs/metapontion/RECONSTRUCTION.md) | What can be reconstructed now, area by area, and what blocks the rest. |
| [docs/metapontion/PLAN-REGISTRATION.md](docs/metapontion/PLAN-REGISTRATION.md) | Measurements taken off the published plans: street-grid bearing, building positions in metres and coordinates. |
| [docs/metapontion/SOURCES.md](docs/metapontion/SOURCES.md) | The documentation available: the standard publication of the site (Mertens 2006, read from a scan that is not redistributed here), 17 open-access items (papers, a thesis, database records, site pages) and one open survey dataset, how much of each was read, reuse terms, and what could not be obtained. |
| [docs/metapontion/TAVOLE-PALATINE-SURVEY.md](docs/metapontion/TAVOLE-PALATINE-SURVEY.md) | The drone survey of the Temple of Hera at Tavole Palatine: contents, measurements, limits. |
| [docs/metapontion/measurements.csv](docs/metapontion/measurements.csv) | 148 dimensions and positions, one per row, each with source, page and confidence. |
| [METAPONTION-BRIEF.md](METAPONTION-BRIEF.md) | The production brief: objective, source list, asset brief by district, acceptance criteria. |

## The picture so far

**What stood around 500 BCE.** Two wide main streets crossing at the edge of the agora (Plateia A, 18.10 m; Plateia III, 22 m). A sanctuary with two large Doric temples (A II and B II), a small older shrine (C I), their altars and a field of rough votive stones. A circular assembly building 62 m across, made of earth banks. A potters' quarter. A boundary wall on the west and north sides only. About three and a half kilometres to the north, the Temple of Hera at Tavole Palatine, newly built.

**What had not been built yet.** The Ionic Temple D, the theatre, the stoas, the Roman fort, and the full ring of walls all come later and stay out of the default scene.

**The moment.** On the reading of the 2011 countryside survey, the decades 510–480 were a crisis: the water table rose, the town flooded, and farm sites fell from 64 to 14. That gives a crowded, waterlogged town in a thinned-out countryside. Mertens (2006) instead describes prosperity until about 450 and puts the crisis after it. The disagreement is recorded, not resolved, so the flooding is a switchable layer.

**What can be built now.** The Tavole Palatine temple can be reconstructed fully: its dimensions are published, Mertens's elevations give its proportions, and there is a drone survey to check them against. Urban Temple A II can be reconstructed to the level of Mertens's drawings, with heights scaled off them. The assembly building is an earthwork with few unknowns. The rest of the civic centre can be blocked out to plan accuracy, and the housing can only be massing: the blocks visible today are a rebuilding of the late 4th century, and no house plans of c. 500 are known.

## How far to trust it

- Every number carries its source. Where sources disagree, both values are given and nothing is averaged.
- The urban dimensions were first taken from a master's thesis that compiles the primary publications, and have now been checked against Mertens 2006. That settled four of the logged disagreements outright, narrowed four more, and added seven new ones.
- Heights for Temple A II and for the Tavole Palatine entablature are scaled off Mertens's reconstruction drawings, not printed figures. They are good to about 5% and are labelled "as drawn".
- Published figures for the Tavole Palatine temple were checked against the survey point cloud and agree: column spacing on the flank measures 2.93 m, against a published 2.90–2.94 m.
- No archaeologist has reviewed this yet. The brief requires that before anything is presented as a reconstruction.
- Nothing is identified as the house, school or tomb of Pythagoras. The tradition that he died at Metapontion is literary; the archaeology does not locate it.

## What is not in this repository

The source papers, the page renders made from them, and the 3.4 GB survey dataset are not committed. The papers and their drawings belong to their authors and publishers, and the dataset is too large. To rebuild the local working folders:

```
scripts/fetch_sources.sh     # downloads the open-access sources into Research/sources/
scripts/render_figures.sh    # renders the plan pages into Research/figures/
```

Both need `curl` and poppler (`pdftotext`, `pdftoppm`). The survey dataset is a manual download; see the survey document. Mertens 2006 is not open access and is not fetched: if a scan is placed in `Research/sources/` under the name given in the source register, `render_figures.sh` also renders its Metapontum drawings, and `scripts/ocr_pdf.sh` makes it searchable. `Research/` and `data/` are ignored by git.

## Scripts

| Script | Purpose |
|---|---|
| `scripts/fetch_sources.sh` | Download the sources and extract their text |
| `scripts/render_figures.sh` | Render the cited plan and reconstruction pages |
| `scripts/las_summary.py` | Print a point cloud's header, coordinate system and height histogram |
| `scripts/las_temple_axes.py` | Fit the two standing colonnades: bearing, length, spacing, heights |
| `scripts/las_column_spacing.py` | Count the column shafts in each row and measure their spacing |
| `scripts/html_text.py` | Strip a saved web page to its visible text |
| `scripts/plan_grid.py` | Rotate a plan image upright and overlay a labelled pixel grid |
| `scripts/plan_runs.py` | Measure line positions along scan lines of a plan, and fit a circle |
| `scripts/plan_pca.py` | Measure the orientation and size of a drawn feature |
| `scripts/build_masterplan.py` | Generate the master plan: the layout file in metres, the map file and the review drawing |
| `scripts/build_blockout.py` | Build the 3D blockout from the layout file and render the review views (run with Blender) |
| `scripts/build_temple_a2.py` | Build the detailed Temple A II and render its review views (run with Blender) |
| `scripts/ocr_pdf.sh`, `scripts/ocr.swift` | Text-recognise a scanned PDF page by page, keeping the columns apart (German, English, Italian) |

The `las_*`, `html_text` and `build_masterplan` scripts use only the Python standard library. `build_blockout.py` and `build_temple_a2.py` run inside Blender (5.2). The `plan_*` scripts need Pillow and NumPy. The text recognition needs macOS with the Swift compiler.

## Credits

The Tavole Palatine survey is by Massimiliano Pepe, Vincenzo Saverio Alfio, Domenica Costantino and Daniele Scaringi (Politecnico di Bari): "Data for 3D reconstruction and Point Cloud classification using Machine Learning in Cultural Heritage environment", Mendeley Data, v1, 2022, [doi:10.17632/ydpn8xnx24.1](https://doi.org/10.17632/ydpn8xnx24.1), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The measurements in this repository are derived from it.

All other sources are cited in [SOURCES.md](docs/metapontion/SOURCES.md).
