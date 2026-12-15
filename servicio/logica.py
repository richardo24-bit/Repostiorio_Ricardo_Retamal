from servicio import cadena

SINIESTROS = {
    "SIN-2026-001": "en liquidacion",
    # Agrega aquí los demás siniestros simulados que usaba tu servicio
}


def responder(pregunta):
    return cadena.ejecutar(pregunta)


def estado_siniestro(siniestro_id):
    return SINIESTROS.get(siniestro_id)
