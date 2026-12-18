# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

## GET /salud

Comprobar el servicio.

Verifica que el servicio HTTP esta activo.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |

**Ejemplos**

#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **200**.

```json
{
  "estado": "ok"
}
```

## POST /consultas

Consultar denuncio y liquidacion.

Devuelve la respuesta y las fuentes que la respaldan.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | 3 a 500 caracteres | Consulta sobre denuncio o liquidacion, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | La consulta no cumple las reglas. |

**Ejemplos**

#### E-02. Una pregunta que el manual responde

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cual es el plazo para devolver?"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "El denuncio de siniestro debe ingresarse dentro del plazo establecido en la poliza indicando fecha, lugar y relato.",
  "fuentes": [
    "manual_denuncios.md",
    "manual.pdf"
  ]
}
```

#### E-03. Una pregunta que el manual no cubre

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cubren danos por meteoritos?"}'
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No encuentro esa informacion en el manual de siniestros.",
  "fuentes": []
}
```

#### E-04. Falta el campo pregunta

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "plazo para devolver"}'
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pregunta",
      "problema": "Field required"
    }
  ]
}
```

## GET /siniestros/{siniestro_id}

Consultar el estado de un siniestro.

Devuelve el estado simulado del siniestro o 404 si no existe.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `siniestro_id` | formato `^SIN-\d{4}-\d{3}$` | Identificador con formato SIN-AAAA-NNN. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 404 | El siniestro no existe. |
| 422 | Identificador con formato invalido. |

**Ejemplos**

#### E-05. Un siniestro que existe

```
curl -s http://127.0.0.1:8000/siniestros/SIN-2026-001
```

Respuesta: estado **200**.

```json
{
  "siniestro_id": "SIN-2026-001",
  "estado": "en liquidacion"
}
```

#### E-06. Un siniestro que no existe

```
curl -s http://127.0.0.1:8000/siniestros/SIN-9999-999
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "No existe el siniestro SIN-9999-999."
}
```

#### E-07. Un identificador mal formado

```
curl -s http://127.0.0.1:8000/siniestros/1001
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "siniestro_id",
      "problema": "String should match pattern '^SIN-\\d{4}-\\d{3}$'"
    }
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Codigo estable del error. |
| `mensaje` | Mensaje legible para quien consume la API. |
| `campos` | Detalle por campo cuando aplica. |
