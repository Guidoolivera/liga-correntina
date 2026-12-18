from __future__ import annotations

import sqlite3

import liga
from liga import cargar, goles_por_fecha


def _crear_base(
    partidos: list[tuple[int, str, str, int | None, int | None]],
) -> sqlite3.Connection:
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", partidos)
    return base


def test_suma_los_goles_de_los_partidos_jugados() -> None:
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_posiciones_ignorando_partidos_sin_jugar() -> None:
    base = _crear_base([
        (1, "alfa", "beta", 2, 0),
        (2, "alfa", "gama", 1, 1),
        (3, "beta", "gama", None, None),
        (4, "alfa", "delta", 3, None),
    ])

    resultado = liga.posiciones(base)

    assert resultado == [
        ("alfa", 2, 1, 1, 0, 3, 1, 2, 4),
        ("gama", 1, 0, 1, 0, 1, 1, 0, 1),
        ("delta", 0, 0, 0, 0, 0, 0, 0, 0),
        ("beta", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca2_ordena_desempates_por_diferencia_goles_favor_y_equipo() -> None:
    base = _crear_base([
        (1, "delta", "uno", 2, 0),
        (1, "gama", "dos", 3, 2),
        (1, "zeta", "tres", 1, 0),
        (1, "alfa", "cuatro", 1, 0),
    ])

    resultado = liga.posiciones(base)

    assert resultado[:4] == [
        ("delta", 1, 1, 0, 0, 2, 0, 2, 3),
        ("gama", 1, 1, 0, 0, 3, 2, 1, 3),
        ("alfa", 1, 1, 0, 0, 1, 0, 1, 3),
        ("zeta", 1, 1, 0, 0, 1, 0, 1, 3),
    ]


def test_ca3_devuelve_ceros_en_tabla_sin_partidos_jugados() -> None:
    base = _crear_base([
        (1, "sportivo", "alvear", None, None),
        (1, "curupay", "boca", None, None),
    ])

    resultado = liga.posiciones(base)

    assert resultado == [
        ("alvear", 0, 0, 0, 0, 0, 0, 0, 0),
        ("boca", 0, 0, 0, 0, 0, 0, 0, 0),
        ("curupay", 0, 0, 0, 0, 0, 0, 0, 0),
        ("sportivo", 0, 0, 0, 0, 0, 0, 0, 0),
    ]


def test_ca4_formatea_tabla_en_columnas_alineadas_con_encabezado() -> None:
    filas = [
        ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4),
        ("alvear", 2, 1, 0, 1, 1, 3, -2, 3),
    ]

    lineas = liga.formatear_posiciones(filas).splitlines()

    assert lineas[0].split() == [
        "equipo", "partidos_jugados", "ganados", "empatados", "perdidos",
        "goles_favor", "goles_contra", "diferencia_goles", "puntos",
    ]
    assert len(lineas) == 4
    assert len(lineas[0]) == len(lineas[1]) == len(lineas[2]) == len(lineas[3])
    assert lineas[2].split() == ["boca-unidos", "2", "1", "1", "0", "4", "1", "3", "4"]
