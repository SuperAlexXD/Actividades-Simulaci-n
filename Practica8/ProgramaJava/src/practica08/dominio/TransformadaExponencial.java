package practica08.dominio;

/**
 * Estrategia concreta: X = -ln(1 - U) / lambda.
 */
public final class TransformadaExponencial implements ITransformada {

    private final double lambda;

    public TransformadaExponencial(double lambda) {
        if (lambda <= 0) {
            throw new IllegalArgumentException("lambda debe ser > 0");
        }
        this.lambda = lambda;
    }

    public double getLambda() {
        return lambda;
    }

    @Override
    public double[] transformar(double[] u) {
        if (u == null) {
            throw new IllegalArgumentException("u no puede ser null");
        }
        double[] x = new double[u.length];
        for (int i = 0; i < u.length; i++) {
            x[i] = -Math.log(1.0 - u[i]) / lambda;
        }
        return x;
    }

    @Override
    public String nombre() {
        return "Exponencial(lambda=" + lambda + ")";
    }
}