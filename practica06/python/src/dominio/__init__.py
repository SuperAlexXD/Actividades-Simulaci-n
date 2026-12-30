"""Paquete de dominio: generadores y pruebas de bondad de ajuste."""
from .resultado import ResultadoPrueba
from .generador import GeneradorPseudoaleatorio
from .lcg import LCGGenerator
from .p_valor import (
    CalculadoraPValor,
    PropiaCalculadoraPValor,
    ScipyCalculadoraPValor,
)
from .prueba import PruebaBondadAjuste
from .chi_cuadrado import ChiCuadradoTest
from .ks import KolmogorovSmirnovTest

__all__ = [
    "ResultadoPrueba",
    "GeneradorPseudoaleatorio",
    "LCGGenerator",
    "CalculadoraPValor",
    "PropiaCalculadoraPValor",
    "ScipyCalculadoraPValor",
    "PruebaBondadAjuste",
    "ChiCuadradoTest",
    "KolmogorovSmirnovTest",
]
