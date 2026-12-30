package practica08.dominio;

/**
 * Builder para configurar el experimento paso a paso.
 */
public final class ExperimentoBuilder {

    private IGeneradorUniforme generador;
    private ITransformada transformada;
    private int n = 10_000;

    public ExperimentoBuilder conGenerador(IGeneradorUniforme generador) {
        this.generador = generador;
        return this;
    }

    public ExperimentoBuilder conTransformada(ITransformada transformada) {
        this.transformada = transformada;
        return this;
    }

    public ExperimentoBuilder conMuestras(int n) {
        this.n = n;
        return this;
    }

    public ExperimentoBase construir() {
        if (generador == null || transformada == null) {
            throw new IllegalStateException("Faltan generador o transformada en el Builder");
        }
        return new ExperimentoExponencial(generador, transformada, n);
    }

    private static final class ExperimentoExponencial extends ExperimentoBase {

        ExperimentoExponencial(
                IGeneradorUniforme generador,
                ITransformada transformada,
                int n) {
            super(generador, transformada, n);
        }

        @Override
        protected double obtenerLambda() {
            if (transformada instanceof TransformadaExponencial t) {
                return t.getLambda();
            }
            throw new IllegalStateException(
                    "La transformada no expone lambda (se esperaba TransformadaExponencial)");
        }

        @Override
        protected void hookPostCalculo(Estadisticas e) {
            System.out.printf(
                    "[lambda=%.2f] media_exp=%.4f var_exp=%.4f error_media=%.2f%% error_var=%.2f%%%n",
                    e.getLambda(),
                    e.getMediaExperimental(),
                    e.getVarianzaExperimental(),
                    e.getErrorMediaPct(),
                    e.getErrorVarianzaPct());
        }
    }
}