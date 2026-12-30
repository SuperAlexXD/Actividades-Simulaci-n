"""Caso de uso: comparar N = 1000, 5000, 10000."""
from typing import List

from src.aplicacion.ejecutar_simulacion import EjecutarSimulacionUseCase
from src.dominio.distribucion import (
    DistribucionObjetivo,
    DistribucionPropuesta,
)
from src.dominio.resultado_simulacion import ResultadoSimulacion


class CompararEscenariosUseCase:
    def __init__(
        self,
        objetivo: DistribucionObjetivo,
        propuesta: DistribucionPropuesta,
        rng_factory,
        semilla_base: int = 42,
    ):
        self._objetivo = objetivo
        self._propuesta = propuesta
        self._rng_factory = rng_factory
        self._semilla_base = semilla_base

    def ejecutar(self, escenarios: List[int]) -> List[ResultadoSimulacion]:
        resultados = []
        for i, n in enumerate(escenarios):
            semilla = self._semilla_base + i
            rng = self._rng_factory(semilla)
            caso = EjecutarSimulacionUseCase(
                self._objetivo, self._propuesta, rng
            )
            resultados.append(caso.ejecutar(n, semilla))
        return resultados