# Práctica 05 — Generador Congruencial Lineal (LCG)

Implementación de un **Generador Congruencial Lineal (LCG)** en Python y Java para la práctica de simulación/estadística computacional. El proyecto genera una secuencia pseudoaleatoria uniforme en `[0, 1)`, calcula estadísticas básicas y detecta si aparece un período dentro de las primeras `n` muestras.

## ¿Qué hace el sistema?

El LCG usa la recurrencia:

`X_{i+1} = (a * X_i + c) mod m`  
`U_{i+1} = X_{i+1} / m`

Con los parámetros por defecto (mismos en ambas implementaciones):

- `a = 1664525`
- `c = 1013904223`
- `m = 2^22 = 4,194,304`
- `semilla = 12345`
- `n = 10,000`

Cada ejecución realiza dos experimentos:

1. **Experimento base**: genera 10.000 valores con la semilla por defecto, muestra los primeros 5 valores normalizados (`U`), intenta detectar el período en la secuencia, imprime estadísticas (`n`, `min`, `max`, `media`, `varianza`, `desv`) y exporta un CSV con las columnas `n,X,U`.
2. **Cambio de semilla**: repite la generación con semilla `54321` y muestra los primeros 5 valores y sus estadísticas (para contrastar el efecto de la semilla).

> Nota: la detección de período busca la primera repetición dentro de las `n` muestras generadas. Con estos parámetros y `n=10000` no se observa repetición (lo cual es esperado).

## Estructura del proyecto

```
.
├── python/
│   ├── lcg.py           # Clase LCG y parámetros (dataclass)
│   ├── analisis.py      # Detección de período, comparación y estadísticas
│   ├── io_utils.py      # Exportación a CSV e impresión de tablas
│   ├── main.py          # Punto de entrada (experimentos)
│   └── requirements.txt # Dependencias opcionales (matplotlib)
├── java/
│   ├── src/lcg/         # Código fuente Java (LCG, Analisis, IoUtils, Main, ParametrosLCG)
│   ├── run.bat          # Compila y ejecuta en Windows
│   └── run.sh           # Compila y ejecuta en Linux/macOS
└── docs/                # Carpeta para documentación/entregables (se crea si hace falta)
```

## Requisitos

- **Python**: 3.10+ (probado con 3.12). No hay dependencias obligatorias para ejecutar; `requirements.txt` lista `matplotlib>=3.7` solo si se quisiera graficar.
- **Java**: JDK 17+ (usa `record`; probado con JDK 25).

## Cómo ejecutar

### Python

Desde la carpeta `python/`:

```bash
cd python
python main.py
```

El experimento base genera el archivo `docs/tabla_comparativa.csv` (ruta relativa al directorio de trabajo actual, igual que en el código original).

### Java (Windows)

Desde la carpeta `java/`:

```bat
cd java
run.bat
```

`run.bat` compila las fuentes en `out/` y ejecuta `lcg.Main`. El CSV se genera en `docs/tabla_comparativa_java.csv` (relativo a `java/`).

### Java (Linux/macOS)

```bash
cd java
chmod +x run.sh
./run.sh
```

## Salida esperada (referencia)

Ambas implementaciones producen la misma secuencia para los mismos parámetros. Ejemplo (experimento base):

```
Primeras 5 U: 0.892350, 0.944997, 0.191534, 0.141753, 0.870222
Período detectado: no detectado en 10000 muestras
```

Las estadísticas deben coincidir entre Python y Java (pequeñas diferencias de redondeo solo en la impresión).

## Notas

- Los artefactos generados (`__pycache__/`, `out/`, `*.class`, CSVs de salida) no se incluyen en el repositorio; se regeneran al ejecutar.
- El código fuente original no se modifica más allá de lo necesario para que compile/ejecute correctamente.
