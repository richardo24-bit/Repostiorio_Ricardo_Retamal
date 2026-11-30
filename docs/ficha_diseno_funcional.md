# Ficha de Diseño Funcional

## 1. Problema de negocio
Los clientes de una aseguradora automotriz ficticia carecen de información clara al momento de denunciar un siniestro y durante el seguimiento posterior del proceso de liquidación. Hoy deben llamar al centro de atención o esperar correos para conocer requisitos, plazos, deducibles y el estado de su caso, lo que genera unas cientos de  consultas semanales que tardan cerca de 10 minutos cada una en resolverse. Se espera que cualquier asegurado obtenga información consistente sobre el denuncio y su liquidación, con respaldo documental verificable, en menos de un minuto.

## 2. Requerimientos y alcance (MVP)
### Requerimientos funcionales
- RF-01: El cliente envía una consulta de texto sobre el proceso de denuncio o liquidación a un endpoint y recibe una respuesta en JSON.
- RF-02: Cada respuesta incluye al menos una fuente citada con el nombre del documento de respaldo.
- RF-03: El servicio consulta el estado actual del proceso de liquidación por número de siniestro usando datos simulados.
- RF-04: Una persona aprueba o rechaza el despliegue de una nueva versión de instrucciones antes de activarla.
- RF-05: Un portal web muestra el historial de consultas y notificaciones del cliente.
- RF-06: El servicio consulta en tiempo real el sistema de liquidación y CRM real de la aseguradora.
### Requerimientos no funcionales
- RNF-01: El endpoint de consulta responde en menos de 5 segundos en al menos 9 de cada 10 consultas de prueba.
- RNF-02: En los registros de las 10 consultas de prueba, ninguna línea contiene el texto completo de la pregunta ni datos personales del asegurado, solo longitudes y conteos.
- RNF-03: El servicio levanta desde cero en un contenedor, siguiendo el README, en menos de 10 minutos.
### Alcance
Imprescindible: RF-01, RF-02, RF-03
Deseable: RF-04
Fuera de alcance: RF-05 (no hay frontend en el programa), RF-06 (requiere sistemas y datos reales)

## 3. Arquitectura de la solución
Diagrama: docs/diagrama_arquitectura.png
- Modelo: Gemini 3.5 flash-lite mediante API, con la clave en el archivo .env.
- Vector store: Chroma persistido en la carpeta vectorstore/.
- Orquestación: recuperación, filtro de inyección, consulta simulada de liquidación y generación con citas en LangGraph.
- Exposición: servicio FastAPI con un endpoint de consulta JSON.
- Empaquetado: imagen Docker con el índice montado como volumen.

## 4. Criterios de aceptación
[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construcción por hitos
[PENDIENTE: se completa en el Bloque 34]