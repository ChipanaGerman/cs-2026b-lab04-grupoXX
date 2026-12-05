# E4 — Revisión del PR

Se aplicó la [lista de revisión](../../calidad/revision_pr.md) al cambio local con OpenAI Codex. Entre los hallazgos, la conversión ASCII podía eliminar caracteres significativos y aceptar por accidente un distrito mal escrito. Se reemplazó por normalización Unicode conservando caracteres base. Las pruebas de distrito y de acentos pasaron. También se verificó la conservación del total ante errores y la ejecución repetida.

| Aspecto | Revisión asistida | Revisión humana |
|---|---|---|
| Criterios de aceptación | 15 casos pasan, incluidos distrito y cantidades inválidas. | Pendiente |
| Reutilización | Se usa el total de Pedido y la validación de cantidades. | Pendiente |
| Hallazgos y falsos positivos | Corrección de normalización aplicada. Pendiente el contraste independiente. | Pendiente |
| Integración | La suite local y las compuertas pasan. | Aprobación humana pendiente |

La comparación se completa cuando otro integrante revise el PR con la lista y registre sus hallazgos. La fusión requiere revisión humana y CI verde.

La [comprobación técnica publicada en el PR #17](https://github.com/ChipanaGerman/cs-2026b-lab04-grupoXX/pull/17#issuecomment-7447202336) registra 15 pruebas de aceptación y 8 compuertas aprobadas para el commit `3eea9bd`. La comparación con la revisión humana sigue pendiente de una revisión publicada y verificable.

Leonardo informó que revisó el PR #17 y decidió **aprobar sin cambios bloqueantes** porque, según su revisión, el cambio cumple los criterios de aceptación y pasa las validaciones. Al comprobar GitHub, la decisión aún no figuraba como una revisión publicada con estado **Approved**.
