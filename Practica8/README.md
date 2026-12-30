# Práctica 08 — Transformada Inversa (Distribución Exponencial)

Este repositorio contiene dos implementaciones (Python y Java) del mismo ejercicio de simulación: generar números pseudoaleatorios uniformes y transformarlos a una distribución exponencial usando el método de la **transformada inversa**.

## ¿Qué hace el sistema?

Para cada valor de `lambda` configurado (por defecto `0.5`, `1.0`, `2.0`) el programa:

1. **Genera** `N` valores uniformes `U(0,1)` con una semilla fija (reproducible).
2. **Transforma** cada valor con la fórmula de la transformada inversa:
   `X = -ln(1 - U) / lambda`
3. **Calcula** media y varianza experimentales y las compara con los valores teóricos de la exponencial (`E[X]=1/lambda`, `Var[X]=1/lambda^2`), reportando el error porcentual.
4. **Exporta** los resultados (muestras, histogramas/densidad y tabla comparativa) en la carpeta `salidas/`.

### Parámetros por defecto
- `N = 10_000`
- `lambda = [0.5, 1.0, 2.0]`
- `semilla = 2026`

Los parámetros se configuran en:
- Python: `ProgramaPython/configuracion.py`
- Java: `ProgramaJava/src/practica08/configuracion/Configuracion.java`

## Estructura

```
.
├── ProgramaPython/          # Implementación en Python (genera CSV y gráficas PNG)
│   ├── main.py              # Punto de entrada
│   ├── configuracion.py
│   ├── requirements.txt
│   ├── aplicacion/
│   ├── dominio/
│   └── infraestructura/
└── ProgramaJava/            # Implementación en Java (genera CSV)
    └── src/practica08/
        ├── Main.java        # Punto de entrada
        ├── aplicacion/
        ├── configuracion/
        ├── dominio/
        └── infraestructura/
```

## Requisitos

- **Python**: 3.10+ (probado con 3.12). Dependencias: `numpy`, `matplotlib`, `pandas`.
- **Java**: JDK 17+ (probado con JDK 25). Sin dependencias externas.

## Cómo ejecutar

### Python

```bash
cd ProgramaPython
pip install -r requirements.txt
python main.py
```

Los resultados se guardan en `ProgramaPython/salidas/` (CSV + PNG con histogramas y densidad teórica).

### Java

Desde la carpeta `ProgramaJava` en PowerShell:

```powershell
cd ProgramaJava
$files = Get-ChildItem -Recurse -Filter *.java src | ForEach-Object { $_.FullName }
New-Item -ItemType Directory -Force -Path build | Out-Null
javac -d build $files
java -cp build practica08.Main
```

En bash (Linux/macOS/Git Bash):

```bash
cd ProgramaJava
mkdir -p build
find src -name "*.java" > sources.txt
javac -d build @sources.txt
java -cp build practica08.Main
```

Los resultados se guardan en `ProgramaJava/salidas/` (archivos CSV, incluyendo histogramas con densidad empírica/teórica para graficar externamente).

## Salidas generadas

Ambas versiones producen:
- `uniformes.csv` — muestra de valores uniformes.
- `exponencial_lambda_<λ>.csv` — muestra transformada para cada lambda.
- `histograma_lambda_<λ>.*` — histograma vs. densidad teórica (PNG en Python, CSV con bins en Java).
- `comparativa_lambdas.*` — comparación visual/datos entre lambdas.
- `tabla_comparativa.csv` — media/varianza experimental vs. teórica y error %.

> La carpeta `salidas/` se crea al ejecutar y no se versiona (ver `.gitignore`).

## Notas

- La versión Java no usa librerías gráficas externas: exporta los datos del histograma y la curva teórica en CSV para poder graficarlos con cualquier herramienta.
- Ambas implementaciones usan el mismo modelo (dominio/infraestructura/aplicación) y producen resultados reproducibles gracias a la semilla fija.
