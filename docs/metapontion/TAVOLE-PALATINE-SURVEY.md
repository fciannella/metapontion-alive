# Tavole Palatine UAV survey (Temple of Hera)

The one Metapontine monument that still stands has an open, survey-grade drone record. This document describes that dataset and what was measured from it. Inspected 17 December 2026.

**The data is not in this repository** (3.4 GB). Download the zip from [Mendeley Data](https://data.mendeley.com/datasets/ydpn8xnx24/1) and extract it so that the files sit in `data/tavole-palatine-uav-mendeley/ydpn8xnx24-1/`. The `data/` folder is ignored by git.

## What it is

**Dataset:** "Data for 3D reconstruction and Point Cloud classification using Machine Learning in Cultural Heritage environment", Mendeley Data, version 1, published 21 January 2022.
**Authors:** Massimiliano Pepe, Vincenzo Saverio Alfio, Domenica Costantino, Daniele Scaringi (Politecnico di Bari).
**DOI:** 10.17632/ydpn8xnx24.1
**Licence:** Creative Commons Attribution 4.0 (CC BY 4.0). Credit the authors, link the licence, and say if you changed the data.

The dataset was made to test machine-learning classification of point clouds. It happens to be a survey-grade record of the one Metapontine monument that still stands.

## Contents of `ydpn8xnx24-1/`

| Folder | Contents |
|---|---|
| `UAV Images/` | 57 TIFF photographs, 5464 × 3640 pixels, about 60 MB each (3.4 GB). Camera model L1D-20c. EXIF date 1 February 2020. GPS position in each file; recorded altitudes 50–61 m. A mix of straight-down and oblique views. |
| `Point Cloud/Temple of Hera.las` | 973,125 points with colour. LAS 1.2, point format 2, written by PDAL 2.1.0 in 2021. No classification stored (every point is class 0). |
| `GNSS Survey/Topographic Survey.txt` | Eight ground control points (IDs 101–108): easting, northing, ellipsoidal height. |
| `Point Cloud Classification/` | `Box_Training.txt` (40,105 rows), `Box_Evaluation.txt` (61,514), `Box_Test.txt` (198,988): x, y, z plus eight geometric features and a label. `Features_Index.txt` lists the feature columns. |
| `Figures/` | Three figures from the authors: the site on a map, the point cloud, the classes. |

## Coordinate system

WGS 84 / UTM zone 33N (EPSG:32633), read from the LAS header. Heights are ellipsoidal, not above sea level. Grid north is 1.18° east of true north here.

| Extent of the point cloud | Min | Max | Span |
|---|---|---|---|
| Easting | 654122.385 | 654153.362 | 30.98 m |
| Northing | 4475503.990 | 4475535.370 | 31.38 m |
| Height | 54.941 | 66.351 | 11.41 m |

## Measured from the point cloud

| Measurement | Value | Published value |
|---|---|---|
| Centre between the two colonnades | 654137.3 E, 4475521.5 N = 40.416054 N, 16.816764 E | |
| Long axis bearing | 95.6–95.9° grid, about 97° true | "east–west" |
| Flank column spacing, north row | 2.93 m | 2.90–2.94 m |
| Flank column spacing, south row | 3.00 m over five shafts (coarse, 0.5 m bins) | 2.90–2.94 m |
| Distance between architrave centre-lines | 14.7 m | 15.0 m (stylobate width 16.06 m less a column diameter of 1.06 m) |
| Surrounding ground (most common height) | 59.7 m | |
| Top of architrave | 66.0 m median, 66.35 m highest | |
| Height of remains above ground | 6.3 m median, 6.65 m highest | Column 5.21 m plus steps and architrave |

The published figures are from the Perseus record and the Conte thesis; see [SOURCES.md](SOURCES.md).

## Limits

- **The point cloud is cropped.** It covers a box of about 31 × 31 m and includes only nine of the ten standing north columns. The temple platform is 35.7 m long, so one end is missing. Do not treat it as a complete scan.
- **The photographs do cover the whole temple** and its surroundings. A complete textured mesh could be made by running them through photogrammetry software with the eight control points. This has not been done.
- The spacing figures come from counting shaft positions in 0.5 m bins, which is good to a few centimetres on the mean of the north row and coarser on the short south row.
- The site today includes modern consolidation and fittings (the photographs show what look like floodlights set into the ground along the platform). The survey records the monument as it stands now, not as excavated.

## Reproducing the numbers

Run from the project root. The `-I` flag keeps Python from loading anything out of the data folder.

```
python3 -I scripts/las_summary.py "data/tavole-palatine-uav-mendeley/ydpn8xnx24-1/Point Cloud/Temple of Hera.las" 5
python3 -I scripts/las_temple_axes.py "data/tavole-palatine-uav-mendeley/ydpn8xnx24-1/Point Cloud/Temple of Hera.las" 65.6
python3 -I scripts/las_column_spacing.py "data/tavole-palatine-uav-mendeley/ydpn8xnx24-1/Point Cloud/Temple of Hera.las"
```

The first prints the header, coordinate system and a height histogram. The second fits a line to each colonnade's architrave and prints bearing, length, spacing and heights. The third counts the column shafts in each row and prints their mean spacing. All use only the Python standard library.
