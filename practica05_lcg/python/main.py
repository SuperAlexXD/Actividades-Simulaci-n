import os
from lcg import ParametrosLCG, LCG
from analisis import detectar_periodo, comparar, estadisticas
from io_utils import exportar_csv, imprimir_tabla


def experimento_base():
    print("=== Experimento base ===")
    print("a=1664525, c=1013904223, m=2^22, semilla=12345, n=10000")
    p = ParametrosLCG()
    lcg = LCG(p)
    secuencia = lcg.generarU(p.n)

    print(f"Primeras 5 U: {[f'{u:.6f}' for u in secuencia[:5]]}")

    lcg_x = LCG(p)
    xs = lcg_x.generar(p.n)
    periodo = detectar_periodo(xs)
    print(f"Período detectado: {periodo if periodo != -1 else 'no detectado en 10000 muestras'}")

    print(f"Estadísticas: {estadisticas(secuencia)}")

    os.makedirs("docs", exist_ok=True)
    exportar_csv(secuencia, os.path.join("docs", "tabla_comparativa.csv"))
    print("CSV exportado en docs/tabla_comparativa.csv")


def experimento_cambio_semilla():
    print("\n=== Cambio de semilla (54321) ===")
    p = ParametrosLCG(semilla=54321)
    lcg = LCG(p)
    secuencia = lcg.generarU(p.n)
    print(f"Primeras 5 U: {[f'{u:.6f}' for u in secuencia[:5]]}")
    print(f"Estadísticas: {estadisticas(secuencia)}")


def main():
    experimento_base()
    experimento_cambio_semilla()


if __name__ == "__main__":
    main()