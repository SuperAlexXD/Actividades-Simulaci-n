import csv
from pathlib import Path
from stats.chi_square import ChiSquareTest

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"

def read_csv(filepath):
    data = {}
    with open(filepath, mode='r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            n = int(row['N'])
            data[n] = {
                'Pi': float(row['Pi']),
                'Time': float(row['Time']),
                'Hits': int(row['Hits']),
                'Misses': int(row['Misses'])
            }
    return data

def main():
    try:
        py_data = read_csv(OUTPUT_DIR / "python_results.csv")
        java_data = read_csv(OUTPUT_DIR / "java_results.csv")
        validator = ChiSquareTest()

        print(f"\n{'N':<9} | {'Pi (Python)':<12} | {'Pi (Java)':<12} | {'T. Python':<10} | {'T. Java':<10} | {'P-Valor (Chi2)'}")
        print("-" * 85)

        for n in py_data.keys():
            p_val = validator.compare(py_data[n], java_data[n])

            # Validacion (alfa = 0.05)
            es_igual = "Iguales" if p_val > 0.05 else "Diferentes"

            print(f"{n:<9} | {py_data[n]['Pi']:<12.6f} | {java_data[n]['Pi']:<12.6f} | {py_data[n]['Time']:<10.6f} | {java_data[n]['Time']:<10.6f} | {p_val:.4f} ({es_igual})")

        print("\n*Nota: Si P-valor > 0.05, no hay diferencia estadistica entre los resultados.")

    except FileNotFoundError:
        print("[!] Error: Ejecuta primero Python y Java para generar los CSVs en la carpeta output.")

if __name__ == "__main__":
    main()
