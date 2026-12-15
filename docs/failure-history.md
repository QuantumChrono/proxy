## Index

| ID | Date | Subsystem | Mechanism | Hours lost |
|---|---|---|---|---|
| FAIL-001 | 2026-12-14 | mechanical / protocol | Unsupported walls and supports caused v2 stringy/rough geometry and a tight hole; v3's split-part 1 mm pins would not mate despite a good hole fit | ~3.5 h |

## FAIL-001 · Protractor versions 2 and 3 failed to print usable geometry
- **Date / week / hours lost:** 2026-12-14 / W1D4 / approximately 3.5 h
- **Conditions:** PLA+ printed in Sunlu PLA+ Black. v2 used supports, Outer/Inner walls, and -0.08 mm hole compensation. Its hole measured 4.55 to 4.60 mm and was too tight. v3 was split into two pieces with 1 mm hexagon pins and +0.08 mm hole compensation; the hole fit well, but the pins would not mate. The failed prints consumed approximately 67 g, while v4 consumed 12 g.
- **Symptoms, in order:** v1 was heavy and its ring could not be glued to the plate. v2 had stringy edges and a rough underside. v2's centre hole was too tight. v3 fitted its hole but the two 1 mm hexagon pins did not mate.
- **Suspects, ranked:**
  | # | Suspected cause | Why | Test that tells them apart | Result |
  |---|---|---|---|---|
  | 1 | Unsupported curved geometry | Supports and wall/orientation choices left thin edges/stringy and rough | Print flat with no supports | v4 had no reported stringy edges or rough underside |
  | 2 | 1 mm pins were too small for repeatable mating | Pins could not mate despite the surrounding hole fitting | Increase pins or split-print features, or use a small coupon test | v4 removed the split-part design; pin mating was not retried |
  | 3 | Wrong hole compensation | v2 shrinkage made the hole too small | Measure v2/v3/v4 holes and fit the same shaft | v4 measured 4.74 +/- 0.06 mm with +0.04 mm compensation |
- **Confirmed cause:** v2's support and wall strategy left poor unsupported geometry, and its -0.08 mm hole compensation produced a 4.55 to 4.60 mm hole that was too tight. v3's 1 mm hexagon pins were too small/reliant for a mating assembly. v4's flat single-piece design eliminated the unsupported construction and pin mating problem.
- **Fix:** v4 used a flat orientation, no supports, 0.12 mm layers, Inner/Outer wall order, +0.04 mm hole compensation, ironing, and the seam at the back. It weighed 12 g, took 1.2 h, and passed: it fits, does not slip, is strong, and is good for use. Its centre hole measured 4.74 +/- 0.06 mm, against a 5.10 mm design size.
- **Siblings:** Unsupported curved parts, split assemblies with features near 1 mm, and holes around 5 mm may share this geometry or slicer compensation problem.
- **Prevention:** Use supports when mixed terrain or geometry genuinely requires them. Before printing, remove redundant supports and weak or unnecessary 2 mm-class features from a large body where a flat or simpler shape performs the same function. Test small mating features with a coupon, and use the slicer estimate for grams and minutes to gate full-part prints.