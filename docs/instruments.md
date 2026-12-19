# Instrument registry

| Instrument | Measures | Resolution | Characterized uncertainty | Method (EXP) | Calibration date | Confounders |
|---|---|---|---|---|---|---|
| AS5600 + 4 × 2 mm diametric magnet | Joint angle | 0.088° (12-bit) | | EXP-I1 noise, EXP-I2 linearity | | Magnet centring, gap (set by AGC), temperature |
| Servo pot tap (ADC1, GPIO 34) | Servo output angle | 12-bit ADC | | W02 pot-tap calibration vs AS5600 | | ADC nonlinearity near the rails, supply noise |
| Phototransistor latency rig | Optical event → GPIO | ~1 µs | | EXP-I3 | | Room light, beam alignment |
| ISR timing | Sample instant | 1 µs | | EXP-I4 | | Interrupt load |
| Calipers | Length | 0.01 mm | ±0.05 mm (hand repeatability) | 10× on the 3.0 mm rod | | Closing force |
| INA219 | Current | ~0.8 mA | | W04, 10 Ω resistor | | Lead resistance |
| DS18B20 ×2 | Case and ambient °C | 0.0625 °C | ±0.5 °C (spec) | Common water-bath offset | | Thermal contact |
| Phone @ 240 fps | Motion onset | 4.17 ms/frame | ±8.3 ms (~2 frames) | LED in frame | | Rolling shutter |
| ArUco on robot links | Endpoint position | | | EXP-ARUCO | | Glare, blur, marker size |
| Printed goniometer | Human joint angle | | ± several ° | W06 | | Placement on skin |
| Printed plate v4 + phone photo | Servo output angle | 5 deg ticks, read to about 1 deg | about ±1 deg (guess [H], replaced by a repeat-reading test) | Read the same 10 photos twice on different days | | Parallax, plate tilt, tick width 0.5 mm |