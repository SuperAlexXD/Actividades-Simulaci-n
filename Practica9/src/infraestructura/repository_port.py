"""Puerto de persistencia de resultados."""
from abc import ABC, abstractmethod
from typing import List

from src.dominio.resultado_simulacion import ResultadoSimulacion


class ResultRepositoryPort(ABC):
    @abstractmethod
    def guardar(self, resultados: List[ResultadoSimulacion]) -> None:
        ...

    @abstractmethod
    def listar(self) -> List[ResultadoSimulacion]:
        ...