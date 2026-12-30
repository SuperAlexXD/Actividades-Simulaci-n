def detectar_periodo(seq: list[int]) -> int:
    vistos = {}
    for i, x in enumerate(seq):
        if x in vistos:
            return i - vistos[x]
        vistos[x] = i
    return -1


def comparar(seq_a: list, seq_b: list, k: int = 20):
    return [(i, seq_a[i], seq_b[i], seq_a[i] == seq_b[i])
            for i in range(min(k, len(seq_a), len(seq_b)))]


def estadisticas(seq: list[float]) -> dict:
    n = len(seq)
    media = sum(seq) / n
    var = sum((x - media) ** 2 for x in seq) / n
    return {"n": n, "min": min(seq), "max": max(seq),
            "media": media, "varianza": var, "desv": var ** 0.5}