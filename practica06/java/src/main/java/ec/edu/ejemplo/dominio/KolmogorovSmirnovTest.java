package ec.edu.ejemplo.dominio;

import java.util.Arrays;

/**
 * Prueba Kolmogorov-Smirnov contra la CDF uniforme estándar F(x) = x.
 */
public final class KolmogorovSmirnovTest extends PruebaBondadAjuste {

    private int n;

    public KolmogorovSmirnovTest(CalculadoraPValor calculadora, double alfa) {
        super(calculadora, alfa);
    }

    public KolmogorovSmirnovTest(CalculadoraPValor calculadora) {
        this(calculadora, 0.05);
    }

    @Override
    public String nombre() {
        return "Kolmogorov-Smirnov";
    }

    @Override
    protected void preprocesar(double[] secuencia) {
        this.n = secuencia.length;
    }

    @Override
    protected double calcularEstadistico(double[] secuencia) {
        // Copia ordenada: no mutamos la secuencia original
        double[] ordenada = secuencia.clone();
        Arrays.sort(ordenada);

        double dMas = 0.0;
        double dMenos = 0.0;
        for (int i = 1; i <= n; i++) {
            double x = ordenada[i - 1];
            double fTeorica = x;                   // F(x) = x para U(0,1)
            double fEmpiricaSup = (double) i / n;      // i/n
            double fEmpiricaInf = (double) (i - 1) / n; // (i-1)/n

            dMas = Math.max(dMas, fEmpiricaSup - fTeorica);
            dMenos = Math.max(dMenos, fTeorica - fEmpiricaInf);
        }
        return Math.max(dMas, dMenos);
    }

    @Override
    protected double calcularPValor(double estadistico) {
        return calculadora.kolmogorovSmirnov(estadistico, n);
    }

    @Override
    protected ResultadoPrueba construirResultado(double estadistico, double pValor) {
        return ResultadoPrueba.simple(nombre(), estadistico, pValor, alfa);
    }
}