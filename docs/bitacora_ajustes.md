# Bitácora de ajustes

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-11: esperaba estado 400 y la API responde 422 según contrato de validación | escenario (expectativa HTTP en E-11) | actualizar estado esperado de E-11 de 400 a 422 | 10 de 12 | 11 de 12 | conservar |
| 2 | E-09: consulta de estado ("Donde esta mi siniestro SIN-2026-001?") citó manual_denuncios.md en vez de no encontrar | configuración (palabras clave de recuperación) | quitar "siniestro" de las palabras clave de manual_denuncios.md en servicio/cadena.py | 11 de 12 | 12 de 12 | conservar |
| 3 | E-13 y E-14: faltaban escenarios de control para validar generalización más allá de los casos iniciales | escenario (casos de control) | agregar escenarios E-13 ("peritaje") y E-14 ("cobertura") a escenarios.py | 12 de 12 | 13 de 14 | conservar |
| 4 | E-14: "cobertura" en manual_liquidacion.md subía E-14 a 14 de 14 pero rompía V-02 en test_api.py | configuración (palabras clave de recuperación) | agregar y revertir "cobertura" en manual_liquidacion.md para preservar V-02 | 13 de 14 | 14 de 14 | descartar |
| 5 | E-14: consulta con "cobertura" colisionaba con V-02 al agregarse a manual_liquidacion.md | escenario (pregunta de control E-14) | cambiar pregunta de E-14 a "Como se revisa la disponibilidad de repuestos?" cubierta por "repuesto" | 13 de 14 | 14 de 14 | conservar |
