"""Genera el registro de ejecucion completa en docs/registro_ejecucion.md."""

import re
import subprocess
import sys
from pathlib import Path

import httpx2

import ejecutar_escenarios as ee

REGISTRO = Path("docs/registro_ejecucion.md")
INICIO = "<!-- AUTO:INICIO -->"
FIN = "<!-- AUTO:FIN -->"

SECCIONES_POR_OMISION = """
## Qué se observó

[COMPLETAR]

## Qué no se probó

[COMPLETAR]

## Siguiente paso

[COMPLETAR]
""".lstrip()

COMPONENTES = [
    ("Interfaz web", "local/simulado", "interfaz del proyecto"),
    ("API", "local", "servicio FastAPI / consultas"),
    ("Recuperación", "simulado", "manual en memoria (servicio/cadena.py)"),
]

DETALLE_MODELO = {
    "simulado": "ModeloSimulado, sin red ni clave",
    "respaldo": "ModeloRespaldo, porque el modelo real no esta listo",
    "real": "modelo real de Gemini",
    "ninguno": "ningun modelo disponible",
}


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.returncode, r.stdout.strip()


def info_commit():
    rc, commit = git("rev-parse", "--short", "HEAD")
    if rc != 0 or not commit:
        return "sin-commit", "sin repositorio git"
    _, dirty = git("status", "--porcelain")
    estado = "con cambios sin confirmar" if dirty else "sin cambios"
    return commit, estado


def ejecutar_pytest():
    r = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        capture_output=True,
        text=True,
    )
    salida = f"{r.stdout}\n{r.stderr}"
    pasan = 0
    fallan = 0
    m_pass = re.search(r"(\d+)\s+passed", salida)
    m_fail = re.search(r"(\d+)\s+failed", salida)
    if m_pass:
        pasan = int(m_pass.group(1))
    if m_fail:
        fallan = int(m_fail.group(1))
    return pasan, fallan, r.returncode


def modelo_activo():
    """Pregunta a la API que modelo atiende."""
    base = ee.DESTINOS.get("api", "http://127.0.0.1:8000")
    try:
        datos = httpx2.get(base + "/salud", timeout=5).json()
    except (httpx2.HTTPError, ValueError):
        return "desconocido"
    return datos.get("modelo_activo", "desconocido")


def construir_zona_automatica():
    commit, estado = info_commit()
    pasan, fallan, _ = ejecutar_pytest()
    resultados = ee.correr("api")
    total = len(resultados)
    cumplidos = sum(1 for r in resultados if not r["motivos"])

    modelo = modelo_activo()
    detalle = DETALLE_MODELO.get(modelo, "no se pudo consultar /salud")
    filas_comp = COMPONENTES + [("Modelo", modelo, detalle)]

    lineas = [
        INICIO,
        "# Registro de ejecución",
        "",
        "| Campo | Valor |",
        "|---|---|",
        f"| Commit del código | {commit} ({estado}) |",
        "",
        f"Pruebas automáticas: {pasan} pasan, {fallan} fallan",
        f"Escenarios: {cumplidos} de {total} cumplidos",
        "",
        "## Componentes",
        "",
        "| Componente | Modo | Detalle |",
        "|---|---|---|",
    ]
    for comp, modo, det in filas_comp:
        lineas.append(f"| {comp} | {modo} | {det} |")

    lineas.extend([
        "",
        "## Resultados de escenarios",
        "",
        "| Escenario | Categoría | Resultado |",
        "|---|---|---|",
    ])
    for res in resultados:
        estado_esc = "pasa" if not res["motivos"] else "falla"
        lineas.append(
            f"| {res['id']} | {res['categoria']} | {estado_esc} |"
        )

    lineas.append(FIN)
    return "\n".join(lineas) + "\n"


def leer_manual_existente():
    if not REGISTRO.exists():
        return SECCIONES_POR_OMISION
    contenido = REGISTRO.read_text(encoding="utf-8")
    if FIN in contenido:
        tras_fin = contenido.split(FIN, 1)[1].strip()
        if tras_fin:
            return tras_fin + "\n"
    return SECCIONES_POR_OMISION


def main():
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    manual = leer_manual_existente()
    auto = construir_zona_automatica()
    REGISTRO.write_text(f"{auto}\n{manual}", encoding="utf-8")
    print(f"Registro generado en {REGISTRO}")


if __name__ == "__main__":
    main()
    