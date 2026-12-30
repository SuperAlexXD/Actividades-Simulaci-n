package practica08.infraestructura;

import practica08.dominio.IGeneradorUniforme;

/**
 * Factory Method concreta: devuelve el generador segun el tipo solicitado.
 */
public final class GeneradorFactory implements IGeneradorFactory {

    public enum Tipo {
        RANDOM,
        SPLITTABLE_RANDOM
    }

    private final Tipo tipo;

    public GeneradorFactory(Tipo tipo) {
        this.tipo = tipo;
    }

    @Override
    public IGeneradorUniforme crear(long semilla) {
        return switch (tipo) {
            case RANDOM -> new GeneradorRandom(semilla);
            case SPLITTABLE_RANDOM -> new GeneradorSplittableRandom(semilla);
        };
    }
}