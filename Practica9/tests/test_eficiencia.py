from src.dominio.calculadora_eficiencia import CalculadoraEficiencia


def test_experimental():
    assert CalculadoraEficiencia.experimental(500, 1000) == 50.0


def test_teorica():
    assert CalculadoraEficiencia.teorica(2.0) == 50.0
    assert abs(CalculadoraEficiencia.teorica(3.0) - 33.3333) < 1e-3