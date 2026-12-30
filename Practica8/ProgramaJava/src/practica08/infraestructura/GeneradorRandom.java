package practica08.infraestructura;

import java.util.Random;

import practica08.dominio.IGeneradorUniforme;

/**
 * Generador uniforme basado en java.util.Random.
 */
public final class GeneradorRandom implements IGeneradorUniforme {

    private final Random random;

    public GeneradorRandom(long semilla) {
        this.random = new Random(semilla);
    }

    @Override
    public double[] generar(int n) {
        if (n <= 0) {
            throw new IllegalArgumentException("n debe ser > 0");
        }
        double[] u = new double[n];
        for (int i = 0; i < n; i++) {
            u[i] = random.nextDouble();
        }
        return u;
    }
}