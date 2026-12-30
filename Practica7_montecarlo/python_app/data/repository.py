import csv
from pathlib import Path

class CSVRepository:
    OUTPUT_DIR = Path(__file__).resolve().parents[2] / "output"

    def save(self, filename, data):
        self.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        filepath = self.OUTPUT_DIR / filename

        with open(filepath, mode='w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["N", "Pi", "Time", "Hits", "Misses"])
            writer.writeheader()
            writer.writerows(data)
