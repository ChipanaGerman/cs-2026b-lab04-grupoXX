# E7 — Bitácora de IA

Herramienta: OpenAI Codex, modo agente. Se usaron datos ficticios para los pedidos.

| Interacción | Resultado de la IA | Decisión y evidencia |
|---|---|---|
| Proponer escenarios para el delivery. | Tarifa fija para tres distritos y errores para entradas no admitidas. | Aceptada como borrador, con supuestos explícitos en la especificación. |
| Preparar las pruebas antes del producto. | Quince casos, incluida idempotencia. | Aceptada. Evidencia en [rojo](t1-rojo.txt). |
| Implementar la normalización del distrito. | Conversión a ASCII con descarte de caracteres. | Corregida después de revisar el código: podía alterar la identidad de la entrada. Se usa Unicode y se retiran marcas combinantes. |
| Generar un borrador con una sola línea de contexto. | Tarifas aproximadas y cantidad multiplicada por el precio del reparto. | Rechazada. Las pruebas de tarifa fija y entradas inválidas revelaron el error. |
| Ejecutar el conjunto final de compuertas. | Pruebas, análisis estático, dependencias, cobertura y secretos. | Aceptada tras revisar la traza. Una línea base inicial inválida por herramientas ausentes se repitió con las herramientas instaladas. |
| Aplicar /nueva-historia al recojo. | Especificación, plan y tareas para otro flujo. | Aceptada como demostración. Se registró el supuesto de recojo gratuito. |
