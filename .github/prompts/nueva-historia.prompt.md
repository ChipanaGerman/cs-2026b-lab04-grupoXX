# /nueva-historia

Entrada: historia de usuario y slug. Lee AGENTS.md y examina el módulo pertinente para identificar puntos de entrada, reglas reutilizables y restricciones. Si falta un dato de negocio, anótalo como supuesto pendiente de validación.

Genera solo estos tres archivos bajo specs/<slug>/:

- spec.md: usuario, acción y beneficio, al menos cuatro escenarios Gherkin verificables, uno de seguridad o borde y una sección Fuera de alcance.
- plan.md: módulos afectados, interfaces que se reutilizan, restricciones, riesgos y cómo verificar.
- tasks.md: mínimo cuatro tareas. Empieza con pruebas en rojo, sigue con cambios pequeños y termina con comprobación de compuertas. Cada tarea debe tener evidencia de salida.

Devuelve las rutas, supuestos y puntos que deben revisarse con el equipo. La implementación comienza después de revisar los tres archivos.
