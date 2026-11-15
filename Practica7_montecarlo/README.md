# Estimación de π mediante el Método de Monte Carlo (Python vs Java)

Este proyecto implementa el método de simulación estocástica de Monte Carlo para estimar el valor de \(\pi\). Se desarrollaron dos simuladores independientes (uno en Python y otro en Java) con el fin de comparar su rendimiento (tiempos de ejecución) y validar estadísticamente sus resultados utilizando la prueba de **Chi-Cuadrado**.

## 🏛️ Arquitectura y Patrones de Diseño

El proyecto fue desarrollado bajo una arquitectura en capas, aplicando los siguientes patrones de diseño para garantizar un código escalable y mantenible:

*   **Singleton:** Centraliza la configuración (tamaños de muestra y semilla) para asegurar la consistencia.
*   **Template Method:** Define el esqueleto del algoritmo de simulación (medición de tiempo, iteraciones y cálculos) en una clase base abstracta, permitiendo que los modelos específicos se implementen en subclases.
*   **Repository:** Desacopla la lógica de simulación del almacenamiento físico, abstrayendo la lectura y escritura de archivos CSV.
*   **Strategy:** Utilizado en el comparador estadístico, permitiendo intercambiar el test de Chi-Cuadrado por otro (como Kolmogorov-Smirnov) sin alterar el flujo principal.

## 📁 Estructura del Proyecto

montecarlo_pi/
│
├── java_app/                    # Simulador independiente en Java
│   └── src/                     # Código fuente (paquetes config, core, repository)
│
├── python_app/                  # Simulador independiente en Python
│   ├── config/                  # Configuración global (Singleton)
│   ├── core/                    # Lógica de simulación (Template Method)
│   ├── data/                    # Manejo de archivos (Repository)
│   └── main.py                  # Orquestador de Python
│
├── comparator/                  # Validador Estadístico
│   ├── stats/                   # Pruebas estadísticas (Strategy)
│   ├── compare.py               # Script de comparación (Chi-Cuadrado)
│   └── requirements.txt         # Dependencias de Python para el comparador
│
└── output/                      # Carpeta generada automáticamente
    ├── python_results.csv       # Resultados de Python
    └── java_results.csv         # Resultados de Java

🚀 Cómo ejecutar el proyecto (Guía rápida)
Asegúrate de tener instalado Java (JDK) y Python 3.

1. Ejecutar la simulación en Java
Desde la raíz del proyecto, compila y ejecuta:

javac -d . java_app/src/config/Configuration.java java_app/src/core/BaseSimulation.java java_app/src/core/PiSimulation.java java_app/src/repository/CsvRepository.java java_app/src/Main.java
java Main
Esto generará el archivo output/java_results.csv.

2. Ejecutar la simulación en Python
Entra a la carpeta de Python y ejecuta el script:


cd python_app
python3 main.py
cd ..
Esto generará el archivo output/python_results.csv.

3. Ejecutar el Comparador Estadístico (Chi-Cuadrado)
Instala las dependencias necesarias y ejecuta el validador:

cd comparator
pip install -r requirements.txt
python3 compare.py

📊 Resultados Obtenidos
El programa de validación arroja una tabla comparativa de tiempos, estimaciones y el P-Valor estadístico. Dado que el P-Valor es mayor a 0.05 en todos los casos, se concluye que ambos lenguajes producen resultados estadísticamente iguales, aunque Java demuestra ser significativamente más rápido en cómputo puro.

Desarrollado como práctica experimental para la asignatura de Simulación.
