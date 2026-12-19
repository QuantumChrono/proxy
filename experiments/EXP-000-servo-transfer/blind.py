import csv, os, random, sys
here = os.path.dirname(os.path.abspath(__file__))
raw = os.path.join(here, "raw_data.csv")
sheet = os.path.join(here, "angles_blind.csv")
reread = os.path.join(here, "angles_reread.csv")

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))
def write(path, rows, cols):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

mode = sys.argv[1]
if mode == "make":
    if os.path.exists(sheet): raise SystemExit("sheet exists")
    write(sheet, [{"photo_file": r["photo_file"], "angle_deg": ""} for r in read(raw)], ["photo_file", "angle_deg"])
elif mode == "reread":
    random.seed(0)
    pick = random.sample([r["photo_file"] for r in read(raw)], 10)
    write(reread, [{"photo_file": p, "angle_deg": ""} for p in sorted(pick)], ["photo_file", "angle_deg"])
elif mode == "merge":
    ang = {r["photo_file"]: r["angle_deg"] for r in read(sheet)}
    rows = read(raw)
    if any(r["angle_deg"] for r in rows): raise SystemExit("raw_data.csv already filled")
    if any(ang[r["photo_file"]] == "" for r in rows): raise SystemExit("blank angles left")
    for r in rows: r["angle_deg"] = ang[r["photo_file"]]
    write(raw, rows, ["sweep_id", "direction", "pulse_us", "angle_deg", "photo_file"])