"""Build data/annual.csv and data/by-state.csv from the PRODES files in archive/."""
import csv, glob, json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")
# Last PRODES year INPE has published as a final (consolidated) rate; later years are its
# preliminary estimate. Raise this when INPE consolidates the next year (first half of each year).
CONSOLIDATED_THROUGH = 2025
CODES = {"Acre": "AC", "Amapá": "AP", "Amazonas": "AM", "Maranhão": "MA", "Mato Grosso": "MT", "Pará": "PA",
         "Rondônia": "RO", "Roraima": "RR", "Tocantins": "TO"}
cfg = json.load(open(os.path.join(A, "loinames-prodes_legal_amazon.json")))
states = {n["gid"]: n["loiname"] for l in cfg["lois"] if l["name"] == "uf" for n in l["loinames"]}
rates = json.load(open(sorted(glob.glob(os.path.join(A, "rates*.json")))[-1]))
periods = sorted(rates["periods"], key=lambda p: p["endDate"]["year"])
annual, by_state = [], []
for p in periods:
    y = p["endDate"]["year"]
    s, e = p["startDate"], p["endDate"]
    areas = {}
    for f in p["features"]:
        name = states[f["loiname"]]
        areas[name] = areas.get(name, 0) + sum(a["area"] for a in f["areas"] if a["type"] == 1)
    assert len(areas) == 9, (y, areas)
    annual.append([y, f"{s['year']}-{s['month']:02d}-{s['day']:02d}", f"{e['year']}-{e['month']:02d}-{e['day']:02d}",
                   round(sum(areas.values())), "true" if y > CONSOLIDATED_THROUGH else "false"])
    for name in sorted(areas):
        by_state.append([y, CODES[name], name, round(areas[name]), "true" if y > CONSOLIDATED_THROUGH else "false"])
with open(os.path.join(D, "annual.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "period_start", "period_end", "deforestation_km2", "preliminary"])
    w.writerows(annual)
with open(os.path.join(D, "by-state.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "state_code", "state", "deforestation_km2", "preliminary"])
    w.writerows(by_state)
print(len(annual), "years;", len(by_state), "state rows; latest", periods[-1]["endDate"]["year"])
