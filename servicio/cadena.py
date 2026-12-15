from servicio.contratos import Fragmento, exigir

MANUAL = [
    {
        "fuente": "manual_denuncios.md",
        "palabras": ("denunci", "denuncio", "plazo", "declarar", "siniestro"),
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


def recuperar(pregunta):
    """Devuelve los fragmentos del manual que sirven a la pregunta."""
    consulta = pregunta.lower()
    return [
        {"fuente": e["fuente"], "texto": e["texto"]}
        for e in MANUAL
        if any(palabra in consulta for palabra in e["palabras"])
    ]


def construir_prompt(pregunta, fragmentos):
    """Arma el texto que se le entrega al modelo."""
    contexto = "\n".join(f"- {f['texto']}" for f in fragmentos)
    return (
        "Responde solo con el contexto. Si no alcanza, dilo.\n"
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
    fragmentos = recuperar(pregunta)
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    return empaquetar(texto, fragmentos)

def ejecutar(pregunta, modelo=None):
    modelo = modelo or ModeloSimulado()
    fragmentos = recuperar(pregunta)
    exigir(list[Fragmento], fragmentos, "recuperar")
    prompt = construir_prompt(pregunta, fragmentos)
    texto = modelo.generar(prompt)
    exigir(str, texto, "generar")
    return empaquetar(texto, fragmentos)