from src.dominio.distribuciones_concretas import (
    DistribucionCuadratica,
    DistribucionLineal,
    DistribucionPropuestaUniforme,
)


def test_lineal_pdf_y_m():
    d = DistribucionLineal()
    assert d.pdf(0.5) == 1.0
    assert d.constante_m() == 2.0
    assert d.razon_aceptacion(0.5) == 0.5


def test_cuadratica_pdf_y_m():
    d = DistribucionCuadratica()
    assert abs(d.pdf(0.5) - 0.75) < 1e-12
    assert d.constante_m() == 3.0
    assert d.razon_aceptacion(0.5) == 0.25


def test_propuesta_uniforme_pdf():
    d = DistribucionPropuestaUniforme()
    assert d.pdf(0.3) == 1.0
    assert d.soporte() == (0.0, 1.0)