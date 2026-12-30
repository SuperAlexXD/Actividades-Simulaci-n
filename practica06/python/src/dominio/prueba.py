"""Interfaz Strategy + Template Method para pruebas de bondad de ajuste."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .p_valor import CalculadoraPValor
from .resultado import ResultadoPrueba


class PruebaBondadAjuste(ABC):
    """Esqueleto común de una prueba de bondad de ajuste.

    Template Method: `ejecutar()` define el algoritmo
    (validar → preprocesar → estadístico → p-valor → construir resultado)
    y las subclases solo implementan los pasos variables.
    """

    def __init__(self, calculadora: CalculadoraPValor, alfa: float = 0.05) -> None:
        if not (0.0 < alfa < 1.0):
            raise ValueError(f"alfa debe estar en (0, 1), recibido: {alfa}")
        self._calculadora = calculadora
        self._alfa = alfa

    @property
    def nombre(self) -> str:
        """Nombre legible de la prueba. Por defecto, el de la clase."""
        return self.__class__.__name__

    @property
    def alfa(self) -> float:
        return self._alfa

    # ------------------------------------------------------------------
    # Template Method
    # ------------------------------------------------------------------
    def ejecutar(self, secuencia: list[float]) -> ResultadoPrueba:
        """Ejecuta la prueba sobre una secuencia en [0, 1)."""
        self._validar(secuencia)
        self._preprocesar(secuencia)

        estadistico, extras = self._calcular_estadistico(secuencia)
        p_valor = self._calcular_p_valor(estadistico)

        return ResultadoPrueba(
            nombre=self.nombre,
            estadistico=estadistico,
            p_valor=p_valor,
            alfa=self._alfa,
            grados_libertad=extras.get("grados_libertad"),
            frecuencias_observadas=extras.get("frecuencias_observadas"),
            frecuencias_esperadas=extras.get("frecuencias_esperadas"),
        )

    # ------------------------------------------------------------------
    # Pasos del Template Method
    # ------------------------------------------------------------------
    def _validar(self, secuencia: list[float]) -> None:
        """Validación común a todas las pruebas."""
        if not secuencia:
            raise ValueError("La secuencia no puede estar vacía")
        for i, v in enumerate(secuencia):
            if not (0.0 <= v < 1.0):
                raise ValueError(
                    f"Valor fuera de [0,1) en posición {i}: {v}"
                )

    @abstractmethod
    def _preprocesar(self, secuencia: list[float]) -> None:
        """Prepara estructuras auxiliares (bins, ordenamiento, etc.)."""

    @abstractmethod
    def _calcular_estadistico(self, secuencia: list[float]) -> tuple[float, dict]:
        """Devuelve (estadistico, extras).

        `extras` puede contener:
        - "grados_libertad": int (solo χ²)
        - "frecuencias_observadas": tuple[int, ...] (solo χ²)
        - "frecuencias_esperadas": tuple[float, ...] (solo χ²)
        """

    @abstractmethod
    def _calcular_p_valor(self, estadistico: float) -> float:
        """Calcula el p-valor a partir del estadístico."""