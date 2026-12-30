"""Cálculo de eficiencia (Strategy de métrica)."""


class CalculadoraEficiencia:
    @staticmethod
    def experimental(aceptados: int, n: int) -> float:
        if n == 0:
            return 0.0
        return (aceptados / n) * 100.0

    @staticmethod
    def teorica(m: float) -> float:
        if m == 0:
            return 0.0
        return (1.0 / m) * 100.0