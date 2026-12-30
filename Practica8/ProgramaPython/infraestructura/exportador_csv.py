"""
Adaptador de exportacion a CSV.

Patron: Adapter (implementa el puerto IExportador con Pandas).
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

import pandas as pd

from dominio.estadisticas import ResultadoEstadistico


class IExportadorCSV:
    def exportar_muestra(self, muestra: Sequence[float], ruta: Path, columna: str) -> None:
        raise NotImplementedError

    def exportar_tabla(self, resultados: Sequence[ResultadoEstadistico], ruta: Path) -> None:
        raise NotImplementedError


class ExportadorCSV(IExportadorCSV):
    def exportar_muestra(self, muestra: Sequence[float], ruta: Path, columna: str) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame({columna: list(muestra)}).to_csv(ruta, index=False)

    def exportar_tabla(self, resultados: Sequence[ResultadoEstadistico], ruta: Path) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        filas = [
            {
                "lambda": r.lam,
                "media_teorica": r.media_teorica,
                "media_experimental": r.media_experimental,
                "varianza_teorica": r.varianza_teorica,
                "varianza_experimental": r.varianza_experimental,
                "error_media_pct": r.error_media_pct,
                "error_varianza_pct": r.error_varianza_pct,
            }
            for r in resultados
        ]
        pd.DataFrame(filas).to_csv(ruta, index=False)