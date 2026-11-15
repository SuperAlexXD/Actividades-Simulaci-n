package config;

public class Configuration {
    private static Configuration instance;
    
    public int[] samples = {1000, 10000, 100000, 1000000};
    public long seed = 42;
    public String outputPath = "output/java_results.csv";

    private Configuration() {}

    public static Configuration getInstance() {
        if (instance == null) {
            instance = new Configuration();
        }
        return instance;
    }
}