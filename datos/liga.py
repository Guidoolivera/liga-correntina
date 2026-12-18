from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Tuple

RAIZ = Path(__file__).parent
CONSULTA_POSICIONES = "posiciones"
SEPARADOR_COLUMNA = "  "
GUION_SEPARADOR = "-"
ENCABEZADOS_POSICIONES = (
    "equipo",
    "partidos_jugados",
    "ganados",
    "empatados",
    "perdidos",
    "goles_favor",
    "goles_contra",
    "diferencia_goles",
    "puntos",
)
FilaPosicion = Tuple[str, int, int, int, int, int, int, int, int]


def cargar(ruta_csv=RAIZ / "data" / "partidos.csv"):
    """Carga el CSV en una base SQLite en memoria."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    with open(ruta_csv, encoding="utf-8", newline="") as archivo:
        filas = [
            (
                int(f["fecha"]),
                f["local"],
                f["visitante"],
                int(f["goles_local"]) if f["goles_local"] else None,
                int(f["goles_visitante"]) if f["goles_visitante"] else None,
            )
            for f in csv.DictReader(archivo)
        ]
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def consultar(base, nombre):
    """Ejecuta sql/<nombre>.sql y devuelve las filas."""
    sql = (RAIZ / "sql" / f"{nombre}.sql").read_text(encoding="utf-8")
    return base.execute(sql).fetchall()


def goles_por_fecha(base):
    return consultar(base, "goles_por_fecha")


def posiciones(base: sqlite3.Connection) -> list[FilaPosicion]:
    """Devuelve la tabla de posiciones ordenada del torneo."""
    return consultar(base, CONSULTA_POSICIONES)


def _calcular_anchos(filas_texto: list[list[str]]) -> list[int]:
    return [max(len(celda) for celda in columna) for columna in zip(*filas_texto)]


def _formatear_fila(celdas: list[str], anchos: list[int]) -> str:
    equipo = celdas[0].ljust(anchos[0])
    valores = [celda.rjust(ancho) for celda, ancho in zip(celdas[1:], anchos[1:])]
    return SEPARADOR_COLUMNA.join([equipo, *valores])


def formatear_posiciones(filas: list[FilaPosicion]) -> str:
    """Formatea la tabla de posiciones en columnas alineadas con encabezado."""
    filas_texto = [list(ENCABEZADOS_POSICIONES), *([str(v) for v in fila] for fila in filas)]
    anchos = _calcular_anchos(filas_texto)
    separador = SEPARADOR_COLUMNA.join(GUION_SEPARADOR * ancho for ancho in anchos)
    lineas = [_formatear_fila(filas_texto[0], anchos), separador]
    lineas.extend(_formatear_fila(fila, anchos) for fila in filas_texto[1:])
    return "\n".join(lineas)


def mostrar_resumen(base: sqlite3.Connection) -> None:
    """Imprime los goles por fecha y la tabla de posiciones."""
    for fecha, goles in goles_por_fecha(base):
        print(f"Fecha {fecha}: {goles} goles")
    print()
    print(formatear_posiciones(posiciones(base)))


if __name__ == "__main__":
    mostrar_resumen(cargar())
