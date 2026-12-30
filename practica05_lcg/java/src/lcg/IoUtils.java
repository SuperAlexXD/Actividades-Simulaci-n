package lcg;

import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;
import java.util.List;

public class IoUtils {

    public static void exportarCsv(double[] seq, String ruta, long m) {
        try (BufferedWriter bw = new BufferedWriter(new FileWriter(ruta))) {
            bw.write("n,X,U\n");
            for (int i = 0; i < seq.length; i++) {
                long x = Math.round(seq[i] * m);
                bw.write(String.format("%d,%d,%.15f%n", i + 1, x, seq[i]));
            }
        } catch (IOException e) {
            throw new RuntimeException("Error escribiendo CSV: " + ruta, e);
        }
    }

    public static void imprimirTabla(List<String[]> filas) {
        System.out.printf("%4s | %12s | %12s | %18s | Igual%n",
                "n", "X_py", "X_java", "U");
        System.out.println("-".repeat(70));
        for (String[] f : filas) {
            System.out.printf("%4s | %12s | %12s | %18s | %s%n",
                    f[0], f[1], f[2], f[3], f[4]);
        }
    }
}