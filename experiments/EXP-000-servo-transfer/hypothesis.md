# EXP-000 · hypothesis

- **Date:** 2026-12-18

## Mechanism

> I believe the plate angle is affected by the servo pulse width because the servo’s position controller maps pulse width to shaft position, while the mount sets the zero point near 1500 µs. I expect the plate to turn clockwise as pulse width increases. Gear train and controller deadband may cause a small difference between ascending and descending approaches.

## Prediction

> I predict the signed plate angle will follow **angle = 0.107 × (1500 − pulse width)** degrees, with deviations of about **±2°** over the tested range (N = 3 complete sweeps).

- At 1000 µs: about **+53.5°**; at 2000 µs: about **−53.5°**.
- At the same pulse width, `angle_down − angle_up` will be within **±2°**.
- At a 100 µs pulse-width change, the angle will change about **10.7° ± 2°**.
- Across 3 cycles, the spread at the same pulse width and approach direction will be **≤2°**.
- Estimated deadband: about **15 µs** (about **1.6°**). Not testable with 100 us steps.

- **What result would prove the mechanism wrong:** The measured angle moves in the opposite direction, or the angle versus pulse data does not approximately follow the predicted straight line relationship.
- **Kill threshold:** N/A (baseline characterization; no improvement target.)
- **Cost cap:** 1 h.