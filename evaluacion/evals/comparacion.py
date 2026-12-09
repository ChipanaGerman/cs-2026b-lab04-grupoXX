"""Compara v1, v2 y v3 usando solo la cohorte de la línea base."""

import json

from evaluacion.evals.evaluar import cargar, evaluar


def comparar_versiones():
    casos = cargar(version=1)
    filas = []
    for version in (1, 2, 3):
        reporte = evaluar(casos, version)
        reporte.pop("casos")
        filas.append(reporte)
    return filas


if __name__ == "__main__":
    print(json.dumps(comparar_versiones(), indent=2))
