# Tareas: Tabla de posiciones

**Módulo:** `datos`
**Plan:** `plan.md`

Marcá `[x]` al terminar cada una. Orden fijo: rojo, verde, prueba humana, E2E, cierre.
Los unitarios se escriben **antes** del código (T1). Los E2E se escriben **después** del OK de la persona (T4), nunca antes.

- [x] T1 **Rojo** (testeador): agregar en `datos/tests/test_liga.py` un test por criterio (`CA-1` a `CA-4`). Correr `python -m pytest -m "not e2e"` en `datos/`: deben fallar por falta de funcionalidad.
- [x] T2 **Verde** (codeador): implementar `datos/sql/posiciones.sql` y `posiciones` + formateo en `datos/liga.py`. Correr `python -m pytest -m "not e2e"`: todos en verde. Indicar cómo probar a mano (< 5 líneas).
- [x] T3 **Prueba humana** (persona): ejecutar `python liga.py` en `datos/` y dar el OK. **PARAR hasta el OK.**
- [x] T4 **E2E** (testeador): agregar test `HU-1` marcado con `@pytest.mark.e2e` en `datos/tests/test_e2e.py`. Correr `python -m pytest -m e2e`: pasan.
- [x] T5 **Cierre y documentación** (codeador): documentar en `datos/README.md` qué hace lo nuevo y cómo probarlo, pasar `spec.md` a `implementada` y dar resumen final (< 8 líneas).
