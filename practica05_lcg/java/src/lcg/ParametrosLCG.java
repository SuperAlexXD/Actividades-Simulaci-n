package lcg;

public record ParametrosLCG(long a, long c, long m, long semilla, int n) {
    public static ParametrosLCG porDefecto() {
        return new ParametrosLCG(1664525L, 1013904223L, 1L << 22, 12345L, 10_000);
    }

    public ParametrosLCG conSemilla(long nuevaSemilla) {
        return new ParametrosLCG(a, c, m, nuevaSemilla, n);
    }
}