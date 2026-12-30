"""Value Object inmutable con el resultado de una simulación."""
from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class ResultadoSimulacion:
    n: int
    aceptados: int
    rechazados: int
    eficiencia_experimental: float
    eficiencia_teorica: float
    muestras_aceptadas: List[float] = field(default_factory=list)
    semilla: int = 0
    distribucion_id: str = ""

    @property
    def desviacion(self) -> float:
        """Diferencia absoluta entre eficiencia experimental y teórica."""
        return abs(self.eficiencia_experimental - self.eficiencia_teorica)