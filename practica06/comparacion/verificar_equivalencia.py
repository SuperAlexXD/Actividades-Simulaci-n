"""Verificación cruzada Python <-> Java.

Compara los CSV generados por ambos programas en ``datos/``:
  - ``datos/python_n{N}.csv`` vs ``datos/java_n{N}.csv`` (secuencias, tol. 1e-15)
  - ``datos/python_resultados.csv`` vs ``datos/java_resultados.csv``
    (estadísticos con tol. 1e-9, decisiones idénticas y p-valores con tol. 1e-2).

Solo utiliza la biblioteca estándar de Python.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

TOL_SECUENCIA = 1e-15
TOL_ESTADISTICO = 1e-9
TOL_P_VALOR = 1e-2


def _leer_secuencia(ruta: Path) -> list[float]:
    with ruta.open("r", encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        return [float(fila["valor"]) for fila in lector]


def _leer_resultados(ruta: Path) -> dict[tuple[int, str], dict[str, str]]:
    with ruta.open("r", encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        return {(int(fila["n"]), fila["prueba"]): fila for fila in lector}


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent
    datos = raiz / "datos"

    req_py = datos / "python_resultados.csv"
    req_java = datos / "java_resultados.csv"
    if not req_py.is_file() or not req_java.is_file():
        print("[ERROR] Faltan python_resultados.csv o java_resultados.csv en datos/.")
        print("        Ejecuta primero ambos programas: python python/main.py y "
              "mvn -f java/pom.xml exec:java")
        return 1

    errores: list[str] = []
    res_py = _leer_resultados(req_py)
    res_java = _leer_resultados(req_java)

    if set(res_py) != set(res_java):
        errores.append(
            f"Claves (n, prueba) distintas: solo Python={set(res_py) - set(res_java)}, "
            f"solo Java={set(res_java) - set(res_py)}"
        )

    # 1) Comparar secuencias generadas para cada n
    cantidades = sorted({n for (n, _) in res_py})
    max_diff_seq = 0.0
    for n in cantidades:
        f_py = datos / f"python_n{n}.csv"
        f_java = datos / f"java_n{n}.csv"
        if not f_py.is_file() or not f_java.is_file():
            errores.append(f"Falta archivo de secuencia para n={n} ({f_py.name} / {f_java.name})")
            continue
        s_py = _leer_secuencia(f_py)
        s_java = _leer_secuencia(f_java)
        if len(s_py) != len(s_java) or len(s_py) != n:
            errores.append(
                f"n={n}: longitudes distintas (Python={len(s_py)}, Java={len(s_java)})"
            )
            continue
        diff = max((abs(a - b) for a, b in zip(s_py, s_java)), default=0.0)
        max_diff_seq = max(max_diff_seq, diff)
        if diff > TOL_SECUENCIA:
            errores.append(f"n={n}: secuencias difieren en {diff:.3e} (> {TOL_SECUENCIA})")

    # 2) Comparar estadísticos, p-valores y decisiones
    max_diff_est = 0.0
    max_diff_p = 0.0
    for clave in sorted(set(res_py) & set(res_java)):
        r_py = res_py[clave]
        r_java = res_java[clave]
        n, prueba = clave

        est_py, est_java = float(r_py["estadistico"]), float(r_java["estadistico"])
        p_py, p_java = float(r_py["p_valor"]), float(r_java["p_valor"])
        diff_est = abs(est_py - est_java)
        diff_p = abs(p_py - p_java)
        max_diff_est = max(max_diff_est, diff_est)
        max_diff_p = max(max_diff_p, diff_p)

        if diff_est > TOL_ESTADISTICO:
            errores.append(
                f"n={n} {prueba}: estadísticos difieren ({est_py} vs {est_java}, diff={diff_est:.3e})"
            )
        if diff_p > TOL_P_VALOR:
            errores.append(
                f"n={n} {prueba}: p-valores difieren ({p_py} vs {p_java}, diff={diff_p:.3e})"
            )
        if r_py["decision"] != r_java["decision"]:
            errores.append(
                f"n={n} {prueba}: decisiones distintas "
                f"(Python={r_py['decision']}, Java={r_java['decision']})"
            )

    print(f"Secuencias comparadas para n = {cantidades}")
    print(f"  Diferencia máxima en secuencias : {max_diff_seq:.3e} (tol. {TOL_SECUENCIA})")
    print(f"  Diferencia máxima en estadísticos: {max_diff_est:.3e} (tol. {TOL_ESTADISTICO})")
    print(f"  Diferencia máxima en p-valores   : {max_diff_p:.3e} (tol. {TOL_P_VALOR})")

    if errores:
        print("\n[ERROR] Se encontraron diferencias entre Python y Java:")
        for e in errores:
            print(f"  - {e}")
        return 1

    print("\n[OK] Python y Java producen resultados equivalentes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
