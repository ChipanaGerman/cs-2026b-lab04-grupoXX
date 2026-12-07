"""Calcula acuerdo exacto, tolerancia ±1 y kappa cuadrática."""

import argparse
import csv
from collections import Counter
import json
from pathlib import Path


def comparar(a, b):
    if len(a) != len(b) or not a or any(type(x) is not int or not 1 <= x <= 5 for x in [*a, *b]):
        raise ValueError("Se requieren listas alineadas con puntajes enteros entre 1 y 5")
    n = len(a)
    diferencias = [abs(x - y) for x, y in zip(a, b)]
    observada = sum(d ** 2 for d in diferencias) / n
    esperada = sum(nx * ny * (x - y) ** 2 for x, nx in Counter(a).items()
                   for y, ny in Counter(b).items()) / n ** 2
    return {
        "n": n, "exacto": diferencias.count(0) / n,
        "mas_menos_uno": sum(d <= 1 for d in diferencias) / n,
        "kappa": 1 - observada / esperada if esperada else None,
    }


def leer(ruta):
    puntajes = {}
    with ruta.open(encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            identificador = fila["id"].strip()
            valor = fila["puntaje"].strip()
            if not identificador or identificador in puntajes or valor not in {"1", "2", "3", "4", "5"}:
                raise ValueError(f"{ruta}: falta un puntaje válido o el ID está duplicado ({identificador})")
            puntajes[identificador] = int(valor)
    return puntajes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivos", type=Path, nargs=3, metavar="CSV")
    args = parser.parse_args()
    try:
        juez, uno, dos = map(leer, args.archivos)
        if len(juez) < 10 or juez.keys() != uno.keys() or juez.keys() != dos.keys():
            raise ValueError("Los tres archivos deben contener los mismos diez o más IDs")
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))

    resultado = {}
    for etiqueta, izquierda, derecha in (
        ("juez_humano_1", juez, uno), ("juez_humano_2", juez, dos), ("humano_1_humano_2", uno, dos)
    ):
        resultado[etiqueta] = comparar(list(izquierda.values()), [derecha[id_] for id_ in izquierda])
        resultado[etiqueta]["desacuerdos"] = [
            {"id": id_, "izquierda": valor, "derecha": derecha[id_]}
            for id_, valor in izquierda.items() if valor != derecha[id_]
        ]
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
