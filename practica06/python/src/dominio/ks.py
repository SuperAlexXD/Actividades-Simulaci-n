"""Prueba Kolmogorov-Smirnov de bondad de ajuste a U(0,1).

Implementa el algoritmo 3 de la guía:

    D = sup_x |F_n(x) - F(x)|

donde F_n es la CDF empírica y F(x) = x es la CDF teórica de U(0,1).
"""
from __future__ import annotations

from .p_valor import CalculadoraPValor
from .prueba import PruebaBondadAjuste


class KolmogorovSmirnovTest(PruebaBondadAjuste):
    """Prueba KS contra la CDF uniforme estándar F(x) = x."""

    def __init__(
        self,
        calculadora: CalculadoraPValor,
        alfa: float = 0.05,
    ) -> None:
        super().__init__(calculadora=calculadora, alfa=alfa)
        self._n: int = 0

    @property
    def nombre(self) -> str:
        return "Kolmogorov-Smirnov"

    # ------------------------------------------------------------------
    # Pasos del Template Method
    # ------------------------------------------------------------------
    def _preprocesar(self, secuencia: list[float]) -> None:
        # Solo guardamos n; el ordenamiento se hace dentro del cálculo
        # para no mutar la lista original del llamador.
        self._n = len(secuencia)

    def _calcular_estadistico(self, secuencia: list[float]) -> tuple[float, dict]:
        n = self._n
        ordenada = sorted(secuencia)

        # D+ = max_i (i/n - F(x_i))
        # D- = max_i (F(x_i) - (i-1)/n)
        # D  = max(D+, D-)
        d_mas = 0.0
        d_menos = 0.0
        for i, x in enumerate(ordenada, start=1):
            f_teorica = x  # F(x) = x para U(0,1)
            f_empirica_sup = i / n
            f_empirica_inf = (i - 1) / n

            d_mas = max(d_mas, f_empirica_sup - f_teorica)
            d_menos = max(d_menos, f_teorica - f_empirica_inf)

        d = max(d_mas, d_menos)
        # Extras vacío: KS no reporta frecuencias ni gl
        return d, {}

    def _calcular_p_valor(self, estadistico: float) -> float:
        return self._calculadora.kolmogorov_smirnov(estadistico, self._n)