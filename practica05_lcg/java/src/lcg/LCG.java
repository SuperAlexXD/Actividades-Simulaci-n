package lcg;

public class LCG {
    private final ParametrosLCG p;
    private long x;

    public LCG(ParametrosLCG p) {
        this.p = p;
        this.x = Math.floorMod(p.semilla(), p.m());
    }

    public long siguiente() {
        x = Math.floorMod(p.a() * x + p.c(), p.m());
        return x;
    }

    public double normalizado() {
        return (double) siguiente() / p.m();
    }

    public long[] generar(int n) {
        long[] out = new long[n];
        for (int i = 0; i < n; i++) out[i] = siguiente();
        return out;
    }

    public double[] generarU(int n) {
        double[] out = new double[n];
        for (int i = 0; i < n; i++) out[i] = normalizado();
        return out;
    }
}