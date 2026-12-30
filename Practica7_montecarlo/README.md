# Estimación de π mediante Monte Carlo (Python vs Java)

Sistema de simulación estocástica que estima el valor de **π** usando el método de Monte Carlo, implementado por separado en **Python** y **Java**, junto con un **comparador estadístico** que valida si ambos resultados son equivalentes mediante la prueba de **Chi-Cuadrado**.

## ¿Qué hace el sistema?

Para cada tamaño de muestra `N` (`1000`, `10000`, `100000`, `1000000`) y con la misma semilla (`42`), cada simulador genera `N` puntos aleatorios `(x, y)` en el cuadrado `[-1, 1] × [-1, 1]` y cuenta cuántos caen dentro del círculo unitario (`x² + y² ≤ 1`). La estimación es:

```
π ≈ 4 × (puntos dentro del círculo) / N
```

Cada programa mide el tiempo de cómputo y exporta sus resultados a `output/`:

- `output/python_results.csv`
- `output/java_results.csv`

El comparador lee ambos CSV, cruza los conteos de aciertos/fallos en una tabla de contingencia y calcula el **p-valor** de Chi-Cuadrado (`α = 0.05`). Un p-valor mayor a `0.05` indica que no hay diferencia estadística significativa entre los resultados de ambos lenguajes, permitiendo además comparar sus tiempos de ejecución.

## Requisitos

| Herramienta | Versión | Uso |
| --- | --- | --- |
| Java (JDK) | 11 o superior | Compilar y ejecutar `java_app` |
| Python | 3.9 o superior | Ejecutar `python_app` y `comparator` |
| `scipy`, `numpy` | ver `comparator/requirements.txt` | Solo para el comparador estadístico |

No se requiere entorno virtual ni dependencias externas para los simuladores: usan únicamente la biblioteca estándar.

## Estructura del proyecto

```
Practica7_montecarlo/
├── java_app/                       # Simulador en Java
│   └── src/
│       ├── Main.java               # Punto de entrada
│       ├── config/Configuration.java       # Singleton: muestras, semilla, ruta de salida
│       ├── core/BaseSimulation.java        # Template Method: medición y cálculo
│       ├── core/PiSimulation.java          # Generación de puntos y conteo
│       └── repository/CsvRepository.java   # Escritura del CSV
│
├── python_app/                     # Simulador en Python
│   ├── main.py                     # Punto de entrada
│   ├── config/settings.py          # Singleton: muestras y semilla
│   ├── core/base_sim.py            # Template Method
│   ├── core/pi_sim.py              # Generación de puntos y conteo
│   └── data/repository.py          # Escritura del CSV
│
├── comparator/                     # Validación estadística
│   ├── compare.py                  # Lee los CSV e imprime la tabla comparativa
│   ├── stats/base_test.py          # Interfaz (Strategy) para pruebas estadísticas
│   ├── stats/chi_square.py         # Implementación de Chi-Cuadrado
│   └── requirements.txt            # scipy, numpy
│
├── .gitignore                      # Excluye artefactos generados
└── output/                         # Se crea automáticamente al ejecutar (no se sube a GitHub)
```

## Cómo ejecutarlo

Todos los comandos se ejecutan **desde la raíz del proyecto** y funcionan igual en Windows (PowerShell), macOS y Linux. Las rutas de salida se resuelven solas, sin importar desde qué carpeta se invoque cada script.

### 1. Simulación en Java

```bash
javac -d build java_app/src/config/Configuration.java java_app/src/core/BaseSimulation.java java_app/src/core/PiSimulation.java java_app/src/repository/CsvRepository.java java_app/src/Main.java
java -cp build Main
```

Genera `output/java_results.csv`.

### 2. Simulación en Python

```bash
python python_app/main.py
```

Genera `output/python_results.csv`. (También funciona entrando a `python_app` y ejecutando `python main.py`.)

### 3. Comparador estadístico

Instalar dependencias una sola vez:

```bash
pip install -r comparator/requirements.txt
```

Ejecutar la comparación (requiere haber corrido antes los dos simuladores):

```bash
python comparator/compare.py
```

Imprime una tabla con la estimación de π, el tiempo de cada lenguaje y el p-valor de Chi-Cuadrado para cada `N`.

## Ejemplo de salida

Los tiempos dependen del equipo; los valores de π y los p-valores son reproducibles gracias a la semilla fija `42`:

```
N         | Pi (Python)  | Pi (Java)    | T. Python  | T. Java    | P-Valor (Chi2)
-------------------------------------------------------------------------------------
1000      | 3.180000     | 3.312000     | 0.000598   | 0.000455   | 0.0673 (Iguales)
10000     | 3.139200     | 3.137200     | 0.005552   | 0.000908   | 0.9452 (Iguales)
100000    | 3.140280     | 3.142040     | 0.052087   | 0.004808   | 0.8149 (Iguales)
1000000   | 3.140244     | 3.143472     | 0.485419   | 0.013740   | 0.1650 (Iguales)
```

En todos los casos el p-valor es mayor a `0.05`: ambos lenguajes producen resultados estadísticamente equivalentes, con Java notablemente más rápido.

## Patrones de diseño

- **Singleton:** configuración centralizada (tamaños de muestra y semilla) en `Configuration` / `Config`.
- **Template Method:** `BaseSimulation` / `BaseSimulation` define el flujo (medición de tiempo, cálculo de π) y delega la lógica aleatoria a las subclases.
- **Repository:** `CsvRepository` / `CSVRepository` aísla la escritura de archivos CSV.
- **Strategy:** `StatTest` permite sustituir la prueba de Chi-Cuadrado por otra sin modificar `compare.py`.

## Notas para subir a GitHub

`.gitignore` excluye `output/`, `build/`, `*.class`, `__pycache__/`, `*.pyc`, entornos virtuales (`venv/`, `.venv/`) y archivos de IDE. Para publicar:

```bash
git init
git add .
git commit -m "Simulador de pi con Monte Carlo en Python y Java"
git remote add origin <URL-del-repositorio>
git push -u origin main
```
