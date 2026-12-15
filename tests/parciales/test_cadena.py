from servicio.cadena import construir_prompt, ejecutar, recuperar


class ModeloEspia:
    """Guarda el prompt que recibe y devuelve una respuesta fija."""

    def __init__(self):
        self.prompts = []

    def generar(self, prompt):
        self.prompts.append(prompt)
        return "respuesta fija"


def test_recuperar_y_construir_prompt_se_entienden():
    pregunta = "Cual es el plazo para hacer el denuncio?"
    prompt = construir_prompt(pregunta, recuperar(pregunta))
    assert "denuncio de siniestro" in prompt


def test_el_modelo_recibe_el_contexto_recuperado():
    espia = ModeloEspia()
    ejecutar("Como avanza la liquidacion en el taller?", modelo=espia)
    assert "liquidacion" in espia.prompts[0]


def test_cadena_completa_con_el_modelo_simulado():
    texto, fuentes = ejecutar("Cual es el plazo para hacer el denuncio?")
    assert texto == (
        "El denuncio de siniestro debe ingresarse dentro del plazo "
        "establecido en la poliza indicando fecha, lugar y relato."
    )
    assert fuentes == ["manual_denuncios.md"]
    