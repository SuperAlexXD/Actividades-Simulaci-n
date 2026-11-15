package core;

import java.util.Random;

public class PiSimulation extends BaseSimulation {
    private int n;
    private Random random;

    @Override
    protected void setup(int n, long seed) {
        this.n = n;
        this.random = new Random(seed);
    }

    @Override
    protected int runSimulation() {
        int hits = 0;
        for (int i = 0; i < n; i++) {
            double x = random.nextDouble() * 2 - 1;
            double y = random.nextDouble() * 2 - 1;
            if ((x * x + y * y) <= 1) {
                hits++;
            }
        }
        return hits;
    }
}