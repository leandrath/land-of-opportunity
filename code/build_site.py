"""
build_site.py - builds index.html from the raw data and code/template.html.

Run from the repository root:   python3 code/build_site.py
Requires Python 3 with pandas, numpy, openpyxl and xlrd.

Steps
1. Read the national statistics by parent income percentile (100 bins) and the
   commuting-zone (CZ) data from data/raw/ (same files as in our PS3 replication).
2. Check the key numbers against our report (rank-rank slope 0.3407, piecewise
   slopes 0.701 / 0.329 / 0.410, 692 CZs).
3. Write the data into the page template and save index.html.

The regression table (Result 3) shows the coefficients of Table 3 of our report,
estimated with code/03_robustness_cz.R in github.com/nico2icon/ps3-replication;
they are written directly into the template.
"""
import json
import numpy as np
import pandas as pd

TEAM = "Anika Elachumanapillai, Leandra Thanasis, Nicolas Vuong and Alexander Wiegand"   # names shown in the footer

# 1. National statistics by parent income percentile ---------------------------
d = pd.read_excel("data/raw/national_percentile_stats.xlsx",
                  sheet_name="By Parent Income Percentile").apply(pd.to_numeric, errors="coerce")
assert len(d) == 100
nat = {"p": d.par_bin.astype(int).tolist(),
       "rank": (100 * d.kid_fam_rank).round(3).tolist(),
       "college": (100 * d.college).round(3).tolist(),
       "teen": (100 * d.kid_teenbirth_givenf).round(3).tolist(),
       "n": d.bin_n.astype(int).tolist()}

# 2a. Checks: weighted rank-rank slope and piecewise extension (as in the report)
p, y, w = d.par_bin.values, 100 * d.kid_fam_rank.values, d.bin_n.values
X = np.c_[np.ones(100), p - 0.5]
slope = np.linalg.solve(X.T @ np.diag(w) @ X, X.T @ np.diag(w) @ y)[1]
s1 = np.minimum(p, 10); s2 = np.minimum(p, 90) - s1; s3 = np.maximum(p - 90, 0)
pw = np.linalg.lstsq(np.c_[np.ones(100), s1, s2, s3], y, rcond=None)[0]
print(f"Rank-rank slope: {slope:.4f} (report: 0.3407)")
print(f"Piecewise slopes: {pw[1]:.3f} / {pw[2]:.3f} / {pw[3]:.3f} (report: 0.701 / 0.329 / 0.410)")
assert round(slope, 4) == 0.3407 and [round(v, 3) for v in pw[1:]] == [0.701, 0.329, 0.410]

# 1b. Commuting-zone data (Online Data Tables V and VIII) -----------------------
raw = "data/raw/online_data_tables.xls"
mob = pd.read_excel(raw, sheet_name="Online Data Table 5", header=None, skiprows=52, nrows=741, usecols="A:E")
mob.columns = ["cz", "czname", "state", "n_children", "abs_mob"]
mob.loc[mob.abs_mob == 0, "abs_mob"] = np.nan            # 0 codes a missing estimate
t8 = pd.read_excel(raw, sheet_name="Online Data Table 8", header=None, skiprows=8, nrows=741, usecols="A:AO")
t8.columns = ["cz", "czname", "state_id", "pop2000", "intersects_msa", "cs_race_bla", "cs_race_theil_2000",
              "cs00_seg_inc", "cs00_seg_inc_pov25", "cs00_seg_inc_aff75", "frac_traveltime_lt15", "hhinc00",
              "gini", "inc_share_1perc", "gini99", "frac_middleclass", "taxrate", "subcty_total_expenditure_pc",
              "tax_st_diff_top20", "eitc_exposure", "ccd_exp_tot", "ccd_pup_tch_ratio", "score_r", "dropout_r",
              "num_inst_pc", "tuition", "gradrate_r", "cs_labforce", "cs_elf_ind_man", "d_tradeusch_pw_1990",
              "frac_worked1416", "mig_inflow", "mig_outflow", "cs_born_foreign", "scap_ski90pcm", "rel_tot",
              "crime_violent", "cs_fam_wkidsinglemom", "cs_divorced", "cs_married", "incgrowth0010"]
x = ["cs00_seg_inc_pov25", "gini99", "score_r", "scap_ski90pcm", "cs_fam_wkidsinglemom"]
m = mob.merge(t8[["cz", "pop2000"] + x], on="cz")
for c in ["n_children", "abs_mob", "pop2000"] + x:
    m[c] = pd.to_numeric(m[c], errors="coerce")
m = m[m.n_children >= 250].dropna(subset=["abs_mob"] + x)   # same sample as Table 3
print(f"Commuting zones: {len(m)} (report: 692)")
assert len(m) == 692
cz = {"name": m.czname.str.strip().tolist(), "state": m.state.astype(str).str.strip().tolist(),
      "mob": m.abs_mob.round(2).tolist(), "pop": m.pop2000.astype(int).tolist()}
for v in x:
    cz[v] = m[v].round(4).tolist()

# 3. Build the page -------------------------------------------------------------
html = open("code/template.html", encoding="utf-8").read()
html = html.replace("__DATA__", json.dumps({"nat": nat, "cz": cz}, separators=(",", ":"))).replace("__TEAM__", TEAM)
open("index.html", "w", encoding="utf-8").write(html)
print("index.html written")
