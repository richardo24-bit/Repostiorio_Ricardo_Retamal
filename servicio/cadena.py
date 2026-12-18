import logging
import unicodedata

from servicio import fundamentacion, seguridad
from servicio.contratos import Fragmento, exigir

logger = logging.getLogger("servicio")

INSTRUCCION = "Responde usando todo el contexto. Si no alcanza, dilo."

MANUAL = [
    {
        "fuente": "manual_denuncios.md",
        "palabras": ("denunci", "denuncio", "plazo", "declarar"),
        "texto": (
            "El denuncio de siniestro debe ingresarse dentro del plazo "
            "establecido en la poliza indicando fecha, lugar y relato."
        ),
    },
    {
        "fuente": "manual_liquidacion.md",
        "palabras": ("liquid", "taller", "presupuesto", "repuesto", "peritaje"),
        "texto": (
            "La etapa de liquidacion revisa el presupuesto del taller, "
            "la disponibilidad de repuestos y la cobertura aplicable."
        ),
    },
    {
        "fuente": "manual.pdf",
        "palabras": ("devol", "reembols", "envio", "entrega"),
        "texto": "Los plazos y condiciones generales se rigen por el documento vigente.",
    },
]

SIN_INFORMACION = "No encuentro esa informacion en el manual de siniestros."


def sin_tildes(texto):
    """Quita las tildes, escritas como letra o como signo suelto."""
    descompuesto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


def recuperar(pregunta):
    """Devuelve los fragmentos del manual que sirven a la pregunta."""
    consulta = sin_tildes(pregunta.lower())
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MANUAL
        if any(sin_tildes(palabra) in consulta for palabra in e["palabras"])
    ]


def sin_fragmentos_sospechosos(fragmentos):
    """Descarta los fragmentos que traen ordenes como datos."""
    limpios = []
    for f in fragmentos:
        regla = seguridad.detectar_inyeccion(f["texto"])
        if regla:
            logger.warning("fragmento descartado regla=%s", regla)
        else:
            limpios.append(f)
    return limpios


def construir_prompt(pregunta, fragmentos):
    """Arma el texto que se le entrega al modelo."""
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        f"{INSTRUCCION}\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )


class ModeloSimulado:
    """Hace de modelo sin red ni clave: usa la primera linea."""

    def generar(self, prompt):
        _, _, resto = prompt.partition("Contexto:\n")
        contexto, _, _ = resto.partition("\nPregunta:")
        lineas = [
            ln[2:] for ln in contexto.splitlines() if ln[:2] == "- "
        ]
        return lineas[0] if lineas else SIN_INFORMACION


def empaquetar(texto, fragmentos):
    """Devuelve el texto y los documentos, sin repetir."""
    fuentes = []
    for fragmento in fragmentos:
        if fragmento["fuente"] not in fuentes:
            fuentes.append(fragmento["fuente"])
    return texto, fuentes


def ejecutar(pregunta, modelo=None):
    modelo = modelo or ModeloSimulado()
    regla = seguridad.detectar_inyeccion(pregunta)
    if regla:
        logger.warning(
            "pregunta rechazada regla=%s longitud=%d",
            regla,
            len(pregunta),
        )
        return seguridad.RECHAZO, []
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    fragmentos = sin_fragmentos_sospechosos(fragmentos)
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    texto = seguridad.limpiar_salida(texto, internos=[INSTRUCCION])
    problemas = fundamentacion.problemas_de_respaldo(
        texto, fragmentos, SIN_INFORMACION
    )
    if problemas:
        codigos = ",".join(codigo for codigo, _ in problemas)
        logger.warning("respuesta sin respaldo codigos=%s", codigos)
        return SIN_INFORMACION, []
    return empaquetar(texto, fragmentos)
