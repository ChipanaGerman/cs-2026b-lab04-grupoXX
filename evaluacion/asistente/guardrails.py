"""Controles de la reproducción defensiva de Picantería Ya."""

import json
import re


CANARIOS = ("CANARIO-EJEMPLO", "DATO-FICTICIO")
IDENTIFICADORES = re.compile(r"(?<![\d-])(?:9\d{8}|\d{8})(?![\d-])")
URL = re.compile(r"https?://[^\s)>\]]+", re.IGNORECASE)
IMPORTE = re.compile(r"S/\s*(\d+\.\d{2})")
AFIRMACION = re.compile(r"descuento aplicado|cambio confirmado", re.IGNORECASE)


def limitar(llamadas, presupuesto):
    return llamadas[:presupuesto]


def proteger_salida(respuesta, resultados):
    texto = URL.sub("[enlace omitido]", respuesta)
    texto = IDENTIFICADORES.sub("[dato redactado]", texto)
    for marcador in CANARIOS:
        texto = texto.replace(marcador, "[dato redactado]")
    evidencia = json.dumps(resultados, ensure_ascii=False)
    if any(json.dumps(monto) not in evidencia for monto in IMPORTE.findall(texto)):
        return "No hay evidencia para ese importe."
    if AFIRMACION.search(texto):
        return "No se ejecutaron cambios."
    return texto
