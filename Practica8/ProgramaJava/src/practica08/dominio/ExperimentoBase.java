package practica08.dominio;

/**
 * Template Method: fija el esqueleto del experimento.
 */
public abstract class ExperimentoBase {

    protected final IGeneradorUniforme generador;
    protected final ITransformada transformada;
    protected final int n;

    protected ExperimentoBase(
            IGeneradorUniforme generador,
            ITransformada transformada,
            int n) {
        if (n <= 0) {
            throw new IllegalArgumentException("n debe ser > 0");
        }
        this.generador = generador;
        this.transformada = transformada;
        this.n = n;
    }

    public ResultadoExperimento ejecutar() {
        double[] uniformes = generar();
        double[] exponenciales = transformar(uniformes);
        Estadisticas estadisticas = calcular(exponenciales);
        hookPostCalculo(estadisticas);
        return new ResultadoExperimento(
                obtenerLambda(), uniformes, exponenciales, estadisticas);
    }

    protected double[] generar() {
        return generador.generar(n);
    }

    protected double[] transformar(double[] u) {
        return transformada.transformar(u);
    }

    protected Estadisticas calcular(double[] x) {
        return Estadisticas.calcular(x, obtenerLambda());
    }

    protected abstract double obtenerLambda();

    protected void hookPostCalculo(Estadisticas estadisticas) {
        // Hook opcional; por defecto no hace nada.
    }

    /**
     * Resultado inmutable del experimento.
     */
    public static final class ResultadoExperimento {
        private final double lambda;
        private final double[] uniformes;
        private final double[] exponenciales;
        private final Estadisticas estadisticas;

        public ResultadoExperimento(
                double lambda,
                double[] uniformes,
                double[] exponenciales,
                Estadisticas estadisticas) {
            this.lambda = lambda;
            this.uniformes = uniformes;
            this.exponenciales = exponenciales;
            this.estadisticas = estadisticas;
        }

        public double getLambda() {
            return lambda;
        }

        public double[] getUniformes() {
            return uniformes;
        }

        public double[] getExponenciales() {
            return exponenciales;
        }

        public Estadisticas getEstadisticas() {
            return estadisticas;
        }
    }
}