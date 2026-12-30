"""Generador congruencial lineal (LCG).

Implementa el algoritmo descrito en la guía:

    X_{n+1} = (a * X_n + c) mod m
    U_n     = X_n / m

con X_0 = semilla.
"""
from __future__ import annotations

from .generador import GeneradorPseudoaleatorio


class LCGGenerator(GeneradorPseudoaleatorio):
    """Generador congruencial lineal con parámetros configurables.

    Parámetros
    ----------
    semilla : int
        Valor inicial X_0. Debe cumplir 0 <= semilla < modulo.
    multiplicador : int
        Constante 'a'.
    incremento : int
        Constante 'c'.
    modulo : int
        Constante 'm' (debe ser > 0).

    Notas
    -----
    Para garantizar periodo completo se recomienda que los parámetros
    cumplan el teorema de Hull-Dobell. Los valores por defecto de la
    práctica (a=1103515245, c=12345, m=2^31) lo cumplen.
    """

    def __init__(
        self,
        semilla: int,
        multiplicador: int,
        incremento: int,
        modulo: int,
    ) -> None:
        if modulo <= 0:
            raise ValueError(f"modulo debe ser > 0, recibido: {modulo}")
        if not (0 <= semilla < modulo):
            raise ValueError(
                f"semilla debe cumplir 0 <= semilla < {modulo}, "
                f"recibido: {semilla}"
            )
        self._semilla_inicial = semilla
        self._a = multiplicador
        self._c = incremento
        self._m = modulo
        self._x = semilla  # estado actual X_n

    # ------------------------------------------------------------------
    # Propiedades de solo lectura (útiles para tests y reportes)
    # ------------------------------------------------------------------
    @property
    def semilla_inicial(self) -> int:
        return self._semilla_inicial

    @property
    def multiplicador(self) -> int:
        return self._a

    @property
    def incremento(self) -> int:
        return self._c

    @property
    def modulo(self) -> int:
        return self._m

    @property
    def estado_actual(self) -> int:
        return self._x

    # ------------------------------------------------------------------
    # Contrato GeneradorPseudoaleatorio
    # ------------------------------------------------------------------
    def siguiente(self) -> float:
        """Calcula X_{n+1}, actualiza el estado y devuelve U = X/m.

        Importante: el valor devuelto es X_{n+1}/m, NO X_n/m. Es decir,
        el primer `siguiente()` devuelve el primer número generado, no
        la semilla. Esto coincide con la guía (pasos 5-8: multiplicar,
        sumar, módulo, dividir, almacenar) y con la secuencia que
        replicará Java.
        """
        self._x = (self._a * self._x + self._c) % self._m
        return self._x / self._m

    def reiniciar(self) -> None:
        self._x = self._semilla_inicial

    # ------------------------------------------------------------------
    # Utilidades
    # ------------------------------------------------------------------
    def __repr__(self) -> str:
        return (
            f"LCGGenerator(semilla={self._semilla_inicial}, "
            f"a={self._a}, c={self._c}, m={self._m})"
        )