"""
Facade de la practica 08.

Patron: Facade + Pipeline (orquesta los 5 algoritmos de la guia en orden).
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

from configuracion import Configuracion
from dominio.estadisticas import ResultadoEstadistico
from dominio.experimento import ExperimentoBuilder, ResultadoExperimento
from dominio.transformada import TransformadaExponencial
from infraestructura.exportador_csv import ExportadorCSV
from infraestructura.exportador_png import ExportadorPNG
from infraestructura.generador_numpy import crear_generador_uniforme


class Practica08Facade:
    def __init__(self, config: Configuracion) -> None:
        self._config = config
        self._csv = ExportadorCSV()
        self._png = ExportadorPNG()

    def ejecutar(self) -> None:
        print("=== Practica 08: Transformada Inversa ===")
        print(f"N = {self._config.n_muestras} | semilla = {self._config.semilla}")
        print(f"Salida: {self._config.carpeta_salida}\n")

        experimentos = self._ejecutar_experimentos()
        self._reportar_uniformes(experimentos)
        self._exportar_todo(experimentos)
        self._imprimir_tabla(experimentos)

        print("\n=== Fin de la practica ===")

    # --- pipeline ---
    def _ejecutar_experimentos(self) -> list[ResultadoExperimento]:
        resultados: list[ResultadoExperimento] = []
        for lam in self._config.tasas_lambda:
            generador = crear_generador_uniforme(self._config.semilla)
            transformada = TransformadaExponencial(lam)
            experimento = (
                ExperimentoBuilder()
                .con_generador(generador)
                .con_transformada(transformada)
                .con_muestras(self._config.n_muestras)
                .construir()
            )
            resultados.append(experimento.ejecutar())
        return resultados

    def _reportar_uniformes(self, experimentos: Sequence[ResultadoExperimento]) -> None:
        u = experimentos[0].uniformes
        print("--- Algoritmo 1: Generacion de uniformes ---")
        print(f"Cantidad generada: {len(u)}")
        print(f"Primeros 10 valores: {[round(v, 6) for v in u[:10]]}")
        media = sum(u) / len(u)
        var = sum((v - media) ** 2 for v in u) / len(u)
        print(f"Media experimental: {media:.6f} (teorica 0.5)")
        print(f"Varianza experimental: {var:.6f} (teorica {1/12:.6f})\n")

    def _exportar_todo(self, experimentos: Sequence[ResultadoExperimento]) -> None:
        salida = self._config.carpeta_salida

        # Algoritmo 2: primeros 10 valores y cantidad
        self._csv.exportar_muestra(
            experimentos[0].uniformes,
            salida / "uniformes.csv",
            "u",
        )

        muestras_por_lambda: dict[float, list[float]] = {}
        resultados_estadisticos: list[ResultadoEstadistico] = []

        for exp in experimentos:
            lam = exp.lam
            resultados_estadisticos.append(exp.estadisticas)

            self._csv.exportar_muestra(
                exp.exponenciales,
                salida / f"exponencial_lambda_{lam}.csv",
                "x",
            )
            self._png.histograma_vs_teorica(
                exp.exponenciales,
                lam,
                salida / f"histograma_lambda_{lam}.png",
            )
            muestras_por_lambda[lam] = exp.exponenciales

        self._png.comparativa_lambdas(
            muestras_por_lambda,
            salida / "comparativa_lambdas.png",
        )
        self._csv.exportar_tabla(
            resultados_estadisticos,
            salida / "tabla_comparativa.csv",
        )

        print("--- Archivos generados ---")
        for archivo in sorted(salida.iterdir()):
            print(f" - {archivo.name}")
        print()

    def _imprimir_tabla(self, experimentos: Sequence[ResultadoExperimento]) -> None:
        print("--- Algoritmo 4: Comparacion de medidas ---")
        encabezado = (
            f"{'lambda':>8} | {'media_teo':>10} | {'media_exp':>10} | "
            f"{'var_teo':>10} | {'var_exp':>10} | {'err_media%':>10} | {'err_var%':>10}"
        )
        print(encabezado)
        print("-" * len(encabezado))
        for exp in experimentos:
            e = exp.estadisticas
            print(
                f"{e.lam:>8.2f} | {e.media_teorica:>10.4f} | "
                f"{e.media_experimental:>10.4f} | {e.varianza_teorica:>10.4f} | "
                f"{e.varianza_experimental:>10.4f} | {e.error_media_pct:>10.2f} | "
                f"{e.error_varianza_pct:>10.2f}"
            )