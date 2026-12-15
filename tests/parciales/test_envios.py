from servicio.logica import estado_siniestro


def test_siniestro_existente_devuelve_estado():
    estado = estado_siniestro("SIN-2026-001")
    assert isinstance(estado, str)
    assert len(estado) > 0


def test_siniestro_inexistente_devuelve_none():
    assert estado_siniestro("SIN-2026-999") is None


def test_no_corrige_identificadores_mal_escritos():
    assert estado_siniestro("sin-2026-001") is None


def test_contrato_el_estado_es_texto_o_none():
    for siniestro_id in ("SIN-2026-001", "SIN-2026-999"):
        estado = estado_siniestro(siniestro_id)
        assert estado is None or isinstance(estado, str)
        