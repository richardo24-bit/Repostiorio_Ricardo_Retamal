from pydantic import BaseModel, Field


class Consulta(BaseModel):
    pregunta: str = Field(
        description="Consulta en lenguaje natural sobre denuncio o liquidacion de siniestros.",
        examples=["¿Cuál es el plazo para denunciar un siniestro?"],
    )


class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Respuesta basada en la documentacion o aviso de falta de informacion."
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