def exportar_csv(secuencia: list[float], ruta: str, m: int = 2**22) -> None:
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("n,X,U\n")
        for i, u in enumerate(secuencia, start=1):
            x = int(round(u * m))
            f.write(f"{i},{x},{u:.15f}\n")


def imprimir_tabla(registros: list[tuple]) -> None:
    print(f"{'n':>4} | {'X_py':>12} | {'X_java':>12} | {'U':>18} | Igual")
    print("-" * 70)
    for n, xa, xb, ok in registros:
        print(f"{n:>4} | {xa:>12} | {xb:>12} | {xa/2**22:>18.15f} | {'OK' if ok else 'NO'}")