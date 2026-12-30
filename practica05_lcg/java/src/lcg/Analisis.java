package lcg;

import java.util.*;

public class Analisis {

    public static int detectarPeriodo(long[] seq) {
        Map<Long, Integer> vistos = new HashMap<>();
        for (int i = 0; i < seq.length; i++) {
            Integer prev = vistos.putIfAbsent(seq[i], i);
            if (prev != null) return i - prev;
        }
        return -1;
    }

    public static boolean comparar(long[] a, long[] b, int k) {
        int lim = Math.min(k, Math.min(a.length, b.length));
        for (int i = 0; i < lim; i++) {
            if (a[i] != b[i]) return false;
        }
        return true;
    }

    public static Map<String, Double> estadisticas(double[] seq) {
        int n = seq.length;
        double min = Double.POSITIVE_INFINITY;
        double max = Double.NEGATIVE_INFINITY;
        double suma = 0.0;
        for (double v : seq) {
            if (v < min) min = v;
            if (v > max) max = v;
            suma += v;
        }
        double media = suma / n;
        double sumaVar = 0.0;
        for (double v : seq) sumaVar += (v - media) * (v - media);
        double varianza = sumaVar / n;

        Map<String, Double> r = new LinkedHashMap<>();
        r.put("n", (double) n);
        r.put("min", min);
        r.put("max", max);
        r.put("media", media);
        r.put("varianza", varianza);
        r.put("desv", Math.sqrt(varianza));
        return r;
    }
}