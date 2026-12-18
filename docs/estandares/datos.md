# Estándares: datos/

Stack: Python, SQL (SQLite), pytest. Además de [general.md](general.md).

## Nombres

| Qué                   | Formato                                 | Ejemplo                         |
| --------------------- | --------------------------------------- | ------------------------------- |
| Módulos Python        | `snake_case.py`                         | `liga.py`                       |
| Funciones y variables | `snake_case`                            | `goles_por_fecha`               |
| Constantes            | `UPPER_SNAKE_CASE`                      | `RAIZ`                          |
| Consultas SQL         | `sql/<nombre_consulta>.sql`             | `goles_por_fecha.sql`           |
| CSV                   | `data/<plural>.csv`                     | `partidos.csv`                  |
| Tablas y columnas SQL | `snake_case`, plural la tabla           | `partidos`, `goles_local`       |
| Tests                 | `tests/test_<tema>.py`                  | `test_liga.py`                  |
| Funciones de test     | `test_ca<N>_<frase>`                    | `test_ca1_suma_goles_por_fecha` |
| E2E                   | `tests/test_e2e.py`, `@pytest.mark.e2e` |                                 |

## Arquitectura

- liga.py cargar (CSV -> SQLite) y consultar (ejecuta sql/.sql)
- sql/ una consulta por archivo data/ CSV de ejemplo tests/ pytest
- El SQL vive en `sql/`, nunca como string largo dentro de Python.
- Una función Python por consulta, que solo llama a `consultar`.
- Base SQLite en memoria; el CSV es la fuente.
- Sin pandas ni dependencias nuevas.

## SQL

- Palabras clave en MAYÚSCULA, una cláusula por línea.
- Siempre columnas explícitas; prohibido `SELECT *`.
- Siempre alias con `AS` usando nombres claros y completos en español (evitar siglas crípticas como `pj` o `dg`, preferir `partidos_jugados`, `diferencia_goles`, `puntos`).
- Parámetros con `?`, nunca concatenar strings.
- Preferir CTEs (`WITH`) antes que subconsultas anidadas en `FROM`.
- Partidos sin jugar tienen goles `NULL`: se tratan explícitamente y se usa `COALESCE(..., 0)` cuando corresponda devolver cero.
- Toda consulta de ranking debe tener `ORDER BY` determinista, cerrando con `equipo ASC` como último criterio de desempate.
- Consulta: máximo 40 líneas.

## Python

- Type hints completos (parámetros y retorno) en funciones nuevas.
- Docstring de una línea en español en funciones públicas.
- `pathlib.Path`, no concatenar rutas con strings.
- Al ejecutar `python liga.py`, mostrar los resultados formateados en columnas alineadas con encabezado.

## Tests

- pytest. Comandos: `python -m pytest -m "not e2e"` y `python -m pytest -m e2e`.
- Incluir tests para casos borde relevantes: partidos sin jugar (`NULL`), empates en criterios de ordenamiento y tabla sin partidos jugados.
