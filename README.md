# Reproducing data in "Exploring the dynamics of stability and lumbar proprioception in hypermobility syndrome: a comparative and mediation analysis" with a random number generator

**Summary**
- All 2,592 numeric cells of the supplementary workbook "Experimental Data" sheet (18 columns x 144 rows: 72 "HMS" rows, then 72 "Control" rows) equal the output of one seeded NumPy stream, `np.random.seed(0)` followed by `np.random.normal(mean, sd, 72)` once per group and column.
- Each (mean, sd) pair is exactly the "mean ± SD" the paper prints for that group in Table 1 or Table 2. The stream is used in the order of the sheet's columns, after 360 draws that are not in the workbook.
- The paper presents these values as measured data from 144 participants; it does not say they were simulated. The data availability statement points to a Zenodo deposit.
- The workbook's own sample means and SDs do not equal the printed ones (0 of 36 match), and its correlations between limits of stability (LOS) and lumbar proprioception are near zero (largest |r| = 0.31) where the paper reports "moderate negative correlations".

## Paper

Mohammad A. ALMohiza, Ravi Shankar Reddy. "Exploring the dynamics of stability and lumbar proprioception in hypermobility syndrome: a comparative and mediation analysis". *Journal of Orthopaedic Surgery and Research* 20, article 285 (2025). DOI: [10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6). Europe PMC: [PMC11907991](https://europepmc.org/article/PMC/PMC11907991).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The supplementary file `13018_2025_5683_MOESM1_ESM.xlsx` has one sheet, "Experimental Data" (A1:T145): 18 numeric columns (`Physical_Activity`, `TSK`, `Beighton_Score`, `FSS`, `SF36_Score`, nine `LOS_*` columns, four `Lumbar_Proprioception_*` columns), a `Group` column (also repeated in column T) and 144 rows. The cells hold 15-16 significant digits (shown to one decimal in Excel). It is transcribed in `experimental_data.csv`; the second `Group` column is named `Group_2` there. `table1.csv`, `table2.csv` and `table3.csv` transcribe the paper's tables.

What the paper says about the values:
- Methods, Participants: "A total of 144 participants were recruited, evenly divided into the HMS (n = 72) and control (n = 72) groups."
- Methods: "each participant completed the LOS test three times. The trial with the best performance was chosen for detailed analysis." and "Each movement was replicated three times, and the mean of these trials was used to gauge the accuracy of lumbar repositioning."
- Table 1 footnote: "The table presents mean ± standard deviation for continuous variables". Table 2 is captioned "Limits of stability and lumbar proprioception between group comparisons".
- Data availability: "The dataset related to this study has been archived in the publicly accessible “Zenodo” repository. It can be accessed using the following DOI: [10.5281/zenodo.10784498]".
- Data analysis: "The data followed a normal distribution when tested with the Shapiro-Wilk test for each variable."
- The article's only sentence about randomness concerns the force platform: "The Iso-free system randomized these directions".

## Finding

The recipe, in the language the authors probably used (Python/NumPy):

```python
import numpy as np

np.random.seed(0)
np.random.normal(size=360)            # stream positions 0-359: not in the workbook

# (sheet column, HMS mean, HMS SD, Control mean, Control SD): the printed "mean ± SD" of Tables 1 and 2
SPECS = [
    ("Physical_Activity",               3.78, 1.54,  3.58, 1.29),   # Table 1
    ("TSK",                            35.34, 6.54, 20.45, 3.56),   # Table 1
    ("Beighton_Score",                  5.46, 1.87,  2.45, 1.35),   # Table 1
    ("FSS",                             5.42, 1.77,  2.56, 1.05),   # Table 1
    ("SF36_Score",                     38.39, 25.66, 80.0, 15.56),  # Table 1
    ("LOS_Forward",                    40.18, 4.67, 77.87,  8.97),  # Table 2
    ("LOS_Right_Forward",              67.89, 7.89, 87.98, 10.87),  # Table 2
    ("LOS_Right",                      71.05, 11.23, 91.27, 11.23), # Table 2
    ("LOS_Right_Backward",             88.88, 13.45, 96.67, 13.56), # Table 2
    ("LOS_Backward",                   86.23, 12.22, 94.24, 11.25), # Table 2
    ("LOS_Left_Backward",              78.45, 9.98, 89.97, 10.98),  # Table 2
    ("LOS_Left",                       83.37, 9.78, 93.67, 12.34),  # Table 2
    ("LOS_Left_Forward",               87.34, 11.23, 96.89, 13.45), # Table 2
    ("LOS_Total",                      77.93, 9.87, 95.67, 11.34),  # Table 2
    ("Lumbar_Proprioception_Flexion",   4.03, 1.07,  2.94,  0.81),  # Table 2
    ("Lumbar_Proprioception_Extension", 4.63, 1.86,  2.88,  0.64),  # Table 2
    ("Lumbar_Proprioception_Left",      5.42, 0.90,  2.58,  0.74),  # Table 2
    ("Lumbar_Proprioception_Right",     5.86, 0.78,  2.98,  0.99),  # Table 2
]

columns = {}
for name, hms_mean, hms_sd, control_mean, control_sd in SPECS:
    hms = np.random.normal(hms_mean, hms_sd, 72)                  # sheet rows 2-73
    control = np.random.normal(control_mean, control_sd, 72)      # sheet rows 74-145
    columns[name] = np.concatenate([hms, control])                # 144 values of this sheet column

for name, values in columns.items():
    print(name, values[:3])
```

- **Parameters.** The four numbers per column in `SPECS` (HMS mean, HMS SD, Control mean, Control SD) are the printed "mean ± SD" of each row: `Physical_Activity` 3.78 ± 1.54 and 3.58 ± 1.29, `TSK` 35.34 ± 6.54 and 20.45 ± 3.56, and so on through the Table 1 rows (Physical activity, TSK, Beighton, FSS, SF-36) and the 13 Table 2 rows (nine LOS, four proprioception).
- **Order.** Stream order equals the sheet's column order, which equals the order of the rows in Table 1 and then Table 2. Each group's block directly follows the previous one: 36 blocks of 72 draws, stream positions 360-2951.
- **No derived columns.** Every numeric column is drawn directly; `LOS_Total` is its own draw, not a function of the other LOS columns (check 9).
- **The paper does not say the values were simulated.**
- **Result.** `python replay.py` regenerates all columns and writes `compare.csv`. It prints per-column counts and ends with:

`2592 of 2592 published cells reproduced (18 columns x 144 rows, seed 0, np.random.normal(mean, sd, 72) per group).`

The largest difference between a published and a generated cell is 4.26e-14, which is the precision of the stored numbers.

## Published vs generated values

Six columns and six rows, to 4 decimals. All 18 columns and 144 rows, with full-precision `published`, `generated` and `diff`, are in `compare.csv`.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Physical_Activity</th><th colspan="2">TSK</th><th colspan="2">LOS_Forward</th><th colspan="2">LOS_Total</th><th colspan="2">Lumbar_Proprioception_Flexion</th><th colspan="2">Lumbar_Proprioception_Right</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>HMS</td><td>4.8556</td><td>4.8556</td><td>33.0677</td><td>33.0677</td><td>38.3059</td><td>38.3059</td><td>59.6791</td><td>59.6791</td><td>3.5088</td><td>3.5088</td><td>5.9432</td><td>5.9432</td></tr>
<tr><td>3</td><td>HMS</td><td>3.7858</td><td>3.7858</td><td>31.5385</td><td>31.5385</td><td>38.7012</td><td>38.7012</td><td>91.8462</td><td>91.8462</td><td>4.9919</td><td>4.9919</td><td>7.0448</td><td>7.0448</td></tr>
<tr><td>73</td><td>HMS</td><td>1.5980</td><td>1.5980</td><td>32.9604</td><td>32.9604</td><td>33.0311</td><td>33.0311</td><td>76.7452</td><td>76.7452</td><td>3.5232</td><td>3.5232</td><td>5.7009</td><td>5.7009</td></tr>
<tr><td>74</td><td>Control</td><td>4.7010</td><td>4.7010</td><td>17.5820</td><td>17.5820</td><td>79.7240</td><td>79.7240</td><td>100.9031</td><td>100.9031</td><td>3.1860</td><td>3.1860</td><td>2.2959</td><td>2.2959</td></tr>
<tr><td>75</td><td>Control</td><td>3.9372</td><td>3.9372</td><td>16.4688</td><td>16.4688</td><td>82.6335</td><td>82.6335</td><td>95.1429</td><td>95.1429</td><td>3.7775</td><td>3.7775</td><td>0.7965</td><td>0.7965</td></tr>
<tr><td>145</td><td>Control</td><td>3.2779</td><td>3.2779</td><td>20.1927</td><td>20.1927</td><td>74.3434</td><td>74.3434</td><td>88.5422</td><td>88.5422</td><td>1.8179</td><td>1.8179</td><td>3.1433</td><td>3.1433</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Sheet structure.** 72 HMS rows then 72 Control rows; the two `Group` columns agree. Table 1's Age, Sex and BMI rows have no columns in the sheet.
2. **Printed vs sample statistics.** For all 36 group-columns, the sheet's mean and SD differ from the printed ones: 0 of 36 means and 0 of 36 SDs equal the printed two-decimal values. The differences in standard-error units have mean -0.24 and SD 0.83, the spread expected from independent draws with the printed parameters.
3. **Ranges.** `Beighton_Score` (0-9 by definition) is non-integer in 144 of 144 rows, with 5 outside 0-9 (min -0.58, max 9.91). `TSK` (17 items scored 1-4, so 17-68) is non-integer in 144 rows with 14 below 17. `FSS` (1-7) has 16 values outside 1-7. `SF36_Score` (0-100) has 8 outside (min -8.26, max 129.34). `Physical_Activity` has one negative value. Individual LOS values above 100 % occur (for example 45 of 144 for `LOS_Right_Backward`); the paper states no upper limit for LOS.
4. **Table 2 arithmetic.** Printed mean differences (Control - HMS) and Cohen's d (pooled SD) agree with the printed means and SDs in 13 of 13 rows. Among the 36 printed SDs, 11.23 occurs three times and 13.45 twice (`LOS - Right` has 11.23 in both groups).
5. **Table 1 p-values.** From the printed means and SDs (n = 72 each), Student t gives p = 0.661 (Age; printed 0.563), 0.37 (BMI; 0.458) and 0.40 (physical activity; 0.342).
6. **Group comparisons on the sheet.** Welch t-tests give p < 0.001 in 17 of 18 columns; `Physical_Activity` gives p = 0.892 (printed 0.342).
7. **Correlations (Fig. 3).** In the HMS rows, the 36 correlations of the nine LOS columns with the four proprioception columns range from -0.21 to +0.31 (mean +0.03); none is -0.30 or lower, and 1 of 36 has p < 0.05. Across all 153 column pairs in the HMS rows the largest |r| is 0.32. The paper's text: "Correlation analysis revealed moderate negative correlations between LOS and lumbar proprioception errors across flexion, extension, and lateral bending movements in HMS individuals".
8. **Mediation (Table 3).** In the HMS rows, `LOS_Total` correlates with `TSK` at r = -0.12 (Table 3 path: 0.40), with `FSS` at -0.21 (0.45), and with mean proprioception error at +0.11 (-0.50); `TSK` with mean proprioception error +0.16 (-0.35); `FSS` +0.08 (-0.30). Table 3 does not say whether its coefficients are standardised or how "Proprioception" is formed, so these are not a test of Table 3.
9. **LOS Total.** The sheet's `LOS_Total` is uncorrelated with the mean of the eight directions (r = -0.10 in HMS rows, +0.27 in Control rows). The printed means of the eight directions average 75.42 (HMS) and 91.07 (Control), against a printed LOS Total of 77.93 and 95.67.
10. **Beighton vs group.** 19 of 72 HMS rows have a Beighton score below 4 and 6 of 72 Control rows above 4. The Methods: "Some control participants had scores > 4 but lacked other diagnostic criteria, while a few HMS participants had scores < 4".
11. **Normality.** Shapiro-Wilk p < 0.05 in 1 of 36 group-columns, including the Beighton and TSK columns.

## Not explained

- **Stream positions 0-359.** The workbook has nothing at these positions. Table 1 lists Age, Sex and BMI before physical activity; 360 equals five blocks of 72. We did not test whether Age or BMI were drawn there: those values are not published.
- **Why the printed summary equals the generating parameters** while the sheet's sample statistics differ (check 2).
- **Table 1 p-values, Table 3 and Fig. 3** are not reproduced by the workbook (checks 5, 7, 8).
- The paper reports that the data come from 144 measured participants; we cannot tell from the workbook how its numbers reached that form.

## Open checks

- The Zenodo deposit 10.5281/zenodo.10784498 was not downloaded. Does it hold the same numbers, an earlier version, or the Age, Sex and BMI columns?
- Are there raw Iso-free stabilometry exports or inclinometer logs for the 144 participants?
- The authors' SPSS and SEM output files (the Table 3 coefficients) were not available.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- Related flagged paper (no reproduction repo yet): Kandakurti et al., Joint-level proprioceptive deficits and postural instability in Fibromyalgia: a biomechanical assessment using digital inclinometry and dynamic posturography, Front. Bioeng. Biotechnol. 2025, https://doi.org/10.3389/fbioe.2025.1622679; shared authors Ravi Shankar Reddy, Mohammad A. ALMohiza; same generator, seed 42.
- Related flagged paper (no reproduction repo yet): Reddy et al., Exploring the impact of physiotherapy on health outcomes in older adults with chronic diseases: a cross-sectional analysis, Front. Public Health 2024, https://doi.org/10.3389/fpubh.2024.1415882; shared authors Ravi Shankar Reddy, Mohammad A. ALMohiza; same generator and seed 0.
- Related flagged paper (no reproduction repo yet): Reddy et al., Shoulder muscle weakness and proprioceptive impairments in type 2 diabetes mellitus: exploring correlations for improved clinical management, PeerJ 2024, https://doi.org/10.7717/peerj.17630; shared authors Ravi Shankar Reddy, Mohammad A. ALMohiza; same generator and seed 0.
- Related flagged paper (no reproduction repo yet): Alkhamis et al., Cognition, fear, and falls: psychological predictors of balance impairment in community-dwelling older adults, Front. Psychiatry 2025, https://doi.org/10.3389/fpsyt.2025.1610894; shared authors Mohammad A. Almohiza, Ravi Shankar Reddy; same generator, seed 42.

Eleven further flagged papers share Ravi Shankar Reddy (King Khalid University affiliation in each article), all with NumPy `normal` matches and no repo yet. Seed 0: Alkhamis et al., J. Orthop. Surg. Res. 2025, https://doi.org/10.1186/s13018-025-05572-y; Alkhamis et al., PLOS ONE 2024, https://doi.org/10.1371/journal.pone.0298625. Seed 42: Reddy et al., Front. Neurol. 2025, https://doi.org/10.3389/fneur.2025.1601778; Alqahtani et al., J. Orthop. Surg. Res. 2025, https://doi.org/10.1186/s13018-025-06054-x; Alshahrani et al., Front. Aging Neurosci. 2025, https://doi.org/10.3389/fnagi.2025.1656854; Koura et al., Front. Med. 2026, https://doi.org/10.3389/fmed.2026.1760680; Kardm et al., Front. Aging Neurosci. 2025, https://doi.org/10.3389/fnagi.2025.1615399; Koura et al., Front. Pediatr. 2025, https://doi.org/10.3389/fped.2025.1595125; Anand et al., PLOS ONE 2025, https://doi.org/10.1371/journal.pone.0323457; Reddy et al., PeerJ 2025, https://doi.org/10.7717/peerj.20372; Alshahrani et al., Front. Public Health 2025, https://doi.org/10.3389/fpubh.2025.1497079.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

`np.random.seed(0)` is the legacy `RandomState` Mersenne Twister; `np.random.normal(loc, scale, n)` returns `loc + scale * z` with `z` the legacy Gaussian draws (polar method, two per pair). Every block has 72 draws, an even number, so the pair alignment never shifts ("even" alignment; stream name `numpy_legacy:normal:even`). Positions 360-2951 hold the 36 blocks (block k, k = 0..35, starts at 360 + 72k).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Physical_Activity' | `np.random.seed(0)`, then `np.random.normal(3.78, 1.54, 432)` | — | 360–431 | 72 of 72 |
| F1B2 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Physical_Activity' | `np.random.seed(0)`, then `np.random.normal(3.58, 1.29, 504)` | — | 432–503 | 72 of 72 |
| F1B3 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'TSK' | `np.random.seed(0)`, then `np.random.normal(35.34, 6.54, 576)` | — | 504–575 | 72 of 72 |
| F1B4 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'TSK' | `np.random.seed(0)`, then `np.random.normal(20.45, 3.56, 648)` | — | 576–647 | 72 of 72 |
| F1B5 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Beighton_Score' | `np.random.seed(0)`, then `np.random.normal(5.46, 1.87, 720)` | — | 648–719 | 72 of 72 |
| F1B6 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Beighton_Score' | `np.random.seed(0)`, then `np.random.normal(2.45, 1.35, 792)` | — | 720–791 | 72 of 72 |
| F1B7 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'FSS' | `np.random.seed(0)`, then `np.random.normal(5.42, 1.77, 864)` | — | 792–863 | 72 of 72 |
| F1B8 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'FSS' | `np.random.seed(0)`, then `np.random.normal(2.56, 1.05, 936)` | — | 864–935 | 72 of 72 |
| F1B9 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'SF36_Score' | `np.random.seed(0)`, then `np.random.normal(38.39, 25.66, 1008)` | — | 936–1007 | 72 of 72 |
| F1B10 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'SF36_Score' | `np.random.seed(0)`, then `np.random.normal(80, 15.56, 1080)` | — | 1008–1079 | 72 of 72 |
| F1B11 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Forward' | `np.random.seed(0)`, then `np.random.normal(40.18, 4.67, 1152)` | — | 1080–1151 | 72 of 72 |
| F1B12 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Forward' | `np.random.seed(0)`, then `np.random.normal(77.87, 8.97, 1224)` | — | 1152–1223 | 72 of 72 |
| F1B13 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right_Forward' | `np.random.seed(0)`, then `np.random.normal(67.89, 7.89, 1296)` | — | 1224–1295 | 72 of 72 |
| F1B14 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right_Forward' | `np.random.seed(0)`, then `np.random.normal(87.98, 10.87, 1368)` | — | 1296–1367 | 72 of 72 |
| F1B15 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right' | `np.random.seed(0)`, then `np.random.normal(71.05, 11.23, 1440)` | — | 1368–1439 | 72 of 72 |
| F1B16 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right' | `np.random.seed(0)`, then `np.random.normal(91.27, 11.23, 1512)` | — | 1440–1511 | 72 of 72 |
| F1B17 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right_Backward' | `np.random.seed(0)`, then `np.random.normal(88.88, 13.45, 1584)` | — | 1512–1583 | 72 of 72 |
| F1B18 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Right_Backward' | `np.random.seed(0)`, then `np.random.normal(96.67, 13.56, 1656)` | — | 1584–1655 | 72 of 72 |
| F1B19 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Backward' | `np.random.seed(0)`, then `np.random.normal(86.23, 12.22, 1728)` | — | 1656–1727 | 72 of 72 |
| F1B20 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Backward' | `np.random.seed(0)`, then `np.random.normal(94.24, 11.25, 1800)` | — | 1728–1799 | 72 of 72 |
| F1B21 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left_Backward' | `np.random.seed(0)`, then `np.random.normal(78.45, 9.98, 1872)` | — | 1800–1871 | 72 of 72 |
| F1B22 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left_Backward' | `np.random.seed(0)`, then `np.random.normal(89.97, 10.98, 1944)` | — | 1872–1943 | 72 of 72 |
| F1B23 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left' | `np.random.seed(0)`, then `np.random.normal(83.37, 9.78, 2016)` | — | 1944–2015 | 72 of 72 |
| F1B24 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left' | `np.random.seed(0)`, then `np.random.normal(93.67, 12.34, 2088)` | — | 2016–2087 | 72 of 72 |
| F1B25 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left_Forward' | `np.random.seed(0)`, then `np.random.normal(87.34, 11.23, 2160)` | — | 2088–2159 | 72 of 72 |
| F1B26 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Left_Forward' | `np.random.seed(0)`, then `np.random.normal(96.89, 13.45, 2232)` | — | 2160–2231 | 72 of 72 |
| F1B27 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Total' | `np.random.seed(0)`, then `np.random.normal(77.93, 9.87, 2304)` | — | 2232–2303 | 72 of 72 |
| F1B28 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'LOS_Total' | `np.random.seed(0)`, then `np.random.normal(95.67, 11.34, 2376)` | — | 2304–2375 | 72 of 72 |
| F1B29 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Flexion' | `np.random.seed(0)`, then `np.random.normal(4.03, 1.07, 2448)` | — | 2376–2447 | 72 of 72 |
| F1B30 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Flexion' | `np.random.seed(0)`, then `np.random.normal(2.94, 0.81, 2520)` | — | 2448–2519 | 72 of 72 |
| F1B31 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Extension' | `np.random.seed(0)`, then `np.random.normal(4.63, 1.86, 2592)` | — | 2520–2591 | 72 of 72 |
| F1B32 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Extension' | `np.random.seed(0)`, then `np.random.normal(2.88, 0.64, 2664)` | — | 2592–2663 | 72 of 72 |
| F1B33 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Left' | `np.random.seed(0)`, then `np.random.normal(5.42, 0.9, 2736)` | — | 2664–2735 | 72 of 72 |
| F1B34 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Left' | `np.random.seed(0)`, then `np.random.normal(2.58, 0.74, 2808)` | — | 2736–2807 | 72 of 72 |
| F1B35 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Right' | `np.random.seed(0)`, then `np.random.normal(5.86, 0.78, 2880)` | — | 2808–2879 | 72 of 72 |
| F1B36 | 13018_2025_5683_MOESM1_ESM.xlsx [Experimental Data], column 'Lumbar_Proprioception_Right' | `np.random.seed(0)`, then `np.random.normal(2.98, 0.99, 2952)` | — | 2880–2951 | 72 of 72 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `experimental_data.csv` | the supplementary workbook, transcribed (full precision) |
| `table1.csv`, `table2.csv`, `table3.csv` | the paper's Tables 1-3, transcribed |
| `replay.py` | regenerates all 2,592 cells with NumPy; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | the numbered supporting observations (needs `scipy`) |
| `compare.csv` | published, generated and difference for every cell |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The authors extend their appreciation to the Deanship of Scientific Research at King Khalid University for funding this work through a small group project under grant number RGP. 1/117/45."
