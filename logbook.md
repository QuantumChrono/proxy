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
- Next: Derive the PWM duty arithmetic on paper, then the first servo sweep.

# Date: 2026-12-05 | Session: W01D2 | Time spent: 123 min
- What I did: Derived the PWM duty formula on paper for 50 Hz, 14 bit. Wired the servo to the buck (5.73 V) with a 1000 uF cap and common ground. Wrote set_pulse_us() without a servo library, ran the sweep, and found the servo's real travel limits with a separate limits sketch.
- Why: To own the low-level motor interface and see timer quantization.
- Measurements: Duty = us x 16383 / 20000. Calculated: 1000 us = 819, 1500 us = 1229, 2000 us = 1638 counts (1 count = 1.22 us). Measured limits: the horn moves from 414 us (413 never responds) to 2573 us (2574 intermittent with delay, 2575 never). Span 2159 us, about 200 degrees by eye, about 0.093 deg/us, centre near 1494 us. Sweep clamp set to 550 to 2450 us.
- Surprises / Mistakes: I typed 850 and 2150 first and it did nothing because my own 900 to 2100 clamp blocked them. The real travel is much wider than the 90 degrees I expected.
- Next step: Compute tendon travel, spool radius (using about 170 degrees) and torque on paper.