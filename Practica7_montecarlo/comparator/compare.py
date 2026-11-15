import csv
from stats.chi_square import ChiSquareTest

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
        py_data = read_csv("../output/python_results.csv")
        java_data = read_csv("../output/java_results.csv")
        validator = ChiSquareTest()
        
        print(f"\n{'N':<9} | {'Pi (Python)':<12} | {'Pi (Java)':<12} | {'T. Python':<10} | {'T. Java':<10} | {'P-Valor (Chi2)'}")
        print("-" * 85)
        
        for n in py_data.keys():
            p_val = validator.compare(py_data[n], java_data[n])
            
            # Validación (alfa = 0.05)
            es_igual = "Iguales" if p_val > 0.05 else "Diferentes"
            
            print(f"{n:<9} | {py_data[n]['Pi']:<12.6f} | {java_data[n]['Pi']:<12.6f} | {py_data[n]['Time']:<10.6f} | {java_data[n]['Time']:<10.6f} | {p_val:.4f} ({es_igual})")
            
        print("\n*Nota: Si P-valor > 0.05, no hay diferencia estadística entre los resultados.")
        
    except FileNotFoundError:
        print("⚠️ Error: Asegúrate de ejecutar primero Python y Java para generar los CSVs en la carpeta output.")

if __name__ == "__main__":
    main()