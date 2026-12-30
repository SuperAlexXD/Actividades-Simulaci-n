import math
from abc import ABC, abstractmethod


class CalculadoraPValor(ABC):
    """Interfaz Strategy para el cálculo de p-valores de las pruebas."""

    @abstractmethod
    def chi_cuadrado(self, estadistico: float, grados_libertad: int) -> float:
        """P(X >= estadistico) para X ~ χ² con `grados_libertad` grados de libertad."""

    @abstractmethod
    def kolmogorov_smirnov(self, d: float, n: int) -> float:
        """P(D_n >= d) para el estadístico KS `d` y tamaño de muestra `n`."""


class ScipyCalculadoraPValor(CalculadoraPValor):
    """Implementación de CalculadoraPValor basada en scipy.stats.

    Las importaciones son perezosas para que el módulo pueda importarse
    incluso en entornos sin SciPy (usando PropiaCalculadoraPValor).
    """

    def chi_cuadrado(self, estadistico: float, grados_libertad: int) -> float:
        if grados_libertad <= 0:
            raise ValueError(f"grados_libertad debe ser > 0, recibido: {grados_libertad}")
        from scipy.stats import chi2
        return float(chi2.sf(estadistico, grados_libertad))

    def kolmogorov_smirnov(self, d: float, n: int) -> float:
        if n <= 0:
            raise ValueError(f"n debe ser > 0, recibido: {n}")
        if not (0.0 <= d <= 1.0):
            raise ValueError(f"d debe estar en [0, 1], recibido: {d}")
        from scipy.stats import kstwo
        return float(kstwo.sf(d, n))


class PropiaCalculadoraPValor(CalculadoraPValor):
    """Implementación sin scipy: serie asintótica de Kolmogorov para KS
    y aproximación de la CDF de χ² por la función gamma incompleta.

    Es el equivalente Python de AsintoticaCalculadoraPValor de Java.
    """

    def chi_cuadrado(self, estadistico: float, grados_libertad: int) -> float:
        if grados_libertad <= 0:
            raise ValueError(f"grados_libertad debe ser > 0, recibido: {grados_libertad}")
        # CDF de χ² con gl: P(X <= x) = P(gl/2, x/2) / Γ(gl/2)
        # donde P es la gamma incompleta regularizada inferior.
        # Usamos math.gamma + serie para P(a, x) (Abramowitz & Stegun 6.5.29).
        a = grados_libertad / 2.0
        x = estadistico / 2.0
        cdf = _gamma_incompleta_inferior_regularizada(a, x)
        return max(0.0, min(1.0, 1.0 - cdf))

    def kolmogorov_smirnov(self, d: float, n: int) -> float:
        if n <= 0:
            raise ValueError(f"n debe ser > 0, recibido: {n}")
        if not (0.0 <= d <= 1.0):
            raise ValueError(f"d debe estar en [0, 1], recibido: {d}")
        if d == 0.0:
            return 1.0
        lam = math.sqrt(n) * d
        suma = 0.0
        for k in range(1, 101):
            term = math.exp(-2.0 * k * k * lam * lam)
            if term < 1e-16:
                break
            suma += (1.0 if k % 2 == 1 else -1.0) * term
        p = 2.0 * suma
        return max(0.0, min(1.0, p))


def _gamma_incompleta_inferior_regularizada(a: float, x: float) -> float:
    """P(a, x) = γ(a, x) / Γ(a), usando serie (x < a+1) o fracción
    continua (x >= a+1). Precisión suficiente para gl <= 50."""
    if x <= 0.0:
        return 0.0
    log_pref = -x + a * math.log(x) - math.lgamma(a)
    if x < a + 1.0:
        # Serie: γ(a,x) = x^a e^{-x} Σ_{n=0}^∞ x^n / (a(a+1)...(a+n))
        suma = 1.0 / a
        term = suma
        ap = a
        for _ in range(1000):
            ap += 1.0
            term *= x / ap
            suma += term
            if abs(term) < abs(suma) * 1e-15:
                break
        return suma * math.exp(log_pref)
    # Fracción continua (Lentz)
    return 1.0 - _gamma_incompleta_superior_regularizada(a, x)


def _gamma_incompleta_superior_regularizada(a: float, x: float) -> float:
    """Q(a, x) = 1 - P(a, x) por fracción continua de Lentz."""
    tiny = 1e-300
    b = x + 1.0 - a
    c = 1.0 / tiny
    d = 1.0 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return h * math.exp(-x + a * math.log(x) - math.lgamma(a))