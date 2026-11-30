# Decision de personalizacion

## 1. El problema
El clasificador de mensajes de asegurados necesita devolver siempre un JSON estricto con tipo_gestion y prioridad.

## 2. Resultado del metodo de decision
- PEFT: 3 puntos
- RAG: 2 puntos
- Fine-tuning completo: 1 puntos

## 3. Tecnica elegida y por que
Me quedo con **PEFT**. Lo que necesito resolver aquí es consistencia en el formato (que siempre devuelva el JSON con `tipo_gestion` y `prioridad`), no falta de información. Como las 4 categorías de triaje casi no cambian, RAG no tiene sentido para esta parte (ese lo dejo solo para consultar manuales y pólizas). Frente al fine-tuning completo, un adapter chico logra lo mismo mucho más barato y sin necesitar un dataset enorme.

## 4. Que necesitarias para ejecutarla
Hoy tengo **12 ejemplos** listos y validados en `dataset_tuning.py` (3 por categoría). Para entrenar un primer modelo confiable quiero llegar a 48 ejemplos (12 por categoría), así que me faltan 36. Como son mensajes cortos de una o dos líneas, a unos 2 minutos por ejemplo es cerca de **1 hora** de etiquetado, más unos 15 minutos para revisar el 20 % al azar (8 ejemplos): en total, alrededor de **1 hora y cuarto** antes de mandar el entrenamiento.