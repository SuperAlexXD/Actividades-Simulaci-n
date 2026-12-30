package ec.edu.ejemplo.dominio;

/**
 * Generador congruencial lineal (LCG).
 *
 * <pre>
 *   X_{n+1} = (a * X_n + c) mod m
 *   U_n     = X_n / m
 * </pre>
 *
 * <p>Importante: el primer {@link #siguiente()} devuelve X_1/m, no X_0/m,
 * para que la secuencia sea idéntica a la implementación Python.</p>
 */
public final class LCGGenerator implements GeneradorPseudoaleatorio {

    private final long semillaInicial;
    private final long a;
    private final long c;
    private final long m;
    private long x;

    public LCGGenerator(long semilla, long multiplicador, long incremento, long modulo) {
        if (modulo <= 0) {
            throw new IllegalArgumentException("modulo debe ser > 0: " + modulo);
        }
        if (semilla < 0 || semilla >= modulo) {
            throw new IllegalArgumentException(
                    "semilla debe cumplir 0 <= semilla < " + modulo + ": " + semilla);
        }
        this.semillaInicial = semilla;
        this.a = multiplicador;
        this.c = incremento;
        this.m = modulo;
        this.x = semilla;
    }

    // Getters de solo lectura para tests y reportes
    public long semillaInicial() { return semillaInicial; }
    public long multiplicador()  { return a; }
    public long incremento()     { return c; }
    public long modulo()         { return m; }
    public long estadoActual()   { return x; }

    @Override
    public double siguiente() {
        // Math.floorMod evita el resultado negativo de % con operandos negativos.
        // Con m = 2^31 y a = 1103515245 el producto máximo es ~2.37e18,
        // que cabe en long (max ~9.22e18), así que no hay overflow.
        x = Math.floorMod(a * x + c, m);
        return (double) x / (double) m;
    }

    @Override
    public void reiniciar() {
        this.x = semillaInicial;
    }

    @Override
    public String toString() {
        return String.format("LCGGenerator(semilla=%d, a=%d, c=%d, m=%d)",
                semillaInicial, a, c, m);
    }
}