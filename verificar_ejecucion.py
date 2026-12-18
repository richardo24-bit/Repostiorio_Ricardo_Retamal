"""Verifica la ejecucion end-to-end del servicio levantado en Docker.

Uso:
    python verificar_ejecucion.py
Se ejecuta desde la raiz del repositorio con docker compose arriba.
"""
import json
import sys
import textwrap
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8000"


def pedir(metodo, ruta, cuerpo=None):
    datos = json.dumps(cuerpo).encode("utf-8") if cuerpo else None
    pedido = urllib.request.Request(
        BASE + ruta,
        data=datos,
        method=metodo,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(pedido, timeout=5) as r:
            return r.status, r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8")


def comprobar(nombre, metodo, ruta, estado_esperado, contiene, cuerpo=None):
    try:
        estado, texto = pedir(metodo, ruta, cuerpo)
    except OSError as e:
        return False, f"no respondio ({e})"
    if estado != estado_esperado:
        return False, f"estado {estado} y se esperaba {estado_esperado}"
    for clave in contiene:
        if clave not in texto:
            return False, f"la respuesta no contiene {clave!r}"
    return True, f"estado {estado}"


def main():
    pruebas = [
        ("EJE-1", "salud", "GET", "/salud", 200, ['"estado":"ok"'], None),
        (
            "EJE-2",
            "consulta con fuente",
            "POST",
            "/consultas",
            200,
            ["manual.pdf"],
            {"pregunta": "Cual es el plazo para devolver?"},
        ),
        (
            "EJE-3",
            "siniestro existente",
            "GET",
            "/siniestros/SIN-2026-001",
            200,
            ["SIN-2026-001"],
            None,
        ),
        (
            "EJE-4",
            "error uniforme 404",
            "GET",
            "/siniestros/SIN-9999-999",
            404,
            ['"codigo":"no_encontrado"'],
            None,
        ),
    ]
    cumplidas = 0
    for id_, nombre, metodo, ruta, estado, contiene, cuerpo in pruebas:
        ok, evidencia = comprobar(nombre, metodo, ruta, estado, contiene, cuerpo)
        cumplidas += ok
        marca = "PASA " if ok else "FALLA"
        linea = f"{marca} {id_} {nombre} -> {evidencia}"
        print(textwrap.fill(linea, 70, subsequent_indent="      "))
    total = len(pruebas)
    print(f"\n{cumplidas} de {total} comprobaciones cumplidas")
    return 0 if cumplidas == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
