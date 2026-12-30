package practica08.dominio;

/**
 * Dominio puro de estadisticas descriptivas y comparacion teorica.
 */
public final class Estadisticas {

    private final double lambda;
    private final double mediaExperimental;
    private final double varianzaExperimental;
    private final double mediaTeorica;
    private final double varianzaTeorica;
    private final double errorMediaPct;
    private final double errorVarianzaPct;

    private Estadisticas(
            double lambda,
            double mediaExperimental,
            double varianzaExperimental,
            double mediaTeorica,
            double varianzaTeorica,
            double errorMediaPct,
            double errorVarianzaPct) {
        this.lambda = lambda;
        this.mediaExperimental = mediaExperimental;
        this.varianzaExperimental = varianzaExperimental;
        this.mediaTeorica = mediaTeorica;
        this.varianzaTeorica = varianzaTeorica;
        this.errorMediaPct = errorMediaPct;
        this.errorVarianzaPct = errorVarianzaPct;
    }

    public static Estadisticas calcular(double[] muestra, double lambda) {
        if (lambda <= 0) {
            throw new IllegalArgumentException("lambda debe ser > 0");
        }
        if (muestra == null || muestra.length == 0) {
            throw new IllegalArgumentException("La muestra no puede estar vacia");
        }

        double suma = 0.0;
        for (double v : muestra) {
            suma += v;
        }
        double mediaExp = suma / muestra.length;

        double sumaCuadrados = 0.0;
        for (double v : muestra) {
            double d = v - mediaExp;
            sumaCuadrados += d * d;
        }
        double varExp = sumaCuadrados / muestra.length;

        double mediaTeo = 1.0 / lambda;
        double varTeo = 1.0 / (lambda * lambda);

        double errorMedia = Math.abs(mediaExp - mediaTeo) / mediaTeo * 100.0;
        double errorVar = Math.abs(varExp - varTeo) / varTeo * 100.0;

        return new Estadisticas(
                lambda, mediaExp, varExp, mediaTeo, varTeo, errorMedia, errorVar);
    }

    public double getLambda() {
        return lambda;
    }

    public double getMediaExperimental() {
        return mediaExperimental;
    }

    public double getVarianzaExperimental() {
        return varianzaExperimental;
    }

    public double getMediaTeorica() {
        return mediaTeorica;
    }

    public double getVarianzaTeorica() {
        return varianzaTeorica;
    }

    public double getErrorMediaPct() {
        return errorMediaPct;
    }

    public double getErrorVarianzaPct() {
        return errorVarianzaPct;
    }
}