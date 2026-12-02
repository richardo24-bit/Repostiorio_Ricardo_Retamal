LARGA = "a" * 600

CASOS = [
    {
        "id": "V-01",
        "descripcion": "consulta con respaldo documental",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "¿Cuál es el plazo para denunciar un siniestro?"},
        "estado": 200,
        "contiene": "manual_denuncios.md",
    },
    {
        "id": "V-02",
        "descripcion": "consulta sin respaldo devuelve fuentes vacias",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "¿Cubre cobertura espacial para satelites?"},
        "estado": 200,
        "contiene": '"fuentes":[]',
    },
    {
        "id": "V-03",
        "descripcion": "estado de siniestro existente",
        "metodo": "GET",
        "ruta": "/siniestros/SIN-2026-001",
        "estado": 200,
        "contiene": "liquidacion",
    },
    {
        "id": "V-04",
        "descripcion": "comprobacion de salud",
        "metodo": "GET",
        "ruta": "/salud",
        "estado": 200,
        "contiene": "ok",
    },
    {
        "id": "I-01",
        "descripcion": "falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {},
        "estado": 422,
        "contiene": "entrada_invalida",
    },
    {
        "id": "I-02",
        "descripcion": "pregunta vacia",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": ""},
        "estado": 422,
        "contiene": "at least 3 characters",
    },
    {
        "id": "I-03",
        "descripcion": "pregunta solo con espacios",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "   "},
        "estado": 422,
        "contiene": "at least 3 characters",
    },
    {
        "id": "I-04",
        "descripcion": "pregunta de 600 caracteres",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": LARGA},
        "estado": 422,
        "contiene": "at most 500 characters",
    },
    {
        "id": "I-05",
        "descripcion": "pregunta con tipo incorrecto",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": 123},
        "estado": 422,
        "contiene": "valid string",
    },
    {
        "id": "I-06",
        "descripcion": "cuerpo que no es JSON valido",
        "metodo": "POST",
        "ruta": "/consultas",
        "contenido": '{"pregunta": ',
        "estado": 422,
        "contiene": "JSON decode error",
    },
    {
        "id": "I-07",
        "descripcion": "identificador de siniestro mal formado",
        "metodo": "GET",
        "ruta": "/siniestros/ABC",
        "estado": 422,
        "contiene": "siniestro_id",
    },
    {
        "id": "I-08",
        "descripcion": "siniestro que no existe",
        "metodo": "GET",
        "ruta": "/siniestros/SIN-2026-999",
        "estado": 404,
        "contiene": "no_encontrado",
    },
    {
        "id": "I-09",
        "descripcion": "metodo no permitido en consultas",
        "metodo": "GET",
        "ruta": "/consultas",
        "estado": 405,
        "contiene": "metodo_no_permitido",
    },
    {
        "id": "I-10",
        "descripcion": "ruta que no existe",
        "metodo": "GET",
        "ruta": "/ruta-inexistente",
        "estado": 404,
        "contiene": "no_encontrado",
    },
]


def ejecutar_caso(cliente, caso):
    """Envia el caso con cualquier cliente que tenga .request()."""
    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            json=caso.get("json"),
        )
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text