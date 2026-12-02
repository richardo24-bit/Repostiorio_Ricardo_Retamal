import argparse
import sys
import urllib.error
import urllib.request
import json


def peticion_http(base_url: str, metodo: str, ruta: str, cuerpo: dict | None = None, raw_body: bytes | None = None):
    url = f"{base_url.rstrip('/')}{ruta}"
    data = raw_body
    headers = {}
    if cuerpo is not None:
        data = json.dumps(cuerpo).encode("utf-8")
        headers["Content-Type"] = "application/json"
    elif raw_body is not None:
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url=url, data=data, headers=headers, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            texto = resp.read().decode("utf-8")
            return resp.status, _parse_json(texto), texto
    except urllib.error.HTTPError as exc:
        texto = exc.read().decode("utf-8")
        return exc.code, _parse_json(texto), texto
    except urllib.error.URLError as exc:
        raise ConnectionError(f"No se pudo conectar a {base_url}: {exc.reason}") from exc


def _parse_json(texto: str):
    if not texto:
        return None
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        return None


def peticion_testclient(cliente, metodo: str, ruta: str, cuerpo: dict | None = None, raw_body: bytes | None = None):
    kwargs = {}
    if cuerpo is not None:
        kwargs["json"] = cuerpo
    elif raw_body is not None:
        kwargs["content"] = raw_body
        kwargs["headers"] = {"Content-Type": "application/json"}
    resp = cliente.request(metodo, ruta, **kwargs)
    return resp.status_code, _parse_json(resp.text), resp.text


def ejecutar_pruebas(invocar):
    casos = []

    def registrar_caso(nombre: str, ok: bool, detalle: str):
        casos.append((nombre, ok, detalle))
        marca = "PASA " if ok else "FALLA"
        print(f"{marca} {nombre} -> {detalle}")

    # 1. Salud (200)
    status, data, _ = invocar("GET", "/salud")
    registrar_caso(
        "salud_200",
        status == 200 and data == {"estado": "ok"},
        f"estado={status}, cuerpo={data}",
    )

    # 2. Consulta valida con respaldo (200)
    status, data, _ = invocar(
        "POST", "/consultas", cuerpo={"pregunta": "¿Cuál es el plazo para denunciar un siniestro?"}
    )
    ok_200_valida = (
        status == 200
        and isinstance(data, dict)
        and set(data.keys()) == {"respuesta", "fuentes"}
        and len(data["respuesta"].strip()) > 0
        and len(data["fuentes"]) >= 1
    )
    registrar_caso(
        "consulta_valida_200",
        ok_200_valida,
        f"estado={status}, fuentes={data.get('fuentes') if isinstance(data, dict) else data}",
    )

    # 3. Consulta valida con espacios en los bordes (str_strip_whitespace=True -> 200)
    status, data, _ = invocar(
        "POST", "/consultas", cuerpo={"pregunta": "   ¿Cuál es el plazo para denunciar un siniestro?   "}
    )
    registrar_caso(
        "consulta_espacios_recortados_200",
        status == 200 and isinstance(data, dict) and "respuesta" in data and "fuentes" in data,
        f"estado={status}, keys={list(data.keys()) if isinstance(data, dict) else data}",
    )

    # 4. Pregunta vacia (422 + formato comun)
    status, data, raw = invocar("POST", "/consultas", cuerpo={"pregunta": ""})
    ok_vacia = (
        status == 422
        and isinstance(data, dict)
        and data.get("codigo") == "entrada_invalida"
        and any(c.get("campo") == "pregunta" for c in (data.get("campos") or []))
        and "input" not in raw
    )
    registrar_caso("consulta_vacia_422", ok_vacia, f"estado={status}, cuerpo={data}")

    # 5. Pregunta demasiado larga (> 500 caracteres -> 422)
    pregunta_larga = "a" * 520
    status, data, raw = invocar("POST", "/consultas", cuerpo={"pregunta": pregunta_larga})
    ok_larga = (
        status == 422
        and isinstance(data, dict)
        and data.get("codigo") == "entrada_invalida"
        and "a" * 50 not in raw
    )
    registrar_caso("consulta_excede_max_422", ok_larga, f"estado={status}, codigo={data.get('codigo') if isinstance(data, dict) else data}")

    # 6. JSON mal formado (422 + campo 'cuerpo')
    status, data, _ = invocar("POST", "/consultas", raw_body=b'{"pregunta": ')
    ok_json = (
        status == 422
        and isinstance(data, dict)
        and data.get("codigo") == "entrada_invalida"
        and any(c.get("campo") == "cuerpo" for c in (data.get("campos") or []))
    )
    registrar_caso("json_invalido_422", ok_json, f"estado={status}, cuerpo={data}")

    # 7. Metodo no permitido en /consultas (405)
    status, data, _ = invocar("GET", "/consultas")
    ok_405 = (
        status == 405
        and isinstance(data, dict)
        and data.get("codigo") == "metodo_no_permitido"
    )
    registrar_caso("metodo_no_permitido_405", ok_405, f"estado={status}, cuerpo={data}")

    # 8. Siniestro existente con formato valido (200)
    status, data, _ = invocar("GET", "/siniestros/SIN-2026-001")
    ok_sin_200 = (
        status == 200
        and isinstance(data, dict)
        and data.get("siniestro_id") == "SIN-2026-001"
        and bool(data.get("estado"))
    )
    registrar_caso("siniestro_existente_200", ok_sin_200, f"estado={status}, cuerpo={data}")

    # 9. Siniestro inexistente con formato valido (404)
    status, data, _ = invocar("GET", "/siniestros/SIN-2026-999")
    ok_sin_404 = (
        status == 404
        and isinstance(data, dict)
        and data.get("codigo") == "no_encontrado"
        and "SIN-2026-999" in str(data.get("mensaje", ""))
    )
    registrar_caso("siniestro_inexistente_404", ok_sin_404, f"estado={status}, cuerpo={data}")

    # 10. Identificador de siniestro mal formado (422)
    status, data, _ = invocar("GET", "/siniestros/ABC")
    ok_sin_422 = (
        status == 422
        and isinstance(data, dict)
        and data.get("codigo") == "entrada_invalida"
        and any(c.get("campo") == "siniestro_id" for c in (data.get("campos") or []))
    )
    registrar_caso("siniestro_formato_invalido_422", ok_sin_422, f"estado={status}, cuerpo={data}")

    pasaron = sum(1 for _, ok, _ in casos if ok)
    print(f"\n{pasaron} de {len(casos)} pruebas HTTP aprobadas")
    return pasaron == len(casos)


def main():
    parser = argparse.ArgumentParser(description="Pruebas HTTP externas para el servicio FastAPI.")
    parser.add_argument("--url", default="http://127.0.0.1:8000", help="URL base del servidor")
    parser.add_argument(
        "--sin-servidor",
        action="store_true",
        help="Ejecuta con TestClient en memoria en vez de conectar a un servidor HTTP",
    )
    args = parser.parse_args()

    if args.sin_servidor:
        from fastapi.testclient import TestClient
        from servicio.main import app

        cliente = TestClient(app, raise_server_exceptions=False)
        ok = ejecutar_pruebas(
            lambda m, r, cuerpo=None, raw_body=None: peticion_testclient(
                cliente, m, r, cuerpo, raw_body
            )
        )
    else:
        try:
            ok = ejecutar_pruebas(
                lambda m, r, cuerpo=None, raw_body=None: peticion_http(
                    args.url, m, r, cuerpo, raw_body
                )
            )
        except ConnectionError as err:
            print(f"ERROR: {err}")
            print(
                "Arranca el servidor con: uvicorn servicio.main:app --reload  (o usa --sin-servidor)"
            )
            sys.exit(2)


if __name__ == "__main__":
    main()