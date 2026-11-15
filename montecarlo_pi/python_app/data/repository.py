import csv
import os

class CSVRepository:
    def save(self, filename, data):
        os.makedirs("../output", exist_ok=True) # Asegura que la carpeta exista
        filepath = f"../output/{filename}"
        
        with open(filepath, mode='w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=["N", "Pi", "Time", "Hits", "Misses"])
            writer.writeheader()
            writer.writerows(data)