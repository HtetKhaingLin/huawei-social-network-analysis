# Huawei Social Network Analysis

### Exploring digital connectivity, influential users
### and community structures using R and graph theory

![R](https://img.shields.io/badge/Language-R-276DC3)
![igraph](https://img.shields.io/badge/Package-igraph-087E82)
![Status](https://img.shields.io/badge/Status-In_Development-orange)

## Project Overview

Does having more connections necessarily mean having
stronger communities?

This project explores the structural characteristics
of Huawei's social media network dataset across
Facebook, Twitter and Instagram using computational
methods, graph theory and community detection.

The objective is to understand how network structures
differ across platforms and explore their potential
implications for marketing and customer engagement.

## Project at a Glance

| Indicator | Value |
|---|---:|
| Social media platforms | 3 |
| Platform-level nodes | 3,000 |
| Directed edges | 610,802 |
| Programming language | R |
| Community detection | Louvain algorithm |

## Research Objectives

- Compare connectivity across social media networks.
- Identify structurally important users.
- Analyze network centrality and community structures.
- Visualize differences in interaction patterns.
- Explore potential business and marketing applications.

## Dataset

Source: [Huawei Social Network Data - Kaggle](https://www.kaggle.com/datasets/andrewlucci/huawei-social-network-data)

The dataset contains adjacency matrices representing
positive social media interactions across three platforms.

Each platform contains 1,000 nodes.

## Methodology

1. Data preparation and adjacency matrix construction
2. Directed graph representation
3. Network density and degree analysis
4. Degree centrality
5. Betweenness centrality
6. Closeness centrality
7. Louvain community detection
8. Network visualization
9. Business interpretation

## Key Results

| Metric | Facebook | Twitter | Instagram |
|---|---:|---:|---:|
| Nodes | 1,000 | 1,000 | 1,000 |
| Directed edges | 100,306 | 500,630 | 9,866 |
| Network density | 10.04% | 50.11% | 0.99% |
| Average total degree | 200.61 | 1,001.26 | 19.73 |
| Communities | 12 | 7 | 12 |
| Modularity | 0.076 | 0.026 | 0.283 |

### Key Findings

- Twitter represents the most densely connected
  network in the supplied dataset.
- Facebook shows intermediate connectivity.
- Instagram has the lowest network density but
  the highest community modularity.

Greater connectivity does not necessarily translate
into stronger community separation.

## Business Applications

| Platform | Potential strategy to test |
|---|---|
| Twitter | Broad awareness campaigns |
| Facebook | Combined reach and community engagement |
| Instagram | Community-focused audience targeting |

These strategies are exploratory hypotheses rather
than measured marketing outcomes.

## Tools and Technologies

- R
- RStudio
- igraph
- dplyr
- readxl
- writexl
- R Markdown
- Microsoft Excel

## Limitations

- The findings describe the supplied dataset, not
  the entire social media platforms.
- Community detection results can vary between runs.
- Directionality and reciprocity require further validation.
- Network centrality does not directly measure
  real-world marketing influence.
- Results shown are from the exported analysis workbook.

## Future Improvements

- PageRank and additional centrality measures
- Network reciprocity analysis
- Community size distribution
- Community detection stability
- Improved network visualizations
- Reproducible analytical workflow
- Interactive network analytics dashboard

## About the Project

This individual academic project was originally developed
for Computational Methods and Data Analysis (4MM451)
and is being expanded as part of my professional
data analytics portfolio.

## Author

**Htet Khaing Lin**

MSc Economic Data Analysis

Prague University of Economics and Business (VŠE)

PMP® Certified | Data Analytics | Business Intelligence

[LinkedIn](https://www.linkedin.com/in/htetkhainglin/)
