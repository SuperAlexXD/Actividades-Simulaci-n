package ec.edu.ejemplo.aplicacion;

import ec.edu.ejemplo.dominio.CalculadoraPValor;
import ec.edu.ejemplo.dominio.ChiCuadradoTest;
import ec.edu.ejemplo.dominio.GeneradorPseudoaleatorio;
import ec.edu.ejemplo.dominio.KolmogorovSmirnovTest;
import ec.edu.ejemplo.dominio.LCGGenerator;
import ec.edu.ejemplo.dominio.ResultadoPrueba;

import java.util.ArrayList;
import java.util.List;

/**
 * Orquesta el experimento completo: para cada n genera la secuencia,
 * ejecuta χ² y KS, y mide tiempos de cada fase.
 */
public final class BenchmarkRunner {

    private final ConfiguracionExperimento config;
    private final CalculadoraPValor calculadora;

    public BenchmarkRunner(ConfiguracionExperimento config, CalculadoraPValor calculadora) {
        config.validar();
        this.config = config;
        this.calculadora = calculadora;
    }

    public List<ResultadoBenchmark> ejecutarTodos() {
        List<ResultadoBenchmark> resultados = new ArrayList<>();
        for (int n : config.experimento().cantidades()) {
            resultados.add(ejecutarUno(n));
        }
        return resultados;
    }

    public ResultadoBenchmark ejecutarUno(int n) {
        if (n <= 0) {
            throw new IllegalArgumentException("n debe ser > 0: " + n);
        }

        // --- Fase 1: generación ---
        long t0 = System.nanoTime();
        GeneradorPseudoaleatorio gen = new LCGGenerator(
                config.lcg().semilla(),
                config.lcg().multiplicador(),
                config.lcg().incremento(),
                config.lcg().modulo());
        double[] secuencia = gen.generar(n);
        long t1 = System.nanoTime();

        // --- Fase 2: chi-cuadrado ---
        ChiCuadradoTest chi = new ChiCuadradoTest(
                calculadora,
                config.experimento().intervalosChiCuadrado(),
                config.experimento().alfa());
        long t2 = System.nanoTime();
        ResultadoPrueba rChi = chi.ejecutar(secuencia);
        long t3 = System.nanoTime();

        // --- Fase 3: Kolmogorov-Smirnov ---
        KolmogorovSmirnovTest ks = new KolmogorovSmirnovTest(
                calculadora,
                config.experimento().alfa());
        long t4 = System.nanoTime();
        ResultadoPrueba rKs = ks.ejecutar(secuencia);
        long t5 = System.nanoTime();

        return new ResultadoBenchmark(
                n,
                t1 - t0,
                t3 - t2,
                t5 - t4,
                rChi,
                rKs);
    }
}