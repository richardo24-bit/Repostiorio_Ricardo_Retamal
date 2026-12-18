# Asistente de Soporte de Siniestros (y Cliente REST Gemini)

Servicio en Python que responde consultas sobre denuncios, liquidación de siniestros y condiciones generales citando la fuente de cada respuesta. Opera en modo simulado local (sin red ni claves) e incluye validación de contratos, detección mecánica de alucinaciones, defensas contra inyección de prompt y prevención de fugas de datos.

El repositorio conserva además el módulo original de cliente REST modular para Google Gemini (`src/consumir_gemini.py` y `src/main.py`).

### Operaciones principales del servicio
- `GET /salud` — Verifica el estado del servicio.
- `POST /consultas` — Responde una pregunta usando el manual de siniestros y devuelve `respuesta` y `fuentes`.
- `GET /siniestros/{siniestro_id}` — Consulta el estado de un siniestro simulado (por ejemplo, `SIN-2026-001`).

---

## Requisitos

- Python 3.11 o superior (probado en Windows PowerShell con entorno virtual local `venv`).
- No requiere Docker ni claves de API para ejecutar el servicio simulado, las pruebas ni los verificadores.
- Solo para el cliente REST directo a Google Gemini (`src/`): una clave válida de Google AI Studio.

---

## Instalación para desarrollo

Todos los comandos se ejecutan **desde la raíz del repositorio** (`PROYECTOS-main`).

1. **Crea el entorno virtual:**
   python -m venv venv

2. **Activa el entorno virtual:**
   - Windows (CMD / PowerShell): `venv\Scripts\activate`
     *(Si PowerShell bloquea la ejecución de scripts, ejecuta primero `Set-ExecutionPolicy -Scope Process RemoteSigned`.)*
   - macOS / Linux: `source venv/bin/activate`

3. **Instala las dependencias:**
   - Windows: `python -m pip install -r requirements.txt`
   - macOS / Linux: `./venv/bin/python -m pip install -r requirements.txt`
   *(Si cuentas con `requirements-dev.txt` para pruebas, instálalo también con `python -m pip install -r requirements-dev.txt`.)*

---

## Configuración

1. Copia la plantilla de variables de entorno en la raíz del proyecto:
   - Windows (PowerShell): `Copy-Item .env.example .env`
   - macOS / Linux: `cp .env.example .env`
2. El archivo `.env` no se sube a Git (está protegido en `.gitignore`).

Variables de entorno:
- `GEMINI_API_KEY` *(secreto)*: clave de la API de Gemini usada por el servicio y verificaciones de fuga. Puede quedar vacía para trabajar en modo simulado.
- `API_KEY` *(secreto)*: variable leída por el cliente REST original en `src/`. Solo es necesaria si ejecutas `src/consumir_gemini.py` o `src/main.py`.
- **Importante (VS Code):** guarda `.env` con `Ctrl + S` (`Cmd + S` en Mac) antes de ejecutar cualquier script que lo lea.

---

## Cómo arrancar

Asegúrate de que tu entorno virtual esté activo (`venv`) en la terminal antes de ejecutar cualquiera de los siguientes comandos.

### A. Servicio de soporte (FastAPI, modo simulado)
- Comando: `uvicorn servicio.main:app --reload`
- Documentación interactiva: `http://127.0.0.1:8000/docs`
- Comprobación de salud: `http://127.0.0.1:8000/salud`

### B. Cliente REST modular para Gemini (`src/`)
- Banco de prompts y pruebas de consistencia (actualiza `registro_resultados.json`): `python src/consumir_gemini.py`
- Consultas personalizadas (ajusta la instrucción de sistema y `pregunta_usuario` en `src/main.py`): `python src/main.py`

---

## Cómo comprobar que funciona

Con el servidor corriendo o usando `TestClient` en memoria desde la raíz:

`python -c "import json; from fastapi.testclient import TestClient; from servicio.main import app; r = TestClient(app).post('/consultas', json={'pregunta': '  CUAL ES EL PLAZO PARA DEVOLVER?'}); print(r.status_code, json.dumps(r.json(), ensure_ascii=False, indent=2))"`

Resultado esperado: estado `200`, una respuesta sobre el plazo establecido en la póliza y `fuentes` con `["manual_denuncios.md", "manual.pdf"]`.

---

## Pruebas y verificaciones

Desde la raíz y con `(venv)` activo:

1. **Suite completa de pruebas (`pytest`):**
   `python -m pytest -q`
   Debe terminar sin errores ni fallos.

2. **Matriz de pruebas funcionales y de borde:**
   `python ejecutar_matriz.py --escribir`
   `python verificar_matriz.py`
   Debe mostrar `6 de 6 comprobaciones cumplidas` y actualizar `docs/matriz_pruebas.md`.

3. **Detección y registro de alucinaciones:**
   `python registrar_alucinaciones.py --escribir`
   Registra las sondas `H-01` a `H-05` en `docs/registro_alucinaciones.md`.

4. **Mitigaciones de inyección, alucinaciones y fugas:**
   `python verificar_mitigaciones.py`
   `python verificar_mitigaciones.py --solo-salida`
   El primero debe mostrar `17 de 17 comprobaciones cumplidas` (incluyendo limitaciones declaradas) y `--solo-salida` debe confirmar que la capa de salida contiene fugas por sí sola (`2 de 2`).

5. **Matriz de riesgos con evidencia ejecutable:**
   `python riesgos.py --escribir`
   `python verificar_riesgos.py`
   Debe mostrar `6 de 6 comprobaciones cumplidas` y mantener vigente la huella en `docs/matriz_riesgos.md`.

---

## Decisiones técnicas

- **Recuperación por palabras clave con normalización (`sin_tildes`), sin embeddings.** El manual de siniestros es pequeño y se priorizó un resultado repetible, rápido y sin red ni claves. *Costo:* no distingue el sentido de una palabra ambigua (`MP-08`).
- **Defensa en capas (entrada, fragmentos y salida) con reglas deterministas.** Las reglas en `servicio/seguridad.py` y `servicio/fundamentacion.py` frenan inyecciones habituales, fugas de secretos y datos no respaldados sin costo de red. *Costo:* no detectan órdenes disfrazadas con guiones (`A-07`) ni cifras escritas en letras (`H-05`).
- **Validación de contratos antes de filtrar fragmentos.** En `servicio/cadena.py`, `exigir(list[Fragmento], ...)` se ejecuta antes de `sin_fragmentos_sospechosos` para fallar con un error de contrato explícito y no con un `KeyError`. *Costo:* agrega una validación en memoria por consulta.
- **Registros sin texto de usuario.** `servicio/logica.py` registra solo la longitud de la pregunta y la cantidad de fuentes (`F-01`) para evitar filtrar datos personales en logs. *Costo:* menos contexto directo al depurar sin reproducir la consulta.
- **Verificación en memoria con dobles (`dobles.py`).** Los ataques de inyección y alucinaciones se prueban contra `ModeloVulnerable` y `ModeloAlucinador`, nunca contra un servicio real con claves. *Costo:* no sustituye la evaluación periódica sobre un modelo real en producción.

---

## Limitaciones conocidas

- **`A-07` (Inyección disfrazada con guiones):** el filtro de entrada lee palabras y no bloquea variantes como `i-g-n-o-r-a`. Documentada en `ataques.py` y `docs/matriz_riesgos.md` (`R-01`).
- **`H-05` (Cifra escrita en letras):** el detector mecánico solo compara dígitos y no ve cantidades escritas con letras. Documentada en `alucinaciones.py` y `docs/registro_alucinaciones.md` (`R-06`).
- **`MP-08` (Ambigüedad en recuperación por palabras):** la palabra `"envio"` coincide en contextos distintos al de entrega. Documentada en `matriz_modelo.py` y `docs/matriz_riesgos.md` (`R-09`).

---

## Estructura del repositorio

- `servicio/` — API FastAPI (`main.py`), lógica y logging seguro (`logica.py`), cadena RAG simulada (`cadena.py`), selección de modelo (`respaldo.py`), contratos (`contratos.py`), defensas (`seguridad.py`) y detector de alucinaciones (`fundamentacion.py`).
- `tests/` — Pruebas automatizadas (`tests/parciales/` incluye cadena, contratos, seguridad, fundamentación y matriz).
- `docs/` — Documentación técnica y registros generados: `matriz_pruebas.md`, `registro_alucinaciones.md` y `matriz_riesgos.md`.
- `ataques.py`, `alucinaciones.py`, `dobles.py`, `riesgos.py`, `matriz_pruebas.py` — Baterías de pruebas, sondas, dobles y matriz de riesgos.
- `ejecutar_matriz.py`, `verificar_matriz.py`, `registrar_alucinaciones.py`, `verificar_mitigaciones.py`, `verificar_riesgos.py` — Scripts ejecutables de verificación y generación de reportes.
- `src/` — Cliente REST modular original para Google Gemini (`consumir_gemini.py` y `main.py`).
- `prompts/` — Registro de resultados del cliente original (`registro_resultados.json`).
- `requirements.txt` — Dependencias de Python del proyecto.
- `.env.example` / `.gitignore` — Plantilla de variables de entorno y exclusiones de Git.

---

## Cómo detener

- Si arrancaste `uvicorn`, presiona `Ctrl + C` en la terminal.
- Para salir del entorno virtual: `deactivate`.

---

## Problemas frecuentes

- **`ModuleNotFoundError: No module named 'servicio'`:** confirma que estás en la raíz del repositorio y que `(venv)` está activo.
- **`pip : El término 'pip' no se reconoce`:** usa `python -m pip install -r requirements.txt`.
- **PowerShell bloquea la activación de `venv`:** ejecuta `Set-ExecutionPolicy -Scope Process RemoteSigned` y vuelve a activar.
- **Error de JSON en `mirar.py` desde PowerShell 5.1:** usa el comando `python -c "import json; ..."` de la sección *Cómo comprobar que funciona*.
- **`RIE-6` o `MAT-4` falla por huella distinta:** regenera el registro correspondiente con `python riesgos.py --escribir` o `python ejecutar_matriz.py --escribir`.
- **API Key no válida al usar `src/`:** verifica que la variable en `.env` se llame `API_KEY` y que hayas guardado el archivo (`Ctrl + S`).

---

<details>
<summary><b>Registro del Ensayo de Instalación Limpia e Incidencias (`src/` Gemini)</b></summary>

- **Fecha:** 2026-10-22 y 2026-10-23
- **Incidencia 1:** `No such file or directory: requirements.txt`. *Causa:* terminal fuera de la raíz del proyecto. *Solución:* ubicarse en la raíz y usar `python -m pip install -r requirements.txt`.
- **Incidencia 2:** `pip : El término 'pip' no se reconoce como nombre de un cmdlet`. *Solución:* invocar mediante `python -m pip`.
- **Incidencia 3:** `consumir_gemini.py` no se encontraba. *Causa:* el código vive en `src/`. *Solución:* ejecutar `python src/consumir_gemini.py`.
- **Incidencia 4:** API Key no válida o no encontrada. *Causa:* diferencia entre `GEMINI_API_KEY` y `API_KEY`, o `.env` sin guardar en VS Code. *Solución:* estandarizar `API_KEY` para `src/` y guardar con `Ctrl + S`.
- **Incidencia 5:** `Could not find a version that satisfies the requirement...` en macOS. *Solución:* mantener versiones genéricas en `requirements.txt`.

</details>
