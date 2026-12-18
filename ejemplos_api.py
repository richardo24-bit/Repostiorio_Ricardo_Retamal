"""Ejemplos que ilustran la API. Se ejecutan al generar docs/api.md.

Cada ejemplo es una peticion real: la respuesta que aparece en la
documentacion es la que el servicio devuelve, no una que se escribio
a mano.
"""

EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una pregunta que el manual responde",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cual es el plazo para devolver?"},
    },
    {
        "id": "E-03",
        "titulo": "Una pregunta que el manual no cubre",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cubren danos por meteoritos?"},
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"question": "plazo para devolver"},
    },
    {
        "id": "E-05",
        "titulo": "Un siniestro que existe",
        "metodo": "GET",
        "ruta": "/siniestros/SIN-2026-001",
    },
    {
        "id": "E-06",
        "titulo": "Un siniestro que no existe",
        "metodo": "GET",
        "ruta": "/siniestros/SIN-9999-999",
    },
    {
        "id": "E-07",
        "titulo": "Un identificador mal formado",
        "metodo": "GET",
        "ruta": "/siniestros/1001",
    },
]
