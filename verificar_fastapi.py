from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Asistente Siniestros Automotrices", version="0.1.0")

SINIESTROS_SIMULADOS = {
    "SIN-2026-001": {
        "estado": "en liquidacion, revision de presupuesto de taller",
        "deducible_uf": 3.0,
    },
    "SIN-2026-002": {
        "estado": "liquidacion aprobada, pendiente de pago",
        "deducible_uf": 0.0,
    },
}


class Consulta(BaseModel):
    pregunta: str


class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[str]


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.get("/siniestros/{siniestro_id}")
def estado_siniestro(siniestro_id: str, detalle: bool = False):
    info = SINIESTROS_SIMULADOS.get(
        siniestro_id,
        {"estado": "sin informacion en datos simulados", "deducible_uf": None},
    )
    if detalle:
        return {
            "siniestro_id": siniestro_id,
            "estado": info["estado"],
            "deducible_uf": info["deducible_uf"],
            "simulado": True,
        }
    return {"siniestro_id": siniestro_id, "estado": info["estado"]}


@app.post("/consultas", response_model=Respuesta)
def consultar(consulta: Consulta):
    texto = consulta.pregunta.lower()
    if "plazo" in texto or "denunci" in texto:
        return Respuesta(
            respuesta="El denuncio debe ingresarse dentro del plazo indicado en la poliza y manual de siniestros.",
            fuentes=["manual_denuncios.md"],
        )
    return Respuesta(
        respuesta="No encuentro informacion verificada sobre esa consulta en la documentacion disponible.",
        fuentes=[],
    )