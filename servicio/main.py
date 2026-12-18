import os
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from fastapi.responses import JSONResponse

from servicio import logica
from servicio.errores import registrar
from servicio.esquemas import Consulta, ErrorRespuesta, EstadoSiniestro, Respuesta

app = FastAPI(
    title="Asistente Siniestros Automotrices",
    version="0.2.0",
    description="Consulta documental sobre denuncio y liquidacion, y estado simulado de siniestros.",
)
registrar(app)

ERRORES_SINIESTRO = {
    404: {"model": ErrorRespuesta, "description": "El siniestro no existe."},
    422: {"model": ErrorRespuesta, "description": "Identificador con formato invalido."},
}

ERRORES_CONSULTA = {
    422: {"model": ErrorRespuesta, "description": "La consulta no cumple las reglas."},
    503: {"model": ErrorRespuesta, "description": "El modelo no esta disponible."},
}


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    """Verifica que el servicio HTTP esta activo."""
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar denuncio y liquidacion",
    responses=ERRORES_CONSULTA,
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta y las fuentes que la respaldan."""
    if os.environ.get("MODELO", "simulado") == "real" and not os.environ.get("GEMINI_API_KEY"):
        return JSONResponse(
            status_code=503,
            content={
                "codigo": "modelo_no_disponible",
                "mensaje": "El modelo no esta disponible: falta GEMINI_API_KEY.",
            },
        )
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/siniestros/{siniestro_id}",
    response_model=EstadoSiniestro,
    tags=["siniestros"],
    summary="Consultar el estado de un siniestro",
    responses=ERRORES_SINIESTRO,
)
def consultar_siniestro(
    siniestro_id: Annotated[
        str,
        Path(
            pattern=r"^SIN-\d{4}-\d{3}$",
            description="Identificador con formato SIN-AAAA-NNN.",
            examples=["SIN-2026-001"],
        ),
    ]
):
    """Devuelve el estado simulado del siniestro o 404 si no existe."""
    estado = logica.estado_siniestro(siniestro_id)
    if estado is None:
        raise HTTPException(404, f"No existe el siniestro {siniestro_id}.")
    return EstadoSiniestro(siniestro_id=siniestro_id, estado=estado)