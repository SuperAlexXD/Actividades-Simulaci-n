# Práctica 06 — Validación Estadística de un Generador LCG (Java y Python)

Sistema de simulación que implementa **dos veces el mismo experimento**, una en **Java** y otra en **Python**, para generar números pseudoaleatorios mediante un **Generador Congruencial Lineal (LCG)**, evaluar su uniformidad con pruebas estadísticas de bondad de ajuste y comparar el **rendimiento (benchmark)** de ambas implementaciones.

---

## ¿Qué hace el sistema?

1. **Genera secuencias pseudoaleatorias en `[0, 1)`** con un Generador Congruencial Lineal:

   $$X_{n+1} = (a \cdot X_n + c) \bmod m, \qquad U_n = \frac{X_n}{m}$$

   Con la configuración por defecto (`config/parametros.json`): semilla `X₀ = 12345`, `a = 1103515245`, `c = 12345`, `m = 2³¹ = 2147483648` (parámetros que cumplen el teorema de Hull-Dobell para periodo completo).

2. **Evalúa la uniformidad de cada secuencia** con dos pruebas de bondad de ajuste frente a la distribución uniforme $U(0,1)$ (hipótesis nula $H_0$: los datos provienen de $U(0,1)$):
   - **Chi-cuadrado ($\chi^2$):** agrupa los valores en `k` intervalos de igual amplitud (por defecto `k = 10`, con `k - 1 = 9` grados de libertad) y compara frecuencias observadas contra esperadas.
   - **Kolmogorov-Smirnov (KS):** calcula la distancia máxima $D$ entre la función de distribución empírica y la teórica $F(x) = x$.
   - **Criterio de decisión:** se rechaza $H_0$ si `p_valor < alfa` (por defecto `alfa = 0.05`).

3. **Ejecuta un benchmark por tamaño de muestra.** Para cada `n` configurado (por defecto `1.000`, `10.000`, `100.000` y `1.000.000`), mide por separado los tiempos de:
   - Generación de la secuencia.
   - Prueba Chi-cuadrado.
   - Prueba Kolmogorov-Smirnov.
   - Tiempo total (Python además realiza un calentamiento previo o *warmup* del intérprete antes de medir).

4. **Exporta resultados e imprime una tabla comparativa** por consola, guardando los CSV en una carpeta común (`datos/` en la raíz del proyecto).

5. **Permite verificar la equivalencia entre Java y Python** mediante un script de comparación cruzada. Con la configuración por defecto, ambas implementaciones producen **exactamente la misma secuencia de números**, los mismos estadísticos y las mismas decisiones estadísticas (*no se rechaza* $H_0$ en todas las pruebas).

### Cálculo de p-valores

- **Python:** usa SciPy (`chi2.sf` y `kstwo.sf`, distribución KS exacta). Si SciPy no está instalado, recurre automáticamente a `PropiaCalculadoraPValor` (gamma incompleta para $\chi^2$ y serie asintótica de Kolmogorov para KS, sin dependencias externas).
- **Java:** `Main` utiliza `AsintoticaCalculadoraPValor` (serie asintótica de Kolmogorov para KS y `ChiSquaredDistribution` de Apache Commons Math para $\chi^2$). El dominio también incluye `CommonsMathCalculadoraPValor`.

> **Nota sobre el p-valor de KS:** al comparar p-valores de KS entre lenguajes puede haber diferencias pequeñas (del orden de $10^{-3}$) por usar SciPy la distribución exacta y Java la aproximación asintótica. Los estadísticos, las secuencias y las decisiones finales coinciden.

---

## Estructura del proyecto

```text
practica06/
├── config/
│   └── parametros.json               # Configuración compartida por Java y Python
├── comparacion/
│   └── verificar_equivalencia.py      # Comparación cruzada de los CSV de Java y Python
├── datos/                             # Carpeta destino de los CSV (vacía en el repo)
├── java/                              # Implementación en Java (Maven)
│   ├── pom.xml
│   └── src/
│       ├── main/java/ec/edu/ejemplo/
│       │   ├── Main.java
│       │   ├── dominio/               # LCG, Chi-cuadrado, KS, calculadoras de p-valor
│       │   ├── aplicacion/            # BenchmarkRunner, ConfiguracionExperimento
│       │   └── infraestructura/       # ReporteCSV
│       └── test/java/ec/edu/ejemplo/  # Pruebas unitarias JUnit 5
├── python/                            # Implementación en Python
│   ├── main.py                        # Punto de entrada (CLI)
│   ├── requirements.txt
│   ├── src/
│   │   ├── dominio/                   # LCG, Chi-cuadrado, KS, calculadoras de p-valor
│   │   ├── aplicacion/                # BenchmarkRunner, ConfiguracionExperimento
│   │   └── infraestructura/           # ReporteCSV
│   └── tests/                         # Pruebas unitarias pytest
├── .gitignore
└── README.md
```

Ambas versiones siguen una **arquitectura en capas** (`dominio`, `aplicacion`, `infraestructura`) y patrones de diseño como *Strategy* (generadores y calculadoras de p-valor), *Template Method* (`PruebaBondadAjuste`) y *Value Object* (`ResultadoPrueba`).

---

## Requisitos previos

- **Java JDK 17 o superior** (compilado con `release = 17`; verificado con OpenJDK 25).
- **Apache Maven 3.8+** instalado y disponible como `mvn` en el `PATH`.
- **Python 3.10 o superior** (verificado con Python 3.12).
- Dependencias de Python listadas en `python/requirements.txt`:
  - `numpy`, `pandas`, `matplotlib`, `scipy`, `pytest`

Verifica tu entorno con:

```bash
java -version
mvn -version
python --version
```

---

## Configuración (`config/parametros.json`)

Ambos programas leen el mismo archivo JSON de configuración:

| Sección | Campo | Descripción |
| --- | --- | --- |
| `lcg` | `semilla` | Semilla inicial $X_0$ (`0 <= semilla < modulo`). |
| `lcg` | `multiplicador` | Constante multiplicativa $a$. |
| `lcg` | `incremento` | Constante aditiva $c$. |
| `lcg` | `modulo` | Módulo $m$ (`> 0`). |
| `experimento` | `cantidades` | Lista de tamaños de muestra $n$ a evaluar. |
| `experimento` | `intervalos_chi_cuadrado` | Número de intervalos `k` para la prueba $\chi^2$ (`>= 2`). |
| `experimento` | `alfa` | Nivel de significancia en `(0, 1)`. |
| `salida` | `directorio_datos` | Carpeta de salida de CSV. Si es relativa (`"datos"`), se resuelve respecto a la **raíz del proyecto** cuando el archivo de configuración está en `config/`, sin importar desde dónde ejecutes el programa. |
| `salida` | `prefijo_python` / `prefijo_java` | Prefijos de los archivos CSV de cada lenguaje. |
| `salida` | `generar_graficos` | Bandera reservada en la configuración (la versión actual genera CSV y tabla por consola, no imágenes). |

---

## Cómo ejecutarlo

Clona o descarga el repositorio y abre una terminal en la **carpeta raíz del proyecto** (`practica06/`).

### 1. Programa en Python

**a) Crear y activar un entorno virtual (recomendado):**

```bash
# Desde la raíz del proyecto
python -m venv .venv
```

Activación en **Windows (PowerShell)**:

```powershell
.venv\Scripts\Activate.ps1
```

Activación en **Windows (CMD)**, **Linux o macOS**:

```bash
# CMD:
.venv\Scripts\activate.bat
# Linux / macOS:
source .venv/bin/activate
```

**b) Instalar dependencias:**

```bash
pip install -r python/requirements.txt
```

**c) Ejecutar el benchmark:**

```bash
# Desde la raíz del proyecto
python python/main.py

# O desde dentro de la carpeta python/
cd python
python main.py
```

Por defecto ambos comandos leen `config/parametros.json` y escriben los CSV en `datos/` (en la raíz del proyecto).

Para usar un archivo de configuración distinto, usa `--config`:

```bash
python python/main.py --config ruta/a/mi_config.json
```

**d) Ejecutar las pruebas unitarias (16 tests):**

```bash
# Desde la raíz del proyecto (con el entorno virtual activado)
python -m pytest python/tests -v
```

### 2. Programa en Java

No requiere instalación manual de librerías: Maven descarga automáticamente `commons-math3`, `gson` y `junit-jupiter` la primera vez.

**a) Compilar y ejecutar con Maven:**

```bash
# Desde la raíz del proyecto
mvn -f java/pom.xml exec:java

# O desde dentro de la carpeta java/
cd java
mvn exec:java
```

**b) Generar y ejecutar el JAR ejecutable (incluye todas las dependencias):**

```bash
# Desde la raíz del proyecto
mvn -f java/pom.xml package
java -jar java/target/practica06-simulacion-1.0.0.jar
```

**c) Pasar una configuración personalizada:**

En Java la ruta del JSON se pasa como **primer argumento posicional**:

```bash
# Con el JAR
java -jar java/target/practica06-simulacion-1.0.0.jar ruta/a/mi_config.json

# Con Maven
mvn -f java/pom.xml exec:java -Dexec.args="ruta/a/mi_config.json"
```

**d) Ejecutar las pruebas unitarias (11 tests):**

```bash
# Desde la raíz del proyecto
mvn -f java/pom.xml test

# O desde dentro de java/
mvn test
```

### 3. Salidas generadas

Los programas imprimen por consola una tabla con los tiempos en milisegundos y las decisiones estadísticas, por ejemplo:

```text
n         |     Gen (ms) |    Chi2 (ms) |      KS (ms) |   Total (ms) | Decisiones
-----------------------------------------------------------------------------------------------
1000      |        0.382 |        0.340 |        0.868 |        1.590 | chi2=no_rechaza ks=no_rechaza
...
```

Además generan en `datos/` (carpeta cuyos CSV están ignorados por Git):

- `python_n{N}.csv` y `java_n{N}.csv`: una fila por número generado, con columnas `indice,valor`.
- `python_resultados.csv` y `java_resultados.csv`: resumen por prueba y tamaño de muestra con columnas:
  `n,prueba,estadistico,p_valor,decision,tiempo_generacion_ms,tiempo_prueba_ms`.

> Los tiempos varían según el hardware, la JVM y el intérprete, y la primera iteración de Java puede incluir tiempos de carga en caliente de la JVM. Además, el tiempo de KS depende del método de p-valor elegido: la distribución exacta de SciPy (`kstwo`) es más costosa para `n` grandes que la serie asintótica usada por Java.

### 4. Verificación cruzada entre Java y Python

Después de ejecutar **ambos** programas (con la misma configuración de LCG y cantidades), puedes comprobar que producen resultados equivalentes usando:

```bash
python comparacion/verificar_equivalencia.py
```

Este script solo utiliza la biblioteca estándar de Python y verifica:

- Que las secuencias `python_n{N}.csv` y `java_n{N}.csv` sean iguales valor a valor (tolerancia `1e-15`).
- Que los estadísticos de $\chi^2$ y KS coincidan (tolerancia `1e-9`).
- Que las decisiones (`rechaza` / `no_rechaza`) sean idénticas y los p-valores sean compatibles (tolerancia `1e-2`, por la diferencia exacta vs. asintótica en KS).

Si todo es correcto, termina con código de salida `0` y el mensaje `[OK] Python y Java producen resultados equivalentes.`

---

## Limpieza de archivos generados

El repositorio incluye un `.gitignore` que excluye automáticamente entornos virtuales, cachés y compilados:

- Python: `.venv/`, `venv/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`.
- Java: `target/`, `*.class`, `*.jar`.
- Salidas de ejecución: `datos/*.csv` y carpetas alternativas `java/datos/`, `python/datos/`.

Para limpiar manualmente los artefactos de Maven puedes ejecutar `mvn -f java/pom.xml clean`.
