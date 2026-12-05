# ADR-012 — Política de uso de IA en el desarrollo

Estado: propuesta para revisión del equipo · 2026-12-05

## Contexto

Picantería Ya requiere cambios explicables, trazables y comprobados. Los asistentes pueden producir código que compila pero duplica reglas, falla casos borde o introduce dependencias ajenas.

## Decisión

OpenAI Codex, GitHub Copilot y asistentes equivalentes aprobados por el equipo pueden proponer especificaciones, pruebas, implementaciones pequeñas, documentación y sugerencias de revisión. El equipo decide requisitos y tarifas, revisa licencias y seguridad, autoriza dependencias, aprueba cambios y conserva la responsabilidad por lo que integra. El asistente no autoriza pagos reales ni fusiona por cuenta propia.

Cada historia lleva spec, plan y tareas. Las pruebas del criterio se escriben primero. Se exige suite general y compuertas sobre el módulo: dependencias aprobadas, pruebas, cobertura de líneas ≥85 %, cobertura de ramas ≥90 %, Ruff, Bandit, Radon máximo B y escaneo de secretos. Otro integrante revisa el PR con la lista acordada. Para fusionar, CI debe estar verde.

Los commits asistidos llevan una línea `Asistencia-IA: herramienta y modo`. El PR identifica los cambios asistidos y enlaza su evidencia. La atribución de integrantes usa los trailers correspondientes del repositorio.

Los prompts usan datos ficticios o anonimizados. Se excluyen claves, tokens y datos personales. Cualquier fragmento de procedencia ajena exige verificar licencia y atribución antes de incorporarlo. Si aparece un secreto, se revoca y se gestiona como incidente.

## Consecuencias

La verificación agrega trabajo de revisión y reduce el riesgo de aceptar sugerencias incorrectas. El equipo mide ese costo en el experimento cruzado y revisa esta política al cambiar las herramientas o los riesgos.
