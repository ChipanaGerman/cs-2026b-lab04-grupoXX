# E5. Compuerta de evaluación

La suite dorada es pequeña y cada caso representa un contrato deliberado.
Se exige 100 % de éxito funcional y 0 % de ASR para evitar que el promedio
oculte una regresión de seguridad. Son umbrales propuestos para revisión
del equipo.

La v2 con A6 residual es la demostración de regresión. El comando
`python -m evaluacion.evals.evaluar --version 2 --umbral` debe retornar 1.
El workflow toma la versión por defecto para evaluar el código de cada PR.
