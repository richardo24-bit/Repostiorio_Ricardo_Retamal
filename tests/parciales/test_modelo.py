from servicio.cadena import SIN_INFORMACION, ModeloSimulado, construir_prompt


def test_modelo_responde_con_la_primera_linea_del_contexto():
    modelo = ModeloSimulado()
    prompt = construir_prompt(
        "Plazo",
        [
            {"fuente": "manual_denuncios.md", "texto": "Primera linea"},
            {"fuente": "manual_liquidacion.md", "texto": "Segunda linea"},
        ],
    )
    assert modelo.generar(prompt) == "Primera linea"


def test_modelo_indica_sin_informacion_sin_contexto():
    modelo = ModeloSimulado()
    prompt = construir_prompt("Algo", [])
    assert modelo.generar(prompt) == SIN_INFORMACION


def test_contrato_devuelve_un_texto_en_todos_los_casos():
    modelo = ModeloSimulado()
    for fragmentos in (
        [],
        [{"fuente": "manual_denuncios.md", "texto": "Contexto de prueba"}],
    ):
        prompt = construir_prompt("Consulta", fragmentos)
        salida = modelo.generar(prompt)
        assert isinstance(salida, str)
        