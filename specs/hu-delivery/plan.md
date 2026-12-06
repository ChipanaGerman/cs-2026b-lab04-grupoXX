# Plan técnico

Implementar una regla pura en `src/pedidos/delivery.py` con un catálogo fijo, normalización Unicode y errores de dominio expresados como ValueError. Usar Decimal. Exponer la operación mediante `Pedido.cotizar_delivery()`, guardando el cargo solo tras la validación y reutilizando `Pedido.calcular_total()`. Conservar los puntos de entrada de pago y la representación de pedidos anteriores. Ninguna nueva dependencia de ejecución.
