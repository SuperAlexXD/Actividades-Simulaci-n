"""Puerto (interfaz) del generador de números aleatorios."""
from abc import ABC, abstractmethod


class RandomGeneratorPort(ABC):
    @abstractmethod
    def uniforme(self, a: float, b: float) -> float:
        ...