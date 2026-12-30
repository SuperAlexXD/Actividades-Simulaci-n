package lcg;

import java.io.File;
import java.util.Map;

public class Main {

    public static void main(String[] args) {
        experimentoBase();
        experimentoCambioSemilla();
    }

    static void experimentoBase() {
        System.out.println("=== Experimento base (Java) ===");
        System.out.println("a=1664525, c=1013904223, m=2^22, semilla=12345, n=10000");

        ParametrosLCG p = ParametrosLCG.porDefecto();

        LCG lcg = new LCG(p);
        double[] u = lcg.generarU(p.n());

        System.out.print("Primeras 5 U: ");
        for (int i = 0; i < 5; i++) {
            System.out.printf("%.6f%s", u[i], i < 4 ? ", " : "");
        }
        System.out.println();

        LCG lcgX = new LCG(p);
        long[] xs = lcgX.generar(p.n());
        int periodo = Analisis.detectarPeriodo(xs);
        System.out.println("Período detectado: " +
                (periodo != -1 ? periodo : "no detectado en 10000 muestras"));

        Map<String, Double> est = Analisis.estadisticas(u);
        System.out.println("Estadísticas: " + est);

        // Crear carpeta docs si no existe (equivalente al makedirs de Python)
        new File("docs").mkdirs();
        IoUtils.exportarCsv(u, "docs/tabla_comparativa_java.csv", p.m());
        System.out.println("CSV exportado en docs/tabla_comparativa_java.csv");
    }

    static void experimentoCambioSemilla() {
        System.out.println("\n=== Cambio de semilla (54321) ===");
        ParametrosLCG p = ParametrosLCG.porDefecto().conSemilla(54321L);
        LCG lcg = new LCG(p);
        double[] u = lcg.generarU(p.n());

        System.out.print("Primeras 5 U: ");
        for (int i = 0; i < 5; i++) {
            System.out.printf("%.6f%s", u[i], i < 4 ? ", " : "");
        }
        System.out.println();
        System.out.println("Estadísticas: " + Analisis.estadisticas(u));
    }
}
