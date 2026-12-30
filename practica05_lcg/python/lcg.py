from dataclasses import dataclass


@dataclass(frozen=True)
class ParametrosLCG:
    a: int = 1664525
    c: int = 1013904223
    m: int = 2**22
    semilla: int = 12345
    n: int = 10_000


class LCG:
    def __init__(self, p: ParametrosLCG):
        self.p = p
        self.x = p.semilla % p.m

    def siguiente(self) -> int:
        self.x = (self.p.a * self.x + self.p.c) % self.p.m
        return self.x

    def normalizado(self) -> float:
        return self.siguiente() / self.p.m

    def generar(self, n: int | None = None) -> list[int]:
        n = self.p.n if n is None else n
        return [self.siguiente() for _ in range(n)]

    def generarU(self, n: int | None = None) -> list[float]:
        return [x / self.p.m for x in self.generar(n)]