package ec.edu.ejemplo.aplicacion;

import com.google.gson.annotations.SerializedName;

public record ConfiguracionExperimento(
        LcgConfig lcg,
        ExperimentoConfig experimento,
        SalidaConfig salida
) {

    public record LcgConfig(
            long semilla,
            long multiplicador,
            long incremento,
            long modulo
    ) {}

    public record ExperimentoConfig(
            int[] cantidades,
            @SerializedName("intervalos_chi_cuadrado") int intervalosChiCuadrado,
            double alfa
    ) {}

    public record SalidaConfig(
            @SerializedName("directorio_datos") String directorioDatos,
            @SerializedName("prefijo_python") String prefijoPython,
            @SerializedName("prefijo_java") String prefijoJava,
            @SerializedName("generar_graficos") boolean generarGraficos
    ) {}

    public void validar() {
        if (lcg == null || experimento == null || salida == null) {
            throw new IllegalStateException("Configuración incompleta");
        }
        if (experimento.cantidades() == null || experimento.cantidades().length == 0) {
            throw new IllegalStateException("cantidades vacío");
        }
        if (experimento.intervalosChiCuadrado() < 2) {
            throw new IllegalStateException("intervalosChiCuadrado debe ser >= 2");
        }
        if (experimento.alfa() <= 0.0 || experimento.alfa() >= 1.0) {
            throw new IllegalStateException("alfa debe estar en (0, 1)");
        }
    }
}