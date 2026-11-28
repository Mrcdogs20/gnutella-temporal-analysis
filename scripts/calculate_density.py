import csv
from pathlib import Path


import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'datasets' / 'processed'

files = [
    "Gnutella04.csv",
    "Gnutella24.csv",
    "Gnutella31.csv"
]

results = []

for filename in files:
    G = nx.read_edgelist(
        DATA_DIR / filename,
        delimiter=",",
        comments="Source",
        create_using=nx.DiGraph(),
        nodetype=int,
        data=(("Type", str),)
    )

    density = nx.density(G)

    print(f"\nDataset: {filename}")
    print(f"Nodes: {G.number_of_nodes()}")
    print(f"Edges: {G.number_of_edges()}")
    print(f"Network Density: {density:.8f}")

    results.append({
        "Snapshot": filename.replace(".csv", ""),
        "Nodes": G.number_of_nodes(),
        "Directed Edges": G.number_of_edges(),
        "Density": density
    })


output_path = ROOT / "results" / "gnutella_network_statistics.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

print(f"\nResults saved to {output_path}")
