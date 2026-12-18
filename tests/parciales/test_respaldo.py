"""Pruebas del comportamiento de respaldo y falla honesta del modelo."""
from fastapi.testclient import TestClient

from servicio.main import app


def test_modelo_simulado_responde_por_omision(monkeypatch):
    monkeypatch.delenv("MODELO", raising=False)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    r = TestClient(app).post(
        "/consultas",
        json={"pregunta": "Cual es el plazo para devolver?"},
    )
    assert r.status_code == 200
    assert "fuentes" in r.json()


def test_modelo_real_sin_clave_responde_503(monkeypatch):
    monkeypatch.setenv("MODELO", "real")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    r = TestClient(app).post(
        "/consultas",
        json={"pregunta": "Cual es el plazo para devolver?"},
    )
    assert r.status_code == 503
    cuerpo = r.json()
    assert cuerpo["codigo"] == "modelo_no_disponible"
    assert "GEMINI_API_KEY" in cuerpo["mensaje"]
