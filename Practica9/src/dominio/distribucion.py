"""Interfaces base del dominio (Strategy). No dependen de frameworks."""
from abc import ABC, abstractmethod
from typing import Tuple


class Distribucion(ABC):
    """Contrato común para cualquier distribución de probabilidad."""

    @abstractmethod
    def pdf(self, x: float) -> float:
        """Densidad de probabilidad en x."""
        ...

    @abstractmethod
    def soporte(self) -> Tuple[float, float]:
        """Intervalo [a, b] donde está definida la distribución."""
        ...


class DistribucionObjetivo(Distribucion, ABC):
    """Distribución objetivo f(x). Añade la razón de aceptación (paso variable)."""

    @abstractmethod
    def constante_m(self) -> float:
        """Constante M = max(f(x)/g(x))."""
        ...

    @abstractmethod
    def razon_aceptacion(self, x: float) -> float:
        """Devuelve f(x) / (M * g(x)) para el criterio U <= R."""
        ...

    @abstractmethod
    def identificador(self) -> str:
        """Nombre legible para reportes."""
        ...


class DistribucionPropuesta(Distribucion, ABC):
    """Distribución propuesta g(x). Debe poder generar candidatos."""

    @abstractmethod
    def generar_candidato(self, rng) -> float:
        """Genera un valor X ~ g(x) usando el RNG inyectado."""
        ...