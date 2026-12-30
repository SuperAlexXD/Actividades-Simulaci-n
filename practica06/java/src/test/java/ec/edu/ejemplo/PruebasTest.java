package ec.edu.ejemplo;

import ec.edu.ejemplo.dominio.ChiCuadradoTest;
import ec.edu.ejemplo.dominio.CommonsMathCalculadoraPValor;
import ec.edu.ejemplo.dominio.KolmogorovSmirnovTest;
import ec.edu.ejemplo.dominio.LCGGenerator;
import ec.edu.ejemplo.dominio.ResultadoPrueba;
import ec.edu.ejemplo.dominio.AsintoticaCalculadoraPValor;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class PruebasTest {

    private static final long SEMILLA = 12345L;
    private static final long A = 1103515245L;
    private static final long C = 12345L;
    private static final long M = 1L << 31;

    private double[] secuencia(int n) {
        return new LCGGenerator(SEMILLA, A, C, M).generar(n);
    }

private final AsintoticaCalculadoraPValor calc = new AsintoticaCalculadoraPValor();

    @Test
    void chiCuadradoLcgGrande() {
        ResultadoPrueba r = new ChiCuadradoTest(calc).ejecutar(secuencia(10_000));
        assertEquals("Chi-cuadrado", r.nombre());
        assertEquals(9, r.gradosLibertad().getAsInt());
        assertFalse(r.rechazaH0(), r.resumen());
    }

    @Test
    void chiCuadradoDetectaSesgo() {
        double[] sesgada = new double[10_000];
        for (int i = 0; i < sesgada.length; i++) {
            sesgada[i] = 0.1 + 0.1 * (i % 4); // 0.1, 0.2, 0.3, 0.4
        }
        ResultadoPrueba r = new ChiCuadradoTest(calc).ejecutar(sesgada);
        assertTrue(r.rechazaH0(), r.resumen());
    }

    @Test
    void ksLcgGrande() {
        ResultadoPrueba r = new KolmogorovSmirnovTest(calc).ejecutar(secuencia(10_000));
        assertEquals("Kolmogorov-Smirnov", r.nombre());
        assertTrue(r.estadistico() >= 0.0 && r.estadistico() <= 1.0);
        assertFalse(r.rechazaH0(), r.resumen());
    }

    @Test
    void ksDetectaSesgo() {
        double[] constante = new double[1000];
        java.util.Arrays.fill(constante, 0.5);
        ResultadoPrueba r = new KolmogorovSmirnovTest(calc).ejecutar(constante);
        assertTrue(r.rechazaH0());
        assertEquals(0.5, r.estadistico(), 1e-12);
    }

    @Test
    void secuenciaVaciaFalla() {
        assertThrows(IllegalArgumentException.class,
                () -> new ChiCuadradoTest(calc).ejecutar(new double[0]));
        assertThrows(IllegalArgumentException.class,
                () -> new KolmogorovSmirnovTest(calc).ejecutar(new double[0]));
    }
}