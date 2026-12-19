"""EXP-000: servo transfer function. Regenerates results.png.
Run: python analysis.py"""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
READ_ERR = 0.5         # deg, biggest gap in the 10-photo re-read
GUESS_SLOPE = -0.107   # deg/us, hypothesis.md (minus: higher pulse, smaller plate number)
GUESS_STEP = -10.7     # deg per +100 us step

# ---- load ----
cyc, dirn, pulse, angle = [], [], [], []
with open(HERE / "raw_data.csv", newline="") as f:
    for r in csv.DictReader(f):
        cyc.append(int(r["sweep_id"]))
        dirn.append(r["direction"])
        pulse.append(float(r["pulse_us"]))
        angle.append(float(r["angle_deg"]))
cyc, dirn = np.array(cyc), np.array(dirn)
p, a = np.array(pulse), np.array(angle)
up = dirn == "up"
print(f"rows: {len(p)} (expected 119)")

# ---- straight-line fit, centred on 1500 us ----
# intercept c = angle at 1500 us, so it should be near 0
def fit(x, y):
    (m, c), cov = np.polyfit(x - 1500, y, 1, cov=True)
    return m, c, np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1])

m, c, sm, sc = fit(p, a)
mu, cu, smu, scu = fit(p[up], a[up])
md, cd, smd, scd = fit(p[~up], a[~up])
line = lambda x: m * (x - 1500) + c
res = a - line(p)
print(f"slope all : {m:.4f} +/- {sm:.4f} deg/us  (guess {GUESS_SLOPE})")
print(f"slope up  : {mu:.4f} +/- {smu:.4f}   slope down: {md:.4f} +/- {smd:.4f}")
print(f"angle at 1500 us: {c:.2f} +/- {sc:.2f} deg  (reference photos read 0)")
print(f"centre (angle 0) at about {1500 - c / m:.0f} us +/- {abs(sc / m):.0f}")
print(f"residuals: rms {res.std():.2f} deg, max {abs(res).max():.2f} deg")
for x, g in [(550, 101.65), (1000, 53.5), (2000, -53.5), (2450, -101.65)]:
    print(f"angle at {x} us: fit {line(x):.1f}, guess {g}")

# ---- up vs down at the 18 inner pulses (550 and 2450 are turnarounds) ----
inner = [x for x in sorted(set(p)) if 550 < x < 2450]
gaps, gap_err = [], []
for x in inner:
    u, d = a[(p == x) & up], a[(p == x) & ~up]
    gaps.append(d.mean() - u.mean())
    gap_err.append(np.sqrt(u.var(ddof=1) / len(u) + d.var(ddof=1) / len(d)))
gaps, gap_err = np.array(gaps), np.array(gap_err)
k = abs(gaps).argmax()
print(f"down minus up: mean {gaps.mean():.2f} +/- "
      f"{gaps.std(ddof=1) / np.sqrt(len(gaps)):.2f} deg (std error over {len(gaps)} pulses)")
print(f"biggest gap {gaps[k]:.2f} +/- {gap_err[k]:.2f} deg at {inner[k]:.0f} us")

# ---- movement per 100 us step (rows are in time order inside each sweep) ----
steps = []
for c_ in sorted(set(cyc)):
    for d_ in ("up", "down"):
        s = (cyc == c_) & (dirn == d_)
        steps += list(np.diff(a[s]) / np.diff(p[s]) * 100)
steps = np.array(steps)
print(f"deg per 100 us: mean {steps.mean():.1f}, sd {steps.std(ddof=1):.1f}, "
      f"min {steps.min():.1f}, max {steps.max():.1f}  (guess {GUESS_STEP} +/- 2)")
print(f"steps moving less than 8 deg: {(abs(steps) < 8).sum()}")

# ---- repeatability across cycles ----
spread = [a[(p == x) & (dirn == d_)].max() - a[(p == x) & (dirn == d_)].min()
          for x in sorted(set(p)) for d_ in ("up", "down")
          if ((p == x) & (dirn == d_)).sum() >= 2]
print(f"3-cycle spread: max {max(spread):.1f} deg, mean {np.mean(spread):.2f} deg  (guess max 2)")
print("deadband: not resolved here, steps were 100 us")

# ---- plot ----
fig, ax = plt.subplots(3, 1, figsize=(8, 11), sharex=True)
ax[0].plot(p[up], a[up], "o", label="up")
ax[0].plot(p[~up], a[~up], "^", mfc="none", label="down")
xs = np.array([550, 2450])
ax[0].plot(xs, line(xs), "k-", lw=1, label=f"fit {m:.4f} deg/us")
ax[0].set_ylabel("plate angle (deg)")
ax[0].legend()
ax[1].plot(p[up], res[up], "o")
ax[1].plot(p[~up], res[~up], "^", mfc="none")
ax[1].axhspan(-READ_ERR, READ_ERR, alpha=0.15, label="reading error")
ax[1].set_ylabel("residual from fit (deg)")
ax[1].legend()
ax[2].errorbar(inner, gaps, yerr=gap_err, fmt="s")
ax[2].axhline(0, color="k", lw=0.5)
ax[2].set_ylabel("down minus up (deg)")
ax[2].set_xlabel("pulse width (us)")
for x in ax:
    x.grid(alpha=0.3)
fig.suptitle("EXP-000 servo transfer, Unit 1, 119 photos")
fig.tight_layout()
fig.savefig(HERE / "results.png", dpi=150)