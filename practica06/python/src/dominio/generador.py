"""Interfaz Strategy para generadores de números pseudoaleatorios."""
from __future__ import annotations

from abc import ABC, abstractmethod


class GeneradorPseudoaleatorio(ABC):
    """Contrato común para cualquier generador de números en [0, 1).

    Cualquier generador concreto (LCG, Mersenne-Twister, etc.) debe
    implementar `siguiente()` y `generar(n)`.
    """

    @abstractmethod
    def siguiente(self) -> float:
        """Devuelve el siguiente número pseudoaleatorio en [0, 1)."""

    @abstractmethod
    def reiniciar(self) -> None:
        """Reinicia el generador a su estado inicial (semilla)."""

    def generar(self, n: int) -> list[float]:
        """Genera `n` números. Implementación por defecto basada en
        `siguiente()`. Las subclases pueden sobrescribirla si tienen
        una forma más eficiente (p. ej., vectorizada)."""
        if n < 0:
            raise ValueError(f"n debe ser >= 0, recibido: {n}")
        return [self.siguiente() for _ in range(n)]