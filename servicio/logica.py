import servicio_rag

SINIESTROS_SIMULADOS = {
    "SIN-2026-001": "en liquidacion, revision de presupuesto en taller",
    "SIN-2026-002": "liquidacion aprobada, pendiente de pago",
}


def responder(pregunta: str) -> tuple[str, list[str]]:
    """Invoca el servicio RAG existente y devuelve (respuesta, fuentes)."""
    resultado = servicio_rag.responder(pregunta)
    return str(resultado.get("respuesta", "")), list(resultado.get("fuentes", []))


def estado_siniestro(siniestro_id: str) -> str:
    """Devuelve el estado simulado del siniestro o 'sin informacion'."""
    return SINIESTROS_SIMULADOS.get(siniestro_id, "sin informacion")