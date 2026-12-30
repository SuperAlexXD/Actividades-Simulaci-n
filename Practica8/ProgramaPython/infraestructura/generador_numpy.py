"""
Adaptador concreto del generador uniforme usando NumPy.

Patron: Factory Method (la funcion crear_generador_uniforme es el punto de creacion)
       + Adapter (implementa el puerto IGeneradorUniforme con NumPy).
"""

from __future__ import annotations

import numpy as np

from dominio.generador import IGeneradorUniforme


class GeneradorNumpy(IGeneradorUniforme):
    """Genera U(0,1) con numpy.random.uniform usando semilla fija."""

    def __init__(self, semilla: int) -> None:
        self._rng = np.random.default_rng(semilla)

    def generar(self, n: int) -> list[float]:
        if n <= 0:
            raise ValueError("n debe ser > 0")
        return self._rng.uniform(0.0, 1.0, n).tolist()


def crear_generador_uniforme(semilla: int) -> IGeneradorUniforme:
    """Factory Method: devuelve un generador concreto."""
    return GeneradorNumpy(semilla=semilla)