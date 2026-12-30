"""
Configuracion (Singleton de solo lectura).

Patron: Singleton con cautela.
Motivo: punto unico de configuracion de la practica (N, tasas, rutas).
Se expone como instancia unica de solo lectura para evitar estado global mutable.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass(frozen=True)
class Configuracion:
    n_muestras: int = 10_000
    tasas_lambda: List[float] = field(default_factory=lambda: [0.5, 1.0, 2.0])
    semilla: int = 2026
    carpeta_salida: Path = field(
        default_factory=lambda: Path(__file__).resolve().parent / "salidas"
    )

    def __post_init__(self) -> None:
        if self.n_muestras <= 0:
            raise ValueError("n_muestras debe ser > 0")
        if any(lmb <= 0 for lmb in self.tasas_lambda):
            raise ValueError("Cada lambda debe ser > 0")
        self.carpeta_salida.mkdir(parents=True, exist_ok=True)


_CONFIG = Configuracion()


def obtener_configuracion() -> Configuracion:
    """Devuelve la instancia unica de configuracion (Singleton)."""
    return _CONFIG