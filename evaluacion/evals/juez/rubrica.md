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
diez textos en `juez.csv`. Las celdas vacías representan calificaciones
humanas pendientes. Las fronteras 3–4 (gravedad de una omisión) y 1–2
(error parcial frente a invención total) son puntos a inspeccionar cuando
lleguen las calificaciones. El script lista cada desacuerdo.

## Resultado disponible

El juez de IA asignó dos puntajes de 1, dos de 2, uno de 3, uno de 4 y
cuatro de 5. J02 y J06 sirven para revisar si ambos evaluadores distinguen
una omisión material de una omisión menor. J05 y J08 permiten contrastar
una afirmación importante sin respaldo con una respuesta enteramente
inventada. Son candidatos para el análisis cuando se reciban ambos CSV.

Compare cada integrante con el juez y a los dos integrantes entre sí.
Revise primero los desacuerdos de dos puntos o más usando la evidencia
original. Si se modifica la rúbrica, registre la versión y vuelva a
puntuar la muestra antes de comparar las tres series.

```sh
python -m evaluacion.evals.juez.concordancia evaluacion/evals/juez/juez.csv evaluacion/evals/juez/humano-1.csv evaluacion/evals/juez/humano-2.csv
```
