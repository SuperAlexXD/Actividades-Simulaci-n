"""Prueba Chi-cuadrado de bondad de ajuste a U(0,1).

Implementa el algoritmo 2 de la guía:

    χ² = Σ (O_i - E_i)² / E_i     para k intervalos
    gl = k - 1
"""
from __future__ import annotations

from .p_valor import CalculadoraPValor
from .prueba import PruebaBondadAjuste


class ChiCuadradoTest(PruebaBondadAjuste):
    """Prueba χ² con `k` intervalos de igual amplitud en [0, 1)."""

    def __init__(
        self,
        calculadora: CalculadoraPValor,
        k: int = 10,
        alfa: float = 0.05,
    ) -> None:
        super().__init__(calculadora=calculadora, alfa=alfa)
        if k < 2:
            raise ValueError(f"k debe ser >= 2, recibido: {k}")
        self._k = k
        self._observadas: list[int] = []
        self._esperadas: list[float] = []
        self._gl: int = 0

    @property
    def nombre(self) -> str:
        return "Chi-cuadrado"

    @property
    def intervalos(self) -> int:
        return self._k

    # ------------------------------------------------------------------
    # Pasos del Template Method
    # ------------------------------------------------------------------
    def _preprocesar(self, secuencia: list[float]) -> None:
        n = len(secuencia)
        # Frecuencia esperada uniforme: n/k para cada intervalo
        esperada = n / self._k
        self._observadas = [0] * self._k
        self._esperadas = [esperada] * self._k
        self._gl = self._k - 1

        # Binning: intervalo i cubre [i/k, (i+1)/k)
        for v in secuencia:
            idx = int(v * self._k)
            # Protección contra v == 1.0 por redondeo (no debería ocurrir
            # porque validamos v < 1, pero es barato)
            if idx == self._k:
                idx = self._k - 1
            self._observadas[idx] += 1

    def _calcular_estadistico(self, secuencia: list[float]) -> tuple[float, dict]:
        chi2 = 0.0
        for o, e in zip(self._observadas, self._esperadas):
            if e == 0:
                continue
            chi2 += (o - e) ** 2 / e

        extras = {
            "grados_libertad": self._gl,
            "frecuencias_observadas": tuple(self._observadas),
            "frecuencias_esperadas": tuple(self._esperadas),
        }
        return chi2, extras

    def _calcular_p_valor(self, estadistico: float) -> float:
        return self._calculadora.chi_cuadrado(estadistico, self._gl)