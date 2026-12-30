"""Tests del generador congruencial lineal."""
from __future__ import annotations

import pytest

from src.dominio import LCGGenerator


PARAMS = dict(
    semilla=12345,
    multiplicador=1103515245,
    incremento=12345,
    modulo=2**31,
)


def test_primer_valor_conocido():
    """Con los parámetros de la práctica, el primer valor es determinista.

    X_1 = (1103515245 * 12345 + 12345) mod 2^31
        = 1406932606
    U_1 = 1406932606 / 2^31 ≈ 0.6551...
    """
    lcg = LCGGenerator(**PARAMS)
    u1 = lcg.siguiente()
    assert u1 == pytest.approx(1406932606 / 2**31, rel=0, abs=1e-15)
    assert lcg.estado_actual == 1406932606


def test_reproducibilidad():
    """Dos instancias con los mismos parámetros generan la misma secuencia."""
    a = LCGGenerator(**PARAMS).generar(100)
    b = LCGGenerator(**PARAMS).generar(100)
    assert a == b


def test_reiniciar():
    """reiniciar() vuelve al estado inicial."""
    lcg = LCGGenerator(**PARAMS)
    primera = lcg.generar(10)
    lcg.reiniciar()
    segunda = lcg.generar(10)
    assert primera == segunda


def test_rango():
    """Todos los valores están en [0, 1)."""
    valores = LCGGenerator(**PARAMS).generar(1000)
    assert all(0.0 <= v < 1.0 for v in valores)


def test_generar_negativo_falla():
    with pytest.raises(ValueError):
        LCGGenerator(**PARAMS).generar(-1)


def test_semilla_fuera_de_rango_falla():
    with pytest.raises(ValueError):
        LCGGenerator(semilla=2**31, multiplicador=1, incremento=0, modulo=2**31)


def test_modulo_invalido_falla():
    with pytest.raises(ValueError):
        LCGGenerator(semilla=0, multiplicador=1, incremento=0, modulo=0)