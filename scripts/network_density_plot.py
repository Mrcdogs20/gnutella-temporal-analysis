import pandas as pd
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
FIGURES_DIR = ROOT / 'figures'

days = [4, 24, 31]
stats = pd.read_csv(ROOT / "results" / "gnutella_network_statistics.csv")
nodes = stats["Nodes"].tolist()
edges = stats["Directed Edges"].tolist()

density = [
    m / (n * (n - 1))
    for n, m in zip(nodes, edges)
]

fig, ax = plt.subplots(figsize=(6, 3.5))

ax.plot(days, density, marker="o", linewidth=2)

ax.set_xlabel("Network Snapshot (2002)")
ax.set_ylabel("Network Density")

ax.set_xticks(days)
ax.set_xticklabels(["Aug 4", "Aug 24", "Aug 31"])

ax.set_ylim(0, 0.0004)
ax.ticklabel_format(style="plain", axis="y")

for day, value in zip(days, density):
    ax.annotate(
        f"{value:.8f}",
        (day, value),
        textcoords="offset points",
        xytext=(0, 10),
        ha="center",
        fontsize=8
    )

ax.margins(x=0.15)

plt.tight_layout()

plt.savefig(FIGURES_DIR / "network_density.pdf", bbox_inches="tight")
plt.savefig(FIGURES_DIR / "network_density.png", dpi=300, bbox_inches="tight")

plt.close(fig)
