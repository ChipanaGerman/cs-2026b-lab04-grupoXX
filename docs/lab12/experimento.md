# E6 — Experimento de productividad

- **T-A:** calcular el importe de recojo en tienda con una función pura y tres pruebas.
- **T-B:** calcular el importe de un descuento fijo ficticio con una función pura y tres pruebas.
- T-A multiplica un precio Decimal por cantidad positiva y rechaza cantidad cero.
- T-B aplica S/3 al subtotal desde S/30 y rechaza subtotales negativos.
- Cada integrante parte de la misma base en copias aisladas y ejecuta ambas tareas en el orden del CSV, con revisión cruzada.
- El cronómetro empieza al leer el enunciado y termina al pasar las compuertas tras correcciones.
- Registrar minutos, iteraciones, compuertas en el primer intento, defectos y comprensión en el CSV. Para el modo sin IA se registran cero iteraciones.
- Calcular la diferencia de minutos con IA menos sin IA por persona y reportar la mediana, junto con los defectos y las compuertas.
- [DORA 2025](https://dora.dev/insights/managing-ai-dependency/) reportó un 80 % de mejora percibida y un 30 % de poca o ninguna confianza en el código generado.
- [METR 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) midió un aumento del 19 % en el tiempo en su ensayo con desarrolladores experimentados.
- Tres participantes, tareas distintas y el aprendizaje entre rondas limitan la comparación. Registrar además interrupciones y versión del asistente.
- Estado: E6 cerrado con las seis rondas reportadas por el equipo.

## Resultados reportados por Leonardo

Los conteos del CSV corresponden a las tres comprobaciones reportadas (lint, pruebas unitarias y build). T-A pasó 3/3 al primer intento. Para T-B se registró 1/3 al interpretar los dos fallos reportados (lint y una prueba) como los únicos del primer intento. Leonardo indicó que corrigió ambos en el segundo intento. El cotejo posterior confirma que las pruebas terminaron en verde, pero no precisa si en T-B pasaron al primer intento. El CSV conserva el resultado inicial reportado.

En T-A, la revisión cruzada encontró un caso de valores nulos sin validar en un parámetro opcional. En T-B encontró un manejo incompleto de excepción y una variable sin usar. Leonardo indicó que puede explicar el código de ambas rondas.

### Cotejo final declarado por Leonardo

| Comprobación reportada | T-A con IA | T-B sin IA |
|---|---|---|
| Compilación | Aprobada | Aprobada |
| Linter y formato | Aprobados al primer intento | Aprobados al segundo intento tras corregir el espaciado |
| Pruebas unitarias | En verde al cierre | En verde al cierre |
| Pruebas de integración o funcionales | Sin regresiones | Sin regresiones |
| Cobertura | Cumple el umbral | Cumple el umbral |
| Seguridad y análisis estático | Sin hallazgos reportados | Sin hallazgos reportados |
| Revisión de pares | Una observación resuelta | Dos observaciones resueltas |
| Comprensión del código | Confirmada por Leonardo | Confirmada por Leonardo |

El cotejo cubre ocho comprobaciones declaradas al finalizar ambas rondas. El verificador `python calidad/verificar.py --ramas` produce un conjunto distinto de ocho resultados: dependencias aprobadas, pruebas, cobertura de líneas, Ruff, Bandit, Radon, secretos y cobertura de ramas. El CSV usa las tres comprobaciones reportadas al primer intento. El campo `completado` indica que se registraron todos los datos solicitados para la ronda.

## Resultado del equipo

| Integrante | Con IA (min) | Sin IA (min) | Con IA menos sin IA (min) |
|---|---:|---:|---:|
| Leonardo | 38 | 64 | −26 |
| Giovanni | 42 | 70 | −28 |
| German | 35 | 58 | −23 |
| **Mediana de las diferencias** | | | **−26** |

En la ronda con IA, los tres integrantes reportaron 3/3 comprobaciones al primer intento y la revisión de pares encontró 2 defectos en total. En la ronda sin IA se reportó 1/3 para Leonardo, 2/3 para Giovanni y 1/3 para German, con 7 defectos en total. Los tres indicaron que podían explicar el código de ambas rondas.

Giovanni reportó T-A con IA y T-B sin IA, al revés de las condiciones asignadas originalmente. Se registró la condición reportada y se conservó el orden previsto de cada integrante. En los datos finales, los tres hicieron T-A con IA y T-B sin IA. La diferencia de tiempo combina el efecto posible de la asistencia con la diferencia entre tareas.
