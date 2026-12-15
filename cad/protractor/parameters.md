# Calibration protractor, parameters and history

Onshape document: [(browser link)](https://cad.onshape.com/documents/2776202a32e01fae9f65e325/w/0bb70d469efd7192783a0ca3/e/623efd43d87e673ec6ab2e30?renderMode=0&uiState=6b2163193e5df68ae76e1928)
Current version: v4 (flat, single piece, lightened)
Purpose: a scale that turns with the servo shaft so a camera can read the angle.

## Variables
| Name | Value | Source | Replaced when |
|---|---|---|---|
| R_arc | 80 mm | assumed. Ticks about 7 mm apart at the rim, plate fits the printer | not planned |
| tick_step_deg | 5 deg | assumed. Reading to about 1 deg by eye | not planned |
| major_step_deg | 15 deg | assumed | not planned |
| plate_t | 2.2 mm | chosen to save material (v1 used 3 mm) | W3 tolerance tests |
| boss_d | 7.2 mm | measured the boss of the parts that came with the servo | W3 |
| inner_r | 12 mm | assumed (hub region) | W3 |
| tick_length | 5 mm | assumed | after photos on W01D5 |
| major_tick_length | 8 mm | assumed | after photos on W01D5 |
| tick_width | 0.5 mm | assumed | after photos on W01D5 |
| centre hole | drawn 5.10 mm | measured the servo shaft, then tested | W3 |

## Measured on the printed v4
| What | Designed | Measured |
|---|---|---|
| Centre hole | 5.10 | 4.74 +/- 0.06 mm (readings 4.68 to 4.80) |
| Hole edge to rim | 77.6 | 77.52 +/- 0.10 mm |
| Thin part thickness | 2.2 | 2.32 +/- 0.05 mm |
| Hub thickness | 3.0 | 3.04 to 3.05 mm |
| Weight | | 12 g (scale and slicer agree) |
| Print time | | 1.2 h |
| Ticks | 45 | 45 (43 on the body, 2 at the edges) |

## Print settings that worked for v4
Flat on the plate, no supports, 0.12 mm layers, Inner/Outer wall order, hole compensation +0.04 mm, ironing on top surfaces, seam at the back, Sunlu PLA+ Black. Settings worked for this part only. Hole shrinkage depends on the shape around the hole.

## Print history
| Version | What changed | Result |
|---|---|---|
| v1 | solid plate | about 35 g, discarded, ring could not be glued |
| v2 | lightened, supports, Outer/Inner walls, -0.08 mm hole compensation | stringy edges, rough underside, hole too tight (4.55 to 4.60) |
| v3 | cut in two with 1 mm hexagon pins, +0.08 mm | good fit, but the pins would not mate |
| v4 | single flat piece, +0.04 mm | final |

## Open issues
- The ticks stay at 80 mm if R_arc changes (the circular pattern is tied to the 80 mm circle).
- The centre hole radius is not a variable and is not linked to R_arc.
- The 3 mm hub thickness is typed in, not a variable.
Plan: fix in W3 by dimensioning with expressions such as #R_arc and adding variables for the hole and hub thickness.