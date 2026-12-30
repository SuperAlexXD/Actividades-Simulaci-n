"""Tests de la prueba Chi-cuadrado."""
from __future__ import annotations

import pytest

from src.dominio import ChiCuadradoTest, LCGGenerator, ScipyCalculadoraPValor


PARAMS = dict(
    semilla=12345,
    multiplicador=1103515245,
    incremento=12345,
    modulo=2**31,
)


def test_estadistico_secuencia_uniforme_grande():
    """Con 10 000 números del LCG, χ² no debe rechazar H0."""
    seq = LCGGenerator(**PARAMS).generar(10_000)
    prueba = ChiCuadradoTest(ScipyCalculadoraPValor(), k=10, alfa=0.05)
    r = prueba.ejecutar(seq)

    assert r.nombre == "Chi-cuadrado"
    assert r.grados_libertad == 9
    assert sum(r.frecuencias_observadas) == 10_000
    assert all(abs(e - 1000.0) < 1e-9 for e in r.frecuencias_esperadas)
    assert 0.0 <= r.p_valor <= 1.0
    assert not r.rechaza_h0, f"p={r.p_valor} inesperadamente bajo"


def test_detecta_sesgo():
    """Una secuencia concentrada en [0, 0.5) debe rechazar H0."""
    seq = [0.1, 0.2, 0.3, 0.4] * 2500  # 10 000 valores sesgados
    prueba = ChiCuadradoTest(ScipyCalculadoraPValor(), k=10)
    r = prueba.ejecutar(seq)
    assert r.rechaza_h0


def test_secuencia_vacia_falla():
    with pytest.raises(ValueError):
        ChiCuadradoTest(ScipyCalculadoraPValor()).ejecutar([])


def test_valor_fuera_de_rango_falla():
    with pytest.raises(ValueError):
        ChiCuadradoTest(ScipyCalculadoraPValor()).ejecutar([0.5, 1.0])


def test_k_invalido_falla():
    with pytest.raises(ValueError):
        ChiCuadradoTest(ScipyCalculadoraPValor(), k=1)