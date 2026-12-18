import re
import medir_guion as m

TEXTO = m.GUION.read_text(encoding="utf-8")


def _dice_pruebas():
    match = re.search(r"(\d+)\s+pruebas", TEXTO)
    return int(match.group(1)) if match else 0


def test_el_guion_del_proyecto_cumple_las_reglas_baratas():
    for regla in (
        m.secciones_y_tiempo, m.palabras_por_seccion,
        m.identificadores, m.riesgos_mayores, m.diapositivas,
        m.pendientes_y_secretos,
    ):
        ok, evidencia = regla(TEXTO)
        assert ok, evidencia


def test_una_seccion_que_no_cabe_en_su_tiempo_falla():
    largo = TEXTO.replace(
        "## 2. Arquitectura",
        "Otra frase de relleno. " * 12 + "\n\n## 2. Arquitectura",
    )
    ok, evidencia = m.palabras_por_seccion(largo)
    assert not ok
    assert "problema" in evidencia


def test_un_tiempo_que_no_suma_ocho_falla():
    ok, evidencia = m.secciones_y_tiempo(
        TEXTO.replace("## 2. Arquitectura (2 min)",
                      "## 2. Arquitectura (3 min)")
    )
    assert not ok
    assert "9" in evidencia


def test_siniestro_id_no_se_confunde_con_un_identificador():
    assert m.IDENTIFICADOR.findall("Siniestro SIN-2026-001 y D-03.") == [("D", "03")]


def test_un_guion_sin_cifras_no_pasa_en_vacio():
    ok, _ = m.cifras("Un guion sin numeros.")
    assert not ok


def test_una_cifra_vieja_falla(monkeypatch):
    dice = _dice_pruebas()
    if dice == 0:
        return
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: dice + 1)
    ok, evidencia = m.cifras(TEXTO)
    assert not ok
    assert f"dice {dice} pruebas y hay {dice + 1}" in evidencia


def test_las_cifras_vigentes_pasan(monkeypatch):
    dice = _dice_pruebas()
    if dice == 0:
        return
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: dice)
    ok, evidencia = m.cifras(TEXTO)
    assert ok, evidencia
