# Metapontion · What the park plans tell us

[Read the 7:30 episode proposal](metapontion-v05.md) · [See the current film script](metapontion-v04.md) · [Open the project master plan](../../../metapontion/MASTERPLAN.md)

**Field check · 28 December 2026 · Working date 510–490 BCE**

**Keep the street grid and temple positions. Correct the way the film shows them.** The site plan supports two parallel temples, a smaller sanctuary building to their south, separate altars, a broad approach and an offset assembly space across the road. It gives us no reason to put a row of houses between the altars and the agora.

![Plan comparison with approximate coordinates read from the park board](metapontion-board-check.svg)

The green shapes come from our project. The crosses show approximate readings from a photograph of the park plan. Hera is the anchor, so it has no cross. The theatre cross marks an area reused in a later period. It cannot locate the exact centre of the earlier circle.

## Two boards, two questions

**Photo 8 · “Metaponto Parco Archeologico dell’Area Urbana”.** Use the large plan for relationships between buildings. The smaller *Planimetria ricostruita* helps identify the sanctuary, the approach and the theatre. The plan combines remains of different dates. The red *voi siete qui* locates the sign on that diagram. It gives no camera bearing for the other photographs.

**Photo 9 · “Ricostruzione volumetrica delle principali fasi di sviluppo del Santuario e congiunzione dell’Agorà”.** Use the four views to choose which buildings belong in the same scene. Their perspective makes them unsuitable for measuring distances.

| Park panel | Period shown | Decision for this walk |
|---|---|---|
| I · upper left | Foundation in the later seventh century to the middle of the sixth BCE | Useful for understanding the earlier open precinct. |
| II · upper right | Second half of the sixth century BCE | Primary visual reference for the two large temples, the smaller building and the circular gathering place. |
| III · lower left | Beginning to middle of the fifth century BCE | Our date straddles the change. Check each addition separately. Keep the early small C shrine. Leave out the later enlargement and Ionic Temple D, dated around 480–470 BCE. |
| IV · lower right | Second half of the fourth to the third century BCE | The semicircular theatre belongs here. Retain the earlier circular earth bank in the film. |

The museum’s [chronology](https://man-metaponto.cultura.gov.it/03.html), [Athenaion](https://man-metaponto.cultura.gov.it/02-03.html), [Ionic temple](https://man-metaponto.cultura.gov.it/02-04.html) and [assembly history](https://man-metaponto.cultura.gov.it/02-05.html) help separate the phases. The visible theatre remains in photos 5 and 7 are a useful scale reference for a visitor today.

## Where the landmarks fall

The model uses metres. Hera is at (0, 0). Positive X runs along the temple axes towards the altars at 125° true. Positive Y runs along Plateia III at 35° true. We estimated the board positions from the photograph, rounded to whole metres to make the comparison readable. **The digits describe a fit to a printed drawing. They are not excavation measurements.**

| Landmark | Project coordinates | Approximate board reading | What follows |
|---|---:|---:|---|
| Hera · A II | (0, 0) | Anchor | We used this footprint to set scale and angle. Its absolute position and compass bearing cannot be tested this way. |
| Apollo · B II | (3.3, 28.7) | (3, 30) | Parallel and slightly staggered. One temple does not face the other. |
| C area | (−7.4, −27.4) | (−8, −28) | The area agrees. The larger footprint on the composite plan would exaggerate early C I. |
| Altar A | (60.9, 0.4) | (58, −2) | Freestanding and slightly skewed. Keep ground between the steps and the altar. |
| Altar B | (55.9, 31.3) | (54, 31) | A plausible location. Its reconstruction relies on a robbed trench. Depth and elevation remain uncertain. |
| Plateia III | X 125.6–147.6 | Band roughly X 124–150 | The middle of the corridor agrees near X 137. Printed edges are too ambiguous to settle a width dispute. Keep the model’s 22 m. |
| Assembly | (193.5, 100.3) | Later theatre area near (199, 98) | Consistent at district scale. The overlay cannot test an exact centre or diameter across phases. |

### What we checked in the actual 3D file

The saved Blender scene was opened read-only and its world-space mesh bounds compared with [the layout](../../../../Config/MetapontionLayout.json). The centres of the A II and B II stone meshes, C I base, both main altars and the assembly ring agree with the coordinates above. The Plateia III mesh is 22 m wide at X 136.6. The assembly ring spans 62 m on both axes. These are checks on the transfer from data into the scene. The model and the JSON share a source.

- **Hera.** The [park guide](https://man-metaponto.cultura.gov.it/02-01.html) describes an elongated 8 × 17 colonnade and a double row at the front. That open rhythm should make Hera recognisable from the side.
- **Apollo.** The [park guide](https://man-metaponto.cultura.gov.it/02-02.html) describes the completed phase with a continuous wall and half-columns. The [Blender construction](../../../../scripts/build_blockout.py#L352-L405) already closes the flanks and rear while freeing the columns towards the front. Preserve these shadows when translating the model into the final image.
- **Assembly.** The [park guide](https://man-metaponto.cultura.gov.it/02-05.html) gives 62 m, a retaining wall, earth banks, two entrances and a rectangular centre. Its estimated capacity is about 8,000. The project parameter is 7,500. Say “thousands” and show the entrances in use. The circle is one building within the agora.
- **Southern edge.** Our model uses a street corridor and a partly inferred wall extension. The [plan notes](../../../metapontion/PLAN-REGISTRATION.md) and [model](../../../../Config/MetapontionLayout.json) distinguish the route from the later built street. Leave the eastern view open. Do not copy every line or boundary marker on the combined plan into 500 BCE.

## What changes on screen

These times refer to [cut IV](metapontion-v04.md). Proposed times are in the [new plan](metapontion-v05.md).

| Existing shot | Check | Direction for cut V |
|---|---|---|
| 00:51–01:11 · coastal map | Basento on the near side, Bradano beyond town and sea to screen right work for this viewing direction. Neither park board establishes the river mouths, landing or beach. | Keep the orientation. Replace the apparent measuring bracket with a shaded range and a plain uncertainty label. |
| 01:54–02:19 · civic aerial and map | The assembly stays on the right of the approach. In the moving view, the bank reads as a small isolated ring. The model already has the correct diameter. | Reproject from the same camera. Let people pass through both gaps so the scale is visible. Keep temporary sellers off the sacred forecourt. |
| 02:19–02:46 · sanctuary | Two fronts are possible beyond the altars. From directly beside one temple we see the long side of its neighbour. | Keep the frontal establishing view. Show the turn and hold the contrasting flanks long enough to read them. Retain the smaller C I and the open ground. |
| 04:45–05:00 · Gulf pullback | The two temples look too much alike. The road and empty forecourt are hard to distinguish. The sea reveal still works. | Keep the inland-to-sea move. Match the roof footprints and altar spacing to the 3D projection. Preserve Apollo’s solid side and give the street a continuous surface. Recheck the centre and two openings of the bank. |

**Does the map flip?** I checked the projection records at source samples 0, 100 and 210 of the civic map sequence. From left to right, Hera’s marker stays at 16–17% of picture width, the altar at 32–34% and the assembly at 61–71%. The coast map also keeps the temple left of the assembly as both come into view. The camera turns for the finale. Do not copy the screen order of the rivers from one camera to another.

**One coast for both shots.** The current map terrain starts with a shoreline around model X 751 m, varied along its course. Its distance graphic uses X 415 and X 740 at Y −180. The closing aerial’s planning scene uses a flat sea edge at X 780. These are different artistic approximations. The graphic’s 325 m gap is an illustration. The ancient beach distance remains uncertain. Use one provisional shoreline curve and one uncertainty band for both views. The final camera looks approximately east at 93°. In that composition the river on the left represents the Bradano. The Basento landing is outside the frame to the south.

**A present-day match.** Photos 1–3 give the colour of the water, the low sand ridges and the scale of scrub. Photos 4–7 give the flat horizon and apparent distances at eye level. Use photo 6 as the wide reference. Test where the theatre edge and a second identified foundation project before promising a matched transition. Keep the modern trees, fence, access stairs and metal profiles in the present.

## How to repeat the board check

<details>
<summary>Photo readings, assumptions and limits</summary>

The original photographs stay private. The measurements below refer to the 960 × 1280 copy of photo 8, with the origin at top left. The park board is oblique, cracked and divided by a seam. The upper plan was read on its own. We did not combine scales from different panels.

The following points were picked by eye, in pixels. Four-point groups follow the visible outline clockwise. For the two road edges we averaged the ends of each picked segment. The theatre pick is only a locator.

| Feature | Pixel picks |
|---|---|
| A II | (252,283) (348,321) (329,365) (235,326) |
| B II | (293,235) (361,262) (351,301) (277,273) |
| C area | (227,351) (286,362) (280,389) (226,381) |
| Altar A | (396,347) (407,351) (398,393) (384,391) |
| Altar B | (413,282) (424,285) (415,324) (406,320) |
| Road edges | (615,194) to (483,517) and (677,185) to (532,544) |
| Later theatre area | (760,278) |

Approximate the lean of the middle seam and convergence of the printed horizontal rules. For each pixel (x,y) take dx = x − 291 and dy = y − 324. Set p = 0.00015 per pixel. Compute u = (dx + 0.026 dy) / (1 + p dx) and v = (dy + 276 p dx) / (1 + p dx). Average the transformed points per feature.

Call the transformed A corners a, b, c, d. Subtract their mean from every centre, then solve in the two basis vectors (b + c − a − d) / 105 and (a + b − c − d) / 45.4. This assumes the drawn outline represents the 52.5 × 22.7 m **foundations** of A II. Using the smaller platform would change the scale.

As a sensitivity check, varying p from 0.00010 to 0.00020 moves the inferred theatre X from roughly 204 to 195 m. The nearby B centre stays close to (3, 30). Picking different edges, camera distortion, errors in the printed drawing and the unknown joint between panels add further uncertainty. This check is useful for detecting reversals, misplaced streets and mixing of periods. It does not warrant moving the registered plan a few metres.

The [project source snapshot](https://github.com/fciannella/metapontion-alive/blob/b3319004e006c41a6a41017599d3d4ceb65493ad/Config/MetapontionLayout.json) matched the local set record and layout. SHA-256 `7479455462e55e67c64a196c16b224f61206c7fab4b20407bafdff4ada526e72`.

</details>

## Decision for the next board review

Place the outgoing shot, the projected 3D view and the proposed next image side by side. Record the camera position, bearing, lens, horizon and light, then check the same landmarks at the start and end of the move. If the temple walls, altar spacing, road or bank drift, hold that shot. Keep the map and the 3D file unchanged until stronger evidence supports a change.
