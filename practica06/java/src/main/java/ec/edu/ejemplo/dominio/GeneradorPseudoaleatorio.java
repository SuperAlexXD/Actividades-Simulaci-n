package ec.edu.ejemplo.dominio;

/**
 * Contrato común para generadores de números pseudoaleatorios en [0, 1).
 */
public interface GeneradorPseudoaleatorio {

    /** Devuelve el siguiente número pseudoaleatorio en [0, 1). */
    double siguiente();

    /** Reinicia el generador a su estado inicial (semilla). */
    void reiniciar();

    /**
     * Genera {@code n} números. Implementación por defecto basada en
     * {@link #siguiente()}; las subclases pueden sobrescribirla.
     */
    default double[] generar(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("n debe ser >= 0, recibido: " + n);
        }
        double[] out = new double[n];
        for (int i = 0; i < n; i++) {
            out[i] = siguiente();
        }
        return out;
    }
}