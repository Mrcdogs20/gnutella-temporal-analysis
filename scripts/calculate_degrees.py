from pathlib import Path


import networkx as nx
import pandas as pd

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

    # Extract degree values for every node
    in_degrees = [d for _, d in G.in_degree()]
    out_degrees = [d for _, d in G.out_degree()]
    total_degrees = [d for _, d in G.degree()]

    # Calculate statistics for each degree type
    for degree_type, values in [
        ("In-Degree", in_degrees),
        ("Out-Degree", out_degrees),
        ("Total Degree", total_degrees)
    ]:
        series = pd.Series(values)

        results.append({
            "Snapshot": filename.replace(".csv", ""),
            "Degree Type": degree_type,
            "Mean": series.mean(),
            "Median": series.median(),
            "Maximum": series.max(),
            "Std Dev": series.std()
        })

df = pd.DataFrame(results)

print(df.to_string(index=False, float_format="%.4f"))

df.to_csv(ROOT / "results" / "gnutella_degree_statistics.csv", index=False)
