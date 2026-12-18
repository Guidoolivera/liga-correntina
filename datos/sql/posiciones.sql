WITH participaciones AS (
    SELECT
        local AS equipo,
        goles_local AS goles_favor,
        goles_visitante AS goles_contra
    FROM partidos
    UNION ALL
    SELECT
        visitante AS equipo,
        goles_visitante AS goles_favor,
        goles_local AS goles_contra
    FROM partidos
),
resumen AS (
    SELECT
        equipo,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL THEN 1 ELSE 0 END AS es_jugado,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL AND goles_favor > goles_contra THEN 1 ELSE 0 END AS es_ganado,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL AND goles_favor = goles_contra THEN 1 ELSE 0 END AS es_empatado,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL AND goles_favor < goles_contra THEN 1 ELSE 0 END AS es_perdido,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL THEN goles_favor ELSE 0 END AS goles_favor_jugado,
        CASE WHEN goles_favor IS NOT NULL AND goles_contra IS NOT NULL THEN goles_contra ELSE 0 END AS goles_contra_jugado
    FROM participaciones
)
SELECT
    equipo,
    COALESCE(SUM(es_jugado), 0) AS partidos_jugados,
    COALESCE(SUM(es_ganado), 0) AS ganados,
    COALESCE(SUM(es_empatado), 0) AS empatados,
    COALESCE(SUM(es_perdido), 0) AS perdidos,
    COALESCE(SUM(goles_favor_jugado), 0) AS goles_favor,
    COALESCE(SUM(goles_contra_jugado), 0) AS goles_contra,
    COALESCE(SUM(goles_favor_jugado - goles_contra_jugado), 0) AS diferencia_goles,
    COALESCE(SUM(es_ganado * 3 + es_empatado), 0) AS puntos
FROM resumen
GROUP BY equipo
ORDER BY puntos DESC, diferencia_goles DESC, goles_favor DESC, equipo ASC;
