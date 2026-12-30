package ec.edu.ejemplo.dominio;

import org.apache.commons.math3.distribution.ChiSquaredDistribution;
import org.apache.commons.math3.distribution.KolmogorovSmirnovDistribution;

/**
 * Implementación de {@link CalculadoraPValor} basada en commons-math3.
 *
 * <p>Equivalente Java de {@code ScipyCalculadoraPValor} en Python:
 * {@code chi2.sf(x, gl)} ↔ {@code new ChiSquaredDistribution(gl).cumulativeProbability}
 * invertida; {@code kstwo.sf(d, n)} ↔ {@code KolmogorovSmirnovDistribution(n).cumulativeProbability}.</p>
 */
public final class CommonsMathCalculadoraPValor implements CalculadoraPValor {

    @Override
    public double chiCuadrado(double estadistico, int gradosLibertad) {
        if (gradosLibertad <= 0) {
            throw new IllegalArgumentException("gradosLibertad debe ser > 0: " + gradosLibertad);
        }
        ChiSquaredDistribution dist = new ChiSquaredDistribution(gradosLibertad);
        // sf(x) = 1 - cdf(x) = P(X >= x)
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
        KolmogorovSmirnovDistribution dist = new KolmogorovSmirnovDistribution(n);
        // cumulativeProbability(d) = P(D_n <= d); sf = 1 - cdf
        return 1.0 - dist.cdf(d);
    }
}