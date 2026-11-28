# Temporal Analysis of the Gnutella Peer-to-Peer Network

**University of Central Florida**  
**CNT 5805 – Network Science**  
**Fall 2026**

## Project Overview

This research project investigates how the structural characteristics of the Gnutella peer-to-peer (P2P) network changed across three network snapshots collected in August 2002. The analysis focuses on network growth, network density, degree distributions, and weakly connected components (WCCs).

Python, NetworkX, and Gephi were used to conduct the quantitative analysis, verify network statistics, and visualize network structures.

## Research Questions

1. How did the size of the Gnutella network change across the selected snapshots?
2. How did network density change as the network grew?
3. How did the degree distributions change across the snapshots?
4. How did the size and proportion of the largest weakly connected component change?
5. Which structural characteristics remained consistent despite substantial network growth?

## Hypotheses

- **H1:** Network density decreases as the number of nodes increases.
- **H2:** The proportion of nodes belonging to the largest weakly connected component remains relatively high across the three snapshots.

## Datasets

The datasets were obtained from the Stanford Network Analysis Project (SNAP).

| Dataset | Observation Date | Nodes | Directed Edges |
|---|---|---:|---:|
| Gnutella04 | August 4, 2002 | 10,876 | 39,994 |
| Gnutella24 | August 24, 2002 | 26,518 | 65,369 |
| Gnutella31 | August 31, 2002 | 62,586 | 147,892 |

Original dataset sources:

- [Gnutella04](https://snap.stanford.edu/data/p2p-Gnutella04.html)
- [Gnutella24](https://snap.stanford.edu/data/p2p-Gnutella24.html)
- [Gnutella31](https://snap.stanford.edu/data/p2p-Gnutella31.html)

The original and processed datasets are not distributed directly through this repository. The provided dataset preparation script automatically downloads the original datasets from Stanford SNAP and converts them into the required CSV format.

## Methodology

The analysis consisted of the following stages:

1. Dataset collection from Stanford SNAP.
2. Conversion of the original edge lists into CSV format.
3. Dataset validation for node counts, edge counts, duplicate edges, self-loops, and invalid records.
4. Quantitative analysis using Python and NetworkX.
5. Statistical verification and network visualization using Gephi.
6. Comparative analysis across the three network snapshots.

![Analysis Workflow](figures/analysis_pipeline.png)

The quantitative analysis was performed on the complete directed networks. Degree-based filtering was applied separately for visualization purposes.

## Key Findings

| Metric | Gnutella04 | Gnutella24 | Gnutella31 |
|---|---:|---:|---:|
| Nodes | 10,876 | 26,518 | 62,586 |
| Directed edges | 39,994 | 65,369 | 147,892 |
| Network density | 0.00033814 | 0.00009296 | 0.00003776 |
| Average total degree | 7.35 | 4.93 | 4.73 |
| Median total degree | 5 | 2 | 2 |
| Number of WCCs | 1 | 11 | 12 |
| Largest WCC size | 10,876 | 26,498 | 62,561 |
| Largest WCC percentage | 100.00% | 99.92% | 99.96% |

Between August 4 and August 31, 2002:

- The number of nodes increased by approximately 475.45%.
- The number of directed edges increased by approximately 269.79%.
- Network density decreased by approximately 88.83%.
- Average total degree decreased from 7.35 to 4.73.
- Total-degree distributions consistently displayed right-skewed patterns.
- The largest WCC contained more than 99% of the nodes in every snapshot.

Both hypotheses were supported by the experimental results.

### Network Growth

![Network Growth](figures/network_growth.png)

### Network Density

![Network Density](figures/network_density.png)

### Total-Degree Distributions

| Gnutella04 | Gnutella24 | Gnutella31 |
|---|---|---|
| ![Gnutella04](figures/degree_distributions/total_degree/Gnutella04.png) | ![Gnutella24](figures/degree_distributions/total_degree/Gnutella24.png) | ![Gnutella31](figures/degree_distributions/total_degree/Gnutella31.png) |

The horizontal axis represents total degree, and the vertical axis represents node count. Axis scales differ across snapshots.

### Filtered Network Visualizations

| Gnutella04 | Gnutella24 | Gnutella31 |
|---|---|---|
| ![Gnutella04](figures/network_visualizations/filtered/Gnutella04.png) | ![Gnutella24](figures/network_visualizations/filtered/Gnutella24.png) | ![Gnutella31](figures/network_visualizations/filtered/Gnutella31.png) |

The filtered network visualizations were generated using Gephi with a minimum total-degree threshold of 20 and the Yifan Hu layout algorithm. These visualizations were used only for qualitative visualization purposes.

## Repository Structure

- `scripts/` — Dataset preparation, validation, quantitative analysis, and figure generation scripts.
- `results/` — Complete quantitative results in CSV format.
- `figures/` — Analysis workflow, network growth and density plots, degree distributions, and Gephi network visualizations.
- `requirements.txt` — Python dependency versions used during testing.
- `datasets/` — Created locally by the dataset preparation script.

## Reproducing the Analysis

### Tested Environment

The Python scripts were tested on macOS using an Apple M4-based system.

| Software | Version |
|---|---|
| Python | 3.9.6 |
| NetworkX | 3.2.1 |
| pandas | 2.3.3 |
| Matplotlib | 3.9.4 |
| NumPy | 2.0.2 |

### 1. Install Dependencies

From the root directory of the cloned repository, create and