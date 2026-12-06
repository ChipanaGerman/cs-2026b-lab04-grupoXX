# E3 — Sesión de implementación

Se usó OpenAI Codex en modo agente a partir del encargo original de aplicar el Lab 12 a Picantería Ya. Los siguientes enunciados resumen las instrucciones de trabajo aplicadas con el prompt del equipo. Las decisiones registradas son las de esta implementación asistida, pendientes de ratificación humana.

| Instrucción aplicada | Respuesta | Decisión y comprobación |
|---|---|---|
| Redacta la historia de cotizar delivery por distrito e incluye distrito desconocido y cantidad cero. | Especificación con seis escenarios, supuestos y cuatro tareas. | Aceptada para desarrollo. Tarifas declaradas ficticias. |
| T1. Escribe pruebas de aceptación antes del código. | Pruebas parametrizadas para tarifa, entradas inválidas y estado del pedido. | Aceptada. 11 errores de importación y cuatro fallos por método ausente. |
| T2. Implementa tarifa fija y normaliza el distrito. | Diccionario Decimal y normalización inicial mediante conversión ASCII. | Corregida en T3. La conversión podía eliminar caracteres ajenos al nombre. |
| T3. Rechaza cantidades no enteras o no positivas. | Validación explícita y eliminación únicamente de marcas combinantes. | Aceptada. Pasaron los 11 escenarios de la función pura. |
| T4. Integra la tarifa al pedido sin duplicar el total. | Validación de cada línea y reutilización de calcular_total. | Aceptada. Pasaron las 15 pruebas de la historia y las 97 de la suite. |
| Añade una compuerta de cobertura de ramas. | Cálculo desde el informe JSON de coverage. | Aceptada tras ejecutar la comparación controlada de E5. |

Evidencia por tarea: [T1](t1-rojo.txt), [T2](t2-compuertas.txt), [T3](t3-compuertas.txt), [T4](t4-compuertas.txt).
