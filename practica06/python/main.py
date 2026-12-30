from __future__ import annotations

import argparse
from pathlib import Path

from src.aplicacion.benchmark import BenchmarkRunner, ResultadoBenchmark
from src.aplicacion.experimento import ConfiguracionExperimento
from src.infraestructura.reporte_csv import ReporteCSV


def main() -> None:
    parser = argparse.ArgumentParser(description="Practica 06 - Simulacion")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "config" / "parametros.json",
        help="Ruta al archivo de configuración JSON",
    )
    args = parser.parse_args()

    config = ConfiguracionExperimento.desde_json(args.config)
    runner = BenchmarkRunner(config)

    print("Calentando intérprete...")
    runner.warmup()
    print("Ejecutando benchmark...")
    resultados = runner.ejecutar_todos()

    # Escribir CSV (las rutas relativas se resuelven respecto a la raíz del proyecto)
    dir_datos = Path(config.salida.directorio_datos)
    if not dir_datos.is_absolute():
        config_abs = args.config.resolve()
        base = config_abs.parent.parent if config_abs.parent.name == "config" else Path.cwd()
        dir_datos = (base / dir_datos).resolve()
    reporte = ReporteCSV(dir_datos, config.salida.prefijo_python)

    for rb in resultados:
        # Regenerar la secuencia para el CSV (determinista, coste bajo)
        from src.dominio import LCGGenerator
        gen = LCGGenerator(
            semilla=config.lcg.semilla,
            multiplicador=config.lcg.multiplicador,
            incremento=config.lcg.incremento,
            modulo=config.lcg.modulo,
        )
        secuencia = gen.generar(rb.n)
        reporte.escribir_secuencia(rb.n, secuencia)

    reporte.escribir_resultados(resultados)

    _imprimir_tabla(resultados)


def _imprimir_tabla(resultados: list[ResultadoBenchmark]) -> None:
    print()
    print(f"{'n':<9} | {'Gen (ms)':>12} | {'Chi2 (ms)':>12} | {'KS (ms)':>12} | {'Total (ms)':>12} | Decisiones")
    print("-" * 95)
    for rb in resultados:
        chi = "rechaza" if rb.chi_cuadrado.rechaza_h0 else "no_rechaza"
        ks = "rechaza" if rb.kolmogorov_smirnov.rechaza_h0 else "no_rechaza"
        print(
            f"{rb.n:<9} | "
            f"{rb.tiempo_generacion_ns / 1_000_000.0:12.3f} | "
            f"{rb.tiempo_chi_cuadrado_ns / 1_000_000.0:12.3f} | "
            f"{rb.tiempo_kolmogorov_smirnov_ns / 1_000_000.0:12.3f} | "
            f"{rb.tiempo_total_ms:12.3f} | "
            f"chi2={chi} ks={ks}"
        )
    print()


if __name__ == "__main__":
    main()