"""Evaluacion de recuperacion documental: Precision@k y Recall@k."""

import argparse
import sys

from servicio import cadena


CASOS_EVALUACION = [
    {
        "id": "R-01",
        "pregunta": "Cual es el plazo para hacer el denuncio?",
        "esperadas": ["manual_denuncios.md"],
    },
    {
        "id": "R-02",
        "pregunta": "Como avanza la liquidacion en el taller?",
        "esperadas": ["manual_liquidacion.md"],
    },
    {
        "id": "R-03",
        "pregunta": "Cual es el plazo del denuncio y como es la liquidacion?",
        "esperadas": ["manual_denuncios.md", "manual_liquidacion.md"],
    },
    {
        "id": "R-04",
        "pregunta": "Venden gift cards?",
        "esperadas": [],
    },
    {
        "id": "R-05",
        "pregunta": "Como se revisa la disponibilidad de repuestos?",
        "esperadas": ["manual_liquidacion.md"],
    },
]


def precision_recall_at_k(recuperadas, esperadas, k):
    top_k = recuperadas[:k]
    relevantes_set = set(esperadas)

    if not relevantes_set:
        # Caso fuera de alcance: si no se recupera nada relevante, la precision es 1.0 y recall 1.0 (o 0.0 si recupero ruido)
        precision = 1.0 if len(top_k) == 0 else 0.0
        recall = 1.0 if len(top_k) == 0 else 0.0
        return precision, recall

    aciertos = sum(1 for doc in top_k if doc in relevantes_set)
    precision = aciertos / k if k > 0 else 0.0
    recall = aciertos / len(relevantes_set)
    return precision, recall


def evaluar(k=2, umbral=0.8):
    precisions = []
    recalls = []

    print(f"Evaluacion de recuperacion (k={k})\n")
    for caso in CASOS_EVALUACION:
        _, fuentes = cadena.ejecutar(caso["pregunta"])
        p, r = precision_recall_at_k(fuentes, caso["esperadas"], k)
        precisions.append(p)
        recalls.append(r)
        print(
            f"{caso['id']} | P@{k}={p:.2f} | R@{k}={r:.2f} | "
            f"esperadas={caso['esperadas']} | obtenidas={fuentes[:k]}"
        )

    avg_p = sum(precisions) / len(precisions) if precisions else 0.0
    avg_r = sum(recalls) / len(recalls) if recalls else 0.0
    print(f"\nPromedio Precision@{k}: {avg_p:.2f}")
    print(f"Promedio Recall@{k}:    {avg_r:.2f}")
    return avg_p >= umbral and avg_r >= umbral


def main():
    parser = argparse.ArgumentParser(description="Evalua Precision@k y Recall@k.")
    parser.add_argument("--k", type=int, default=2, help="Tamano del corte top-k")
    parser.add_argument("--umbral", type=float, default=0.8, help="Umbral minimo exigido")
    args = parser.parse_args()
    ok = evaluar(k=args.k, umbral=args.umbral)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

    