"""Caso de uso: ejecutar una simulación individual."""
from src.dominio.distribucion import (
    DistribucionObjetivo,
    DistribucionPropuesta,
)
from src.dominio.motor_aceptacion_rechazo import MotorAceptacionRechazo
from src.dominio.resultado_simulacion import ResultadoSimulacion


class EjecutarSimulacionUseCase:
    def __init__(
        self,
        objetivo: DistribucionObjetivo,
        propuesta: DistribucionPropuesta,
        rng,
    ):
        self._objetivo = objetivo
        self._propuesta = propuesta
        self._rng = rng

    def ejecutar(self, n: int, semilla: int = 0) -> ResultadoSimulacion:
        motor = MotorAceptacionRechazo(
            objetivo=self._objetivo,
            propuesta=self._propuesta,
            rng=self._rng,
            semilla=semilla,
        )
        return motor.ejecutar(n)