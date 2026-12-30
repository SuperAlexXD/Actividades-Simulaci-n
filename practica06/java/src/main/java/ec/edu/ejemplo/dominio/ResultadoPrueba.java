package ec.edu.ejemplo.dominio;

import java.util.Optional;
import java.util.OptionalInt;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/**
 * Resultado de una prueba estadística de bondad de ajuste.
 *
 * <p>Value Object inmutable. Los campos de frecuencias solo aplican a
 * Chi-cuadrado; para Kolmogorov-Smirnov quedan vacíos.</p>
 */
public record ResultadoPrueba(
        String nombre,
        double estadistico,
        double pValor,
        double alfa,
        OptionalInt gradosLibertad,
        Optional<int[]> frecuenciasObservadas,
        Optional<double[]> frecuenciasEsperadas
) {

    public ResultadoPrueba {
        if (nombre == null || nombre.isBlank()) {
            throw new IllegalArgumentException("nombre no puede estar vacío");
        }
        if (alfa <= 0.0 || alfa >= 1.0) {
            throw new IllegalArgumentException("alfa debe estar en (0, 1): " + alfa);
        }
    }

    /** Constructor de conveniencia para pruebas sin frecuencias (KS). */
    public static ResultadoPrueba simple(
            String nombre, double estadistico, double pValor, double alfa) {
        return new ResultadoPrueba(
                nombre, estadistico, pValor, alfa,
                OptionalInt.empty(),
                Optional.empty(),
                Optional.empty());
    }

    /** Constructor de conveniencia para Chi-cuadrado. */
    public static ResultadoPrueba chiCuadrado(
            double estadistico, double pValor, double alfa, int gradosLibertad,
            int[] observadas, double[] esperadas) {
        return new ResultadoPrueba(
                "Chi-cuadrado", estadistico, pValor, alfa,
                OptionalInt.of(gradosLibertad),
                Optional.of(observadas.clone()),
                Optional.of(esperadas.clone()));
    }

    public boolean rechazaH0() {
        return pValor < alfa;
    }

    public String decision() {
        return rechazaH0()
                ? "Se rechaza H0: los números NO siguen U(0,1)"
                : "No se rechaza H0: compatible con U(0,1)";
    }

    public String resumen() {
        String extra = gradosLibertad.isPresent()
                ? " gl=" + gradosLibertad.getAsInt()
                : "";
        return String.format(
                "[%s] estadistico=%.6f%s p=%.6f alfa=%.2f -> %s",
                nombre, estadistico, extra, pValor, alfa, decision());
    }

    /** Serialización de las frecuencias observadas, útil para CSV. */
    public String observadasComoTexto() {
        return frecuenciasObservadas
                .map(arr -> IntStream.of(arr)
                        .mapToObj(Integer::toString)
                        .collect(Collectors.joining(";")))
                .orElse("");
    }

    public String esperadasComoTexto() {
        return frecuenciasEsperadas
                .map(arr -> IntStream.range(0, arr.length)
                        .mapToObj(i -> String.format("%.6f", arr[i]))
                        .collect(Collectors.joining(";")))
                .orElse("");
    }
}