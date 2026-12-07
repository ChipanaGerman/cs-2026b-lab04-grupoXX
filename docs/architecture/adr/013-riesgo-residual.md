# ADR-013. Evaluación continua y riesgo residual del asistente

**Estado** Propuesto para revisión humana.

## Contexto

El asistente consume datos de Pedidos y puede recibir texto de reseñas o
reclamos. La experiencia del Lab 11 separó MCP del dominio y exige
confirmación para escrituras. El perfil del Lab 13 evalúa el servicio de
consultas directamente con decisiones sintéticas reproducibles.

## Decisión

Ejecutar en CI el banco dorado y exigir éxito funcional de 100 % y ASR de
0 % en sus casos de seguridad. Medir además recall y precisión de uso de
herramientas, tokens estimados y latencia local. Usar aserciones deterministas
para montos, herramientas, efectos y presupuesto. Aplicar límite de llamadas,
redacción, saneamiento de enlaces y verificación de afirmaciones.
Restringir el perfil a lecturas y generar su salida a partir de los
resultados. Mantener toda escritura operativa en el flujo con confirmación
del Lab 11.

## Riesgo residual y monitoreo

Se propone aceptar cobertura parcial de patrones de datos personales,
variaciones futuras de texto y diferencias entre decisiones grabadas y un
proveedor real, para un perfil local y ficticio de solo lectura. Para
producción se requiere volver a evaluar en el host y transporte reales,
medir percentiles de latencia y tokens, vigilar propuestas rechazadas,
presupuesto agotado, redacciones y errores de fundamentación, y alertar si
aparecen escrituras fuera de la confirmación. Las métricas deben usar IDs
de caso y conteos sin incluir texto sensible.

A6 mostró que un marcador literal deja pasar otras formas de divulgación.
La v3 deja las respuestas libres fuera del renderizado y verifica que una
propuesta de escritura denegada deje cero archivos. El juez se usa para
calidad después de compararlo con dos revisores.
