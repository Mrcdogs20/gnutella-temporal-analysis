from pathlib import Path
from urllib.request import urlretrieve
import gzip
import shutil
import csv

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL_DIR = ROOT / "datasets" / "original"
PROCESSED_DIR = ROOT / "datasets" / "processed"

ORIGINAL_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://snap.stanford.edu/data"

snapshots = ["04", "24", "31"]

for day in snapshots:
    dataset = f"p2p-Gnutella{day}"

    gz_path = ORIGINAL_DIR / f"{dataset}.txt.gz"
    txt_path = ORIGINAL_DIR / f"{dataset}.txt"
    csv_path = PROCESSED_DIR / f"Gnutella{day}.csv"

    # Download the original SNAP dataset if needed
    if not txt_path.exists():
        if not gz_path.exists():
            print(f"Downloading {dataset}...")
            urlretrieve(
                f"{BASE_URL}/{dataset}.txt.gz",
                gz_path
            )

        # Decompress the original dataset
        with gzip.open(gz_path, "rb") as source:
            with open(txt_path, "wb") as target:
                shutil.copyfileobj(source, target)

    # Convert the original edge list to CSV
    edge_count = 0

    with open(txt_path, "r") as source:
        with open(csv_path, "w", newline="") as target:
            writer = csv.writer(target)
            writer.writerow(["Source", "Target", "Type"])

            for line in source:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                source_node, target_node = line.split()

                writer.writerow([
                    int(source_node),
                    int(target_node),
                    "Directed"
                ])

                edge_count += 1

    print(f"Prepared {csv_path.name}: {edge_count} edges")

print("\nDataset preparation complete.")
