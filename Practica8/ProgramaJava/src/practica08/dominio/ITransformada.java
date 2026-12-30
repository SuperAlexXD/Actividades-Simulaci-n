package practica08.dominio;

/**
 * Interfaz de la Transformada Inversa.
 *
 * Patron: Strategy.
 * Motivo: la guia pide Transformada Inversa (exponencial); Strategy deja abierta
 * la extension a otras distribuciones sin modificar el pipeline.
 */
public interface ITransformada {

    double[] transformar(double[] u);

    String nombre();
}