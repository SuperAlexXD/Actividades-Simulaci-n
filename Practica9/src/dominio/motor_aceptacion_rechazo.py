"""Motor del método de aceptación-rechazo (Template Method)."""
from typing import List

from src.dominio.calculadora_eficiencia import CalculadoraEficiencia
from src.dominio.distribucion import (
    DistribucionObjetivo,
    DistribucionPropuesta,
)
from src.dominio.resultado_simulacion import ResultadoSimulacion


class MotorAceptacionRechazo:
    """
    Implementa el esqueleto del algoritmo de Von Neumann.
    El paso variable (razon_aceptacion) lo define la DistribucionObjetivo.
    """

    def __init__(
        self,
        objetivo: DistribucionObjetivo,
        propuesta: DistribucionPropuesta,
        rng,
        semilla: int = 0,
    ):
        self._objetivo = objetivo
        self._propuesta = propuesta
        self._rng = rng
        self._semilla = semilla

    def ejecutar(self, n: int) -> ResultadoSimulacion:
        aceptados = 0
        rechazados = 0
        muestras: List[float] = []

        for _ in range(n):
            x = self._propuesta.generar_candidato(self._rng)
            u = self._rng.uniforme(0.0, 1.0)
            r = self._objetivo.razon_aceptacion(x)
            if u <= r:
                aceptados += 1
                muestras.append(x)
            else:
                rechazados += 1

        eficiencia_exp = CalculadoraEficiencia.experimental(aceptados, n)
        eficiencia_teo = CalculadoraEficiencia.teorica(
            self._objetivo.constante_m()
        )

        return ResultadoSimulacion(
            n=n,
            aceptados=aceptados,
            rechazados=rechazados,
            eficiencia_experimental=eficiencia_exp,
            eficiencia_teorica=eficiencia_teo,
            muestras_aceptadas=muestras,
            semilla=self._semilla,
            distribucion_id=self._objetivo.identificador(),
        )