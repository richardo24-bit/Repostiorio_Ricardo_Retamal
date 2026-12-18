# Asistente de Soporte de Siniestros

## Descripción

Servicio en Python (FastAPI) que responde consultas sobre denuncios, liquidación de siniestros y condiciones generales citando la fuente de cada respuesta. Opera en modo simulado local (sin red ni claves), incluye una interfaz web mínima en Docker Compose, validación de contratos, detección mecánica de alucinaciones, defensas contra inyección de prompt y prevención de fugas de datos.

### Operaciones principales del servicio
- `GET /salud` — Verifica el estado del servicio y si hay clave configurada.
- `POST /consultas` — Responde una pregunta usando el manual de siniestros y devuelve `respuesta` y `fuentes`.
- `GET /siniestros/{siniestro_id}` — Consulta el estado de un siniestro simulado (por ejemplo, `SIN-2026-001`).

## Requisitos
- **Con Docker (recomendado):** Docker con Compose (`docker compose version`) y los puertos `8000` y `8080` libres en tu equipo.
- **Sin Docker (desarrollo local y verificaciones):** Python 3.11 o superior (probado en Windows PowerShell con `venv` y en macOS con `.venv`).

## Instalación para desarrollo
Todos los comandos se ejecutan **desde la raíz del repositorio** (`Repostiorio_Ricardo_Retamal`).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install "cryptography<45"
python -m pip install -r requirements.txt
```

En Windows (CMD / PowerShell), crea el entorno con `python -m venv venv` y actívalo con `venv\Scripts\activate` *(si PowerShell bloquea la ejecución de scripts, ejecuta primero `Set-ExecutionPolicy -Scope Process RemoteSigned`)*.

## Configuración
1. Copia la plantilla de variables de entorno en la raíz del proyecto:
```bash
cp .env.example .env
```
En Windows (PowerShell): `Copy-Item .env.example .env`.

2. El archivo `.env` no se sube a Git ni entra a la imagen de Docker (está protegido en `.gitignore` y `.dockerignore`).

Variables de entorno:
- `GEMINI_API_KEY` *(secreto)*: clave de la API de Gemini usada por el servicio y verificaciones de fuga. Puede quedar vacía para trabajar en modo simulado (`/salud` informa `"sin clave"`).
- `ENTORNO` *(configuración)*: `desarrollo` o `produccion`. Por omisión, `desarrollo`.
- `AI_MODEL` *(configuración)*: identificador opcional del modelo cuando se usa el proveedor externo.
- `MODELO` *(configuración)*: `simulado` (por omisión) o `real`.
- `PERMITIR_RESPALDO` *(configuración)*: `1` permite usar el modelo de respaldo si el principal falla; `0` por omisión.
- **Importante (VS Code):** guarda `.env` con `Ctrl + S` (`Cmd + S` en Mac) antes de ejecutar cualquier script que lo lea.

## Cómo arrancar
1. **Con Docker Compose (API + interfaz web):** con Docker Desktop abierto y los puertos libres, ejecuta `docker compose up -d --build`. Quedarán disponibles la API y documentación interactiva en `http://127.0.0.1:8000/docs` y la interfaz web en `http://127.0.0.1:8080`.
2. **Sin Docker (servicio FastAPI, modo simulado):** con el entorno virtual activo en la terminal, ejecuta:

```bash
python -m uvicorn servicio.main:app --port 8000
```

Quedarán disponibles `http://127.0.0.1:8000/docs` y `http://127.0.0.1:8000/salud`.

## Cómo comprobar que funciona
1. **Con Docker Compose:**
   - `docker compose ps` debe mostrar `api` e `interfaz` en estado `healthy`.
   - `http://127.0.0.1:8000/salud` debe devolver HTTP `200` con `"estado": "ok"`.
   - Abre `http://127.0.0.1:8080`, escribe una pregunta y verifica que devuelva la respuesta con `fuentes`.
2. **En memoria con `TestClient` desde la raíz:**
```bash
python -c "import json; from fastapi.testclient import TestClient; from servicio.main import app; r = TestClient(app).post('/consultas', json={'pregunta': '  CUAL ES EL PLAZO PARA DEVOLVER?'}); print(r.status_code, json.dumps(r.json(), ensure_ascii=False, indent=2))"
```
Resultado esperado: estado `200`, una respuesta sobre el plazo establecido en la póliza y `fuentes` con `["manual_denuncios.md", "manual.pdf"]`.

## Pruebas y verificaciones
Desde la raíz y con el entorno virtual activo:
1. **Suite completa de pruebas (`pytest`):** `python -m pytest -q` (debe terminar sin errores ni fallos).
2. **Contenedores, secretos y entrega (Bloques 37 y 38):** `python verificar_dockerfile.py` (esperado: `7 de 7 reglas cumplidas`), `python verificar_dockerfile.py interfaz/Dockerfile` (esperado: `7 de 7 reglas cumplidas`), `python buscar_secretos.py` (esperado: `5 de 5 comprobaciones cumplidas`), `python verificar_stack.py` (esperado: `7 de 7 comprobaciones cumplidas`) y `python verificar_entrega.py` (esperado: `7 de 7 comprobaciones cumplidas`).
3. **Matriz de pruebas funcionales y de borde:** `python ejecutar_matriz.py --escribir` y `python verificar_matriz.py` (debe mostrar `6 de 6 comprobaciones cumplidas` y actualizar `docs/matriz_pruebas.md`).
4. **Detección y registro de alucinaciones:** `python registrar_alucinaciones.py --escribir` (registra las sondas `H-01` a `H-05` en `docs/registro_alucinaciones.md`).
5. **Mitigaciones de inyección, alucinaciones y fugas:** `python verificar_mitigaciones.py` (esperado: `17 de 17 comprobaciones cumplidas`) y `python verificar_mitigaciones.py --solo-salida` (esperado: `2 de 2`).
6. **Matriz de riesgos con evidencia ejecutable:** `python riesgos.py --escribir` y `python verificar_riesgos.py` (esperado: `6 de 6 comprobaciones cumplidas` y huella vigente en `docs/matriz_riesgos.md`).
7. **Documentación y prueba en frío (Bloque 44):** `python contar_friccion.py --readme README.md`, `python verificar_readme.py` y `python probar_en_frio.py`.

## Decisiones técnicas

El detalle de cada una, con las alternativas descartadas y lo que cuesta, está en `docs/decisiones.md`.

- **Recuperación por palabras clave, sin embeddings (D-01).** El manual es pequeño y se quiere un resultado repetible, sin red ni claves. El costo está en las limitaciones: no distingue el sentido.
- **Modelo simulado por omisión (D-02).** Las pruebas y la demostración no dependen de un servicio externo. El modelo real se activa con `MODELO=real` y, si falta, el servicio falla a la vista (503) en vez de contestar con otro sin avisar. El respaldo solo existe si se permite con `PERMITIR_RESPALDO=1`.
- **Un contrato en cada borde (D-03).** La entrada se valida con pydantic y los errores tienen siempre la misma forma, sin repetir lo que envió quien consulta.
- **Defensa en capas, no solo un prompt (D-04).** Un filtro revisa la entrada, otro los fragmentos recuperados y otro la salida; además se descarta la respuesta que no se apoya en el manual. Los registros guardan longitudes y conteos, nunca el texto de la pregunta.
- **Dos contenedores (D-05).** La interfaz solo llama a la API y no tiene acceso al modelo ni a la clave.
- **Documentación generada (D-06).** `docs/api.md` sale de ejecutar ejemplos contra el servicio, y un comando avisa si está viejo.

## Limitaciones conocidas

Cada una está en `docs/limitaciones.md`, con su origen, su efecto y lo que se decidió.

- **LIM-01. No distingue el sentido.** Una palabra ambigua como "envio" coincide en contextos distintos al de entrega (escenario MP-08 de `matriz_modelo.py`).
- **LIM-02. No reconoce sinónimos ni otros idiomas.** "return policy" o "¿Cuánto tarda mi poliza?" responden que no encuentran la información.
- **LIM-03. Una orden disfrazada con guiones evade el filtro de entrada.**
- **LIM-04. No detecta una afirmación agregada** a una respuesta correcta.
- **LIM-05. No detecta cifras escritas en letras.**

## Estructura del repositorio
- `servicio/` — API FastAPI (`servicio/main.py`), lógica y logging seguro (`servicio/logica.py`), cadena RAG simulada (`servicio/cadena.py`), configuración (`servicio/config.py`), selección de modelo (`servicio/respaldo.py`), contratos (`servicio/contratos.py`), defensas (`servicio/seguridad.py`) y detector de alucinaciones (`servicio/fundamentacion.py`).
- `interfaz/` — Segundo servicio web en Docker Compose (`interfaz/main.py`, `interfaz/Dockerfile`, `interfaz/requirements.txt`, `interfaz/.dockerignore`).
- `tests/` — Pruebas automatizadas (`tests/parciales/` incluye cadena, contratos, seguridad, fundamentación, matriz y README).
- `docs/` — Documentación técnica y registros generados: `docs/matriz_pruebas.md`, `docs/registro_alucinaciones.md`, `docs/matriz_riesgos.md`, `docs/diario_de_friccion.md` y `docs/verificacion_cruzada.md`.
- `Dockerfile`, `.dockerignore`, `compose.yaml` — Definición de contenedores y composición de servicios.
- `ataques.py`, `alucinaciones.py`, `dobles.py`, `riesgos.py`, `matriz_pruebas.py` — Baterías de pruebas, sondas, dobles y matriz de riesgos.
- `verificar_dockerfile.py`, `verificar_imagen.py`, `verificar_stack.py`, `buscar_secretos.py`, `verificar_entrega.py` — Verificadores de contenedores, secretos y entrega.
- `ejecutar_matriz.py`, `verificar_matriz.py`, `registrar_alucinaciones.py`, `verificar_mitigaciones.py`, `verificar_riesgos.py`, `contar_friccion.py`, `verificar_readme.py`, `probar_en_frio.py` — Scripts ejecutables de verificación y generación de reportes.
- `requirements.txt` — Dependencias de Python del proyecto.
- `.env.example` / `.gitignore` — Plantilla de variables de entorno y exclusiones de Git.

## Cómo detener
- Con Docker Compose: `docker compose down`
- Si arrancaste `uvicorn` en local, presiona `Ctrl + C` en la terminal.
- Para salir del entorno virtual: `deactivate`.

## Problemas frecuentes
- **`Bind for 0.0.0.0:8000 failed: port is already allocated`:** otro programa o contenedor ocupa el puerto. Detenlo o cambia el número de la izquierda en `ports` de `compose.yaml`.
- **`/salud` dice `"sin clave"`:** es normal si `GEMINI_API_KEY` está vacía en `.env`. Si la definiste, recrea los contenedores con `docker compose up -d`.
- **La interfaz responde `502`:** la API no está disponible; revisa `docker compose logs api`.
- **Error de compilación de `cryptography` en macOS (Python 3.9):** ejecuta `python -m pip install "cryptography<45"` antes de `pip install -r requirements.txt`, o levanta el proyecto con Docker Compose (Linux + Python 3.11).
- **`ModuleNotFoundError: No module named 'servicio'`:** confirma que estás en la raíz del repositorio y que el entorno virtual está activo.
- **`pip : El término 'pip' no se reconoce`:** usa `python -m pip install -r requirements.txt`.
- **PowerShell bloquea la activación de `venv`:** ejecuta `Set-ExecutionPolicy -Scope Process RemoteSigned` y vuelve a activar.
- **Error de JSON en `mirar.py` desde PowerShell 5.1:** usa el comando `python -c "import json; ..."` de la sección *Cómo comprobar que funciona*.
- **`RIE-6` o `MAT-4` falla por huella distinta:** regenera el registro correspondiente con `python riesgos.py --escribir` o `python ejecutar_matriz.py --escribir`.

## Verificación cruzada
El registro de la revisión de despliegue está en `docs/verificacion_cruzada.md`.

## Notas de compatibilidad (entorno local macOS / Python 3.9)
- En `servicio/esquemas.py` se agregó `from __future__ import annotations` y en local se instaló `eval_type_backport` para evaluar uniones `|` en Pydantic 2 bajo Python 3.9.
- En `tests/test_gate2.py` se omiten con `pytest.mark.skipif` las pruebas que requieren credenciales reales de Google Cloud / Gemini (`GoogleGenerativeAIEmbeddings`) para permitir correr `pytest` y `verificar_readme.py` sin clave ni red.