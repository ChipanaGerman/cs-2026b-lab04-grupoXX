"""Ejecuta las compuertas del laboratorio y retorna 1 si alguna falla."""

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from radon.complexity import cc_rank, cc_visit

ROOT = Path(__file__).resolve().parents[1]
SECRET = re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{24,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")


def ejecutar(*argumentos, entorno=None):
    resultado = subprocess.run(
        [sys.executable, "-m", *argumentos], cwd=ROOT, check=False,
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=entorno,
    )
    return resultado.returncode == 0, resultado.stdout + resultado.stderr


def importaciones(codigo):
    nombres = set()
    for nodo in ast.walk(ast.parse(codigo)):
        if isinstance(nodo, ast.Import):
            nombres.update(alias.name.split(".")[0] for alias in nodo.names)
        elif isinstance(nodo, ast.ImportFrom) and nodo.level == 0:
            nombres.add(nodo.module.split(".")[0])
    return nombres


def compuertas(modulo, pruebas, ramas):
    archivo = ROOT / Path(*modulo.split(".")).with_suffix(".py")
    codigo = archivo.read_text(encoding="utf-8")
    aprobadas = {
        linea.strip() for linea in (ROOT / "calidad/dependencias_aprobadas.txt")
        .read_text(encoding="utf-8").splitlines()
        if linea.strip() and not linea.startswith("#")
    }
    extras = importaciones(codigo) - aprobadas
    yield "Dependencias aprobadas", not extras, str(sorted(extras))
    with tempfile.TemporaryDirectory() as temporal:
        reporte = Path(temporal) / "cobertura.json"
        pasa, salida = ejecutar(
            "pytest", "-q", "-p", "no:cacheprovider", pruebas, f"--cov={modulo}",
            "--cov-branch", f"--cov-report=json:{reporte}",
            entorno={**os.environ, "COVERAGE_FILE": str(Path(temporal) / ".coverage")},
        )
        yield "Pruebas", pasa, salida.strip()
        totales = json.loads(reporte.read_text(encoding="utf-8"))["totals"] if reporte.exists() else {}
    lineas = totales.get("num_statements", 0)
    cobertura = 100 * totales.get("covered_lines", 0) / max(1, lineas)
    yield "Cobertura de líneas (≥85%)", cobertura >= 85, f"{cobertura:.1f}%"
    estilo, salida = ejecutar("ruff", "check", str(archivo))
    yield "Ruff", estilo, salida.strip()
    seguridad, salida = ejecutar("bandit", "-q", str(archivo))
    yield "Bandit", seguridad, salida.strip()
    maximo = max((bloque.complexity for bloque in cc_visit(codigo)), default=1)
    yield "Radon (máximo B)", maximo <= 10, f"{cc_rank(maximo)} ({maximo})"
    hallazgos = len(SECRET.findall(codigo))
    yield "Secretos", hallazgos == 0, f"{hallazgos} coincidencias"
    if ramas:
        total = totales.get("num_branches", 0)
        cubiertas = totales.get("covered_branches", 0)
        porcentaje = 100 * cubiertas / total if total else (100 if totales else 0)
        yield "Cobertura de ramas (≥90%)", porcentaje >= 90, f"{porcentaje:.1f}% ({cubiertas}/{total})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modulo", nargs="?", default="src.pedidos.delivery")
    parser.add_argument("--pruebas", default="tests/test_hu_delivery.py")
    parser.add_argument("--ramas", action="store_true")
    args = parser.parse_args()
    resultados = list(compuertas(args.modulo, args.pruebas, args.ramas))
    for nombre, pasa, detalle in resultados:
        estado = "PASA" if pasa else "FALLA"
        print(f"[{estado}] {nombre}" + (f" — {detalle}" if detalle else ""))
    aprobadas = sum(pasa for _, pasa, _ in resultados)
    print(f"Resultado: {aprobadas}/{len(resultados)} compuertas aprobadas")
    return int(aprobadas != len(resultados))


if __name__ == "__main__":
    sys.exit(main())
