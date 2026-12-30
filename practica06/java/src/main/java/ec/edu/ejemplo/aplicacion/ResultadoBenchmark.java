package ec.edu.ejemplo.aplicacion;

import ec.edu.ejemplo.dominio.ResultadoPrueba;

/**
 * Resultado del benchmark para un tamaño de muestra n.
 * Tiempos en nanosegundos.
 */
public record ResultadoBenchmark(
        int n,
        long tiempoGeneracionNs,
        long tiempoChiCuadradoNs,
        long tiempoKolmogorovSmirnovNs,
        ResultadoPrueba chiCuadrado,
        ResultadoPrueba kolmogorovSmirnov
) {

    public long tiempoTotalNs() {
        return tiempoGeneracionNs + tiempoChiCuadradoNs + tiempoKolmogorovSmirnovNs;
    }

    public double tiempoTotalMs() {
        return tiempoTotalNs() / 1_000_000.0;
    }
}