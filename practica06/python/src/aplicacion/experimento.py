"""Configuración del experimento, espejo de config/parametros.json."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class LcgConfig:
    semilla: int
    multiplicador: int
    incremento: int
    modulo: int


@dataclass(frozen=True)
class ExperimentoConfig:
    cantidades: tuple[int, ...]
    intervalos_chi_cuadrado: int
    alfa: float


@dataclass(frozen=True)
class SalidaConfig:
    directorio_datos: str
    prefijo_python: str
    prefijo_java: str
    generar_graficos: bool


@dataclass(frozen=True)
class ConfiguracionExperimento:
    lcg: LcgConfig
    experimento: ExperimentoConfig
    salida: SalidaConfig

    def validar(self) -> None:
        if not self.experimento.cantidades:
            raise ValueError("cantidades vacío")
        if self.experimento.intervalos_chi_cuadrado < 2:
            raise ValueError("intervalos_chi_cuadrado debe ser >= 2")
        if not (0.0 < self.experimento.alfa < 1.0):
            raise ValueError("alfa debe estar en (0, 1)")

    @classmethod
    def desde_json(cls, ruta: Path) -> "ConfiguracionExperimento":
        with ruta.open("r", encoding="utf-8") as f:
            raw = json.load(f)

        lcg_raw = raw["lcg"]
        exp_raw = raw["experimento"]
        sal_raw = raw["salida"]

        config = cls(
            lcg=LcgConfig(
                semilla=int(lcg_raw["semilla"]),
                multiplicador=int(lcg_raw["multiplicador"]),
                incremento=int(lcg_raw["incremento"]),
                modulo=int(lcg_raw["modulo"]),
            ),
            experimento=ExperimentoConfig(
                cantidades=tuple(int(x) for x in exp_raw["cantidades"]),
                intervalos_chi_cuadrado=int(exp_raw["intervalos_chi_cuadrado"]),
                alfa=float(exp_raw["alfa"]),
            ),
            salida=SalidaConfig(
                directorio_datos=sal_raw["directorio_datos"],
                prefijo_python=sal_raw["prefijo_python"],
                prefijo_java=sal_raw["prefijo_java"],
                generar_graficos=bool(sal_raw["generar_graficos"]),
            ),
        )
        config.validar()
        return config