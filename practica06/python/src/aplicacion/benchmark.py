"""Orquestador del experimento: para cada n mide generación, χ² y KS."""
from __future__ import annotations

import time
from dataclasses import dataclass

from ..dominio import (
    ChiCuadradoTest,
    KolmogorovSmirnovTest,
    LCGGenerator,
    ResultadoPrueba,
)
from .experimento import ConfiguracionExperimento


@dataclass(frozen=True)
class ResultadoBenchmark:
    """Resultado del benchmark para un tamaño de muestra n. Tiempos en ns."""
    n: int
    tiempo_generacion_ns: int
    tiempo_chi_cuadrado_ns: int
    tiempo_kolmogorov_smirnov_ns: int
    chi_cuadrado: ResultadoPrueba
    kolmogorov_smirnov: ResultadoPrueba

    @property
    def tiempo_total_ns(self) -> int:
        return (
            self.tiempo_generacion_ns
            + self.tiempo_chi_cuadrado_ns
            + self.tiempo_kolmogorov_smirnov_ns
        )

    @property
    def tiempo_total_ms(self) -> float:
        return self.tiempo_total_ns / 1_000_000.0


class BenchmarkRunner:
    """Espejo de BenchmarkRunner.java."""

    def __init__(self, config: ConfiguracionExperimento) -> None:
        config.validar()
        self._config = config
        self._calculadora = _crear_calculadora()

    def ejecutar_todos(self) -> list[ResultadoBenchmark]:
        self.warmup()
        return [self.ejecutar_uno(n) for n in self._config.experimento.cantidades]

    def warmup(self) -> None:
        """Calienta el intérprete/caches antes de medir."""
        self.ejecutar_uno(1000)
        self.ejecutar_uno(1000)

    def ejecutar_uno(self, n: int) -> ResultadoBenchmark:
        if n <= 0:
            raise ValueError(f"n debe ser > 0: {n}")

        cfg = self._config

        # Fase 1: generación
        t0 = time.perf_counter_ns()
        gen = LCGGenerator(
            semilla=cfg.lcg.semilla,
            multiplicador=cfg.lcg.multiplicador,
            incremento=cfg.lcg.incremento,
            modulo=cfg.lcg.modulo,
        )
        secuencia = gen.generar(n)
        t1 = time.perf_counter_ns()

        # Fase 2: chi-cuadrado
        chi = ChiCuadradoTest(
            calculadora=self._calculadora,
            k=cfg.experimento.intervalos_chi_cuadrado,
            alfa=cfg.experimento.alfa,
        )
        t2 = time.perf_counter_ns()
        r_chi = chi.ejecutar(secuencia)
        t3 = time.perf_counter_ns()

        # Fase 3: Kolmogorov-Smirnov
        ks = KolmogorovSmirnovTest(
            calculadora=self._calculadora,
            alfa=cfg.experimento.alfa,
        )
        t4 = time.perf_counter_ns()
        r_ks = ks.ejecutar(secuencia)
        t5 = time.perf_counter_ns()

        return ResultadoBenchmark(
            n=n,
            tiempo_generacion_ns=t1 - t0,
            tiempo_chi_cuadrado_ns=t3 - t2,
            tiempo_kolmogorov_smirnov_ns=t5 - t4,
            chi_cuadrado=r_chi,
            kolmogorov_smirnov=r_ks,
        )


def _crear_calculadora():
    """Crea la calculadora de p-valor. Usa scipy si está disponible,
    si no, cae a la implementación propia con la serie de Kolmogorov."""
    from ..dominio.p_valor import ScipyCalculadoraPValor, PropiaCalculadoraPValor
    try:
        import scipy.stats  # noqa: F401
        return ScipyCalculadoraPValor()
    except ImportError:
        return PropiaCalculadoraPValor()