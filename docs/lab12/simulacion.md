# Lab 12 — Simulación de E4 y E6

Demostración preparada con Codex a partir del commit `3eea9bd21e3c0e107124c6707a84f91e604157cb` del PR #17. Las ejecuciones técnicas descritas se hicieron en la nube. El comentario de ejemplo y las seis filas del CSV son simulados y carecen de atribución a integrantes del equipo.

## E4 — Revisión técnica y ejemplo de comentario

| Comprobación | Resultado observado |
|---|---|
| Dos platos de S/20 en Cercado, con dos cotizaciones consecutivas | Total de S/45.50 en ambas consultas y un cargo de S/5.50 |
| Distrito inválido, pedido vacío o cantidad inválida | Se rechaza la cotización y se conservan el cargo previo de S/2.00 y el total previo de S/42.00 |
| Normalización del distrito | Las variantes de acentos, mayúsculas y espacios cubiertas por las pruebas conservan la tarifa esperada |
| Verificación local | 8/8 compuertas, 15 pruebas de aceptación dentro de las 97 pruebas de la suite por defecto |

Se contrastaron la [especificación](../../specs/hu-delivery/spec.md), el [cálculo](../../src/pedidos/delivery.py), su [integración](../../src/pedidos/dominio.py) y las [pruebas](../../tests/test_hu_delivery.py). El pedido valida las cantidades y el distrito antes de asignar el cargo. Recalcular el total suma el cargo a los subtotales de las líneas. La revisión asistida anterior documentó un problema en la normalización ASCII de una versión anterior. En el commit revisado, las pruebas para las variantes de escritura pasaron.

> **Ejemplo simulado de comentario de revisión.** Comprobé que dos platos de S/20 en Cercado mantengan un total de S/45.50 al repetir la cotización. Verifiqué que un distrito o una cantidad inválidos conserven el cargo y el total previos. La cobertura de las variantes de escritura coincide con la revisión asistida. Resultado del ejemplo: recomendar aprobación técnica para los escenarios verificados.

## E6 — Demostración y cálculo de ejemplo

Codex implementó T-A y T-B en dos copias temporales del mismo commit. En cada copia se ejecutaron primero las tres pruebas, que fallaron al importar el módulo aún sin implementar. Después de implementar las funciones, cada ejercicio pasó sus tres pruebas y las ocho compuertas con `--ramas`.

- **T-A:** dos unidades, una unidad y rechazo de cantidad cero. Se reutilizó el validador del módulo de delivery.
- **T-B:** descuento en el umbral de S/30, subtotal inferior al umbral y rechazo de subtotal negativo. El umbral se interpretó como inclusivo.

El [CSV simulado](experimento-simulado.csv) contiene ejemplos ficticios de minutos, iteraciones, compuertas, defectos y comprensión. Las etiquetas de condición ilustran la asignación del protocolo. Ambas demostraciones técnicas fueron implementadas con IA.

| Participante simulado | Minutos con IA | Minutos sin IA | Diferencia con IA menos sin IA |
|---|---:|---:|---:|
| A | 9 | 13 | −4 |
| B | 10 | 12 | −2 |
| C | 11 | 14 | −3 |
| **Mediana** | | | **−3** |

En las filas simuladas, pasaron las ocho compuertas en el primer intento en 2 de 3 rondas con IA y 1 de 3 sin IA. Se anotaron 1 y 2 defectos, respectivamente. Estas cifras muestran cómo aplicar el cálculo del protocolo. El efecto sobre la productividad del equipo requiere mediciones.

## Estado de la entrega

La simulación documenta el procedimiento de revisión y el análisis de una muestra ficticia. El [registro de la revisión del PR](revision-pr.md) y el [CSV del equipo](experimento.csv) conservan su estado. La publicación de una versión final requiere una decisión del equipo sobre el PR y la etiqueta.
