from servicio.cadena import SIN_INFORMACION, ModeloSimulado, construir_prompt


def test_modelo_responde_con_la_primera_linea_del_contexto():
    modelo = ModeloSimulado()
    prompt = construir_prompt(
        "Plazo",
        [
            {"fuente": "manual.pdf", "texto": "Primera linea"},
            {"fuente": "manual.pdf", "texto": "Segunda linea"},
        ],
    )
    salida = modelo.generar(prompt)
    assert isinstance(salida, str)
    assert salida == "Primera linea"


def test_modelo_indica_sin_informacion_sin_contexto():
    modelo = ModeloSimulado()
    prompt = construir_prompt("Algo", [])
    assert modelo.generar(prompt) == SIN_INFORMACION
    