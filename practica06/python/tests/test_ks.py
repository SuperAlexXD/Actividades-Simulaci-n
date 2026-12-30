"""Tests de la prueba Kolmogorov-Smirnov."""
from __future__ import annotations

import pytest

from src.dominio import KolmogorovSmirnovTest, LCGGenerator, ScipyCalculadoraPValor


PARAMS = dict(
    semilla=12345,
    multiplicador=1103515245,
    incremento=12345,
    modulo=2**31,
)


def test_ks_lcg_grande():
    """Con 10 000 números del LCG, KS no debe rechazar H0."""
    seq = LCGGenerator(**PARAMS).generar(10_000)
    prueba = KolmogorovSmirnovTest(ScipyCalculadoraPValor(), alfa=0.05)
    r = prueba.ejecutar(seq)

    assert r.nombre == "Kolmogorov-Smirnov"
    assert r.grados_libertad is None
    assert 0.0 <= r.estadistico <= 1.0
    assert 0.0 <= r.p_valor <= 1.0
    assert not r.rechaza_h0, f"D={r.estadistico}, p={r.p_valor}"


def test_ks_detecta_sesgo():
    """Una secuencia constante no es U(0,1); KS debe rechazar."""
    seq = [0.5] * 1000
    prueba = KolmogorovSmirnovTest(ScipyCalculadoraPValor())
    r = prueba.ejecutar(seq)
    assert r.rechaza_h0
    assert r.estadistico == pytest.approx(0.5, abs=1e-12)


def test_ks_no_muta_la_secuencia():
    """El cálculo de KS no debe alterar el orden de la lista original."""
    seq = [0.9, 0.1, 0.5, 0.3, 0.7]
    copia = list(seq)
    KolmogorovSmirnovTest(ScipyCalculadoraPValor()).ejecutar(seq)
    assert seq == copia


def test_ks_secuencia_vacia_falla():
    with pytest.raises(ValueError):
        KolmogorovSmirnovTest(ScipyCalculadoraPValor()).ejecutar([])