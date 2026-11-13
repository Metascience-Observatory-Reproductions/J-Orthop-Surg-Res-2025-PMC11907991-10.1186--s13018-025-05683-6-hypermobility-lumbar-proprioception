"""Regenerate the supplementary dataset of PMC11907991 from np.random.seed(0), and compare every cell.

Paper: "Exploring the dynamics of stability and lumbar proprioception in hypermobility syndrome:
a comparative and mediation analysis", J Orthop Surg Res 20, 285 (2025).
https://doi.org/10.1186/s13018-025-05683-6

The supplementary workbook (13018_2025_5683_MOESM1_ESM.xlsx, sheet "Experimental Data", transcribed
in experimental_data.csv) has 144 rows: 72 "HMS" rows followed by 72 "Control" rows. Each of its 18
numeric columns is regenerated as two consecutive np.random.normal(mean, sd, 72) draws (HMS, then
Control) from one seeded stream, where (mean, sd) are exactly the "mean ± SD" values printed in the
paper's Table 1 (TSK etc.) and Table 2 (LOS and proprioception), in the order the columns appear
in the sheet. The stream starts after 360 draws (see README, "Not explained").

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 72
SKIP = 360   # draws consumed before the first published block

# sheet column -> (table file, row label in that table), in the order the draws are taken
ORDER = [
    ("Physical_Activity", "table1.csv", "Physical activity level (hours/week)"),
    ("TSK", "table1.csv", "Kinesiophobia level (TSK)"),
    ("Beighton_Score", "table1.csv", "Beighton score"),
    ("FSS", "table1.csv", "Fatigue Severity Scale (FSS)"),
    ("SF36_Score", "table1.csv", "SF-36 Health Survey Score"),
    ("LOS_Forward", "table2.csv", "LOS - Forward (%)"),
    ("LOS_Right_Forward", "table2.csv", "LOS - Right-Forward (%)"),
    ("LOS_Right", "table2.csv", "LOS - Right (%)"),
    ("LOS_Right_Backward", "table2.csv", "LOS - Right-Backward (%)"),
    ("LOS_Backward", "table2.csv", "LOS - Backward (%)"),
    ("LOS_Left_Backward", "table2.csv", "LOS - Left-Backward (%)"),
    ("LOS_Left", "table2.csv", "LOS - Left (%)"),
    ("LOS_Left_Forward", "table2.csv", "LOS - Left-Forward (%)"),
    ("LOS_Total", "table2.csv", "LOS - Total Objective (%)"),
    ("Lumbar_Proprioception_Flexion", "table2.csv", "Proprioception Error- Flexion (°)"),
    ("Lumbar_Proprioception_Extension", "table2.csv", "Proprioception error - Extension (°)"),
    ("Lumbar_Proprioception_Left", "table2.csv", "Proprioception Error- Lateral Bending Left (°)"),
    ("Lumbar_Proprioception_Right", "table2.csv", "Proprioception Error - Lateral Bending Right (°)"),
]


def mean_sd(text):
    m, s = re.match(r"\s*([-\d.]+)\s*±\s*([-\d.]+)", text).groups()
    return float(m), float(s)


def printed(table, label):
    rows = list(csv.reader(open(HERE / table, encoding="utf-8")))
    row = next(r for r in rows if r[0] == label)
    return mean_sd(row[1]), mean_sd(row[2])      # (HMS mean, sd), (Control mean, sd)


# --- the generating recipe ---------------------------------------------------------------
np.random.seed(0)
np.random.normal(size=SKIP)                      # 360 draws that are not in the workbook
gen = {}
for col, table, label in ORDER:
    (m1, s1), (m2, s2) = printed(table, label)
    gen[col] = np.concatenate([np.random.normal(m1, s1, N),      # HMS, rows 2-73
                               np.random.normal(m2, s2, N)])     # Control, rows 74-145

# --- compare with the published workbook --------------------------------------------------
rows = list(csv.DictReader(open(HERE / "experimental_data.csv", encoding="utf-8")))
TOL = 1e-9          # the workbook stores 15 significant digits; the screen used the same scale
out, ok_all = [], 0
per_col = {}
for i, r in enumerate(rows):
    rec = {"sheet_row": r["sheet_row"], "Group": r["Group"]}
    for col, _, _ in ORDER:
        pub, g = float(r[col]), float(gen[col][i])
        d = pub - g
        ok = abs(d) <= TOL
        per_col[col] = per_col.get(col, 0) + ok
        ok_all += ok
        rec[f"{col}_published"] = repr(pub)
        rec[f"{col}_generated"] = repr(g)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, _, _ in ORDER:
    print(f"{col}: {per_col[col]}/{len(rows)}")
n = len(rows) * len(ORDER)
maxd = max(abs(float(v)) for rec in out for k, v in rec.items() if k.endswith("_diff"))
print(f"\nlargest |published - generated| = {maxd:.2e} (the workbook stores 15-16 significant digits)")
print(f"{ok_all} of {n} published cells reproduced (18 columns x 144 rows, seed 0, "
      f"np.random.normal(mean, sd, 72) per group).")
sys.exit(0 if ok_all == n else 1)
