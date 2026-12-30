"""Orquestador CLI: ejecuta escenarios, guarda y grafica."""
from src.aplicacion.comparar_escenarios import CompararEscenariosUseCase
from src.aplicacion.generar_reporte import GenerarReporteUseCase
from src.dominio.distribuciones_concretas import (
    DistribucionCuadratica,
    DistribucionLineal,
    DistribucionPropuestaUniforme,
)
from src.infraestructura.csv_repository import CsvResultRepository
from src.infraestructura.matplotlib_visualizer import MatplotlibVisualizer
from src.infraestructura.numpy_rng import NumpyRandomGenerator


def main():
    escenarios = [1000, 5000, 10000]

    configuraciones = [
        ("lineal", DistribucionLineal()),
        ("cuadratica", DistribucionCuadratica()),
    ]

    propuesta = DistribucionPropuestaUniforme()
    rng_factory = lambda semilla: NumpyRandomGenerator(semilla)
    visualizer = MatplotlibVisualizer()
    repo = CsvResultRepository("resultados/resultados.csv")

    todos = []
    for nombre, objetivo in configuraciones:
        print(f"\n===== Distribución objetivo: {nombre} =====")
        caso = CompararEscenariosUseCase(
            objetivo=objetivo,
            propuesta=propuesta,
            rng_factory=rng_factory,
            semilla_base=42,
        )
        resultados = caso.ejecutar(escenarios)
        reporte = GenerarReporteUseCase(resultados)
        print(reporte.tabla_texto())
        print()
        print(reporte.resumen_analitico())

        # Gráficos por escenario
        for r in resultados:
            ruta_hist = f"resultados/hist_{nombre}_N{r.n}.png"
            visualizer.histograma_con_curva(
                muestras=r.muestras_aceptadas,
                objetivo=objetivo,
                titulo=f"{nombre} — N={r.n}",
                ruta_salida=ruta_hist,
            )
        # Gráfico de eficiencia por distribución
        ruta_eff = f"resultados/eficiencia_{nombre}.png"
        visualizer.grafico_eficiencia(resultados, ruta_eff)
        todos.extend(resultados)

    repo.guardar(todos)
    print("\nResultados guardados en resultados/resultados.csv")


if __name__ == "__main__":
    main()