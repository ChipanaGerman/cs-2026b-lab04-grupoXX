# HU-13 — Cotizar recojo en picantería

Como cliente, quiero cotizar el recojo en el local para conocer cuánto pagaré al retirar el pedido.

```gherkin
Escenario: Recojo de un pedido con dos platos
  Dado un pedido con dos platos de S/20.00
  Cuando se cotiza el recojo
  Entonces el total es S/40.00 y el costo de delivery es S/0.00

Escenario: Cambio desde delivery
  Dado un pedido con S/5.50 de delivery
  Cuando se cotiza el recojo
  Entonces el cargo de delivery se elimina y se recalcula el total

Escenario: Pedido vacío
  Dado un pedido sin líneas
  Cuando se cotiza el recojo
  Entonces se rechaza sin modificar el pedido

Escenario: Cantidad inválida en un pedido legado
  Dada una línea con cantidad cero
  Cuando se cotiza el recojo
  Entonces se rechaza sin modificar el cargo ni el total anterior

Escenario: Recojo cotizado dos veces
  Dado un pedido válido
  Cuando se cotiza el recojo dos veces
  Entonces el total se mantiene igual y el stock se conserva
```

## Fuera de alcance

Horarios, reservas, pagos, ubicación del local y cambios de inventario.
