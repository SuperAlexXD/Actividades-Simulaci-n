package practica08.infraestructura;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

import practica08.dominio.Estadisticas;

/**
 * Adapter concreto de exportacion a CSV.
 *
 * En Java no se usa libreria grafica externa (la guia no la exige).
 * Se exportan bins, conteos y curva teorica para que puedan graficarse
 * fuera del sistema Java sin acoplarlo a JFreeChart.
 */
public final class ExportadorCSV implements IExportador {

    @Override
    public void exportarMuestra(double[] muestra, Path ruta, String columna) {
        try {
            crearPadre(ruta);
            try (BufferedWriter w = Files.newBufferedWriter(ruta)) {
                w.write(columna);
                w.newLine();
                for (double v : muestra) {
                    w.write(String.format(Locale.US, "%.10f", v));
                    w.newLine();
                }
            }
        } catch (IOException e) {
            throw new IllegalStateException("Error exportando muestra a " + ruta, e);
        }
    }

    @Override
    public void exportarTabla(List<Estadisticas> resultados, Path ruta) {
        try {
            crearPadre(ruta);
            try (BufferedWriter w = Files.newBufferedWriter(ruta)) {
                w.write("lambda,media_teorica,media_experimental,"
                        + "varianza_teorica,varianza_experimental,"
                        + "error_media_pct,error_varianza_pct");
                w.newLine();
                for (Estadisticas e : resultados) {
                    w.write(String.format(
                            Locale.US,
                            "%.4f,%.6f,%.6f,%.6f,%.6f,%.4f,%.4f",
                            e.getLambda(),
                            e.getMediaTeorica(),
                            e.getMediaExperimental(),
                            e.getVarianzaTeorica(),
                            e.getVarianzaExperimental(),
                            e.getErrorMediaPct(),
                            e.getErrorVarianzaPct()));
                    w.newLine();
                }
            }
        } catch (IOException e) {
            throw new IllegalStateException("Error exportando tabla a " + ruta, e);
        }
    }

    @Override
    public void exportarHistogramaConTeorica(
            double[] muestra, double lambda, int bins, Path ruta) {

        double min = Double.POSITIVE_INFINITY;
        double max = Double.NEGATIVE_INFINITY;
        for (double v : muestra) {
            if (v < min) min = v;
            if (v > max) max = v;
        }
        if (!Double.isFinite(min) || !Double.isFinite(max) || max <= min) {
            max = min + 1e-9;
        }

        double ancho = (max - min) / bins;
        int[] conteos = new int[bins];
        for (double v : muestra) {
            int idx = (int) ((v - min) / ancho);
            if (idx == bins) idx = bins - 1;
            if (idx < 0) idx = 0;
            conteos[idx]++;
        }

        try {
            crearPadre(ruta);
            try (BufferedWriter w = Files.newBufferedWriter(ruta)) {
                w.write("bin_centro,frecuencia_relativa,densidad_empirica,densidad_teorica");
                w.newLine();
                int n = muestra.length;
                for (int i = 0; i < bins; i++) {
                    double centro = min + (i + 0.5) * ancho;
                    double freqRel = (double) conteos[i] / n;
                    double densidadEmp = freqRel / ancho;
                    double densidadTeo = lambda * Math.exp(-lambda * centro);
                    w.write(String.format(
                            Locale.US,
                            "%.6f,%.6f,%.6f,%.6f",
                            centro, freqRel, densidadEmp, densidadTeo));
                    w.newLine();
                }
            }
        } catch (IOException e) {
            throw new IllegalStateException("Error exportando histograma a " + ruta, e);
        }
    }

    @Override
    public void exportarComparativaLambdas(
            List<double[]> muestras, List<Double> lambdas, int bins, Path ruta) {

        try {
            crearPadre(ruta);
            try (BufferedWriter w = Files.newBufferedWriter(ruta)) {
                w.write("lambda,bin_centro,densidad_empirica,densidad_teorica");
                w.newLine();
                for (int k = 0; k < muestras.size(); k++) {
                    double[] muestra = muestras.get(k);
                    double lambda = lambdas.get(k);

                    double min = Double.POSITIVE_INFINITY;
                    double max = Double.NEGATIVE_INFINITY;
                    for (double v : muestra) {
                        if (v < min) min = v;
                        if (v > max) max = v;
                    }
                    if (!Double.isFinite(min) || !Double.isFinite(max) || max <= min) {
                        max = min + 1e-9;
                    }
                    double ancho = (max - min) / bins;
                    int[] conteos = new int[bins];
                    for (double v : muestra) {
                        int idx = (int) ((v - min) / ancho);
                        if (idx == bins) idx = bins - 1;
                        if (idx < 0) idx = 0;
                        conteos[idx]++;
                    }
                    int n = muestra.length;
                    for (int i = 0; i < bins; i++) {
                        double centro = min + (i + 0.5) * ancho;
                        double densidadEmp = (double) conteos[i] / n / ancho;
                        double densidadTeo = lambda * Math.exp(-lambda * centro);
                        w.write(String.format(
                                Locale.US,
                                "%.4f,%.6f,%.6f,%.6f",
                                lambda, centro, densidadEmp, densidadTeo));
                        w.newLine();
                    }
                }
            }
        } catch (IOException e) {
            throw new IllegalStateException("Error exportando comparativa a " + ruta, e);
        }
    }

    private static void crearPadre(Path ruta) throws IOException {
        Path padre = ruta.toAbsolutePath().getParent();
        if (padre != null) {
            Files.createDirectories(padre);
        }
    }
}