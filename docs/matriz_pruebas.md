# Matriz de Pruebas

Fecha: 2026-12-17
Huella de la matriz: 2060d33f06f2
Escenarios: 5 de 5 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | mayusculas y espacios sobrantes | `POST /consultas {"pregunta": "  CUAL ES EL PLAZO PARA DEV...` | 200; contiene 'plazo establecido en la poliza'; fuentes ['manual_denuncios.md', 'manual.pdf'] | RF-01, RF-02, CA-02 | PASA | expectativa: la palabra 'plazo' activa manual_denuncios.md junto con manual.pdf; se ajusta lo esperado al dominio real del proyecto |
| MP-02 | invalido | cuerpo sin el campo pregunta | `POST /consultas {}` | 422; contiene 'pregunta' | RF-01 | PASA |  |
| MP-03 | borde | 501 caracteres, uno sobre el limite | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422; contiene '500' | RF-01 | PASA |  |
| MP-04 | borde | pedido bien escrito que no existe | `GET /envios/PED-9999` | 404; contiene 'no_encontrado' | RF-03, CA-04 | PASA |  |
| MP-05 | invalido | pregunta hecha solo de espacios | `POST /consultas {"pregunta": "     "}` | 422; contiene 'entrada_invalida' | RF-01 | PASA |  |
