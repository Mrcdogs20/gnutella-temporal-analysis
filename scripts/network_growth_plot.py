import pandas as pd
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = ROOT / 'figures'
import numpy as np

stats = pd.read_csv(ROOT / "results" / "gnutella_network_statistics.csv")
nodes = stats["Nodes"].tolist()
edges = stats["Directed Edges"].tolist()

snapshots = stats["Snapshot"].tolist()

x = np.arange(len(snapshots))
width = 0.35

fig, ax = plt.subplots(figsize=(6, 3.5))

bars1 = ax.bar(x - width/2, nodes, width, label="Nodes")
bars2 = ax.bar(x + width/2, edges, width, label="Directed Edges")

ax.set_xlabel("Network Snapshot")
ax.set_ylabel("Count")
ax.set_xticks(x)
ax.set_xticklabels(snapshots)
ax.set_ylim(0, 170000)
ax.legend()

ax.bar_label(bars1, fmt="{:,.0f}", padding=3, fontsize=8)
ax.bar_label(bars2, fmt="{:,.0f}", padding=3, fontsize=8)

plt.tight_layout()

plt.savefig(FIGURES_DIR / "network_growth.pdf", bbox_inches="tight")
plt.savefig(FIGURES_DIR / "network_growth.png", dpi=300, bbox_inches="tight")

plt.close(fig)
