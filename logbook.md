# Date: 2026-10-31 | Session: W01D1 | Time spent: 120 min
- What I did: Ran the arrival checks. ESP32 x2 COM port: pass. Buck: pass, tuned. Calipers: pass. PT333-3C: pass. LED: pass. Magnet: likely diametric. Creep test: skipped. Servos (visually): pass. docs/vision.md: updated. Print: not done; already have a phone tripod.
- Why: Robu's 15-day return window closes on 2026-11-10. A dead part found in W3 can't be returned.
- Measurements:
  - Adapter output: 12.48 V.
  - Buck output: factory 6.88 V, tuned to 5.75 V.
  - Caliper zero repeatability: ±0.01 mm over 10 closes.
  - PT333-3C: 0.00 V in the dark, up to 3.34 V close to the flashlight. At a fixed angle and distance the reading is steady (1.78, 2.6, 2.78, 3.24, etc. V). It changes with light angle and distance, as expected.
  - Magnet: 4 x 2 mm, stands on its edge, so likely diametric. Confirm with the AS5600 test.
  - Meter DC check: two 1.5 V batteries in series read 3.27 V, one reads 1.63 V.
  - Meter AC check: stabiliser IN 231 to 232 V, OUT 209 to 210 V. Meter at the socket 242 to 243 V. AC range unverified, so I can't say which is right.
- Surprises / Mistakes: The phototransistor reading depends on light angle and distance, so it looks unstable until the light is held still. The red lead of my multimeter came loose and I opened it and soldered it back.
- Commit: ddabe7f
- Next: Derive the PWM duty arithmetic on paper, then the first servo sweep.

# Date: 2026-12-05 | Session: W01D2 | Time spent: 123 min
- What I did: Derived the PWM duty formula on paper for 50 Hz, 14 bit. Wired the servo to the buck (5.73 V) with a 1000 uF cap and common ground. Wrote set_pulse_us() without a servo library, ran the sweep, and found the servo's real travel limits with a separate limits sketch.
- Why: To own the low-level motor interface and see timer quantization.
- Measurements: Duty = us x 16383 / 20000. Calculated: 1000 us = 819, 1500 us = 1229, 2000 us = 1638 counts (1 count = 1.22 us). Measured limits: the horn moves from 414 us (413 never responds) to 2573 us (2574 intermittent with delay, 2575 never). Span 2159 us, about 200 degrees by eye, about 0.093 deg/us, centre near 1494 us. Sweep clamp set to 550 to 2450 us.
- Surprises / Mistakes: I typed 850 and 2150 first and it did nothing because my own 900 to 2100 clamp blocked them. The real travel is much wider than the 90 degrees I expected.
- Commit: 3821ef5
- Next step: Compute tendon travel, spool radius (using about 170 degrees) and torque on paper.

# Date: 2026-12-07 | Session: W01D3 | Time spent: 90 min
- What I did: Derived tendon travel, spool radius, joint torque and fingertip force on paper. Drew my hand with a string path. Wrote an interrupt timestamp sketch. Tested GPIO interrupt monotonic timing on ESP32.
- Why: To set mechanical limits before CAD, and to learn the timing tool for later latency tests.
- Measurements / Data: s = 23.6 mm (3 joints x 5 mm x 90 deg); r_s = 7.9 mm (170 deg working angle); tau_j = 0.11 N-m; F_tip = 2.2 N, an upper bound that uses assumed r_j = 5 mm, 50 mm lever and 1.8 kg-cm placeholder torque. Test A, one brief touch (G27 and - rail): 52 falling edges in about 28.3 ms (contact bounce). Largest gap inside the burst 7.0 ms. Gaps of 2 to 5 us are near the resolution limit. Test B (G26 100 Hz PWM into G27): 10000 us on every line.
- What I learned: One touch of two wires looks like many touches to the ESP32, because metal contacts bounce at a microscopic level. The ESP32's clock repeats a 10 ms gap to the nearest microsecond. I had no guess before the tests, so nothing surprised me. Next time I'll write a guess first.
- Commit: a1209d5
- Next step: Create Onshape CAD model of calibration protractor (arc of at least 220 degrees).

# Date: 2026-12-14 | Session: W01D4 (work spread over several days) | Time spent: >400 min

- **What I did:** Designed the protractor in Onshape with named variables. Printed four versions and settled on a flat single-piece one. Filled the ticks with correction fluid.
- **Why:** To read the servo's angle from photos in EXP-000.
- **Measurements:**
  - Centre hole: 4.74 +/- 0.06 mm.
  - Hole edge to rim: 77.52 +/- 0.10 mm (designed: 77.6 mm).
  - Thin part: 2.32 +/- 0.05 mm (designed: 2.2 mm).
  - Hub: 3.04 to 3.05 mm (designed: 3.0 mm).
  - Weight: 12 g.
  - Print time: 1.2 h.
  - Ticks: 45.
  - Slip test: no slipping, and the dot returned to the same place after moving.
  - First solid version: about 35 g and 57 min.
- **Surprises / Mistakes:**
  1. Outer/Inner walls over supports gave stringy edges and a tight hole.
  2. The two-piece version with 1 mm pins would not assemble.
  3. Printing flat as one piece fixed both.
  4. I printed solid without asking whether I needed to.
  5. The ticks and the hole radius are not linked to R_arc, so changing R_arc leaves them behind. Left for W3.
- **Commit**: 5ab2e16   
- **Next step:** EXP-000, the servo sweep with photos.

# Date: 2026-12-18 | Session: W01D5 | Time spent: >240 min
- **What I did:** Ran EXP-000. Pass 2 is the data: 119 sweep photos plus 2 reference photos at 1500 us. Pulse 550 to 2450 us in 100 us steps, 3 cycles up and down. Wrote hypothesis.md and committed it before the run.
- **Why:** To measure the servo's real angle against pulse width, in both directions, before any tendon is added.
- **Measurements / Data:** Raw data is in raw_data.csv (angles not read yet), photos are 237 MB. Start and end reference photos both read 0 deg, overlay shows only an exposure change. Supply 5.8 ± 0.05 V with rare drops to 5.70 to 5.73 V. Ambient 25 C (AC display). Camera about 40 cm above the plate. Guess before the run: 0.107 deg/us, +53.5 deg at 1000 us, -53.5 deg at 2000 us, about +-101.65 deg at the ends.
- **Surprises / Mistakes:** Pass 1 failed. Storage ran out at photo 65 and the phone moved a little, and I deleted its photos. Step 120 (cycle 3, down, 550 us) can not be photographed because the sketch goes home as soon as it prints. Tripod did not drift in a 10 s test.
- **Next step:** Read the angles from the photos, write analysis.py, and decide what to do with the photo storage.