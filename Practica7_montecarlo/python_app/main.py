from config.settings import Config
from core.pi_sim import PiSimulation
from data.repository import CSVRepository

def main():
    config = Config()
    sim = PiSimulation()
    repo = CSVRepository()
    
    results = []
    print("--- Simulacion Independiente en Python ---")
    for n in config.samples:
        res = sim.execute(n, config.seed)
        results.append(res)
        print(f"Python | N: {n:7d} | Pi: {res['Pi']:.6f} | Tiempo: {res['Time']:.6f} s")
        
    repo.save("python_results.csv", results)
    print("[OK] Resultados de Python exportados a output/python_results.csv")

if __name__ == "__main__":
    main()