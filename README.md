# Huawei Social Network Analysis

**Portfolio Project 01 | Network analytics, data validation and business insights**

![Network density and modularity](visualizations/density_modularity.png)

Does having more connections necessarily mean having more distinct communities? This individual academic project, originally developed in R for Computational Methods and Data Analysis (4MM451) at VŠE, compares the structure of three Huawei social network matrices. The portfolio revision validates the raw matrices and independently reproduces key findings in Python.

## Key results

**3,000 platform-level nodes · 305,401 unique undirected edges · 3 networks**

| Metric | Facebook | Twitter | Instagram |
|---|---:|---:|---:|
| Nodes | 1,000 | 1,000 | 1,000 |
| Unique edges | 50,153 | 250,315 | 4,933 |
| Network density | 10.04% | 50.11% | 0.99% |
| Average degree | 100.31 | 500.63 | 9.87 |
| Connected components | 1 | 1 | 1 |
| Isolated nodes | 0 | 0 | 0 |
| Louvain communities (seed 123) | 9 | 7 | 16 |
| Modularity (seed 123) | 0.079 | 0.024 | 0.279 |

Twitter is the densest network in this dataset, while Instagram has the highest Louvain modularity. This ordering also held for seeds 124 and 125; exact community counts and modularity vary. Higher modularity is relative to the fitted partition and its null model, not proof of distinct customer segments.

## Data and validation

Source: [Huawei Social Network Data — Kaggle](https://www.kaggle.com/datasets/andrewlucci/huawei-social-network-data).

All three 1,000 × 1,000 matrices were verified as binary, complete, symmetric and loop-free, with matching unique row and column identifiers. The initial directed graph representation counted 610,802 arcs; the revised undirected model counts each pair once, yielding 305,401 edges. Density is unchanged. The data does not establish one-way influence or whether symmetry reflects real reciprocal behavior versus dataset construction. Raw matrices and user labels are not included; see [data instructions](data/README.md).

## Methodology

1. Read and validate adjacency matrices; align row and column labels.
2. Construct undirected simple graphs and calculate density, mean degree, connected components and isolates.
3. Calculate degree summaries and normalized harmonic centrality (reciprocal shortest-path distance, zero for unreachable nodes).
4. Apply Louvain community detection to full networks at seeds 123, 124 and 125 using NetworkX. Report seed 123 as the baseline, not a cherry-picked maximum.
5. Draw 100-node induced samples using the full-network community memberships. Sample nodes missing external links can appear isolated even though the full graph is connected.

![Sampled networks](visualizations/network_comparison.png)

The original R project used degree, betweenness, closeness and Louvain. The revised R implementation is supplied for independent use; the checked published tables and figures are from the Python implementation. R/igraph and Python/NetworkX may return different Louvain partitions even with identical numerical seeds.

## Business interpretation

| Network | Hypothesis to investigate | Potential evaluation |
|---|---|---|
| Twitter | Broad awareness campaigns | Incremental reach |
| Facebook | Combined reach and community engagement | Reach and engagement lift |
| Instagram | Community-focused messaging | Engagement lift by group |

These are hypotheses for future experiments, not demonstrated marketing outcomes. Centrality and modularity describe structure, not verified influence, audience demographics, sentiment or conversion. Cross-network modularity comparisons can be sensitive to density and network construction; degree-preserving null-model comparisons are a useful next step.

## Explore the project

- [Case study (PDF)](presentation/case_study.pdf)
- [Technical report (HTML)](docs/index.html) (download and open locally, or enable GitHub Pages)
- [Network summary](results/network_summary.csv)
- [Community sizes](results/community_sizes.csv)
- [Louvain seed sensitivity](results/louvain_seed_check.csv)
- [Centrality summary](results/centrality_summary.csv)
- [R implementation](scripts/network_analysis.R)
- [Python reproduction script](scripts/reproduce.py)

## Reproduce the analysis

Download the source matrices from Kaggle and place the three XLSX files in `data/raw/` (not tracked by Git). Run these commands from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/reproduce.py
```

Optional R implementation:

```r
install.packages(c("readxl", "igraph"))
source("scripts/network_analysis.R")
```

The R script writes separate output files to `results/r/`. The public tables and graphics have been regenerated and checked with Python; the revised R implementation has not been executed in the preparation environment. Exact Louvain output can differ by software version. No original user labels are exported.

## Author

**Htet Khaing Lin** · MSc Economic Data Analysis, Prague University of Economics and Business (VŠE) · PMP® certified.

[LinkedIn](https://www.linkedin.com/in/htetkhainglin/) | Individual academic portfolio project, not commissioned by Huawei.
