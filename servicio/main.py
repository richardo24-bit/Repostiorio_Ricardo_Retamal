from fastapi import FastAPI

from servicio import logica
from servicio.esquemas import Consulta, EstadoSiniestro, Respuesta

app = FastAPI(
    title="Asistente Siniestros Automotrices",
    version="0.1.0",
    description="Consulta documental sobre denuncio y liquidacion, y estado simulado de siniestros.",
)


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    """Verifica que el servicio HTTP esta activo."""
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar denuncio y liquidacion",
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta y las fuentes que la respaldan."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/siniestros/{siniestro_id}",
    response_model=EstadoSiniestro,
    tags=["siniestros"],
    summary="Consultar el estado de un siniestro",
)
def consultar_siniestro(siniestro_id: str):
    """Devuelve el estado del siniestro segun los datos simulados."""
    return EstadoSiniestro(
        siniestro_id=siniestro_id,
        estado=logica.estado_siniestro(siniestro_id),
    )