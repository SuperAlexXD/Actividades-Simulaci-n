package practica08.aplicacion;

import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

import practica08.configuracion.Configuracion;
import practica08.dominio.Estadisticas;
import practica08.dominio.ExperimentoBase;
import practica08.dominio.ExperimentoBase.ResultadoExperimento;
import practica08.dominio.ExperimentoBuilder;
import practica08.dominio.TransformadaExponencial;
import practica08.infraestructura.ExportadorCSV;
import practica08.infraestructura.GeneradorFactory;

/**
 * Facade de la practica 08.
 *
 * Patron: Facade + Pipeline (orquesta los 5 algoritmos de la guia en orden).
 */
public final class Practica08Facade {

    private final Configuracion config;
    private final ExportadorCSV exportador;
    private final GeneradorFactory factory;

    public Practica08Facade(Configuracion config) {
        this.config = config;
        this.exportador = new ExportadorCSV();
        this.factory = new GeneradorFactory(GeneradorFactory.Tipo.RANDOM);
    }

    public void ejecutar() {
        System.out.println("=== Practica 08: Transformada Inversa (Java) ===");
        System.out.printf("N = %d | semilla = %d%n",
                config.getNMuuestras(), config.getSemilla());
        System.out.println("Salida: " + config.getCarpetaSalida());
        System.out.println();

        List<ResultadoExperimento> experimentos = ejecutarExperimentos();
        reportarUniformes(experimentos);
        exportarTodo(experimentos);
        imprimirTabla(experimentos);

        System.out.println();
        System.out.println("=== Fin de la practica ===");
    }

    private List<ResultadoExperimento> ejecutarExperimentos() {
        List<ResultadoExperimento> resultados = new ArrayList<>();
        for (double lambda : config.getTasasLambda()) {
            ExperimentoBase experimento = new ExperimentoBuilder()
                    .conGenerador(factory.crear(config.getSemilla()))
                    .conTransformada(new TransformadaExponencial(lambda))
                    .conMuestras(config.getNMuuestras())
                    .construir();
            resultados.add(experimento.ejecutar());
        }
        return resultados;
    }

    private void reportarUniformes(List<ResultadoExperimento> experimentos) {
        double[] u = experimentos.get(0).getUniformes();
        System.out.println("--- Algoritmo 1: Generacion de uniformes ---");
        System.out.println("Cantidad generada: " + u.length);

        StringBuilder sb = new StringBuilder("Primeros 10 valores: [");
        int limite = Math.min(10, u.length);
        for (int i = 0; i < limite; i++) {
            if (i > 0) sb.append(", ");
            sb.append(String.format(Locale.US, "%.6f", u[i]));
        }
        sb.append("]");
        System.out.println(sb);

        double suma = 0.0;
        for (double v : u) suma += v;
        double media = suma / u.length;
        double sumaCuad = 0.0;
        for (double v : u) {
            double d = v - media;
            sumaCuad += d * d;
        }
        double var = sumaCuad / u.length;
        System.out.printf(Locale.US, "Media experimental: %.6f (teorica 0.5)%n", media);
        System.out.printf(Locale.US, "Varianza experimental: %.6f (teorica %.6f)%n",
                var, 1.0 / 12.0);
        System.out.println();
    }

    private void exportarTodo(List<ResultadoExperimento> experimentos) {
        Path salida = config.getCarpetaSalida();

        exportador.exportarMuestra(
                experimentos.get(0).getUniformes(),
                salida.resolve("uniformes.csv"),
                "u");

        List<double[]> muestras = new ArrayList<>();
        List<Double> lambdas = new ArrayList<>();
        List<Estadisticas> resultadosEstadisticos = new ArrayList<>();

        for (ResultadoExperimento exp : experimentos) {
            double lambda = exp.getLambda();
            resultadosEstadisticos.add(exp.getEstadisticas());
            muestras.add(exp.getExponenciales());
            lambdas.add(lambda);

            exportador.exportarMuestra(
                    exp.getExponenciales(),
                    salida.resolve("exponencial_lambda_" + lambda + ".csv"),
                    "x");

            exportador.exportarHistogramaConTeorica(
                    exp.getExponenciales(),
                    lambda,
                    50,
                    salida.resolve("histograma_lambda_" + lambda + ".csv"));
        }

        exportador.exportarComparativaLambdas(
                muestras, lambdas, 50,
                salida.resolve("comparativa_lambdas.csv"));

        exportador.exportarTabla(
                resultadosEstadisticos,
                salida.resolve("tabla_comparativa.csv"));

        System.out.println("--- Archivos generados ---");
        try (var stream = java.nio.file.Files.list(salida)) {
            stream.sorted().forEach(p -> System.out.println(" - " + p.getFileName()));
        } catch (java.io.IOException e) {
            System.out.println("No se pudo listar la carpeta de salida: " + e.getMessage());
        }
        System.out.println();
    }

    private void imprimirTabla(List<ResultadoExperimento> experimentos) {
        System.out.println("--- Algoritmo 4: Comparacion de medidas ---");
        String encabezado = String.format(
                Locale.US,
                "%8s | %10s | %10s | %10s | %10s | %10s | %10s",
                "lambda", "media_teo", "media_exp", "var_teo", "var_exp",
                "err_media%", "err_var%");
        System.out.println(encabezado);
        System.out.println("-".repeat(encabezado.length()));
        for (ResultadoExperimento exp : experimentos) {
            Estadisticas e = exp.getEstadisticas();
            System.out.printf(
                    Locale.US,
                    "%8.2f | %10.4f | %10.4f | %10.4f | %10.4f | %10.2f | %10.2f%n",
                    e.getLambda(),
                    e.getMediaTeorica(),
                    e.getMediaExperimental(),
                    e.getVarianzaTeorica(),
                    e.getVarianzaExperimental(),
                    e.getErrorMediaPct(),
                    e.getErrorVarianzaPct());
        }
    }
}