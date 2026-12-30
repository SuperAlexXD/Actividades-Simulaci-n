"""Escritura de CSV. Formato idéntico al de ReporteCSV.java."""
from __future__ import annotations

from pathlib import Path

from ..aplicacion.benchmark import ResultadoBenchmark


class ReporteCSV:
    def __init__(self, directorio_datos: Path, prefijo: str) -> None:
        self._dir = Path(directorio_datos)
        self._prefijo = prefijo

    def escribir_secuencia(self, n: int, secuencia: list[float]) -> Path:
        self._dir.mkdir(parents=True, exist_ok=True)
        archivo = self._dir / f"{self._prefijo}_n{n}.csv"
        with archivo.open("w", encoding="utf-8", newline="") as f:
            f.write("indice,valor\n")
            for i, v in enumerate(secuencia):
                # '.17g' = misma precisión que Java '%.17g' con Locale.ROOT
                f.write(f"{i},{format(v, '.17g')}\n")
        return archivo

    def escribir_resultados(self, resultados: list[ResultadoBenchmark]) -> Path:
        self._dir.mkdir(parents=True, exist_ok=True)
        archivo = self._dir / f"{self._prefijo}_resultados.csv"
        with archivo.open("w", encoding="utf-8", newline="") as f:
            f.write("n,prueba,estadistico,p_valor,decision,"
                    "tiempo_generacion_ms,tiempo_prueba_ms\n")
            for rb in resultados:
                self._escribir_fila(f, rb, rb.chi_cuadrado, rb.tiempo_chi_cuadrado_ns)
                self._escribir_fila(f, rb, rb.kolmogorov_smirnov, rb.tiempo_kolmogorov_smirnov_ns)
        return archivo

    def _escribir_fila(self, f, rb: ResultadoBenchmark, r, tiempo_prueba_ns: int) -> None:
        tiempo_gen_ms = rb.tiempo_generacion_ns / 1_000_000.0
        tiempo_prueba_ms = tiempo_prueba_ns / 1_000_000.0
        decision = "rechaza" if r.rechaza_h0 else "no_rechaza"
        f.write(
            f"{rb.n},{r.nombre},{format(r.estadistico, '.10f')},"
            f"{format(r.p_valor, '.10f')},{decision},"
            f"{format(tiempo_gen_ms, '.3f')},{format(tiempo_prueba_ms, '.3f')}\n"
        )