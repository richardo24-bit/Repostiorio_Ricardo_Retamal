# Registro de pruebas de la API
Fecha: 2026-12-01
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 14 de 14 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | consulta con respaldo documental | POST /consultas {"pregunta": "¿Cuál es el plazo para den... | 200 | 200 | PASA |
| V-02 | consulta sin respaldo devuelve fuentes vacias | POST /consultas {"pregunta": "¿Cubre cobertura espacial ... | 200 | 200 | PASA |
| V-03 | estado de siniestro existente | GET /siniestros/SIN-2026-001 | 200 | 200 | PASA |
| V-04 | comprobacion de salud | GET /salud | 200 | 200 | PASA |
| I-01 | falta el campo pregunta | POST /consultas {} | 422 | 422 | PASA |
| I-02 | pregunta vacia | POST /consultas {"pregunta": ""} | 422 | 422 | PASA |
| I-03 | pregunta solo con espacios | POST /consultas {"pregunta": "   "} | 422 | 422 | PASA |
| I-04 | pregunta de 600 caracteres | POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | pregunta con tipo incorrecto | POST /consultas {"pregunta": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /consultas {"pregunta":  | 422 | 422 | PASA |
| I-07 | identificador de siniestro mal formado | GET /siniestros/ABC | 422 | 422 | PASA |
| I-08 | siniestro que no existe | GET /siniestros/SIN-2026-999 | 404 | 404 | PASA |
| I-09 | metodo no permitido en consultas | GET /consultas | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
