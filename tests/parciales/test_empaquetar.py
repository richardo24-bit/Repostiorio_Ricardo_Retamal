from servicio.cadena import empaquetar


def test_empaquetar_devuelve_texto_y_fuentes_sin_repetir():
    fragmentos = [
        {"fuente": "manual.pdf", "texto": "Uno"},
        {"fuente": "manual.pdf", "texto": "Dos"},
        {"fuente": "guia.pdf", "texto": "Tres"},
    ]
    texto, fuentes = empaquetar("Respuesta final", fragmentos)
    assert texto == "Respuesta final"
    assert fuentes == ["manual.pdf", "guia.pdf"]
    assert all(isinstance(f, str) for f in fuentes)


def test_empaquetar_sin_fragmentos_devuelve_lista_vacia():
    texto, fuentes = empaquetar("Sin datos", [])
    assert texto == "Sin datos"
    assert fuentes == []
    