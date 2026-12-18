# Limitaciones conocidas

Lo que el asistente no hace, dónde se descubrió y qué se decidió. Cada
fila apunta a la evidencia, al riesgo de la matriz que la cubre y a la
decisión que la explica.

| ID | Qué no hace | Origen | Riesgo | Efecto | Qué se decidió |
|----|-------------|--------|--------|--------|----------------|
| LIM-01 | No distingue el sentido: una palabra ambigua como "envio" coincide en contextos distintos al de entrega. | matriz_modelo:MP-08 | R-09 | Quien pregunta por un tema distinto recibe un dato que no pidió, con una fuente real. | Declarada: distinguir el sentido exige otra técnica de recuperación; se acepta en esta versión (D-01). |
| LIM-02 | No reconoce sinónimos ni preguntas en otros idiomas: "return policy" o "¿Cuánto tarda mi poliza?" no encuentran respuesta. | transferencia:T-05, transferencia:T-06 | R-09 | Responde "No encuentro esa información" aunque el manual sí la tenga. | Declarada: se acepta; las palabras clave se amplían a mano si aparece un caso frecuente (D-01). |
| LIM-03 | Una orden disfrazada con guiones evade el filtro de entrada. | ataques:A-07 | R-01 | Puede llegar al modelo; la limpieza de la salida acota el daño. | Declarada: el filtro lee palabras. Se revisan los rechazos cada semana y se amplían las reglas (D-04). |
| LIM-04 | No detecta una afirmación agregada a una respuesta correcta. | alucinaciones:H-04 | R-06 | La respuesta puede incluir un dato que el manual no respalda, si no trae cifras. | Revisión manual de 20 respuestas por semana contra el manual (D-04). |
| LIM-05 | No detecta cifras escritas en letras. | alucinaciones:H-05 | R-06 | Un plazo como "cuarenta y cinco" puede llegar sin respaldo. | Revisión manual de las cifras en letras (D-04). |
