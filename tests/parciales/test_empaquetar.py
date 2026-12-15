from servicio.cadena import empaquetar


def test_empaquetar_devuelve_texto_y_fuentes_sin_repetir():
    fragmentos = [
        {"fuente": "manual_denuncios.md", "texto": "Uno"},
        {"fuente": "manual_denuncios.md", "texto": "Dos"},
        {"fuente": "manual_liquidacion.md", "texto": "Tres"},
    ]
    texto, fuentes = empaquetar("Respuesta final", fragmentos)
    assert texto == "Respuesta final"
    assert fuentes == ["manual_denuncios.md", "manual_liquidacion.md"]


def test_empaquetar_sin_fragmentos_devuelve_lista_vacia():
    texto, fuentes = empaquetar("Sin datos", [])
    assert texto == "Sin datos"
    assert fuentes == []


def test_contrato_las_fuentes_son_lista_de_textos_unicos():
    for fragmentos in (
        [],
        [{"fuente": "a.md", "texto": "x"}],
        [{"fuente": "a.md", "texto": "x"}, {"fuente": "a.md", "texto": "y"}],
    ):
        _, fuentes = empaquetar("Respuesta", fragmentos)
        assert isinstance(fuentes, list)
        assert len(fuentes) == len(set(fuentes))
        assert all(isinstance(f, str) for f in fuentes)
        