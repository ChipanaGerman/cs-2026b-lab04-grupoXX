# E4 — Revisión del PR

Se aplicó la [lista de revisión](../../calidad/revision_pr.md) al cambio local con OpenAI Codex. Entre los hallazgos, la conversión ASCII podía eliminar caracteres significativos y aceptar por accidente un distrito mal escrito. Se reemplazó por normalización Unicode conservando caracteres base. Las pruebas de distrito y de acentos pasaron. También se verificó la conservación del total ante errores y la ejecución repetida.

| Aspecto | Revisión asistida | Revisión humana |
|---|---|---|
| Criterios de aceptación | 15 casos pasan, incluidos distrito y cantidades inválidas. | Pendiente |
| Reutilización | Se usa el total de Pedido y la validación de cantidades. | Pendiente |
| Hallazgos y falsos positivos | Corrección de normalización aplicada. Pendiente el contraste independiente. | Pendiente |
| Integración | La suite local y las compuertas pasan. | Aprobación humana pendiente |

La comparación se completa cuando otro integrante revise el PR con la lista y registre sus hallazgos. La fusión requiere revisión humana y CI verde.
