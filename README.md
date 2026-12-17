# Metapontion Alive

A project to build a walkable, historically defensible 3D model of the Greek colony of Metapontion (Latin Metapontum; modern Metaponto, Basilicata) as it stood around 500 BCE. It follows [Lagina Alive](https://github.com/fciannella/lagina-alive), which did the same for the sanctuary of Hekate at Lagina.

**Status, 17 December 2026: research phase.** The repository holds the facts gathered so far and an assessment of what they are enough to build. No geometry has been built yet.

## Start here

| Document | What it answers |
|---|---|
| [docs/metapontion/FINDINGS.md](docs/metapontion/FINDINGS.md) | What stood at c. 500 BCE, how big it was, and which source says so. Includes the 15 places where sources disagree and the list of what is still missing. |
| [docs/metapontion/RECONSTRUCTION.md](docs/metapontion/RECONSTRUCTION.md) | What can be reconstructed now, area by area, and what blocks the rest. |
| [docs/metapontion/SOURCES.md](docs/metapontion/SOURCES.md) | The documentation available: 17 open-access items (papers, a thesis, database records, site pages) and one open survey dataset, how much of each was read, reuse terms, and what could not be obtained. |
| [docs/metapontion/TAVOLE-PALATINE-SURVEY.md](docs/metapontion/TAVOLE-PALATINE-SURVEY.md) | The drone survey of the Temple of Hera at Tavole Palatine: contents, measurements, limits. |
| [docs/metapontion/measurements.csv](docs/metapontion/measurements.csv) | 72 dimensions, one per row, each with source, page and confidence. |
| [METAPONTION-BRIEF.md](METAPONTION-BRIEF.md) | The production brief: objective, source list, asset brief by district, acceptance criteria. |

## The picture so far

**What stood around 500 BCE.** Two wide main streets crossing at the edge of the agora (Plateia A, 18.10 m; Plateia III, 22 m). A sanctuary with two large Doric temples (A II and B II), a small older shrine (C I), their altars and a field of rough votive stones. A circular assembly building 62 m across, made of earth banks. A potters' quarter. A boundary wall on the west and north sides only. About three and a half kilometres to the north, the Temple of Hera at Tavole Palatine, newly built.

**What had not been built yet.** The Ionic Temple D, the theatre, the stoas, the Roman fort, and the full ring of walls all come later and stay out of the default scene.

**The moment.** The decades 510–480 were a crisis. The water table rose, the town flooded, and farm sites in the countryside fell from 64 to 14. The scene is a crowded, waterlogged town in a thinned-out countryside.

**What can be built now.** The Tavole Palatine temple can be reconstructed fully: its dimensions are published and there is a drone survey to check them against. The civic centre can be blocked out to plan accuracy. The rest of the city can only be massing, mainly because the standard publication of the site (Mertens 2006) is not open access and has not been read yet.

## How far to trust it

- Every number carries its source. Where sources disagree, both values are given and nothing is averaged.
- Most urban dimensions come from a master's thesis that compiles the primary publications. They are working values until checked against the originals.
- Published figures for the Tavole Palatine temple were checked against the survey point cloud and agree: column spacing on the flank measures 2.93 m, against a published 2.90–2.94 m.
- No archaeologist has reviewed this yet. The brief requires that before anything is presented as a reconstruction.
- Nothing is identified as the house, school or tomb of Pythagoras. The tradition that he died at Metapontion is literary; the archaeology does not locate it.

## What is not in this repository

The source papers, the page renders made from them, and the 3.4 GB survey dataset are not committed. The papers and their drawings belong to their authors and publishers, and the dataset is too large. To rebuild the local working folders:

```
scripts/fetch_sources.sh     # downloads the open-access sources into Research/sources/
scripts/render_figures.sh    # renders the plan pages into Research/figures/
```

Both need `curl` and poppler (`pdftotext`, `pdftoppm`). The survey dataset is a manual download; see the survey document. `Research/` and `data/` are ignored by git.

## Scripts

| Script | Purpose |
|---|---|
| `scripts/fetch_sources.sh` | Download the sources and extract their text |
| `scripts/render_figures.sh` | Render the cited plan and reconstruction pages |
| `scripts/las_summary.py` | Print a point cloud's header, coordinate system and height histogram |
| `scripts/las_temple_axes.py` | Fit the two standing colonnades: bearing, length, spacing, heights |
| `scripts/las_column_spacing.py` | Count the column shafts in each row and measure their spacing |
| `scripts/html_text.py` | Strip a saved web page to its visible text |

The Python scripts use only the standard library.

## Credits

The Tavole Palatine survey is by Massimiliano Pepe, Vincenzo Saverio Alfio, Domenica Costantino and Daniele Scaringi (Politecnico di Bari): "Data for 3D reconstruction and Point Cloud classification using Machine Learning in Cultural Heritage environment", Mendeley Data, v1, 2022, [doi:10.17632/ydpn8xnx24.1](https://doi.org/10.17632/ydpn8xnx24.1), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The measurements in this repository are derived from it.

All other sources are cited in [SOURCES.md](docs/metapontion/SOURCES.md).
