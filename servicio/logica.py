import logging

from servicio import cadena, respaldo

logger = logging.getLogger("servicio")

SINIESTROS = {
    "SIN-2026-001": "en liquidacion",
    # Agrega aquí los demás siniestros simulados que usaba tu servicio
}


def responder(pregunta):
    modelo = respaldo.elegir_modelo()
    texto, fuentes = cadena.ejecutar(pregunta, modelo)
    logger.info(
        "consulta atendida longitud=%d fuentes=%d",
        len(pregunta),
        len(fuentes),
    )
    return texto, fuentes


def estado_siniestro(siniestro_id):
    return SINIESTROS.get(siniestro_id)