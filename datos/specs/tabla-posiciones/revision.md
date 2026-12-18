# Revisión: Tabla de posiciones (`datos`)

**Spec:** `datos/specs/tabla-posiciones/spec.md`
**Plan:** `datos/specs/tabla-posiciones/plan.md`
**Tareas:** `datos/specs/tabla-posiciones/tasks.md`
**Resultado general:** Aprobada con observaciones menores (sin bloqueantes funcionales ni incumplimientos de límites).

---

## 1. Historias de usuario

| ID | Estado | Prueba E2E | Notas |
|---|---|---|---|
| HU-1 | Cumplida | `test_hu1_muestra_tabla_de_posiciones_ordenada` (`datos/tests/test_e2e.py:17-31`, `@pytest.mark.e2e`) | Valida encabezado, cantidad de filas (10: encabezado + separador + 8 equipos) y orden/valores de equipos representativos (`boca-unidos`, `mandiyu`, `curupay`) contra `data/partidos.csv`. `test_el_script_corre_de_punta_a_punta` (`datos/tests/test_e2e.py:10-14`) valida la permanencia de `Fecha 1: 10 goles`. |

---

## 2. Criterios de aceptación

| ID | Estado | Test | Observaciones |
|---|---|---|---|
| CA-1 | Cumplido | `test_ca1_calcula_posiciones_ignorando_partidos_sin_jugar` (`datos/tests/test_liga.py:25-40`) | Prueba victoria, empate, derrota, partido `(None, None)` y partido incompleto `(3, None)`, validando las 9 columnas y equipo sin partidos jugados en `0`. |
| CA-2 | Cumplido | `test_ca2_ordena_desempates_por_diferencia_goles_favor_y_equipo` (`datos/tests/test_liga.py:43-58`) | Prueba desempate por `diferencia_goles DESC`, `goles_favor DESC` y `equipo ASC` sobre `resultado[:4]` (equipos con 3 pts). `puntos DESC` queda ejercitado en CA-1 y en el E2E, aunque no se aserta explícitamente contra equipos de menor puntaje dentro de este test. |
| CA-3 | Cumplido | `test_ca3_devuelve_ceros_en_tabla_sin_partidos_jugados` (`datos/tests/test_liga.py:61-74`) | Verifica todos los equipos en `0` ordenados por `equipo ASC` cuando todos los partidos tienen goles `NULL`. |
| CA-4 | Parcial a nivel unitario (cumplido en conjunto con E2E) | `test_ca4_formatea_tabla_en_columnas_alineadas_con_encabezado` (`datos/tests/test_liga.py:77-91`) | La implementación cumple todo el criterio (`datos/liga.py:73-89`), pero el test unitario solo prueba `formatear_posiciones(filas)` y **no verifica la parte "sin quitar `goles_por_fecha`"** de `mostrar_resumen(base)` (esa parte solo queda cubierta indirectamente por los E2E en `datos/tests/test_e2e.py:14,22`). Tampoco aserta el contenido de la línea separadora `lineas[1]`. |

---

## 3. T3 (prueba humana) y control de `tasks.md`

- **T3 marcada antes de los E2E:** `T3` figura marcada `[x]` en `datos/specs/tabla-posiciones/tasks.md:11` antes de `T4` (`tasks.md:12`). *(Nota: al revisar solo el estado actual de los archivos sin historial git, se constata el estado final marcado en `tasks.md`, pero no puede verificarse cronológicamente desde archivos el instante exacto en que se marcó respecto a la escritura de `test_e2e.py`.)*
- **Tareas en `tasks.md`:** Todas las tareas (`T1` a `T5`, líneas 9-13) están marcadas `[x]` y coinciden con los artefactos entregados:
  - `T1`: `test_ca1`..`test_ca4` en `datos/tests/test_liga.py`.
  - `T2`: `datos/sql/posiciones.sql` y funciones nuevas en `datos/liga.py`.
  - `T3`: marcada `[x]`.
  - `T4`: `test_hu1_muestra_tabla_de_posiciones_ordenada` en `datos/tests/test_e2e.py`.
  - `T5`: documentación agregada en `datos/README.md:14-18` y `datos/specs/tabla-posiciones/spec.md:4` en estado `implementada`.

---

## 4. Cumplimiento de estándares (`general.md` y `datos.md`)

### 4.1 Límites (conteo real)

| Regla | Límite | Medido | Estado |
|---|---|---|---|
| Archivo de código (`datos/liga.py`) | <= 150 líneas | **92 líneas** | Cumple |
| Consulta SQL (`datos/sql/posiciones.sql`) | <= 40 líneas (`datos.md:37`) | **37 líneas** | Cumple |
| Archivo de test (`datos/tests/test_liga.py`) | <= 200 líneas | **91 líneas** | Cumple |
| Archivo de test (`datos/tests/test_e2e.py`) | <= 200 líneas | **31 líneas** | Cumple |
| Líneas por función (`datos/liga.py`) | <= 20 | `cargar`: 20 (preexistente), `consultar`: 4, `goles_por_fecha`: 2, `posiciones`: 3, `_calcular_anchos`: 2, `_formatear_fila`: 4, `formatear_posiciones`: 8, `mostrar_resumen`: 6 | Cumple |
| Líneas por función (`datos/tests/test_liga.py`) | <= 20 | `_crear_base`: 10, `test_suma...`: 2, `test_ca1...`: 16, `test_ca2...`: 16, `test_ca3...`: 14, `test_ca4...`: 15 | Cumple |
| Líneas por función (`datos/tests/test_e2e.py`) | <= 20 | `test_el_script...`: 5, `test_hu1...`: 15 | Cumple |
| Parámetros por función | <= 3 | Máximo **2** (`consultar`, `_formatear_fila`) | Cumple |
| Anidamiento (`if`/`for`) | <= 2 niveles | Máximo **2** en `datos/liga.py:64` (`_calcular_anchos`) y `datos/liga.py:75` (`formatear_posiciones`); **0** en todos los tests | Cumple |

### 4.2 `docs/estandares/general.md`

- **Idioma e identificadores:** Dominio en español, sin tildes ni `ñ` en identificadores ni nombres de archivo. Cumple.
- **Booleanos (`general.md:28`):** Flags en SQL con prefijo `es_` (`es_jugado`, `es_ganado`, `es_empatado`, `es_perdido` en `datos/sql/posiciones.sql:17-20`). Cumple.
- **Constantes (`general.md:29`):** Constantes de dominio/formato extraídas en `datos/liga.py:8-22`.
  - *Hallazgo menor:* en `datos/tests/test_e2e.py:22`, el índice mágico `[3:]` asume exactamente 2 fechas jugadas + 1 línea en blanco antes de la tabla.
- **Sin código comentado / TODO / debug:** Cumple.
- **Tests (`general.md:36-41`):** Un test por CA con ID en el nombre, estructura Dado/Cuando/Entonces, sin `if`/`for`, independientes entre sí, un único E2E nuevo para la tarea. Cumple.
- **Un archivo de código por tarea (`general.md:46`):** Se tocaron `datos/sql/posiciones.sql` y `datos/liga.py`, previsto por `plan.md:6-9` y exigido por la arquitectura de `datos.md:21-24` (en conflicto gana el estándar del módulo según `general.md:4`). Cumple.

### 4.3 `docs/estandares/datos.md`

- **Nombres (`datos.md:5-17`):** `snake_case` en módulos, funciones, variables, tablas y columnas; `UPPER_SNAKE_CASE` en constantes; `sql/posiciones.sql`; `test_ca<N>_<frase>`; `@pytest.mark.e2e`. Cumple.
  - *Hallazgo menor:* `datos/liga.py:6` importa `Tuple` de `typing` para `FilaPosicion` (`datos/liga.py:23`), pese a declarar `from __future__ import annotations` en la línea 1 y usar `list[...]` en el resto del archivo (y `tuple[...]` en `datos/tests/test_liga.py:10`). Es válido, aunque inconsistente en estilo de tipado.
- **Arquitectura (`datos.md:19-26`):** SQL en `sql/posiciones.sql`, `posiciones(base)` solo llama a `consultar`, SQLite en memoria, sin dependencias nuevas. Cumple.
- **SQL (`datos.md:28-37`):** Palabras clave en MAYÚSCULA, una cláusula por línea, sin `SELECT *`, alias explícitos con `AS` en español sin siglas, CTEs (`participaciones`, `resumen`), manejo explícito de `NULL` + `COALESCE(..., 0)`, `ORDER BY` determinista cerrando en `equipo ASC`, 37 líneas (<= 40). Cumple.
- **Python (`datos.md:39-44`):** Type hints completos en todas las funciones nuevas (`datos/liga.py:58,63,67,73,83`), docstrings de una línea en español en funciones públicas nuevas (`datos/liga.py:59,74,84`), uso de `pathlib.Path`, salida de `python liga.py` en columnas alineadas con encabezado. Cumple.

---

## 5. Casos borde sin test

1. **Victoria de visitante / derrota de local en tests unitarios (`datos/tests/test_liga.py`):** En `test_ca1` y `test_ca2` todas las victorias corresponden al equipo local; ningún test unitario ejercita la rama `es_ganado` para el equipo visitante ni `es_perdido` para el local (solo se cubren indirectamente en el E2E con `partidos.csv`).
2. **Salida integrada de `mostrar_resumen(base)`:** No hay test unitario (p. ej. con `capsys`) que valide que `mostrar_resumen` imprime tanto `goles_por_fecha` como la tabla alineada (parte de CA-4).
3. **Empate `0-0`:** No hay test unitario con marcador `0-0` para confirmar explícitamente que el cero no se trata como `NULL`/vacío (tanto en carga CSV como en SQL).
4. **Partido incompleto con `goles_local = NULL` y `goles_visitante != NULL`:** `test_ca1` (`datos/tests/test_liga.py:30`) prueba `(3, None)` pero no `(None, 3)` en la tabla `partidos`.
5. **Tabla `partidos` vacía (0 filas):** Ni `posiciones(base)` ni `formatear_posiciones([])` tienen test para el caso sin registros.
6. **Nombres de equipos más cortos que `"equipo"` en `formatear_posiciones`:** `test_ca4` (`datos/tests/test_liga.py:78-81`) usa `"boca-unidos"` (11) y `"alvear"` (6), pero no prueba cuando todos los nombres son más cortos que el encabezado `"equipo"` (6).

---

## 6. Código que existe solo para que un test pase

- **Ninguno.** Tanto `datos/sql/posiciones.sql` como `datos/liga.py` implementan lógica general sin valores hardcodeados ni atajos orientados a los tests. *(Los `COALESCE(..., 0)` en `datos/sql/posiciones.sql:27-34` son defensivos dado el `ELSE 0` del CTE `resumen`, pero responden explícitamente a `docs/estandares/datos.md:35` y `plan.md:12`.)*

---

## 7. Cambios fuera del alcance de la spec

- **Ninguno relevante** dentro de los archivos revisados del módulo `datos/`.
  - *Detalle mínimo:* se agregó `from __future__ import annotations` y el tipo de retorno `-> None` al test preexistente `test_suma_los_goles_de_los_partidos_jugados` (`datos/tests/test_liga.py:1,21`), sin modificar su comportamiento ni sus aserciones.
  - *(Nota: la verificación se limita a los archivos leídos del módulo `datos/`, sin ejecución de `git status`/`git diff` sobre el resto del repositorio.)*
