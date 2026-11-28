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

    # Calculate weakly connected components
    components = list(nx.weakly_connected_components(G))

    # Find the largest weakly connected component
    largest_wcc = max(components, key=len)

    total_nodes = G.number_of_nodes()
    largest_size = len(largest_wcc)
    largest_percentage = (largest_size / total_nodes) * 100

    print(f"\nDataset: {filename}")
    print(f"Total Nodes: {total_nodes}")
    print(f"Number of WCCs: {len(components)}")
    print(f"Largest WCC Size: {largest_size}")
    print(f"Largest WCC Percentage: {largest_percentage:.2f}%")

    results.append({
        "Snapshot": filename.replace(".csv", ""),
        "Total Nodes": total_nodes,
        "Number of WCCs": len(components),
        "Largest WCC Size": largest_size,
        "Largest WCC Percentage": largest_percentage,
        "Nodes Outside Largest WCC": total_nodes - largest_size
    })


output_path = ROOT / "results" / "gnutella_wcc_statistics.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

print(f"\nResults saved to {output_path}")
