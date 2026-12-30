package ec.edu.ejemplo;

import ec.edu.ejemplo.dominio.LCGGenerator;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class LcgTest {

    private static final long SEMILLA = 12345L;
    private static final long A = 1103515245L;
    private static final long C = 12345L;
    private static final long M = 1L << 31; // 2^31

    private LCGGenerator nuevo() {
        return new LCGGenerator(SEMILLA, A, C, M);
    }

    @Test
    void primerValorConocido() {
        LCGGenerator lcg = nuevo();
        double u1 = lcg.siguiente();
        // X_1 = (1103515245 * 12345 + 12345) mod 2^31 = 1406932606
        assertEquals(1406932606.0 / M, u1, 1e-15);
        assertEquals(1406932606L, lcg.estadoActual());
    }

    @Test
    void reproducibilidad() {
        double[] a = nuevo().generar(100);
        double[] b = nuevo().generar(100);
        assertArrayEquals(a, b);
    }

    @Test
    void reiniciar() {
        LCGGenerator lcg = nuevo();
        double[] primera = lcg.generar(10);
        lcg.reiniciar();
        double[] segunda = lcg.generar(10);
        assertArrayEquals(primera, segunda);
    }

    @Test
    void rango() {
        for (double v : nuevo().generar(1000)) {
            assertTrue(v >= 0.0 && v < 1.0, "fuera de rango: " + v);
        }
    }

    @Test
    void semillaFueraDeRangoFalla() {
        assertThrows(IllegalArgumentException.class,
                () -> new LCGGenerator(M, A, C, M));
    }

    @Test
    void moduloInvalidoFalla() {
        assertThrows(IllegalArgumentException.class,
                () -> new LCGGenerator(0, A, C, 0));
    }
}