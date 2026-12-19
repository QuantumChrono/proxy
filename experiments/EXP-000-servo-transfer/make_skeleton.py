import csv, re, os
exp = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(exp, "raw_data.csv")
if os.path.exists(out):
    raise SystemExit("raw_data.csv exists, not overwriting")
lines = open(os.path.join(exp, "serial_log.txt"), encoding="utf-8").read().splitlines()
start = max(i for i, l in enumerate(lines) if "photo_n,cycle" in l)
rows = []
for l in lines[start + 1:]:
    m = re.search(r"(\d+),(\d+),(up|down),(\d+)\s*$", l)
    if m:
        rows.append(m.groups())
photos = sorted(f for f in os.listdir(os.path.join(exp, "photos"))
                if f.lower().endswith((".jpg", ".jpeg")) and not f.lower().startswith("rig"))
print(len(rows), "log rows,", len(photos), "photos")
if len(rows) != 120 or len(photos) != 121:
    raise SystemExit("expected 120 rows and 121 photos, stop and check")
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sweep_id", "direction", "pulse_us", "angle_deg", "photo_file"])
    for n, c, d, p in rows[:119]:
        w.writerow([c, d, p, "", photos[int(n)]])
print("refs:", photos[0], photos[120], "| first sweep:", photos[1], "| last:", photos[119])