# EXP-000 · setup

## Pre-flight
- [x] hypothesis.md committed
- [x] Warm-up: servo ran a long time before the run (not timed), plus one sweep of about 12 s in the sketch. Protocol asks 5 min at 0.5 Hz.
- [x] Instruments in docs/instruments.md (plate + photo row, uncertainty is a guess for now)

## Variables
| Role | Variable | How it's set or measured |
|---|---|---|
| Independent | pulse width, 550 to 2450 us, 100 us steps | firmware/f0_arduino_exp000 |
| Dependent (metric of record) | plate angle, deg | read from photo against pointer line |
| Held fixed | ambient 25 C (AC display), servo Unit 1, operator, approach direction per sweep | metadata.json |

## Apparatus
- Hardware + fixture: servo Unit 1 (MG90S), shaft up, clamped. Plate v4 on the shaft by friction, 0 under the pointer at 1500 us. Paper pointer strip, not touching the plate.
- Instruments: phone camera on tripod, about 40 cm above the plate (by eye), 2 s timer, focus locked. Bedroom bar light. Supply 5.8 ± 0.05 V, rare dips to 5.70 to 5.73 V.
- Firmware SHA: see metadata.json

## Procedure
1. Servo holds 1500 us. Press plate on, 0 under pointer. Photo 0.
2. Warm-up sweep, no photos.
3. 120 steps, up then down, 3 cycles. Per step: Enter, wait for the printed line, photo.
4. After "Done" the servo returns to 1500 us. Photo 121.

Angles are written as printed on the plate, plus numbers on the clockwise side.
Deviations: pass 1 discarded. Step 120 not photographed.