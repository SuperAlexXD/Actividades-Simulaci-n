package repository;

import core.BaseSimulation.SimulationResult;
import java.io.FileWriter;
import java.io.IOException;
import java.util.List;

public class CsvRepository {
    private String filepath;

    public CsvRepository(String filepath) {
        this.filepath = filepath;
    }

    public void save(List<SimulationResult> results) {
        try (FileWriter writer = new FileWriter(filepath)) {
            writer.append("N,Pi,Time,Hits,Misses\n");
            for (SimulationResult res : results) {
                writer.append(String.format("%d,%.6f,%.6f,%d,%d\n", 
                    res.n, res.pi, res.time, res.hits, res.misses));
            }
            System.out.println("✅ Resultados de Java exportados a " + filepath);
        } catch (IOException e) {
            System.err.println("Error al escribir CSV: " + e.getMessage());
        }
    }
}