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
- Estado: Leonardo reportó dos rondas. Faltan cuatro mediciones y la evidencia de las ocho compuertas del protocolo para las rondas reportadas.

## Resultados reportados por Leonardo

Los conteos del CSV corresponden a las tres comprobaciones reportadas (lint, pruebas unitarias y build). T-A pasó 3/3 al primer intento. Para T-B se registró 1/3 al interpretar los dos fallos reportados (lint y una prueba) como los únicos del primer intento. Leonardo indicó que corrigió ambos en el segundo intento. Estos conteos aún requieren contraste con la salida de las ocho compuertas del protocolo.

En T-A, la revisión cruzada encontró un caso de valores nulos sin validar en un parámetro opcional. En T-B encontró un manejo incompleto de excepción y una variable sin usar. Leonardo indicó que puede explicar el código de ambas rondas.

La diferencia de tiempo reportada por Leonardo es 38 − 64 = −26 minutos (con IA menos sin IA). La mediana del equipo queda pendiente.
