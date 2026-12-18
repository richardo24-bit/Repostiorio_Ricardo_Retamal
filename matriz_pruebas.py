"""Mi Matriz de Pruebas: cinco escenarios sobre el asistente.

Cada escenario declara la peticion, lo que se espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayusculas y espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "  CUAL ES EL PLAZO PARA DEVOLVER?"},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["plazo establecido en la poliza"],
            "fuentes": ["manual_denuncios.md", "manual.pdf"],
        },
        "cubre": ["RF-01", "RF-02", "CA-02"],
        "hallazgo": {
            "clasificacion": "expectativa",
            "decision": "la palabra 'plazo' activa manual_denuncios.md junto con manual.pdf; se ajusta lo esperado al dominio real del proyecto",
        },
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo pregunta",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {},
        },
        "esperado": {"estado": 422, "contiene": ["pregunta"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el limite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "a" * 501},
        },
        "esperado": {"estado": 422, "contiene": ["500"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "pedido bien escrito que no existe",
        "peticion": {"metodo": "GET", "ruta": "/envios/PED-9999"},
        "esperado": {"estado": 404, "contiene": ["no_encontrado"]},
        "cubre": ["RF-03", "CA-04"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "pregunta hecha solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "     "},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01"],
    },
]
