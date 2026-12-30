"""
Estrategias de Transformada Inversa.

Patron: Strategy.
Motivo: la guia pide Transformada Inversa (exponencial); Strategy deja abierta
la extension a otras distribuciones sin modificar el pipeline.
"""

from __future__ import annotations

import math
from abc import ABC, abstractmethod


class ITransformada(ABC):
    """Interfaz de la Transformada Inversa."""

    @abstractmethod
    def transformar(self, u: list[float]) -> list[float]:
        raise NotImplementedError

    @abstractmethod
    def nombre(self) -> str:
        raise NotImplementedError


class TransformadaExponencial(ITransformada):
    """X = -ln(1 - U) / lambda."""

    def __init__(self, lam: float) -> None:
        if lam <= 0:
            raise ValueError("lambda debe ser > 0")
        self._lambda = float(lam)

    @property
    def lam(self) -> float:
        return self._lambda

    def transformar(self, u: list[float]) -> list[float]:
        return [-math.log(1.0 - valor) / self._lambda for valor in u]

    def nombre(self) -> str:
        return f"Exponencial(lambda={self._lambda})"