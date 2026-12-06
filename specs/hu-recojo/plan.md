# Plan técnico

Usar Pedido como punto de entrada y reutilizar calcular_total y el subtotal de LineaPedido. Reutilizar la validación de cantidades de la cotización si queda disponible como regla compartida. Validar antes de asignar Decimal("0.00") al cargo. Comprobar estado previo y posterior con datos ficticios y ejecutar la suite de Lab 12. Supuesto por validar: todos los locales admiten recojo gratuito.
