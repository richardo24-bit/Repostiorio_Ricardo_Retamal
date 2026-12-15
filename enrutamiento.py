from langchain_core.runnables import Runnable, RunnableBranch, RunnableLambda


def _a_texto(salida):
    if hasattr(salida, "content"):
        return str(salida.content)
    return str(salida)


def _llamar_rama(rama, entrada):
    if isinstance(rama, Runnable):
        return rama.invoke(entrada)
    if callable(rama):
        return rama(entrada)
    return rama


def construir_paso_clasificacion(modelo):
    """Clasifica la entrada y normaliza la salida con .strip().lower()."""

    def _clasificar(entrada):
        crudo = _llamar_rama(modelo, entrada)
        return _a_texto(crudo).strip().lower()

    return RunnableLambda(_clasificar)


def construir_cadena_queja_segura(cadena_queja=None, fallback=None):
    """Envuelve la rama de quejas con respaldo ante error."""
    rama_queja = cadena_queja or (lambda x: "respuesta empática de queja")
    rama_fallback = fallback or (
        lambda x: "Nuestro equipo revisará tu queja a la brevedad."
    )

    def _ejecutar_segura(entrada):
        try:
            return _llamar_rama(rama_queja, entrada)
        except Exception:
            return _llamar_rama(rama_fallback, entrada)

    return RunnableLambda(_ejecutar_segura)


def procesar_mensaje_seguro(
    cadena_o_entrada,
    mensaje=None,
    *,
    paso_clasificacion=None,
    cadena_queja=None,
    cadena_pregunta=None,
    fallback=None,
):
    """Ejecuta una cadena o flujo de forma segura sin propagar excepciones."""
    respuesta_segura = (
        fallback
        if fallback is not None
        else "No pudimos procesar tu mensaje en este momento; nuestro equipo lo revisará a la brevedad."
    )
    try:
        if isinstance(cadena_o_entrada, Runnable) or (
            callable(cadena_o_entrada) and not isinstance(cadena_o_entrada, dict)
        ):
            payload = (
                mensaje
                if isinstance(mensaje, dict)
                else {"mensaje": mensaje if mensaje is not None else ""}
            )
            return _llamar_rama(cadena_o_entrada, payload)

        texto_mensaje = (
            cadena_o_entrada["mensaje"]
            if isinstance(cadena_o_entrada, dict) and "mensaje" in cadena_o_entrada
            else cadena_o_entrada
        )
        if not texto_mensaje or not str(texto_mensaje).strip():
            return _llamar_rama(respuesta_segura, cadena_o_entrada)

        payload = (
            cadena_o_entrada
            if isinstance(cadena_o_entrada, dict)
            else {"mensaje": str(texto_mensaje)}
        )
        if paso_clasificacion is not None:
            cadena = construir_cadena_con_enrutamiento(
                paso_clasificacion=paso_clasificacion,
                cadena_queja=cadena_queja,
                cadena_pregunta=cadena_pregunta,
            )
            return _llamar_rama(cadena, payload)
        if cadena_pregunta is not None:
            return _llamar_rama(cadena_pregunta, payload)
        if cadena_queja is not None:
            return _llamar_rama(cadena_queja, payload)
        return payload
    except Exception:
        if callable(respuesta_segura) or isinstance(respuesta_segura, Runnable):
            return _llamar_rama(respuesta_segura, mensaje if mensaje is not None else cadena_o_entrada)
        return str(respuesta_segura)

def construir_cadena_con_enrutamiento(
    paso_clasificacion,
    cadena_queja=None,
    cadena_pregunta=None,
):
    """Deriva la entrada hacia cadena_queja si clasifica como 'queja', o a cadena_pregunta."""
    rama_queja = cadena_queja or (lambda x: x)
    rama_pregunta = cadena_pregunta or (lambda x: x)

    def _evaluar_queja(entrada):
        categoria = _llamar_rama(paso_clasificacion, entrada)
        return _a_texto(categoria).strip().lower() == "queja"

    return RunnableBranch(
        (_evaluar_queja, RunnableLambda(lambda x: _llamar_rama(rama_queja, x))),
        RunnableLambda(lambda x: _llamar_rama(rama_pregunta, x)),
    )
