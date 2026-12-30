package ec.edu.ejemplo;

import com.google.gson.Gson;
import ec.edu.ejemplo.aplicacion.BenchmarkRunner;
import ec.edu.ejemplo.aplicacion.ConfiguracionExperimento;
import ec.edu.ejemplo.aplicacion.ResultadoBenchmark;
import ec.edu.ejemplo.dominio.AsintoticaCalculadoraPValor;
import ec.edu.ejemplo.dominio.CalculadoraPValor;
import ec.edu.ejemplo.infraestructura.ReporteCSV;

import java.io.IOException;
import java.io.Reader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public final class Main {

    private Main() {}

    public static void main(String[] args) throws IOException {
        Path configPath = resolverConfigPath(args);
        ConfiguracionExperimento config = cargarConfig(configPath);

        CalculadoraPValor calc = new AsintoticaCalculadoraPValor();
        BenchmarkRunner runner = new BenchmarkRunner(config, calc);

        // 1) Generar todas las secuencias y medir tiempos
        //    (ejecutarUno ya mide por dentro; aquí solo recolectamos)
        System.out.println("Ejecutando benchmark...");
        List<ResultadoBenchmark> resultados = runner.ejecutarTodos();

        // 2) Escribir CSV (las rutas relativas se resuelven respecto a la raíz del proyecto)
        Path dirDatos = resolverDirDatos(configPath, config.salida().directorioDatos());
        ReporteCSV reporte = new ReporteCSV(dirDatos, config.salida().prefijoJava());

        // Para el CSV de secuencias necesitamos regenerar (o guardar en memoria).
        // Como n=1_000_000 son 8 MB por double, lo hacemos por partes:
        // ejecutamos de nuevo solo para escribir la secuencia (coste despreciable
        // frente al análisis estadístico).
        for (ResultadoBenchmark rb : resultados) {
            double[] seq = new ec.edu.ejemplo.dominio.LCGGenerator(
                    config.lcg().semilla(),
                    config.lcg().multiplicador(),
                    config.lcg().incremento(),
                    config.lcg().modulo()).generar(rb.n());
            reporte.escribirSecuencia(rb.n(), seq);
        }
        reporte.escribirResultados(resultados);

        // 3) Imprimir tabla
        imprimirTabla(resultados);
    }

    private static Path resolverConfigPath(String[] args) {
        if (args.length > 0) {
            return Path.of(args[0]);
        }
        // Busca primero desde la raíz del proyecto y luego desde java/
        Path desdeRaiz = Path.of("config", "parametros.json");
        if (Files.exists(desdeRaiz)) {
            return desdeRaiz;
        }
        return Path.of("..", "config", "parametros.json");
    }

    private static Path resolverDirDatos(Path configPath, String directorioDatos) {
        Path dirDatos = Path.of(directorioDatos);
        if (dirDatos.isAbsolute()) {
            return dirDatos;
        }
        Path configAbs = configPath.toAbsolutePath().normalize();
        Path parent = configAbs.getParent();
        Path base = (parent != null
                && "config".equals(parent.getFileName().toString())
                && parent.getParent() != null)
                ? parent.getParent()
                : Path.of("").toAbsolutePath();
        return base.resolve(dirDatos).normalize();
    }

    private static ConfiguracionExperimento cargarConfig(Path ruta) throws IOException {
        if (!Files.exists(ruta)) {
            throw new IOException("No existe el archivo de configuración: " + ruta.toAbsolutePath());
        }
        try (Reader r = Files.newBufferedReader(ruta, StandardCharsets.UTF_8)) {
            return new Gson().fromJson(r, ConfiguracionExperimento.class);
        }
    }

    private static void imprimirTabla(List<ResultadoBenchmark> resultados) {
        System.out.println();
        System.out.printf("%-9s | %-12s | %-12s | %-12s | %-12s | %s%n",
                "n", "Gen (ms)", "Chi2 (ms)", "KS (ms)", "Total (ms)", "Decisiones");
        System.out.println("-".repeat(95));
        for (ResultadoBenchmark rb : resultados) {
            System.out.printf("%-9d | %12.3f | %12.3f | %12.3f | %12.3f | chi2=%s ks=%s%n",
                    rb.n(),
                    rb.tiempoGeneracionNs() / 1_000_000.0,
                    rb.tiempoChiCuadradoNs() / 1_000_000.0,
                    rb.tiempoKolmogorovSmirnovNs() / 1_000_000.0,
                    rb.tiempoTotalMs(),
                    rb.chiCuadrado().rechazaH0() ? "rechaza" : "no_rechaza",
                    rb.kolmogorovSmirnov().rechazaH0() ? "rechaza" : "no_rechaza");
        }
        System.out.println();
    }
}