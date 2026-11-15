import config.Configuration;
import core.BaseSimulation.SimulationResult;
import core.PiSimulation;
import repository.CsvRepository;

import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Configuration config = Configuration.getInstance();
        PiSimulation simulator = new PiSimulation();
        CsvRepository repository = new CsvRepository(config.outputPath);
        
        List<SimulationResult> results = new ArrayList<>();
        
        System.out.println("--- Simulación Independiente en Java ---");
        for (int n : config.samples) {
            SimulationResult res = simulator.execute(n, config.seed);
            results.add(res);
            System.out.printf("Java   | N: %7d | Pi: %.6f | Tiempo: %.6f s\n", n, res.pi, res.time);
        }
        
        repository.save(results);
    }
}