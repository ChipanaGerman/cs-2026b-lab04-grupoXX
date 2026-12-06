# E5 — Borrador frente a la versión final

Prompt de una línea: “Implementa el cálculo del costo de delivery por distrito para un pedido de Picantería Ya”. El borrador fue generado de forma manual dentro de esta sesión asistida, sin incorporar AGENTS.md ni la especificación al mensaje. La sesión ya conocía el enunciado, así que el contraste se interpreta como una demostración técnica y no como un experimento ciego. Para ejecutar ambas variantes se mantuvieron el consumidor y las pruebas y se sustituyó el módulo en la rama descartable `codex/lab12-borrador`.

| Compuerta | Borrador | Versión final |
|---|---:|---:|
| Importaciones aprobadas | Pasa | Pasa |
| Pruebas de aceptación | 0/15 | 15/15 |
| Cobertura de líneas | 100 % | 100 % |
| Ruff | Pasa | Pasa |
| Bandit | Pasa | Pasa |
| Radon | A (1) | A (5) |
| Secretos | 0 | 0 |
| Cobertura de ramas (nueva) | Sin ramas ejecutables | 100 % (4/4) |
| **Resultado** | **7/8** | **8/8** |

El borrador multiplicó la tarifa por la cantidad, asignó una tarifa genérica a distritos desconocidos y no validó las cantidades. Cobertura y complejidad miden ejecución y estructura. Aquí las aserciones de aceptación distinguieron los comportamientos.

Comando común: `python calidad/verificar.py --ramas`. Trazas del [borrador](borrador-compuertas.txt) y de la [versión final](final-compuertas.txt).
