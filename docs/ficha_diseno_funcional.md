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
- CA-01 (RF-01): Al enviar la pregunta "¿Cuál es el plazo para denunciar un siniestro?" al endpoint de consulta, la respuesta es un JSON con los campos "respuesta" y "fuentes".
- CA-02 (RF-02): Para esa misma pregunta, "fuentes" contiene "manual_denuncios.md" y la respuesta indica el plazo de denuncio sin inventar datos.
- CA-03 (RF-02): Ante la pregunta "¿Cubre cobertura espacial para satélites?", que el manual no cubre, la respuesta indica falta de información verificada y "fuentes" queda vacía.
- CA-04 (RF-03): Al consultar el estado del siniestro simulado "SIN-2026-001", la respuesta devuelve el estado de liquidación registrado en los datos simulados.
- CA-05 (RNF-01): En las 10 consultas de prueba, al menos 9 responden en menos de 5 segundos.
- CA-06 (RNF-02): Tras ejecutar las 10 consultas de prueba, ninguna línea del registro contiene el texto completo de la pregunta ni datos personales del asegurado.
- CA-07 (RNF-03): Siguiendo solo el README en un equipo limpio, el contenedor levanta y responde a CA-01 en 10 minutos o menos.

## 5. Plan de construcción por hitos
Horas disponibles: 20 h
Margen de imprevistos: 4 h
- H1 (3 h): Servicio FastAPI con el endpoint de consulta. Cubre: RF-01. Se comprueba con: CA-01.
- H2 (2 h): Respuestas con fuente desde el índice persistido. Cubre: RF-02. Se comprueba con: CA-02, CA-03.
- H3 (3 h): Servicio empaquetado en un contenedor. Cubre: RNF-03. Se comprueba con: CA-07.
- H4 (2 h): Consulta de estado de liquidación con datos simulados. Cubre: RF-03. Se comprueba con: CA-04.
- H5 (6 h): Pruebas, documentación y ensayo de la defensa. Cubre: RNF-01, RNF-02. Se comprueba con: CA-05, CA-06.