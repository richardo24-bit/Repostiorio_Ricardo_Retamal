from servicio.cadena import construir_prompt


def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    fragmentos = [
        {"fuente": "manual.pdf", "texto": "Tienes 30 dias desde la compra para devolver."}
    ]
    prompt = construir_prompt("Cual es el plazo para devolver?", fragmentos)
    assert isinstance(prompt, str)
    assert "Tienes 30 dias desde la compra para devolver." in prompt
    assert "Cual es el plazo para devolver?" in prompt


def test_varios_fragmentos_van_uno_por_linea():
    fragmentos = [
        {"fuente": "manual.pdf", "texto": "Primero"},
        {"fuente": "manual.pdf", "texto": "Segundo"},
    ]
    prompt = construir_prompt("Pregunta", fragmentos)
    assert "- Primero\n- Segundo" in prompt


def test_contexto_vacio_mantiene_estructura():
    prompt = construir_prompt("Pregunta sin contexto", [])
    assert isinstance(prompt, str)
    assert "Contexto:\n\nPregunta: Pregunta sin contexto" in prompt
    