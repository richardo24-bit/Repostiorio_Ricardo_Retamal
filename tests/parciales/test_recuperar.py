from servicio.cadena import recuperar


def test_denuncio_trae_el_fragmento_de_denuncios():
    fragmentos = recuperar("Cual es el plazo para hacer el denuncio?")
    textos = [f["texto"] for f in fragmentos]
    assert any("denuncio de siniestro" in t.lower() for t in textos)


def test_liquidacion_trae_el_fragmento_de_liquidacion():
    fragmentos = recuperar("Como avanza la liquidacion en el taller?")
    assert any("liquidacion" in f["texto"].lower() for f in fragmentos)


def test_pregunta_fuera_del_manual_no_trae_nada():
    assert recuperar("Venden gift cards?") == []


def test_no_distingue_mayusculas():
    assert recuperar("DENUNCIO") == recuperar("denuncio")


def test_contrato_cada_fragmento_tiene_fuente_y_texto():
    for pregunta in ("denuncio", "liquidacion", "denuncio y liquidacion"):
        for fragmento in recuperar(pregunta):
            assert set(fragmento) == {"fuente", "texto"}
            assert all(isinstance(v, str) for v in fragmento.values())
            