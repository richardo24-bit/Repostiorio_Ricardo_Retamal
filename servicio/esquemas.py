from __future__ import annotations
from pydantic import BaseModel, ConfigDict, Field


class Consulta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Consulta sobre denuncio o liquidacion, entre 3 y 500 caracteres.",
        examples=["¿Cuál es el plazo para denunciar un siniestro?"],
    )


class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Respuesta basada en la documentacion o indicacion de falta de informacion."
    )
    fuentes: list[str] = Field(
        description="Documentos que respaldan la respuesta; vacia si no hay respaldo."
    )


class EstadoSiniestro(BaseModel):
    siniestro_id: str = Field(
        description="Identificador del siniestro automotriz.",
        examples=["SIN-2026-001"],
    )
    estado: str = Field(
        description="Estado actual de liquidacion segun los datos simulados."
    )


class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo o seccion que incumple la regla.")
    problema: str = Field(description="Regla o motivo del rechazo.")


class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Codigo estable del error.")
    mensaje: str = Field(description="Mensaje legible para quien consume la API.")
    campos: list[CampoInvalido] | None = Field(
        default=None,
        description="Detalle por campo cuando aplica.",
    )
