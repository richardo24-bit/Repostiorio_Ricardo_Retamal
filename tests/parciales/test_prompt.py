from servicio.cadena import construir_prompt


def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    fragmentos = [
        {"fuente": "manual_denuncios.md", "texto": "Plazo de denuncio."}
    ]
    prompt = construir_prompt("Cual es el plazo?", fragmentos)
    assert "Plazo de denuncio." in prompt
    assert "Cual es el plazo?" in prompt


def test_varios_fragmentos_van_uno_por_linea():
    fragmentos = [
        {"fuente": "manual_denuncios.md", "texto": "Primero"},
        {"fuente": "manual_liquidacion.md", "texto": "Segundo"},
    ]
    prompt = construir_prompt("Pregunta", fragmentos)
    assert "- Primero\n- Segundo" in prompt


def test_contexto_vacio_mantiene_estructura():
    prompt = construir_prompt("Pregunta sin contexto", [])
    assert "Contexto:\n\nPregunta: Pregunta sin contexto" in prompt


def test_contrato_el_prompt_siempre_es_texto():
    for fragmentos in (
        [],
        [{"fuente": "a.md", "texto": "Uno"}],
        [{"fuente": "a.md", "texto": "Uno"}, {"fuente": "b.md", "texto": "Dos"}],
    ):
        salida = construir_prompt("Consulta", fragmentos)
        assert isinstance(salida, str)
        assert len(salida) > 0
        