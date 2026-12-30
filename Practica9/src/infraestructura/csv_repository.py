"""Adaptador CSV del repositorio de resultados."""
import csv
from pathlib import Path
from typing import List

from src.dominio.resultado_simulacion import ResultadoSimulacion
from src.infraestructura.repository_port import ResultRepositoryPort


class CsvResultRepository(ResultRepositoryPort):
    def __init__(self, ruta: str = "resultados/resultados.csv"):
        self._ruta = Path(ruta)
        self._ruta.parent.mkdir(parents=True, exist_ok=True)

    def guardar(self, resultados: List[ResultadoSimulacion]) -> None:
        with self._ruta.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "n", "aceptados", "rechazados",
                "eficiencia_experimental", "eficiencia_teorica",
                "semilla", "distribucion_id",
            ])
            for r in resultados:
                writer.writerow([
                    r.n, r.aceptados, r.rechazados,
                    f"{r.eficiencia_experimental:.6f}",
                    f"{r.eficiencia_teorica:.6f}",
                    r.semilla, r.distribucion_id,
                ])

    def listar(self) -> List[ResultadoSimulacion]:
        if not self._ruta.exists():
            return []
        with self._ruta.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return [
                ResultadoSimulacion(
                    n=int(row["n"]),
                    aceptados=int(row["aceptados"]),
                    rechazados=int(row["rechazados"]),
                    eficiencia_experimental=float(row["eficiencia_experimental"]),
                    eficiencia_teorica=float(row["eficiencia_teorica"]),
                    muestras_aceptadas=[],
                    semilla=int(row["semilla"]),
                    distribucion_id=row["distribucion_id"],
                )
                for row in reader
            ]