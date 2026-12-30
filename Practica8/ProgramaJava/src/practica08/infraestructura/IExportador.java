package practica08.infraestructura;

import java.nio.file.Path;
import java.util.List;

import practica08.dominio.Estadisticas;

/**
 * Puerto de exportacion (Adapter).
 */
public interface IExportador {

    void exportarMuestra(double[] muestra, Path ruta, String columna);

    void exportarTabla(List<Estadisticas> resultados, Path ruta);

    /**
     * Exporta bins, conteos y curva teorica para graficar fuera de Java.
     */
    void exportarHistogramaConTeorica(
            double[] muestra, double lambda, int bins, Path ruta);

    void exportarComparativaLambdas(List<double[]> muestras, List<Double> lambdas, int bins, Path ruta);
}