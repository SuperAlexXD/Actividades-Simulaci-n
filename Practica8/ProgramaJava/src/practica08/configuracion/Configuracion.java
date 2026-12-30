package practica08.configuracion;

import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.List;

/**
 * Configuracion (Singleton de solo lectura).
 *
 * Patron: Singleton con cautela.
 * Motivo: punto unico de configuracion de la practica (N, tasas, rutas).
 * Se expone como instancia unica de solo lectura para evitar estado global mutable.
 */
public final class Configuracion {

    private static final Configuracion INSTANCIA = new Configuracion();

    private final int nMuuestras;
    private final List<Double> tasasLambda;
    private final long semilla;
    private final Path carpetaSalida;

    private Configuracion() {
        this.nMuuestras = 10_000;
        this.tasasLambda = List.of(0.5, 1.0, 2.0);
        this.semilla = 2026L;
        this.carpetaSalida = Paths.get(System.getProperty("user.dir"), "salidas");
        validar();
        crearCarpetaSalida();
    }

    public static Configuracion obtener() {
        return INSTANCIA;
    }

    private void validar() {
        if (nMuuestras <= 0) {
            throw new IllegalStateException("nMuuestras debe ser > 0");
        }
        for (double lmb : tasasLambda) {
            if (lmb <= 0) {
                throw new IllegalStateException("Cada lambda debe ser > 0");
            }
        }
    }

    private void crearCarpetaSalida() {
        try {
            java.nio.file.Files.createDirectories(carpetaSalida);
        } catch (java.io.IOException e) {
            throw new IllegalStateException("No se pudo crear la carpeta de salida", e);
        }
    }

    public int getNMuuestras() {
        return nMuuestras;
    }

    public List<Double> getTasasLambda() {
        return tasasLambda;
    }

    public long getSemilla() {
        return semilla;
    }

    public Path getCarpetaSalida() {
        return carpetaSalida;
    }
}