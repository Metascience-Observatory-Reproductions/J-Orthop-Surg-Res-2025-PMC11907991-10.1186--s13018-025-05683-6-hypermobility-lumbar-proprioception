"""Consistency checks on the PMC11907991 workbook that need no random-number generator.

Reads experimental_data.csv (the supplementary workbook), table1.csv, table2.csv, table3.csv (the
paper's printed tables). Prints numbered observations; run:  python checks.py
"""

import csv
import re
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "experimental_data.csv", encoding="utf-8")))
COLS = [c for c in rows[0] if c not in ("sheet_row", "Group", "Group_2")]
X = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
H = np.array([r["Group"] == "HMS" for r in rows])
LOS = [c for c in COLS if c.startswith("LOS_") and c != "LOS_Total"]
PRO = [c for c in COLS if c.startswith("Lumbar")]


def table(name):
    return list(csv.reader(open(HERE / name, encoding="utf-8")))


def ms(t):
    m, s = re.match(r"\s*([-\d.]+)\s*±\s*([-\d.]+)", t).groups()
    return float(m), float(s)


# sheet column -> (printed row label, table file); same pairing as replay.py
PAIR = {
    "Physical_Activity": ("table1.csv", "Physical activity level (hours/week)"),
    "TSK": ("table1.csv", "Kinesiophobia level (TSK)"),
    "Beighton_Score": ("table1.csv", "Beighton score"),
    "FSS": ("table1.csv", "Fatigue Severity Scale (FSS)"),
    "SF36_Score": ("table1.csv", "SF-36 Health Survey Score"),
    "LOS_Forward": ("table2.csv", "LOS - Forward (%)"),
    "LOS_Right_Forward": ("table2.csv", "LOS - Right-Forward (%)"),
    "LOS_Right": ("table2.csv", "LOS - Right (%)"),
    "LOS_Right_Backward": ("table2.csv", "LOS - Right-Backward (%)"),
    "LOS_Backward": ("table2.csv", "LOS - Backward (%)"),
    "LOS_Left_Backward": ("table2.csv", "LOS - Left-Backward (%)"),
    "LOS_Left": ("table2.csv", "LOS - Left (%)"),
    "LOS_Left_Forward": ("table2.csv", "LOS - Left-Forward (%)"),
    "LOS_Total": ("table2.csv", "LOS - Total Objective (%)"),
    "Lumbar_Proprioception_Flexion": ("table2.csv", "Proprioception Error- Flexion (°)"),
    "Lumbar_Proprioception_Extension": ("table2.csv", "Proprioception error - Extension (°)"),
    "Lumbar_Proprioception_Left": ("table2.csv", "Proprioception Error- Lateral Bending Left (°)"),
    "Lumbar_Proprioception_Right": ("table2.csv", "Proprioception Error - Lateral Bending Right (°)"),
}
PR = {}
for col, (tf, label) in PAIR.items():
    r = next(r for r in table(tf) if r[0] == label)
    PR[col] = (ms(r[1]), ms(r[2]), r)


def head(n, t):
    print(f"\n[{n}] {t}")


head(1, "Sheet structure")
print(f"rows: {len(rows)} ({H.sum()} HMS, {(~H).sum()} Control); HMS rows are sheet rows 2-73, Control rows 74-145")
print("the two 'Group' columns (F and T) are identical:", all(r["Group"] == r["Group_2"] for r in rows))
print("columns for Age, Sex and BMI (reported in Table 1) in the sheet: none")

head(2, "Sample mean and SD in the sheet versus the printed mean ± SD (36 group-columns)")
nm = ns = 0
zs = []
print(f"{'column':33s} {'grp':4s} {'printed':>14s} {'sheet mean/SD':>16s}  mean shift in SEs")
for col in COLS:
    for g, mask, k in (("HMS", H, 0), ("Ctl", ~H, 1)):
        (pm, ps) = PR[col][k]
        v = X[col][mask]
        m, s = v.mean(), v.std(ddof=1)
        z = (m - pm) / (ps / np.sqrt(len(v)))
        zs.append(z)
        nm += abs(m - pm) <= 0.005   # equal to the printed 2 decimals
        ns += abs(s - ps) <= 0.005
        print(f"{col:33s} {g:4s} {pm:7.2f}±{ps:<6.2f} {m:8.2f}±{s:<6.2f} {z:+6.2f}")
print(f"sheet mean equals printed mean at 2 decimals: {nm} of 36; sheet SD equals printed SD: {ns} of 36")
print(f"mean shift in standard errors: mean {np.mean(zs):+.2f}, SD {np.std(zs, ddof=1):.2f} "
      f"(draws from N(mean, sd) give shifts with SD about 1)")

head(3, "Values outside the possible range of the instrument (per the paper's Methods)")
LIM = {  # (low, high, integer?)
    "Beighton_Score": (0, 9, True), "TSK": (17, 68, True), "FSS": (1, 7, False),
    "SF36_Score": (0, 100, False), "Physical_Activity": (0, 168, False)   # hours/week,
}
for col, (lo, hi, integer) in LIM.items():
    v = X[col]
    msg = f"{col}: min {v.min():.2f}, max {v.max():.2f}; outside {lo}-{hi}: {int(((v < lo) | (v > hi)).sum())} of {len(v)}"
    if integer:
        msg += f"; non-integer: {int((v != np.round(v)).sum())} of {len(v)}"
    print(msg)
for col in LOS + ["LOS_Total"]:
    print(f"{col}: above 100 %: {int((X[col] > 100).sum())}", end="; ")  # the paper states no upper limit for LOS
print()
print("Lumbar proprioception errors below 0: " + str(int(sum((X[c] < 0).sum() for c in PRO))))

head(4, "Table 2: Mean Difference and Cohen's d recomputed from the printed means and SDs")
nd = nc = 0
for col in COLS[5:]:
    (m1, s1), (m2, s2), row = PR[col]
    md, d = m2 - m1, (m2 - m1) / np.sqrt((s1**2 + s2**2) / 2)
    pd_, pc = float(row[4]), float(row[5])
    nd += abs(md - pd_) < 0.0051
    nc += abs(abs(d) - abs(pc)) < 0.0051
    print(f"{row[0]:50s} printed {pd_:+7.2f} / {pc:+6.2f}   recomputed {md:+7.2f} / {d:+6.2f}")
print(f"mean difference (Control - HMS) matches: {nd} of 13; Cohen's d (pooled SD) matches within 0.005: {nc} of 13")

import collections
sds = collections.Counter(f"{PR[c][k][1]:.2f}" for c in COLS for k in (0, 1))
print("printed SD values that occur more than once among the 36 group-columns: "
      + ", ".join(f"{v} x{n}" for v, n in sorted(sds.items()) if n > 1))

head(5, "Table 1 p-values recomputed from the printed summaries (Student t, n = 72 per group)")
for r in table("table1.csv")[1:]:
    if "±" not in r[1]:
        continue
    (m1, s1), (m2, s2) = ms(r[1]), ms(r[2])
    p = stats.ttest_ind_from_stats(m1, s1, 72, m2, s2, 72).pvalue
    print(f"{r[0]:40s} printed p {r[3]:>8s}   recomputed p {p:.3g}")

head(6, "Group comparisons on the sheet's own values (Welch t-test)")
n_sig = 0
for col in COLS:
    t = stats.ttest_ind(X[col][H], X[col][~H], equal_var=False)
    n_sig += t.pvalue < 0.001
print(f"p < 0.001 in {n_sig} of 18 columns")
print("Physical_Activity (printed p = 0.342): p = %.3f" % stats.ttest_ind(X["Physical_Activity"][H], X["Physical_Activity"][~H], equal_var=False).pvalue)

head(7, "Correlation between LOS and lumbar proprioception errors in the HMS rows (paper: 'moderate negative correlations', Fig. 3)")
R = np.array([[np.corrcoef(X[a][H], X[b][H])[0, 1] for b in PRO] for a in LOS + ["LOS_Total"]])
print(f"{R.size} correlations (9 LOS columns x 4 proprioception columns): min {R.min():+.2f}, max {R.max():+.2f}, "
      f"mean {R.mean():+.2f}; negative: {(R < 0).sum()}; r <= -0.3: {(R <= -0.3).sum()}")
print("p < 0.05 (two-sided, df = 70): %d" % (2 * stats.t.sf(np.abs(R) * np.sqrt(70 / (1 - R**2)), 70) < 0.05).sum())
A = np.corrcoef(np.array([X[c][H] for c in COLS]))
np.fill_diagonal(A, 0)
print(f"all 18 columns, HMS rows: largest |r| between any two columns = {abs(A).max():.2f} (153 pairs); "
      f"|r| >= 0.3: {int((abs(A) >= 0.3).sum() // 2)} pairs")
B = np.corrcoef(np.array([X[c][~H] for c in COLS]))
np.fill_diagonal(B, 0)
print(f"Control rows: largest |r| = {abs(B).max():.2f}; |r| >= 0.3: {int((abs(B) >= 0.3).sum() // 2)} pairs")

head(8, "Variables of the mediation model (Table 3) in the HMS rows")
pro = np.mean([X[c][H] for c in PRO], axis=0)
los = X["LOS_Total"][H]
for a, b, name in ((los, X["TSK"][H], "LOS_Total ~ TSK (Table 3: LOS -> Kinesiophobia 0.40)"),
                   (X["TSK"][H], pro, "TSK ~ mean proprioception error (Table 3: -0.35)"),
                   (los, X["FSS"][H], "LOS_Total ~ FSS (Table 3: LOS -> Fatigue 0.45)"),
                   (X["FSS"][H], pro, "FSS ~ mean proprioception error (Table 3: -0.30)"),
                   (los, pro, "LOS_Total ~ mean proprioception error (Table 3: -0.50)")):
    r, p = stats.pearsonr(a, b)
    print(f"{name}: r = {r:+.2f}, p = {p:.2f}")
print("(Table 3 does not say whether its coefficients are standardised or how 'Proprioception' is formed.)")

head(9, "LOS_Total versus the eight directional LOS columns")
mean8 = np.mean([X[c] for c in LOS], axis=0)
print("printed Table 2 means of the eight directions: HMS %.2f, Control %.2f; printed LOS Total: %.2f, %.2f"
      % (np.mean([PR[c][0][0] for c in LOS]), np.mean([PR[c][1][0] for c in LOS]), PR["LOS_Total"][0][0], PR["LOS_Total"][1][0]))
print("sheet: correlation of LOS_Total with the mean of the eight directions: r = %+.2f (HMS rows), %+.2f (Control rows)"
      % (np.corrcoef(X["LOS_Total"][H], mean8[H])[0, 1], np.corrcoef(X["LOS_Total"][~H], mean8[~H])[0, 1]))

head(10, "Beighton score against the group definition (Beighton >= 4 'generalized joint hypermobility')")
b = X["Beighton_Score"]
print(f"HMS rows with Beighton < 4: {int((b[H] < 4).sum())} of 72; Control rows with Beighton > 4: {int((b[~H] > 4).sum())} of 72 "
      "(Methods: 'Some control participants had scores > 4 ... a few HMS participants had scores < 4')")

head(11, "Normality (the paper: the data 'followed a normal distribution' by Shapiro-Wilk for each variable)")
ps = [stats.shapiro(X[c][m]).pvalue for c in COLS for m in (H, ~H)]
print(f"Shapiro-Wilk p < 0.05 in {sum(p < 0.05 for p in ps)} of 36 group-columns (including the Beighton and TSK columns)")
