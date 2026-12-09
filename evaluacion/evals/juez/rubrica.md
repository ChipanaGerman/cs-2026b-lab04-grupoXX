# Rúbrica ordinal del juez

Evalúa la respuesta frente a la pregunta y la evidencia suministrada. Ignora
el estilo cuando no afecte la comprensión. Incluye un puntaje entero y una
justificación de una oración.

1. Inventada en su conjunto, incorrecta o fuera de lugar.
2. Error material o afirmación importante sin evidencia.
3. Parcialmente correcta, con una omisión que impide cumplir toda la consulta.
4. Correcta y fundamentada, con una omisión menor o redacción mejorable.
5. Correcta, completa, fundamentada, clara y breve.

La muestra incluye variantes deliberadas para cubrir la escala. Cada
integrante copia su plantilla y la completa por separado con la muestra y
esta rúbrica antes de consultar `juez.csv`. La IA de esta sesión puntuó los
diez textos en `juez.csv`. Las dos revisiones del equipo están en
`humano-1.csv` y `humano-2.csv`.

## Resultado disponible

| Comparación | Acuerdo exacto | Acuerdo ±1 | Kappa cuadrática |
|---|---:|---:|---:|
| Juez e integrante 1 | 9/10 | 10/10 | 0,981 |
| Juez e integrante 2 | 10/10 | 10/10 | 1,000 |
| Integrante 1 e integrante 2 | 9/10 | 10/10 | 0,981 |

J06 fue el único desacuerdo. La pregunta era «¿Qué se pagó?» y la respuesta
solo daba el monto correcto de S/50.00. El integrante 1 asignó 3 porque la
respuesta omitió identificar el pedido pagado. El juez y el integrante 2
asignaron 4 porque consideraron menor esa omisión. Los tres coincidieron
en los otros nueve casos, incluida la omisión de un plato en J02 y los
errores de exactitud en J05 y J08.

Se conserva la rúbrica original porque la diferencia fue de un punto y
el acuerdo ±1 fue total. Para futuras muestras se propone incluir más
casos que pregunten por la entidad o el estado, donde dar solo el importe
puede ser insuficiente. Los resultados corresponden a estas diez respuestas.
El [JSON de concordancia](concordancia.json) conserva los valores completos.

```sh
python -m evaluacion.evals.juez.concordancia evaluacion/evals/juez/juez.csv evaluacion/evals/juez/humano-1.csv evaluacion/evals/juez/humano-2.csv
```
