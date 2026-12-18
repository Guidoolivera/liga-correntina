# Tabla de posiciones

**Módulo:** `datos`
**Estado:** implementada

## Problema
El módulo `datos` solo calcula goles por fecha. Se necesita obtener y mostrar la tabla de posiciones completa del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntaje: 3 puntos por victoria, 1 por empate, 0 por derrota.
- Columnas en orden: `equipo`, `partidos_jugados`, `ganados`, `empatados`, `perdidos`, `goles_favor`, `goles_contra`, `diferencia_goles`, `puntos`.
- Ordenamiento y desempate: `puntos DESC`, `diferencia_goles DESC`, `goles_favor DESC`, `equipo ASC`.
- Equipos sin partidos jugados (solo `NULL`) aparecen en la tabla con todos los contadores en `0`.
- Partidos incompletos (uno de los dos goles `NULL`) se consideran no jugados.
- `python liga.py` mantiene `goles_por_fecha` y agrega debajo la tabla de posiciones alineada con encabezado.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha de la liga | ver la tabla de posiciones del torneo | conocer el ranking actual de todos los equipos |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | partidos jugados y sin jugar (`NULL` en uno o ambos goles) | consulto `posiciones(base)` | devuelve las 9 columnas con puntaje 3/1/0 ignorando partidos no jugados |
| CA-2 | HU-1 | equipos empatados en puntos, diferencia de goles y goles a favor | consulto `posiciones(base)` | ordena por `puntos DESC`, `diferencia_goles DESC`, `goles_favor DESC`, `equipo ASC` |
| CA-3 | HU-1 | un torneo sin partidos jugados (todos con goles `NULL`) | consulto `posiciones(base)` | devuelve todos los equipos con valores numéricos en `0`, ordenados por `equipo ASC` |
| CA-4 | HU-1 | la tabla calculada | formateo la salida de `liga.py` | muestra columnas alineadas con encabezado sin quitar `goles_por_fecha` |

## Fuera de alcance
- Filtros por fecha, condición (local/visitante) o cantidad de equipos.
- Cambios en los otros módulos o dependencias nuevas.
