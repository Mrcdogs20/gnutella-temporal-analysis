from pathlib import Path


import csv
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'datasets' / 'processed'

files = [
    "Gnutella04.csv",
    "Gnutella24.csv",
    "Gnutella31.csv"
]

for filename in files:
    nodes = set()
    edges = []
    duplicates = 0
    self_loops = 0
    invalid_rows = 0

    with open(DATA_DIR / filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                source = int(row["Source"])
                target = int(row["Target"])
                edge_type = row["Type"]

                if edge_type != "Directed":
                    invalid_rows += 1
                    continue

                edges.append((source, target))
                nodes.update([source, target])

                if source == target:
                    self_loops += 1

            except (ValueError, TypeError, KeyError):
                invalid_rows += 1

    edge_counts = Counter(edges)
    duplicates = sum(
        count - 1 for count in edge_counts.values()
        if count > 1
    )

    print(f"\nDataset: {filename}")
    print(f"Unique nodes: {len(nodes)}")
    print(f"Total edge records: {len(edges)}")
    print(f"Unique directed edges: {len(edge_counts)}")
    print(f"Duplicate edge records: {duplicates}")
    print(f"Self-loops: {self_loops}")
    print(f"Invalid/missing rows: {invalid_rows}")
