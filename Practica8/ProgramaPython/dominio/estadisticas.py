"""
Dominio puro de estadisticas descriptivas y comparacion teorica.

Patron: dominio puro (sin dependencias de infraestructura).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class ResultadoEstadistico:
    lam: float
    media_experimental: float
    varianza_experimental: float
    media_teorica: float
    varianza_teorica: float
    error_media_pct: float
    error_varianza_pct: float


def calcular_estadisticas(muestra: Sequence[float], lam: float) -> ResultadoEstadistico:
    """Calcula media, varianza, valores teoricos y errores porcentuales."""
    if lam <= 0:
        raise ValueError("lambda debe ser > 0")
    if len(muestra) == 0:
        raise ValueError("La muestra no puede estar vacia")

    arreglo = np.asarray(muestra, dtype=float)
    media_exp = float(np.mean(arreglo))
    var_exp = float(np.var(arreglo, ddof=0))

    media_teo = 1.0 / lam
    var_teo = 1.0 / (lam ** 2)

    error_media = abs(media_exp - media_teo) / media_teo * 100.0
    error_var = abs(var_exp - var_teo) / var_teo * 100.0

    return ResultadoEstadistico(
        lam=lam,
        media_experimental=media_exp,
        varianza_experimental=var_exp,
        media_teorica=media_teo,
        varianza_teorica=var_teo,
        error_media_pct=error_media,
        error_varianza_pct=error_var,
    )