"""
Puerto del generador de numeros uniformes U(0,1).

Patron: Puerto (arquitectura hexagonal) + Factory Method (implementado en infraestructura).
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class IGeneradorUniforme(ABC):
    """Interfaz que todo generador de uniformes debe cumplir."""

    @abstractmethod
    def generar(self, n: int) -> list[float]:
        """Devuelve una lista de n valores U(0,1)."""
        raise NotImplementedError