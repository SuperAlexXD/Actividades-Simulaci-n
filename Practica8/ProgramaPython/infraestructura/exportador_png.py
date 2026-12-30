"""
Adaptador de graficas con Matplotlib.

Patron: Adapter (implementa el puerto IExportadorPNG con Matplotlib).
"""

from __future__ import annotations

import math
from pathlib import Path
from typing import Sequence

import matplotlib

matplotlib.use("Agg")  # backend sin ventana, para guardar PNG

import matplotlib.pyplot as plt  # noqa: E402


class ExportadorPNG:
    def histograma_vs_teorica(
        self,
        muestra: Sequence[float],
        lam: float,
        ruta: Path,
        bins: int = 50,
    ) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(muestra, bins=bins, density=True, alpha=0.6,
                color="steelblue", edgecolor="white", label="Muestra")

        x_max = max(muestra) if muestra else 1.0
        pasos = 200
        xs = [i * x_max / pasos for i in range(pasos + 1)]
        ys = [lam * math.exp(-lam * x) for x in xs]
        ax.plot(xs, ys, color="crimson", linewidth=2, label="Densidad teorica")

        ax.set_title(f"Histograma vs densidad teorica (lambda={lam})")
        ax.set_xlabel("x")
        ax.set_ylabel("Densidad")
        ax.legend()
        fig.tight_layout()
        fig.savefig(ruta, dpi=120)
        plt.close(fig)

    def comparativa_lambdas(
        self,
        muestras_por_lambda: dict[float, Sequence[float]],
        ruta: Path,
        bins: int = 50,
    ) -> None:
        ruta.parent.mkdir(parents=True, exist_ok=True)

        fig, axes = plt.subplots(1, len(muestras_por_lambda),
                                 figsize=(5 * len(muestras_por_lambda), 4),
                                 sharey=True)
        if len(muestras_por_lambda) == 1:
            axes = [axes]

        for ax, (lam, muestra) in zip(axes, muestras_por_lambda.items()):
            ax.hist(muestra, bins=bins, density=True, alpha=0.6,
                    color="steelblue", edgecolor="white")
            x_max = max(muestra) if muestra else 1.0
            pasos = 200
            xs = [i * x_max / pasos for i in range(pasos + 1)]
            ys = [lam * math.exp(-lam * x) for x in xs]
            ax.plot(xs, ys, color="crimson", linewidth=2)
            ax.set_title(f"lambda = {lam}")
            ax.set_xlabel("x")

        axes[0].set_ylabel("Densidad")
        fig.suptitle("Comparacion de la exponencial al variar lambda")
        fig.tight_layout()
        fig.savefig(ruta, dpi=120)
        plt.close(fig)