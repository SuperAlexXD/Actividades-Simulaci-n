from src.dominio.distribuciones_concretas import (
    DistribucionLineal,
    DistribucionPropuestaUniforme,
)
from src.dominio.motor_aceptacion_rechazo import MotorAceptacionRechazo
from src.infraestructura.numpy_rng import NumpyRandomGenerator


def test_motor_conteos_y_eficiencia():
    rng = NumpyRandomGenerator(semilla=123)
    motor = MotorAceptacionRechazo(
        objetivo=DistribucionLineal(),
        propuesta=DistribucionPropuestaUniforme(),
        rng=rng,
        semilla=123,
    )
    r = motor.ejecutar(10000)
    assert r.aceptados + r.rechazados == 10000
    assert 40.0 < r.eficiencia_experimental < 60.0
    assert r.eficiencia_teorica == 50.0