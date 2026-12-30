"""
Experimento con Template Method + Builder.

Patron: Template Method (ExperimentoBase fija el esqueleto)
       + Builder (ExperimentoBuilder configura N, lambda, semilla).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from dominio.estadisticas import ResultadoEstadistico, calcular_estadisticas
from dominio.generador import IGeneradorUniforme
from dominio.transformada import ITransformada


@dataclass
class ResultadoExperimento:
    lam: float
    uniformes: list[float]
    exponenciales: list[float]
    estadisticas: ResultadoEstadistico


class ExperimentoBase(ABC):
    """Template Method: esqueleto fijo del experimento."""

    def __init__(
        self,
        generador: IGeneradorUniforme,
        transformada: ITransformada,
        n: int,
    ) -> None:
        if n <= 0:
            raise ValueError("n debe ser > 0")
        self._generador = generador
        self._transformada = transformada
        self._n = n

    def ejecutar(self) -> ResultadoExperimento:
        uniformes = self._generar()
        exponenciales = self._transformar(uniformes)
        estadisticas = self._calcular(exponenciales)
        self._hook_post_calculo(estadisticas)
        return ResultadoExperimento(
            lam=getattr(self._transformada, "lam", float("nan")),
            uniformes=uniformes,
            exponenciales=exponenciales,
            estadisticas=estadisticas,
        )

    # --- pasos del template ---
    def _generar(self) -> list[float]:
        return self._generador.generar(self._n)

    def _transformar(self, u: list[float]) -> list[float]:
        return self._transformada.transformar(u)

    def _calcular(self, x: list[float]) -> ResultadoEstadistico:
        lam = getattr(self._transformada, "lam", None)
        if lam is None:
            raise ValueError("La transformada no expone lambda")
        return calcular_estadisticas(x, lam)

    def _hook_post_calculo(self, _estadisticas: ResultadoEstadistico) -> None:
        """Hook opcional; por defecto no hace nada."""
        return None


class ExperimentoExponencial(ExperimentoBase):
    """Implementacion concreta del template para la exponencial."""

    def _hook_post_calculo(self, estadisticas: ResultadoEstadistico) -> None:
        print(
            f"[lambda={estadisticas.lam}] "
            f"media_exp={estadisticas.media_experimental:.4f} "
            f"var_exp={estadisticas.varianza_experimental:.4f} "
            f"error_media={estadisticas.error_media_pct:.2f}% "
            f"error_var={estadisticas.error_varianza_pct:.2f}%"
        )


class ExperimentoBuilder:
    """Builder para configurar el experimento paso a paso."""

    def __init__(self) -> None:
        self._generador: IGeneradorUniforme | None = None
        self._transformada: ITransformada | None = None
        self._n: int = 10_000

    def con_generador(self, generador: IGeneradorUniforme) -> "ExperimentoBuilder":
        self._generador = generador
        return self

    def con_transformada(self, transformada: ITransformada) -> "ExperimentoBuilder":
        self._transformada = transformada
        return self

    def con_muestras(self, n: int) -> "ExperimentoBuilder":
        self._n = n
        return self

    def construir(self) -> ExperimentoBase:
        if self._generador is None or self._transformada is None:
            raise ValueError("Faltan generador o transformada en el Builder")
        return ExperimentoExponencial(
            generador=self._generador,
            transformada=self._transformada,
            n=self._n,
        )