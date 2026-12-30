"""Value Object inmutable que representa el resultado de una prueba
de bondad de ajuste.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass(frozen=True)
class ResultadoPrueba:
    """Resultado de una prueba estadística de bondad de ajuste.

    Atributos
    ---------
    nombre : str
        Nombre de la prueba ("Chi-cuadrado" o "Kolmogorov-Smirnov").
    estadistico : float
        Valor del estadístico de prueba (χ² o D).
    p_valor : float
        Valor p asociado al estadístico.
    alfa : float
        Nivel de significancia usado en la decisión.
    grados_libertad : Optional[int]
        Grados de libertad (solo para χ²; None para KS).
    frecuencias_observadas : Optional[tuple[int, ...]]
        Frecuencias por intervalo (solo χ²).
    frecuencias_esperadas : Optional[tuple[float, ...]]
        Frecuencias esperadas por intervalo (solo χ²).
    """

    nombre: str
    estadistico: float
    p_valor: float
    alfa: float
    grados_libertad: Optional[int] = None
    frecuencias_observadas: Optional[tuple[int, ...]] = None
    frecuencias_esperadas: Optional[tuple[float, ...]] = None

    @property
    def rechaza_h0(self) -> bool:
        """True si se rechaza H0 (p < alfa)."""
        return self.p_valor < self.alfa

    @property
    def decision(self) -> str:
        """Texto legible de la decisión estadística."""
        if self.rechaza_h0:
            return "Se rechaza H0: los números NO siguen U(0,1)"
        return "No se rechaza H0: compatible con U(0,1)"

    def resumen(self) -> str:
        """Representación de una línea, útil para logs y CSV."""
        extra = ""
        if self.grados_libertad is not None:
            extra = f" gl={self.grados_libertad}"
        return (
            f"[{self.nombre}] estadistico={self.estadistico:.6f}"
            f"{extra} p={self.p_valor:.6f} alfa={self.alfa} "
            f"-> {self.decision}"
        )