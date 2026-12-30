package practica08.dominio;

/**
 * Puerto del generador de numeros uniformes U(0,1).
 *
 * Patron: Puerto (arquitectura hexagonal) + Factory Method (en infraestructura).
 */
public interface IGeneradorUniforme {

    /**
     * Devuelve un arreglo de n valores U(0,1).
     */
    double[] generar(int n);
}