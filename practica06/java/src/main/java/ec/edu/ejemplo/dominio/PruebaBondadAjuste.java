package ec.edu.ejemplo.dominio;

/**
 * Esqueleto común de una prueba de bondad de ajuste.
 *
 * <p><b>Template Method:</b> {@link #ejecutar(double[])} define el algoritmo
 * (validar → preprocesar → estadístico → p-valor → construir resultado)
 * y las subclases solo implementan los pasos variables.</p>
 */
public abstract class PruebaBondadAjuste {

    protected final CalculadoraPValor calculadora;
    protected final double alfa;

    protected PruebaBondadAjuste(CalculadoraPValor calculadora, double alfa) {
        if (calculadora == null) {
            throw new IllegalArgumentException("calculadora no puede ser null");
        }
        if (alfa <= 0.0 || alfa >= 1.0) {
            throw new IllegalArgumentException("alfa debe estar en (0, 1): " + alfa);
        }
        this.calculadora = calculadora;
        this.alfa = alfa;
    }

    public abstract String nombre();

    public double alfa() {
        return alfa;
    }

    // ------------------------------------------------------------------
    // Template Method
    // ------------------------------------------------------------------
    public final ResultadoPrueba ejecutar(double[] secuencia) {
        validar(secuencia);
        preprocesar(secuencia);

        double estadistico = calcularEstadistico(secuencia);
        double pValor = calcularPValor(estadistico);

        return construirResultado(estadistico, pValor);
    }

    // ------------------------------------------------------------------
    // Pasos del Template Method (abstractos)
    // ------------------------------------------------------------------
    protected abstract void preprocesar(double[] secuencia);
    protected abstract double calcularEstadistico(double[] secuencia);
    protected abstract double calcularPValor(double estadistico);
    protected abstract ResultadoPrueba construirResultado(double estadistico, double pValor);

    // ------------------------------------------------------------------
    // Validación común
    // ------------------------------------------------------------------
    protected void validar(double[] secuencia) {
        if (secuencia == null || secuencia.length == 0) {
            throw new IllegalArgumentException("La secuencia no puede estar vacía");
        }
        for (int i = 0; i < secuencia.length; i++) {
            double v = secuencia[i];
            if (Double.isNaN(v) || v < 0.0 || v >= 1.0) {
                throw new IllegalArgumentException(
                        "Valor fuera de [0,1) en posición " + i + ": " + v);
            }
        }
    }
}