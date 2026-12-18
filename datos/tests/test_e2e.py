import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "liga.py"


@pytest.mark.e2e
def test_el_script_corre_de_punta_a_punta():
    salida = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True)

    assert "Fecha 1: 10 goles" in salida.stdout


@pytest.mark.e2e
def test_hu1_muestra_tabla_de_posiciones_ordenada() -> None:
    salida = subprocess.run(
        [sys.executable, str(SCRIPT)], capture_output=True, text=True, check=True
    )
    lineas_tabla = salida.stdout.strip().splitlines()[3:]

    assert lineas_tabla[0].split() == [
        "equipo", "partidos_jugados", "ganados", "empatados", "perdidos",
        "goles_favor", "goles_contra", "diferencia_goles", "puntos",
    ]
    assert len(lineas_tabla) == 10
    assert lineas_tabla[2].split() == ["boca-unidos", "2", "1", "1", "0", "4", "1", "3", "4"]
    assert lineas_tabla[5].split() == ["mandiyu", "2", "1", "1", "0", "2", "1", "1", "4"]
    assert lineas_tabla[9].split() == ["curupay", "2", "0", "0", "2", "0", "3", "-3", "0"]
