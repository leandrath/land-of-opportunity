# Where is the Land of Opportunity? An interactive replication

Website for Problem Set 4, Empirical Methods (22MO0010), University of Zurich, HS 2026.
It presents the main results of Chetty, Hendren, Kline & Saez (2014), *Where is the Land of Opportunity? The Geography of Intergenerational Mobility in the United States*, *Quarterly Journal of Economics* 129(4), 1553–1623, and of our replication (Problem Set 3).

- **Website:** https://leandrath.github.io/land-of-opportunity/
- **Repository:** https://github.com/leandrath/land-of-opportunity
- **Replication package (PS3):** https://github.com/nico2icon/ps3-replication

## Structure

```
index.html              the website (one self-contained page, opened by GitHub Pages)
code/
  template.html         page layout, texts and JavaScript (data placeholder: __DATA__)
  build_site.py         reads the raw data, checks the key numbers, writes index.html
data/raw/               input data, not modified (same files as in the PS3 replication)
```

## How the website is built

```
python3 code/build_site.py
```

The script (Python 3 with `pandas`, `numpy`, `openpyxl`, `xlrd`):

1. reads the national statistics by parent income percentile and the commuting-zone data from `data/raw/`;
2. checks the key numbers against our report (rank-rank slope 0.3407, piecewise slopes 0.701 / 0.329 / 0.410, 692 commuting zones) and stops if they differ;
3. writes the data into `code/template.html` and saves `index.html`.

To change a text, edit `code/template.html` and run the script again.

## Where the numbers come from

| Page | Content | Source |
|---|---|---|
| The paper | 0.34, 4.4% vs. 12.9% | Paper (abstract, Table I) |
| The paper | 0.3407 | Our replication (PS3, Table 1) |
| Parents and children | Chart, regression line, bent line | Computed in the browser from `national_percentile_stats.xlsx`; same method as PS3 scripts `01_table1_figure1.R` and `02_extension_linearity.R` |
| Where you grow up | Bubble chart, trend line | Computed in the browser from `online_data_tables.xls` (Online Data Tables V and VIII) |
| What predicts mobility? | Regression table | Table 3 of our report, estimated with `03_robustness_cz.R` (state-clustered standard errors) |

## Data

| File | Content | Source |
|---|---|---|
| `data/raw/national_percentile_stats.xlsx` | National statistics by parent income percentile (100 bins, 9,867,736 children born 1980–82) | Opportunity Insights, https://opportunityinsights.org/paper/land-of-opportunity/ |
| `data/raw/online_data_tables.xls` | Commuting-zone mobility estimates and characteristics | Authors' replication package, https://doi.org/10.7910/DVN/NALG3E |

## Technology

Plain HTML, CSS and JavaScript; charts with Plotly.js (loaded from a CDN). Hosted for free on GitHub Pages: *Settings → Pages → Branch: main, folder: / (root)*.
