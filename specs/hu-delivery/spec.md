# HU-12 — Cotizar delivery por distrito

Como cliente de Picantería Ya, quiero conocer el costo de delivery de mi pedido antes de pagarlo para confirmar el total.

Tarifas ficticias en soles por pedido: Cercado S/5.50, Yanahuara S/6.00 y José Luis Bustamante y Rivero S/7.50. Se aceptan diferencias de acentos, mayúsculas y espacios. La cantidad debe ser un entero positivo.

```gherkin
Escenario: Cotización para un distrito cubierto
  Dado un pedido de dos platos para Cercado
  Cuando se consulta la tarifa
  Entonces el delivery cuesta S/5.50 una sola vez

Escenario: Nombre de distrito con variantes de escritura
  Dado el distrito " JOSE LUIS  BUSTAMANTE Y RIVERO "
  Cuando se cotiza un plato
  Entonces el delivery cuesta S/7.50

Escenario: Distrito sin cobertura
  Dado un pedido para un distrito desconocido
  Cuando se cotiza el delivery
  Entonces se rechaza con un error de cobertura
  Y el pedido conserva su estado

Escenario: Cantidad inválida
  Dada una cantidad de cero o menor, fraccionaria o booleana
  Cuando se cotiza para Cercado
  Entonces se rechaza con un error de cantidad

Escenario: Cotización repetida
  Dado un pedido de dos platos de S/20.00 para Cercado
  Cuando se cotiza dos veces el mismo pedido
  Entonces el total es S/45.50 en ambas consultas

Escenario: Pedido sin líneas o con una línea inválida
  Dado un pedido vacío o con una línea cuya cantidad es cero
  Cuando se recalcula la cotización
  Entonces se rechaza sin modificar el cargo ni el total previo
```

## Fuera de alcance

Geocodificación, descuentos, persistencia de tarifas, cambios al cobro y precios reales. El punto de entrada es la cotización del pedido existente.
