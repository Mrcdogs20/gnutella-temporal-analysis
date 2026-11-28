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

threshold = 20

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

    selected_nodes = [
        node for node, degree in G.degree()
        if degree >= threshold
    ]

    filtered_G = G.subgraph(selected_nodes)

    print(f"\nDataset: {filename}")
    print(f"Original nodes: {G.number_of_nodes()}")
    print(f"Original edges: {G.number_of_edges()}")
    print(f"Filtered nodes: {filtered_G.number_of_nodes()}")
    print(f"Filtered edges: {filtered_G.number_of_edges()}")
    print(
        f"Nodes retained: "
        f"{filtered_G.number_of_nodes() / G.number_of_nodes() * 100:.2f}%"
    )
    print(
        f"Edges retained: "
        f"{filtered_G.number_of_edges() / G.number_of_edges() * 100:.2f}%"
    )

    results.append({
        "Snapshot": filename.replace(".csv", ""),
        "Degree Threshold": threshold,
        "Original Nodes": G.number_of_nodes(),
        "Original Edges": G.number_of_edges(),
        "Filtered Nodes": filtered_G.number_of_nodes(),
        "Filtered Edges": filtered_G.number_of_edges(),
        "Nodes Retained Percentage": (
            filtered_G.number_of_nodes() / G.number_of_nodes() * 100
        ),
        "Edges Retained Percentage": (
            filtered_G.number_of_edges() / G.number_of_edges() * 100
        )
    })


output_path = ROOT / "results" / "gnutella_filtered_statistics.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

print(f"\nResults saved to {output_path}")
