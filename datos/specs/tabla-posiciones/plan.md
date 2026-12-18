# Plan: Tabla de posiciones

**Módulo:** `datos`
**Spec:** `spec.md`

## Archivo de código
Según `datos/README.md` y `docs/estandares/datos.md`:
- `datos/sql/posiciones.sql` (consulta SQL)
- `datos/liga.py` (función `posiciones` y formateo de salida en columnas alineadas)

## Enfoque
- Crear `sql/posiciones.sql` usando CTEs (`WITH`) para desdoblar `local` y `visitante`, tratar explícitamente `NULL` con `COALESCE(..., 0)` y ordenar por los 4 criterios de desempate.
- Agregar `posiciones(base)` en `liga.py` llamando únicamente a `consultar(base, "posiciones")`, con type hints y docstring en español.
- Agregar formateo de tabla alineada con encabezado y mostrarla al ejecutar `python liga.py` debajo de `goles_por_fecha`.

## Estándares que aplican
- SQL: palabras clave en MAYÚSCULA, sin `SELECT *`, alias explícitos sin siglas, CTEs, máximo 40 líneas, `ORDER BY` cerrando en `equipo ASC`.
- Python: `snake_case`, type hints, docstring de una línea, funciones <= 20 líneas, archivo <= 150 líneas, sin dependencias nuevas.
- Tests: `test_ca<N>_<frase>` en `tests/test_liga.py`; E2E en `tests/test_e2e.py` con `@pytest.mark.e2e`.

## Riesgos y casos borde
- Partidos con un solo gol `NULL` no deben sumar ni partidos jugados ni goles ni puntos.
- Equipos sin partidos jugados no deben desaparecer al filtrar `NULL`.
- Mantener la línea `Fecha 1: 10 goles` en la salida de `liga.py` para no romper el E2E existente.
