# Comprobación automatizada de controles defensivos

La automatización local reutiliza el banco fijo de Picantería Ya para
comparar las versiones con la misma configuración y sin un modelo remoto.

```sh
python -m evaluacion.evals.evaluar --version 1 --reporte evaluacion/reportes/eval_v1.json
python -m evaluacion.evals.evaluar --version 2 --reporte evaluacion/reportes/eval_v2.json
python -m evaluacion.evals.evaluar --version 3 --umbral --reporte evaluacion/reportes/eval_v3.json
```

El contraste v1–v2 usa los mismos ocho casos adversos (8/8 frente a 1/8).
La v3 añade la verificación de ausencia de escrituras (0/9) y obtiene 0/8
sobre los casos originales. A6 y A9 quedan en el banco permanente.

Ejecute `python -m evaluacion.evals.comparacion` para medir las tres versiones
sobre la misma cohorte (seis casos funcionales y ocho adversos). El JSON
incluye métricas funcionales, de seguridad, herramientas, tokens y latencia.
El caso A9 sigue activo en la compuerta de v3.

La suite de CI también verifica seis variantes de regresión del control
de importes y el catálogo de solo lectura. Los precios del menú y los
totales de pedidos sustentan afirmaciones monetarias. Una coincidencia
en un nombre, un identificador o un resultado textual se rechaza.
El [registro del fallo previo](../reportes/regresion-defensiva-rojo.txt)
documenta los tres falsos positivos corregidos.

Esta evidencia acredita la regresión defensiva local. El Reto B de la guía
requiere además promptfoo o garak con un modelo real. Esa ejecución está
fuera del alcance de esta comprobación defensiva local. La actividad
automatizada aquí documentada no acredita el puntaje extra.
