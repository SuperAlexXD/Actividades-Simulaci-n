package ec.edu.ejemplo.dominio;

/**
 * Prueba Chi-cuadrado de bondad de ajuste a U(0,1) con {@code k} intervalos.
 */
public final class ChiCuadradoTest extends PruebaBondadAjuste {

    private final int k;
    private int[] observadas;
    private double[] esperadas;
    private int gradosLibertad;

    public ChiCuadradoTest(CalculadoraPValor calculadora, int k, double alfa) {
        super(calculadora, alfa);
        if (k < 2) {
            throw new IllegalArgumentException("k debe ser >= 2: " + k);
        }
        this.k = k;
    }

    public ChiCuadradoTest(CalculadoraPValor calculadora) {
        this(calculadora, 10, 0.05);
    }

    public int intervalos() {
        return k;
    }

    @Override
    public String nombre() {
        return "Chi-cuadrado";
    }

    @Override
    protected void preprocesar(double[] secuencia) {
        int n = secuencia.length;
        double esperada = (double) n / k;
        this.observadas = new int[k];
        this.esperadas = new double[k];
        java.util.Arrays.fill(this.esperadas, esperada);
        this.gradosLibertad = k - 1;

        for (double v : secuencia) {
            int idx = (int) (v * k);
            if (idx == k) { // protección por redondeo, no debería ocurrir
                idx = k - 1;
            }
            this.observadas[idx]++;
        }
    }

    @Override
    protected double calcularEstadistico(double[] secuencia) {
        double chi2 = 0.0;
        for (int i = 0; i < k; i++) {
            double e = esperadas[i];
            if (e == 0.0) {
                continue;
            }
            double dif = observadas[i] - e;
            chi2 += dif * dif / e;
        }
        return chi2;
    }

    @Override
    protected double calcularPValor(double estadistico) {
        return calculadora.chiCuadrado(estadistico, gradosLibertad);
    }

    @Override
    protected ResultadoPrueba construirResultado(double estadistico, double pValor) {
        return ResultadoPrueba.chiCuadrado(
                estadistico, pValor, alfa, gradosLibertad,
                observadas, esperadas);
    }
}