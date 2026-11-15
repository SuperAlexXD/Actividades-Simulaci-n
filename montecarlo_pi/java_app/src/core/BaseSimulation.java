package core;

public abstract class BaseSimulation {
    
    // Template Method: define el esqueleto del algoritmo
    public SimulationResult execute(int n, long seed) {
        setup(n, seed);
        
        long startTime = System.nanoTime();
        int hits = runSimulation();
        long endTime = System.nanoTime();
        
        double timeInSeconds = (endTime - startTime) / 1_000_000_000.0;
        double piEst = 4.0 * hits / n;
        int misses = n - hits;
        
        return new SimulationResult(n, piEst, timeInSeconds, hits, misses);
    }

    // Métodos que las subclases deben implementar
    protected abstract void setup(int n, long seed);
    protected abstract int runSimulation();

    // Clase interna para transportar los datos (DTO)
    public static class SimulationResult {
        public int n;
        public double pi;
        public double time;
        public int hits;
        public int misses;

        public SimulationResult(int n, double pi, double time, int hits, int misses) {
            this.n = n;
            this.pi = pi;
            this.time = time;
            this.hits = hits;
            this.misses = misses;
        }
    }
}