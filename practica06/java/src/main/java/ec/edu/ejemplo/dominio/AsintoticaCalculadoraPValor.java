package ec.edu.ejemplo.dominio;

import org.apache.commons.math3.distribution.ChiSquaredDistribution;

/**
 * Implementación de CalculadoraPValor con la serie asintótica de Kolmogorov.
 *
 * <p>Para KS usa:</p>
 * <pre>
 *   P(D_n >= d) ≈ 2 Σ_{k=1}^{∞} (-1)^{k-1} exp(-2 k² n d²)
 * </pre>
 *
 * <p>Para chi-cuadrado delega en {@link ChiSquaredDistribution}, que sí es
 * rápida y numéricamente estable para gl moderados.</p>
 */
public final class AsintoticaCalculadoraPValor implements CalculadoraPValor {

    @Override
    public double chiCuadrado(double estadistico, int gradosLibertad) {
        if (gradosLibertad <= 0) {
            throw new IllegalArgumentException(
                "gradosLibertad debe ser > 0: " + gradosLibertad);
        }
        ChiSquaredDistribution dist = new ChiSquaredDistribution(gradosLibertad);
        return 1.0 - dist.cumulativeProbability(estadistico);
    }

    @Override
    public double kolmogorovSmirnov(double d, int n) {
        if (n <= 0) {
            throw new IllegalArgumentException("n debe ser > 0: " + n);
        }
        if (d < 0.0 || d > 1.0) {
            throw new IllegalArgumentException("d debe estar en [0, 1]: " + d);
        }
        if (d == 0.0) {
            return 1.0;
        }

        double lambda = Math.sqrt(n) * d;
        double sum = 0.0;
        for (int k = 1; k <= 100; k++) {
            double term = Math.exp(-2.0 * k * k * lambda * lambda);
            if (term < 1e-16) {
                break;
            }
            sum += ((k % 2 == 1) ? 1.0 : -1.0) * term;
        }
        double p = 2.0 * sum;
        return Math.max(0.0, Math.min(1.0, p));
    }
}