# EXP-000 · interpretation

| Metric | Predicted | Measured ± uncertainty | N | Agree? |
|---|---|---|---|---|
| Slope | 0.107 deg/µs | 0.0925 ± 0.0005 [H] deg/µs | 119 photos | No. My guess was 16% too high |
| Direction | higher pulse turns plate clockwise | counterclockwise (plate numbers go up) | 119 | No, wrong way |
| Angle at 1000 / 2000 µs | ±53.5° | -46.3 / +46.3° (typical miss 0.85°) | 119 | No, 13% low |
| Angle at 550 / 2450 µs | ±101.65° | -87.9 / +87.9° | 119 | No, 14% low |
| Per 100 µs step | 10.7 ± 2° | 9.3° (sd 0.7°) | 113 steps | Yes, inside my band |
| 3-cycle spread | at most 2° | max 1.0°, mean 0.24° | 40 groups | Yes |
| Down minus up | 1 to 2° | 1.14 ± 0.12° | 18 pulses | Yes |

Note: my first estimate in W01D2 was about 200 deg (0.093 deg/us). I changed it to 230 deg after looking at the protractor again. That was a mistake. hypothesis.md was committed with 0.107, so the table uses it. Measured: 0.0925.

- **Did the prediction hold?** Partly. The line is straight, both directions have the same slope, and step size and repeatability were inside my guesses. The slope was 16% too high and I had the turning direction wrong. I used 230° of travel. The real travel is about 200°.
- **Is the mechanism supported or refuted?** The straight line is supported. Points miss the line by 0.85° typically over a 176° range. The up/down difference is supported too. Down reads higher than up at all 18 pulses, by 1.14 ± 0.12°. That is about 12 µs. The data cannot tell a dead zone (servo ignores small changes) from loose gears.
- **Strongest alternative explanation:** The plate is held on the shaft by friction only. It may lag behind the shaft each time the direction changes. That would give the same up/down difference. Rubbing on the pointer strip or the books would too.
- **What it changes:** Use 0.0925 deg/µs with 0° at 1500 µs. Expect about ±0.6° (about 6 µs) of uncertainty depending on which side the servo came from. The 170° spool angle still fits inside the 200° travel.
- **Next experiment:** EXP-001: 5 µs steps from 1400 to 1600 µs, up and down. Log the pot voltage next to each plate photo, and put a mark across the plate and the servo body to see slip. This splits dead zone from slack. Also check the edges at 420 and 2570 µs. The line is only measured from 550 to 2450 µs.
- **Post angle:** I printed my own protractor and took 119 photos of a small servo motor. It stops about a degree short of where I tell it, and where it stops depends on which way it came from.