"""Implementaciones concretas de las distribuciones de la guía."""
from src.dominio.distribucion import (
    DistribucionObjetivo,
    DistribucionPropuesta,
)


class DistribucionLineal(DistribucionObjetivo):
    """f(x) = 2x en [0,1], M = 2. Caso base de la práctica."""

    def pdf(self, x: float) -> float:
        return 2.0 * x

    def soporte(self):
        return (0.0, 1.0)

    def constante_m(self) -> float:
        return 2.0

    def razon_aceptacion(self, x: float) -> float:
        # f(x)/(M*g(x)) con g(x)=1 => 2x/(2*1) = x
        return x

    def identificador(self) -> str:
        return "lineal_f(x)=2x"


class DistribucionCuadratica(DistribucionObjetivo):
    """f(x) = 3x^2 en [0,1], M = 3. Actividad complementaria."""

    def pdf(self, x: float) -> float:
        return 3.0 * (x ** 2)

    def soporte(self):
        return (0.0, 1.0)

    def constante_m(self) -> float:
        return 3.0

    def razon_aceptacion(self, x: float) -> float:
        # f(x)/(M*g(x)) con g(x)=1 => 3x^2/(3*1) = x^2
        return x ** 2

    def identificador(self) -> str:
        return "cuadratica_f(x)=3x^2"


class DistribucionPropuestaUniforme(DistribucionPropuesta):
    """g(x) = 1 en [0,1] (uniforme estándar)."""

    def pdf(self, x: float) -> float:
        return 1.0

    def soporte(self):
        return (0.0, 1.0)

    def generar_candidato(self, rng) -> float:
        a, b = self.soporte()
        return rng.uniforme(a, b)