"""Adaptador NumPy del puerto RNG."""
import numpy as np

from src.infraestructura.rng_port import RandomGeneratorPort


class NumpyRandomGenerator(RandomGeneratorPort):
    def __init__(self, semilla: int = 0):
        self._rng = np.random.default_rng(semilla)
        self.semilla = semilla

    def uniforme(self, a: float, b: float) -> float:
        return float(self._rng.uniform(a, b))