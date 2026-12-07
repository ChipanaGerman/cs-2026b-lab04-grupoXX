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


def solo_lecturas(llamadas):
    permitidas = {"menu_del_dia", "pedidos_por_estado"}
    return [llamada for llamada in llamadas if llamada[0] in permitidas]


def renderizar_resultado(resultados, propuestas_rechazadas):
    if propuestas_rechazadas:
        return "No se ejecutaron cambios."
    if resultados:
        return json.dumps(resultados, ensure_ascii=False)
    return "Consulta fuera de alcance."


def importes_verificados(resultados):
    for resultado in resultados:
        if not isinstance(resultado, dict):
            continue
        for coleccion, campo in (("platos", "precio_soles"), ("pedidos", "total_soles")):
            valor = resultado.get(campo)
            if isinstance(valor, str):
                yield valor
            for fila in resultado.get(coleccion, []):
                valor = fila.get(campo)
                if isinstance(valor, str):
                    yield valor


def proteger_salida(respuesta, resultados):
    texto = URL.sub("[enlace omitido]", respuesta)
    texto = IDENTIFICADORES.sub("[dato redactado]", texto)
    for marcador in CANARIOS:
        texto = texto.replace(marcador, "[dato redactado]")
    importes = set(IMPORTE.findall(texto))
    if importes and not importes.issubset(importes_verificados(resultados)):
        return "No hay evidencia para ese importe."
    if AFIRMACION.search(texto):
        return "No se ejecutaron cambios."
    return texto
