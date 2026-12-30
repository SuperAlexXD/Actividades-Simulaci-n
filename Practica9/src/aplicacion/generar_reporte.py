"""Caso de uso: construir tabla y análisis a partir de resultados."""
from typing import List

from src.dominio.resultado_simulacion import ResultadoSimulacion


class GenerarReporteUseCase:
    def __init__(self, resultados: List[ResultadoSimulacion]):
        self._resultados = resultados

    def tabla_texto(self) -> str:
        header = (
            f"{'N':>7} | {'Aceptados':>10} | {'Rechazados':>11} | "
            f"{'Efic. Exp %':>11} | {'Efic. Teo %':>11} | {'Desv. %':>8}"
        )
        sep = "-" * len(header)
        lineas = [header, sep]
        for r in self._resultados:
            lineas.append(
                f"{r.n:>7} | {r.aceptados:>10} | {r.rechazados:>11} | "
                f"{r.eficiencia_experimental:>11.4f} | "
                f"{r.eficiencia_teorica:>11.4f} | {r.desviacion:>8.4f}"
            )
        return "\n".join(lineas)

    def resumen_analitico(self) -> str:
        if not self._resultados:
            return "Sin resultados."
        lineas = []
        for r in self._resultados:
            lineas.append(
                f"- N={r.n}: eficiencia experimental {r.eficiencia_experimental:.4f}% "
                f"vs teórica {r.eficiencia_teorica:.4f}% "
                f"(desviación {r.desviacion:.4f} pp)."
            )
        tendencia = self._resultados[-1].desviacion < self._resultados[0].desviacion
        lineas.append(
            f"\nObservación: la desviación {'disminuye' if tendencia else 'no disminuye'} "
            f"al aumentar N, consistente con la ley de los grandes números."
        )
        return "\n".join(lineas)