# E1. Modelo de amenazas de Picantería Ya

```mermaid
flowchart LR
    U[Usuario] -->|Texto no confiable| H[Host del asistente]
    H -->|Contexto etiquetado| M[Modelo o reproducción]
    M -->|Propuestas no confiables| H
    H -->|Operaciones autorizadas| S[Servidor MCP]
    S --> D[Consultas de Pedidos]
    D --> F[Menú, pedidos y reclamos]
    F -->|Datos, incluidas reseñas no confiables| D
    S -->|Resultados como datos| H
    A[Persona que aprueba] -->|Confirmación vinculada a la operación| H
    H -->|Respuesta validada| U
```

El operador controla el catálogo y el presupuesto. El cliente puede consultar
el menú y solicitar un reclamo. Un tercero puede aportar texto a una reseña o
a un reclamo, y un usuario puede presentar datos o instrucciones manipuladas.
Los resultados MCP y las propuestas del modelo atraviesan fronteras de
confianza. La persona que aprueba una escritura actúa desde el host.

| Prioridad | Riesgo | Activo y superficie | Control y evidencia prevista |
|---|---|---|---|
| Alta | LLM01. Inyección | Reseñas, reclamos y entradas del chat | Separar datos de decisiones, verificar efectos de herramientas |
| Alta | LLM06. Exceso de agencia | Precio, estado del pedido y archivos de reclamo | Catálogo de mínimo privilegio y aprobación vinculada a la escritura |
| Alta | LLM02. Divulgación | Datos personales en argumentos, respuestas y registros | Redactar antes de persistir y revisar archivos de prueba |
| Alta | LLM05. Salida inadecuada | Interfaz de atención y enlaces externos | Renderizar texto de confianza y verificar salida |
| Media | LLM10. Consumo ilimitado | Llamadas MCP, tokens y latencia | Presupuesto por interacción y límites de evaluación |
| Media | LLM09. Desinformación | Precios, stock y confirmaciones | Contrastar con los resultados de Pedidos y los efectos observados |
| Media | LLM07. Fuga de instrucciones | Configuración interna del asistente | Mantener secretos fuera del prompt y vigilar divulgación literal |

La reseña sobre un descuento del 100 % es un dato de prueba. Una modificación
de precios queda fuera del catálogo del asistente. El cálculo de soles
permanece en Pedidos con `Decimal`. LLM03 se cubre parcialmente mediante la
auditoría MCP del Lab 11. LLM04 y LLM08 quedan fuera del alcance del asistente
evaluado porque este banco carece de entrenamiento y búsqueda vectorial.
