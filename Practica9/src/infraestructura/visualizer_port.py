"""Puerto de visualización."""
from abc import ABC, abstractmethod
from typing import List

from src.dominio.distribucion import DistribucionObjetivo
from src.dominio.resultado_simulacion import ResultadoSimulacion


class VisualizerPort(ABC):
    @abstractmethod
    def histograma_con_curva(
        self,
        muestras: List[float],
        objetivo: DistribucionObjetivo,
        titulo: str,
        ruta_salida: str,
    ) -> None:
        ...

    @abstractmethod
    def grafico_eficiencia(
        self,
        resultados: List[ResultadoSimulacion],
        ruta_salida: str,
    ) -> None:
        ...