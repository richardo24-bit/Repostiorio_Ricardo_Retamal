# Decision de personalizacion

## 1. El problema
El clasificador de mensajes de asegurados necesita devolver siempre un JSON estricto con `tipo_gestion` y `prioridad`, mientras que la consulta de manuales y pólizas requiere recuperar fragmentos vigentes y declarar fuentes o abstención cuando no haya respaldo documental.

## 2. Comparativa: RAG vs. Fine-Tuning completo vs. PEFT / LoRA

| Criterio | RAG | Fine-tuning completo | PEFT / LoRA |
|---|---|---|---|
| **Objetivo principal** | Incorporar conocimiento externo actualizado y trazable en tiempo de consulta | Adaptar todos los pesos del modelo base a un dominio o tarea específica | Adaptar comportamiento, formato o dominio entrenando matrices de bajo rango con pesos base congelados |
| **Actualización ante cambios** | Alta agilidad: se actualizan o re-indexan documentos sin reentrenar el modelo | Baja agilidad: requiere nuevo ciclo de curaduría de datos y reentrenamiento total | Media: permite intercambiar adaptadores livianos, pero no reemplaza conocimiento documental cambiante |
| **Trazabilidad y control de alucinaciones** | Alta: permite citar fuentes recuperadas y responder sin información si no hay contexto | Baja por sí solo: el conocimiento queda implícito en los pesos y puede inventar datos | Baja por sí solo: mejora adherencia a formato/patrón, pero no garantiza citación verificable |
| **Costo de datos y cómputo** | Bajo costo inicial; depende de chunking, recuperación y longitud del contexto | Alto costo: exige dataset amplio, más memoria/GPU y mayor tiempo de entrenamiento | Menor costo que fine-tuning completo: menor consumo de VRAM y adaptadores compactos |
| **Encaje en el proyecto** | Elegido para consulta de manuales y siniestros (`servicio/cadena.py`) | Descartado por costo computacional y menor agilidad ante cambios de reglas | Elegido para el clasificador de mensajes por formato JSON estricto y categorías estables |

## 3. Resultado del metodo de decision
- **PEFT:** 3 puntos
- **RAG:** 2 puntos
- **Fine-tuning completo:** 1 punto

## 4. Tecnica elegida y por que
Me quedo con **PEFT** para el clasificador de mensajes de asegurados. Lo que necesito resolver aquí es consistencia en el formato (que siempre devuelva el JSON con `tipo_gestion` y `prioridad`), no falta de información. Como las 4 categorías de triaje casi no cambian, RAG no tiene sentido para esta parte (ese lo dejo solo para consultar manuales y pólizas). Frente al fine-tuning completo, un adapter chico logra lo mismo mucho más barato y sin necesitar un dataset enorme.

## 5. Que necesitarias para ejecutarla
Hoy tengo **12 ejemplos** listos y validados en `dataset_tuning.py` (3 por categoría). Para entrenar un primer modelo confiable quiero llegar a 48 ejemplos (12 por categoría), así que me faltan 36. Como son mensajes cortos de una o dos líneas, a unos 2 minutos por ejemplo es cerca de **1 hora** de etiquetado, más unos 15 minutos para revisar el 20 % al azar (8 ejemplos): en total, alrededor de **1 hora y cuarto** antes de mandar el entrenamiento.

## 6. Nota sobre evaluacion de recuperacion (RAG)
En la evaluación de recuperación (`k=2`) sobre casos de manuales y fuera de alcance, se obtuvo `Promedio Recall@2 = 1.00` (cobertura completa sin perder fuentes esperadas ni devolver fuentes en casos fuera de alcance) y `Promedio Precision@2 = 0.70` al aplicar corte fijo `k=2` sobre consultas de una sola fuente esperada (`1 / 2 = 0.50` en casos mono-fuente vs. `1.00` en multi-fuente o abstención).