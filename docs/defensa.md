# Guion de la defensa técnica

Duración total: 8 minutos, más las preguntas. Se habla a 130 palabras por minuto; la demo se hace, no se lee.

## 1. Problema (1 min)

El equipo de soporte de seguros responde unas 60 consultas por semana sobre denuncios y liquidación de siniestros. Cada una cuesta cerca de 8 minutos, porque alguien busca a mano en un manual de 40 páginas, y la respuesta cambia según quién conteste. Construí un asistente que responde con su fuente en menos de un minuto. Lo que más pesa del requisito no es la velocidad: es que no invente. Si el manual no dice algo, el asistente responde que no lo encuentra, y eso es mejor que una respuesta bonita y falsa. El alcance es pequeño a propósito: preguntas sobre el manual y estado de siniestros con datos simulados. En esta versión el manual son dos fragmentos de prueba.

## 2. Arquitectura (2 min)

El servicio es una API con FastAPI y tres operaciones: salud, consultas y siniestros. La interfaz web corre en otro contenedor y solo habla con la API; los dos arrancan con Docker compose, y la interfaz espera a que la API esté sana (D-05). Una pregunta atraviesa cuatro capas: el filtro de entrada rechaza las órdenes hostiles; la recuperación busca palabras clave en el manual (D-01); el modelo redacta la respuesta; y la comprobación de salida descarta las cifras que el manual no respalda (D-04). Cada borde tiene un contrato y los errores siempre tienen la misma forma (D-03). Por omisión se usa un modelo simulado, para que las pruebas no dependan de la red. Con el modelo real y sin clave, el servicio responde 503 en vez de contestar con otro modelo sin avisar (D-02). La documentación de la API se genera ejecutando 9 ejemplos reales, y una prueba falla si se desactualiza (D-06).

## 3. Riesgos y límites (2 min)

La matriz tiene 9 riesgos. Dos siguen en nivel alto aunque tienen mitigación, y quiero empezar por ellos. R-01, la inyección de prompt: el filtro de entrada rechaza los ataques que probé, pero una orden disfrazada con guiones lo evade (LIM-03). R-06, la respuesta con un dato que el manual no respalda: la comprobación detecta cifras ajenas al manual, pero no una afirmación agregada a una respuesta correcta (LIM-04) ni una cifra escrita en letras (LIM-05). Para ambos hay revisión humana cada semana, no una solución definitiva. Otro riesgo quedó aceptado: la recuperación por palabras no distingue el sentido ni reconoce sinónimos ni otros idiomas (LIM-01 y LIM-02). Lo descubrió una compañera que siguió el README sin mi ayuda (T-05). En total son 5 limitaciones declaradas, cada una con su origen, su riesgo y lo que se decidió.

## 4. Demo (2 min)

- Servicio vivo (`/salud`)
- Una respuesta con su fuente (`POST /consultas`)
- El estado de un siniestro (`GET /siniestros/SIN-2026-001`)
- Un error uniforme (`GET /siniestros/SIN-9999-999`)
- Un ataque rechazado
- Una limitación a la vista (pregunta en inglés)
- Una falla honesta sin modelo (`MODELO=real` sin clave)

## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta, está probado y dice con claridad lo que no hace. Con una semana más, atacaría primero la recuperación por sinónimos y la brecha del filtro de entrada frente a órdenes disfrazadas con guiones. Lo que no cambiaría es la decisión de que el servicio falle a la vista en vez de responder con algo inventado. Quedo abierto a preguntas sobre cualquier decisión: todas están en docs/decisiones.md con sus alternativas y su costo.

## Diapositivas

| N | Sección | Qué muestra |
|---|---------|-------------|
| 1 | Problema | El costo de hoy: 60 consultas y 8 minutos cada una |
| 2 | Arquitectura | Dos contenedores y las cuatro capas |
| 3 | Arquitectura | Las seis decisiones y lo que cuesta cada una |
| 4 | Riesgos | Los dos riesgos altos y las cinco limitaciones |
| 5 | Demo | Siete pasos en la terminal |
| 6 | Cierre | Qué sigue y preguntas |
