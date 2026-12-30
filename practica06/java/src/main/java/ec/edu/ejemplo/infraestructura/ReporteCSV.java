package ec.edu.ejemplo.infraestructura;

import ec.edu.ejemplo.aplicacion.ResultadoBenchmark;
import ec.edu.ejemplo.dominio.ResultadoPrueba;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

/**
 * Escribe los CSV de salida. El formato es idéntico al de Python
 * para que verificar_equivalencia.py pueda comparar línea a línea.
 */
public final class ReporteCSV {

    private final Path directorioDatos;
    private final String prefijo;

    public ReporteCSV(Path directorioDatos, String prefijo) {
        this.directorioDatos = directorioDatos;
        this.prefijo = prefijo;
    }

    public void escribirSecuencia(int n, double[] secuencia) throws IOException {
        Files.createDirectories(directorioDatos);
        Path archivo = directorioDatos.resolve(String.format("%s_n%d.csv", prefijo, n));
        try (BufferedWriter w = Files.newBufferedWriter(archivo, StandardCharsets.UTF_8)) {
            w.write("indice,valor\n");
            for (int i = 0; i < secuencia.length; i++) {
                // Locale.ROOT para que el separador decimal sea '.' siempre,
                // independientemente de la configuración regional de Windows.
                w.write(String.format(Locale.ROOT, "%d,%.17g%n", i, secuencia[i]));
            }
        }
    }

    public void escribirResultados(List<ResultadoBenchmark> resultados) throws IOException {
        Files.createDirectories(directorioDatos);
        Path archivo = directorioDatos.resolve(String.format("%s_resultados.csv", prefijo));
        try (BufferedWriter w = Files.newBufferedWriter(archivo, StandardCharsets.UTF_8)) {
            w.write("n,prueba,estadistico,p_valor,decision,tiempo_generacion_ms,tiempo_prueba_ms\n");
            for (ResultadoBenchmark rb : resultados) {
                escribirFilaPrueba(w, rb, rb.chiCuadrado(), rb.tiempoChiCuadradoNs());
                escribirFilaPrueba(w, rb, rb.kolmogorovSmirnov(), rb.tiempoKolmogorovSmirnovNs());
            }
        }
    }

    private void escribirFilaPrueba(BufferedWriter w, ResultadoBenchmark rb,
                                    ResultadoPrueba r, long tiempoPruebaNs) throws IOException {
        double tiempoGenMs = rb.tiempoGeneracionNs() / 1_000_000.0;
        double tiempoPruebaMs = tiempoPruebaNs / 1_000_000.0;
        w.write(String.format(Locale.ROOT,
                "%d,%s,%.10f,%.10f,%s,%.3f,%.3f%n",
                rb.n(),
                r.nombre(),
                r.estadistico(),
                r.pValor(),
                r.rechazaH0() ? "rechaza" : "no_rechaza",
                tiempoGenMs,
                tiempoPruebaMs));
    }
}