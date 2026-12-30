# Simulación del método de aceptación-rechazo

Librería educativa en Python que implementa el **método de aceptación-rechazo (Von Neumann)** para generar muestras de una distribución de probabilidad objetivo `f(x)` a partir de una distribución propuesta `g(x)` de la que se pueden generar valores aleatorios.

El sistema compara el comportamiento empírico con el resultado analítico para distintos tamaños de muestra, muestra el ajuste de los histogramas frente a la densidad teórica y evalúa la eficiencia del algoritmo.

## Presentación del sistema

### Fundamento

Dado un objetivo `f(x)` y una propuesta `g(x)` con el mismo soporte, se elige una constante `M = máx(f(x) / g(x))` y en cada iteración se repite:

1. Generar un candidato `X ~ g(x)`.
2. Generar `U ~ Uniforme(0, 1)`.
3. Aceptar `X` si `U <= f(X) / (M · g(X))`; en caso contrario, rechazarlo.

La eficiencia teórica de aceptación es `1 / M` y la eficiencia experimental se calcula como `aceptados / N · 100`.

### Distribuciones incluidas

| Componente | Expresión | Soporte | Constante `M` | Eficiencia teórica |
| --- | --- | --- | --- | --- |
| `DistribucionLineal` (objetivo) | `f(x) = 2x` | `[0, 1]` | `2` | `50 %` |
| `DistribucionCuadratica` (objetivo) | `f(x) = 3x²` | `[0, 1]` | `3` | `33.3333 %` |
| `DistribucionPropuestaUniforme` (propuesta) | `g(x) = 1` | `[0, 1]` | — | — |

Las razones de aceptación resultantes son `x` para el caso lineal y `x²` para el cuadrático.

### Escenarios y resultados

El programa ejecuta ambos objetivos para `N = 1000`, `5000` y `10000` con semillas reproducibles (`42`, `43`, `44` por escenario) e imprime en consola:

- Una tabla con `N`, aceptados, rechazados, eficiencia experimental, eficiencia teórica y desviación (en puntos porcentuales).
- Un resumen analítico sobre la tendencia de la desviación al aumentar `N` (ley de los grandes números).

Además genera en `resultados/`:

- `resultados.csv`: registro de todas las corridas (parámetros, conteos y eficiencias).
- `hist_<distribucion>_N<N>.png`: histograma de las muestras aceptadas superpuesto con la curva `f(x)` teórica.
- `eficiencia_<distribucion>.png`: evolución de la eficiencia experimental frente a la teórica según `N`.

Los gráficos se producen con el backend `Agg` de Matplotlib, por lo que no requieren interfaz gráfica.

### Arquitectura

El sistema sigue una arquitectura de **puertos y adaptadores** (hexagonal), con el dominio aislado de librerías externas:

- `src/dominio`: contratos (`Distribucion`, `DistribucionObjetivo`, `DistribucionPropuesta`), distribuciones concretas, `MotorAceptacionRechazo` (Template Method), `CalculadoraEficiencia` y el value object inmutable `ResultadoSimulacion`.
- `src/aplicacion`: casos de uso `EjecutarSimulacionUseCase`, `CompararEscenariosUseCase` y `GenerarReporteUseCase`.
- `src/infraestructura`: puertos (`RandomGeneratorPort`, `ResultRepositoryPort`, `VisualizerPort`) y adaptadores concretos con NumPy, CSV y Matplotlib, inyectados por dependencia.
- `src/presentacion`: `main.py`, orquestador CLI que arma los escenarios, conecta los adaptadores y presenta los resultados.

Principios aplicados: Strategy (distribuciones y cálculo de eficiencia), Template Method (esqueleto del algoritmo), separación de responsabilidades e inversión de dependencias.

## Estructura del proyecto

```text
.
├── README.md
├── requirements.txt
├── src/
│   ├── aplicacion/       # Casos de uso
│   ├── dominio/          # Modelo y lógica del algoritmo
│   ├── infraestructura/  # Puertos y adaptadores (NumPy, CSV, Matplotlib)
│   └── presentacion/     # Punto de entrada CLI (main.py)
└── tests/                # Pruebas unitarias con pytest
```

## Requisitos

- Python 3.10 o superior
- Dependencias listadas en `requirements.txt`: `numpy`, `matplotlib`, `scipy` y `pytest`

## Instalación

Desde la raíz del proyecto:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En Linux o macOS:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Ejecución

Con las dependencias instaladas y situado en la raíz del proyecto, ejecute:

```powershell
python -m src.presentacion.main
```

Alternativamente, si el entorno virtual está activado:

```powershell
python src/presentacion/main.py
```

La carpeta `resultados/` se crea automáticamente si no existe y se sobrescriben los archivos de salida en cada ejecución.

## Pruebas

```powershell
pytest
```

La suite verifica el conteo de aceptados/rechazados y la eficiencia del motor, el cálculo de eficiencia experimental y teórica, y las pdf, constantes `M` y razones de aceptación de las distribuciones.

## Extensión

Para añadir otra distribución objetivo:

1. Cree una subclase de `DistribucionObjetivo` en `src/dominio/distribuciones_concretas.py` (o en un módulo nuevo) implementando `pdf`, `soporte`, `constante_m`, `razon_aceptacion` e `identificador`.
2. Regístrela en la lista `configuraciones` de `src/presentacion/main.py`.

El motor y los casos de uso no requieren cambios, ya que reciben la distribución por inyección de dependencias.
