package ec.edu.ejemplo.dominio;

/**
 * Contrato para calcular p-valores. Aísla el dominio de la librería
 * concreta (commons-math3 en la implementación por defecto).
 */
public interface CalculadoraPValor {

    /** P(X >= estadistico) para una chi-cuadrado con {@code gl} grados de libertad. */
    double chiCuadrado(double estadistico, int gradosLibertad);

    /** P(D_n >= d) para la prueba KS con n observaciones. */
    double kolmogorovSmirnov(double d, int n);
}