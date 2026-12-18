# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones

- `sql/posiciones.sql` y `posiciones(base)` en `liga.py` calculan el ranking completo (3/1/0 puntos; desempate por diferencia de goles, goles a favor y `equipo ASC`), ignorando partidos sin jugar (`NULL`) y mostrando equipos sin partidos jugados en `0`.
- `python liga.py` imprime los goles por fecha y debajo la tabla de posiciones alineada con encabezado.
- Tests (desde `datos/`): `python -m pytest -m "not e2e"` (unitarios) y `python -m pytest -m e2e` (E2E).
