package practica08;

import practica08.aplicacion.Practica08Facade;
import practica08.configuracion.Configuracion;

/**
 * Punto de entrada de la practica 08 (Java).
 *
 * Presentacion: solo invoca el Facade. No contiene logica de dominio.
 */
public final class Main {

    private Main() {
    }

    public static void main(String[] args) {
        Configuracion config = Configuracion.obtener();
        new Practica08Facade(config).ejecutar();
    }
}