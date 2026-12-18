"""Selecciona el modelo activo para atender consultas."""

from servicio.cadena import ModeloSimulado


def elegir_modelo():
    """Devuelve el modelo simulado por omision."""
    return ModeloSimulado()
