"""
Punto de entrada de la practica 08 (Python).

Presentacion: solo invoca el Facade. No contiene logica de dominio.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Permite ejecutar `python main.py` desde ProgramaPython/ sin instalar paquete.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from aplicacion.practica08_facade import Practica08Facade  # noqa: E402
from configuracion import obtener_configuracion  # noqa: E402


def main() -> None:
    config = obtener_configuracion()
    Practica08Facade(config).ejecutar()


if __name__ == "__main__":
    main()