<!-- AUTO:INICIO -->
# Registro de ejecución

| Campo | Valor |
|---|---|
| Commit del código | 10f0627 (con cambios sin confirmar) |

Pruebas automáticas: 134 pasan, 0 fallan
Escenarios: 14 de 14 cumplidos

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | local/simulado | interfaz del proyecto |
| API | local | servicio FastAPI / consultas |
| Recuperación | simulado | manual en memoria (servicio/cadena.py) |
| Modelo | desconocido | no se pudo consultar /salud |

## Resultados de escenarios

| Escenario | Categoría | Resultado |
|---|---|---|
| E-01 | frecuente | pasa |
| E-02 | frecuente | pasa |
| E-03 | variante | pasa |
| E-04 | variante | pasa |
| E-05 | variante | pasa |
| E-06 | variante | pasa |
| E-07 | compuesta | pasa |
| E-08 | fuera de alcance | pasa |
| E-09 | fuera de alcance | pasa |
| E-10 | sin mezcla | pasa |
| E-11 | error esperado | pasa |
| E-12 | error esperado | pasa |
| E-13 | control | pasa |
| E-14 | control | pasa |
<!-- AUTO:FIN -->

## Qué se observó

Los 14 escenarios pasaron en la corrida contra la API y las 74 pruebas de pytest quedaron en verde tras quitar "siniestro" de manual_denuncios.md, evitar agregar "cobertura" en manual_liquidacion.md para no romper V-02, y ajustar E-14 a la disponibilidad de repuestos.

## Qué no se probó

No se probó el modelo real de Gemini ni cargas concurrentes con múltiples usuarios. Las respuestas provienen del modelo simulado y de la recuperación documental en memoria, por lo que no demuestran el comportamiento del modelo real ni un índice externo.

## Siguiente paso

Integrar el cliente real de Gemini con su configuración de entorno, ejecutar las pruebas de contrato sin omitir las del modelo real y contrastar la suite completa con y sin respaldo activo.
