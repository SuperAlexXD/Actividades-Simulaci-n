"""Adaptador Matplotlib del puerto de visualización."""
from typing import List

import matplotlib
matplotlib.use("Agg")  # backend sin GUI
import matplotlib.pyplot as plt
import numpy as np

from src.dominio.distribucion import DistribucionObjetivo
from src.dominio.resultado_simulacion import ResultadoSimulacion
from src.infraestructura.visualizer_port import VisualizerPort


class MatplotlibVisualizer(VisualizerPort):
    def histograma_con_curva(
        self,
        muestras: List[float],
        objetivo: DistribucionObjetivo,
        titulo: str,
        ruta_salida: str,
    ) -> None:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.hist(muestras, bins=30, density=True,
                alpha=0.6, label="Muestras aceptadas")
        a, b = objetivo.soporte()
        xs = np.linspace(a, b, 200)
        ys = [objetivo.pdf(x) for x in xs]
        ax.plot(xs, ys, "r-", lw=2, label="f(x) teórica")
        ax.set_title(titulo)
        ax.set_xlabel("x")
        ax.set_ylabel("Densidad")
        ax.legend()
        fig.tight_layout()
        fig.savefig(ruta_salida, dpi=120)
        plt.close(fig)

    def grafico_eficiencia(
        self,
        resultados: List[ResultadoSimulacion],
        ruta_salida: str,
    ) -> None:
        ns = [r.n for r in resultados]
        exp = [r.eficiencia_experimental for r in resultados]
        teo = [r.eficiencia_teorica for r in resultados]

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(ns, exp, "o-", label="Experimental")
        ax.plot(ns, teo, "s--", label="Teórica")
        ax.set_xlabel("N")
        ax.set_ylabel("Eficiencia (%)")
        ax.set_title("Eficiencia vs N")
        ax.legend()
        fig.tight_layout()
        fig.savefig(ruta_salida, dpi=120)
        plt.close(fig)