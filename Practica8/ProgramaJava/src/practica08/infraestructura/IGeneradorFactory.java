package practica08.infraestructura;

import practica08.dominio.IGeneradorUniforme;

/**
 * Puerto de la Factory Method para generadores uniformes.
 */
public interface IGeneradorFactory {

    IGeneradorUniforme crear(long semilla);
}