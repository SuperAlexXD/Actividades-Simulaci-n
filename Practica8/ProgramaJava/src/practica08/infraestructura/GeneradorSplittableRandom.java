package practica08.infraestructura;

import java.util.SplittableRandom;

import practica08.dominio.IGeneradorUniforme;

/**
 * Generador uniforme basado en java.util.SplittableRandom (alternativa a Random).
 */
public final class GeneradorSplittableRandom implements IGeneradorUniforme {

    private final SplittableRandom random;

    public GeneradorSplittableRandom(long semilla) {
        this.random = new SplittableRandom(semilla);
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