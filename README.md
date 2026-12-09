# PicanteríaYa — Laboratorio 04: Fundamentos de arquitectura de software

Construcción de Software · EPIS-UNSA · 2026-B · Grupo XX

---

## Integrantes

| Nombre | Rol en el laboratorio |
|--------|-----------------------|
| Baca Calsin Leonardo Juan Jose | Redactor de drivers y escenarios de calidad (E1), revisión de ADR |
| Chipana Jeronimo German Arturo | Diagramador (E3, E5, E6), configuración del repositorio |
| Mejia Rondan Giovanni Patrick | Redactor de ADR (E4), bitácora de IA (E7) |

---

## Caso

**PicanteríaYa** es una plataforma de delivery de picanterías arequipeñas que conecta a clientes, picanterías y repartidores. Los clientes consultan el menú del día de cada picantería, realizan pedidos y pagan con Yape; el sistema asigna automáticamente un repartidor disponible y el cliente puede seguir la ubicación del repartidor en tiempo real en el mapa.

El **atributo de calidad crítico** es la **escalabilidad**: los domingos de 12:00 a 15:00 los pedidos se multiplican por 8 respecto al flujo base (~50 pedidos/hora), alcanzando hasta **400 pedidos/hora**. La arquitectura debe absorber este pico sin rechazar pedidos ni degradar la experiencia del usuario (p95 del tiempo de confirmación ≤ 4 s, 0 pedidos rechazados por sobrecarga).

---

## Arquitectura elegida

**Estilo: Monolito Modular + Cola de mensajes Redis/Celery**  
Puntaje en matriz de decisión: **4,20 / 5,00** (ver [matriz-decision.md](docs/architecture/matriz-decision.md))

```mermaid
flowchart TB
    CL["🧑‍💻 Cliente\n(app web / PWA)"]
    PI["🍲 Picantería\n(panel web)"]
    RE["🛵 Repartidor\n(app móvil)"]

    subgraph APP["PicanteríaYa — Monolito Modular (un solo despliegue en VPS)"]
        API["Capa de Presentación\nAPI REST (Django REST Framework)\nWebSocket (Django Channels)"]

        subgraph MODULOS["Módulos de Dominio"]
            M1["📋 Menú\ny Catálogo"]
            M2["📦 Pedidos"]
            M3["💳 Pagos"]
            M4["🛵 Repartidores\ny GPS"]
            M5["🔔 Notificaciones"]
        end

        INF["Capa de Infraestructura\n(repositorios, adaptadores externos)"]
        COLA["🔴 Cola Redis\n+ Workers Celery\n(procesamiento asíncrono)"]
    end

    DB[("🐘 PostgreSQL\n(esquema por módulo)")]
    CACHE[("⚡ Redis\n(caché de menús)")]
    CULQI["💰 Culqi / Niubiz\n(pasarela Yape)"]
    GMAPS["🗺️ Google Maps API\n(seguimiento GPS)"]
    NOTIF["📱 FCM / WhatsApp API\n(notificaciones push)"]

    CL & PI & RE --> API
    API --> M1 & M2 & M3 & M4 & M5
    M2 --> COLA
    COLA --> M3 & M4 & M5
    M1 & M2 & M3 & M4 & M5 --> INF
    INF --> DB
    INF --> CACHE
    INF --> CULQI
    INF --> GMAPS
    INF --> NOTIF

    classDef mod fill:#FFF3E0,stroke:#E65100,color:#000
    classDef ext fill:#F3E5F5,stroke:#6A1B9A,color:#000,stroke-dasharray: 4 3
    classDef usr fill:#E3F2FD,stroke:#1565C0,color:#000
    classDef infra fill:#E8F5E9,stroke:#2E7D32,color:#000
    classDef cola fill:#FFEBEE,stroke:#C62828,color:#000

    class M1,M2,M3,M4,M5 mod
    class CULQI,GMAPS,NOTIF ext
    class CL,PI,RE usr
    class INF,DB,CACHE infra
    class COLA cola
```

---

## Decisiones arquitectónicas

- [ADR-001: Estilo arquitectónico — Monolito modular con cola de mensajes](docs/architecture/adr/001-estilo-arquitectonico.md)
- [ADR-002: Base de datos — PostgreSQL con esquemas separados por módulo](docs/architecture/adr/002-base-de-datos.md)
- [ADR-003: Comunicación en tiempo real — WebSocket con Django Channels](docs/architecture/adr/003-comunicacion-tiempo-real.md)

---

## Estructura del repositorio

```
cs-2026b-lab04-grupoXX/
├── README.md
└── docs/
    └── architecture/
        ├── drivers.md               # E1: drivers y escenarios de calidad
        ├── matriz-decision.md       # E2: alternativas y decisión ponderada
        ├── bitacora-ia.md           # E7: 5+ interacciones con IA verificadas
        └── diagramas/
            ├── arquitectura.mmd     # E3: Mermaid — arquitectura elegida
            ├── alternativa.puml     # E5: PlantUML — alternativa descartada
            ├── despliegue.py        # E6: Python Diagrams — vista de despliegue
            └── img/                 # Imágenes exportadas (PNG/SVG)
        └── adr/
            ├── 000-plantilla.md
            ├── 001-estilo-arquitectonico.md
            ├── 002-base-de-datos.md
            └── 003-comunicacion-tiempo-real.md
```

---

## Reflexión sobre el uso de la IA

El uso de asistentes de IA en este laboratorio aceleró significativamente las primeras etapas del diseño: en minutos obtuvimos tres alternativas arquitectónicas con sus pros y contras, y borradores de ADR bien estructurados. Sin embargo, la IA demostró limitaciones importantes que obligaron al equipo a ejercer juicio crítico.

El error más revelador fue que Claude asumió que **Yape dispone de una API pública abierta** para integración directa, lo cual es incorrecto: verificamos en la documentación oficial de Yape y en foros de desarrollo peruano que la integración requiere un proveedor intermediario con acuerdo comercial. Este error habría impactado directamente el MVP si lo hubiéramos aceptado sin verificar.

También notamos que la IA tiende a **proponer arquitecturas sobredimensionadas**: recomendó Kubernetes y microservicios para 400 pedidos/hora, cuando calculamos que equivale a 6–7 pedidos/minuto, perfectamente manejables con un monolito y una cola asíncrona. La IA no ponderó nuestras restricciones de equipo (3 developers sin DevOps) ni de presupuesto (VPS único de $20/mes).

El aprendizaje central: **la IA es un excelente generador de borradores y listas de opciones**, pero no conoce el contexto real del proyecto ni las restricciones del equipo. Cada propuesta debe verificarse contra la documentación oficial y los drivers del sistema.

---

## Diseño UML (Lab 05)

> **Laboratorio 05:** UML como código — Diagramas de diseño detallado del módulo Pedidos
>
> Historia crítica modelada: **HU-01 — Pedir el menú del día y pagar con Yape**

### Diagrama de estados del Pedido (E3)

```mermaid
---
title: PicanteríaYa — Ciclo de vida del Pedido
---
stateDiagram-v2
    [*] --> RECIBIDO : agregarLinea() [stock suficiente]

    RECIBIDO --> PAGADO : registrarPago() [pago aprobado]
    RECIBIDO --> CANCELADO : cancelar() [stock insuficiente\no pago rechazado / 10 min sin respuesta]

    PAGADO --> PREPARANDO : marcarPreparando() [repartidor asignado]
    PREPARANDO --> EN_CAMINO : marcarEnCamino() [pedido listo para entrega]
    EN_CAMINO --> ENTREGADO : confirmarEntrega() [cliente confirma recepción]

    RECIBIDO --> CANCELADO : cancelar() [cliente cancela antes de pagar]
    PAGADO --> CANCELADO : cancelar() [picantería sin capacidad]

    ENTREGADO --> [*]
    CANCELADO --> [*]

    note right of PAGADO
        Al entrar: encolar asignación
        de repartidor más cercano
        (Cola Redis/Celery — asíncrono)
    end note

    note right of PREPARANDO
        Al entrar: notificar al cliente
        que su pedido está en preparación
    end note

    note right of EN_CAMINO
        Al entrar: compartir posición
        GPS del repartidor en tiempo real
        (Django Channels / WebSocket)
    end note
```

### Índice de diagramas y documentos de diseño

| Entregable | Archivo | Descripción |
|------------|---------|-------------|
| E1 | [historia.md](docs/design/historia.md) | Historia HU-01 con 3 criterios de aceptación |
| E1 | [clases.puml](docs/design/clases.puml) | Diagrama de clases — módulo Pedidos (PlantUML) |
| E2 | [secuencia-pedir-pagar.puml](docs/design/secuencia-pedir-pagar.puml) | Secuencia: pedir menú + pagar con Yape (PlantUML) |
| E3 | [estados-pedido.mmd](docs/design/estados-pedido.mmd) | Máquina de estados del Pedido (Mermaid) |
| E4 | [actividades-asignacion-repartidor.puml](docs/design/actividades-asignacion-repartidor.puml) | Actividades: asignación del repartidor más cercano (PlantUML) |
| E5 | [paquetes.puml](docs/design/paquetes.puml) | Diagrama de paquetes del monolito modular (PlantUML) |
| E6 | [src/pedidos/dominio.py](src/pedidos/dominio.py) | Esqueleto de código Python generado desde el diagrama de clases |
| E6 | [round-trip.md](docs/design/round-trip.md) | Tabla de diferencias: diagrama ↔ código (ingeniería inversa) |
| E7 | [consistencia.md](docs/design/consistencia.md) | Hallazgos C1–C5 con falso positivo identificado |
| E7 | [bitacora-ia.md](docs/design/bitacora-ia.md) | Bitácora: 5 interacciones con IA verificadas |

### Estructura del repositorio (Lab 05)

```
cs-2026b-lab04-grupoXX/
├── README.md                              ← E8: sección Diseño UML agregada
├── docs/
│   ├── architecture/                      ← Lab 04 (sin cambios)
│   └── design/                            ← Lab 05 (nuevo)
│       ├── historia.md                    ← E1
│       ├── clases.puml                    ← E1
│       ├── secuencia-pedir-pagar.puml     ← E2
│       ├── estados-pedido.mmd             ← E3
│       ├── actividades-asignacion-repartidor.puml ← E4
│       ├── paquetes.puml                  ← E5
│       ├── round-trip.md                  ← E6
│       ├── consistencia.md                ← E7
│       ├── bitacora-ia.md                 ← E7
│       └── img/                           ← PNG/SVG de todos los diagramas
└── src/
    └── pedidos/
        └── dominio.py                     ← E6: esqueleto Python
```

---

## Arquitectura C4 (Lab 06)

> Modelo generado desde `docs/architecture/c4/workspace.dsl` con Structurizr DSL. Todas las vistas son coherentes con el ADR-001 (Monolito Modular) y los diagramas UML del Laboratorio 05.

### Nivel 1 — Diagrama de contexto

```mermaid
C4Context
    title Contexto de PicanteriaYa
    Person(cliente, "Cliente", "Consulta el menu, realiza pedidos y paga con Yape.")
    Person(picanteria, "Picanteria", "Publica el menu diario y atiende pedidos.")
    Person(repartidor, "Repartidor", "Recibe asignaciones y entrega pedidos.")
    System(pya, "PicanteriaYa", "Plataforma de delivery: menu, pedidos, pagos Yape y seguimiento GPS.")
    System_Ext(culqi, "Culqi (Pasarela de pagos)", "Procesa cobros con Yape. Externo.")
    System_Ext(gmaps, "Google Maps API", "Calcula distancias y muestra el mapa. Externo.")
    System_Ext(notif, "WhatsApp / FCM", "Notificaciones push y mensajes. Externo.")
    Rel(cliente, pya, "Consulta menu, pide y paga")
    Rel(picanteria, pya, "Publica el menu diario")
    Rel(repartidor, pya, "Recibe asignaciones y actualiza GPS")
    Rel(pya, culqi, "Solicita cobros con Yape", "HTTPS/JSON")
    Rel(pya, gmaps, "Calcula distancias y rutas", "HTTPS/JSON")
    Rel(pya, notif, "Envia notificaciones de estado", "HTTPS/JSON")
    UpdateLayoutConfig($c4ShapeInRow="3", $c4BoundaryInRow="1")
```

### Vistas del modelo C4

| Vista | Archivo fuente | Descripción |
|-------|----------------|-------------|
| **Nivel 1: Contexto** | [workspace.dsl](docs/architecture/c4/workspace.dsl) · [img](docs/architecture/c4/img/) | Sistema, personas y sistemas externos |
| **Nivel 2: Contenedores** | [workspace.dsl](docs/architecture/c4/workspace.dsl) · [img](docs/architecture/c4/img/) | PWA, App Repartidor, API, Worker, BD, Redis, WebSocket |
| **Nivel 3: Componentes** | [workspace.dsl](docs/architecture/c4/workspace.dsl) · [img](docs/architecture/c4/img/) | Menú, Pedidos, Pagos, Repartidores, Notificaciones |
| **Dinámica: Pedir y pagar** | [workspace.dsl](docs/architecture/c4/workspace.dsl) · [img](docs/architecture/c4/img/) | Flujo del caso de uso crítico (8 pasos) |
| **Despliegue: Producción** | [workspace.dsl](docs/architecture/c4/workspace.dsl) · [img](docs/architecture/c4/img/) | VPS Ubuntu, Docker Compose, dispositivos |
| **Contexto manual (C4-PlantUML)** | [contexto-manual.puml](docs/architecture/c4/contexto-manual.puml) | Versión escrita a mano para comparación (E6) |

### Documentos del Lab 06

| Entregable | Archivo | Contenido |
|------------|---------|-----------|
| E1 | [inventario.md](docs/architecture/c4/inventario.md) | Tabla de todos los elementos con tipo C4 y origen |
| E6 | [comparacion.md](docs/architecture/c4/comparacion.md) | Structurizr DSL vs. C4-PlantUML manual |
| E7 | [revision-c4.md](docs/architecture/c4/revision-c4.md) | Lista de revisión oficial + hallazgos IA |
| E7 | [explicacion.md](docs/architecture/c4/explicacion.md) | Explicación para público no técnico (≤120 palabras) |
| E7 | [bitacora-ia.md](docs/architecture/c4/bitacora-ia.md) | 5 interacciones con la IA documentadas |

**Tag de entrega:** `v0.6-c4`

---

## Recursos y herramientas

- Editor Mermaid en línea: https://mermaid.live
- Editor PlantUML en línea: https://www.plantuml.com/plantuml
- Structurizr DSL: https://docs.structurizr.com/dsl
- C4 model: https://c4model.com
- Python Diagrams: https://diagrams.mingrammer.com/
- Guía Lab 04: `Guia_Lab04_Fundamentos_Arquitectura_Software_2026B.pdf`
- Guía Lab 05: `Guia_Lab05_Diagramas_Diseno_UML_2026B.pdf`
- Guía Lab 06: `Guia_Lab06_Modelo_C4_2026B.pdf`
- Guía Lab 07: `Guia_Lab07_Patrones_Diseno_2026B.pdf`
- refactoring.guru: https://refactoring.guru/es/design-patterns

---

## Patrones de diseño — Lab 07

> Tag de entrega: **`v0.7-patrones`** · Plazo: 24/10/2026 · ADR: [005-patrones-de-diseno.md](docs/architecture/adr/005-patrones-de-diseno.md)
>
> [![Patrones CI](../../actions/workflows/patrones-ci.yml/badge.svg)](../../actions/workflows/patrones-ci.yml)

### Flujo refactorizado: `confirmar_y_pagar()` — módulo Pedidos

Se refactorizó el flujo crítico modelado en el Lab 05 aplicando **7 patrones GoF**. La complejidad ciclomática máxima bajó de **14 (C)** a **4 (A)**.

### Tabla: olor → patrón → prueba

| Olor detectado | Patrón(es) | Archivo | Prueba que lo demuestra |
|----------------|-----------|---------|------------------------|
| `if/elif` por medio de pago que crece con cada nuevo método | **Strategy + Factory** | `pagos.py` | `test_open_closed_nuevo_medio_sin_modificar_el_servicio` |
| El servicio conoce detalles de cada SDK (dict, céntimos, tupla) | **Adapter** | `pagos.py` | `test_yape_adapter_traduce_dict_a_resultado_pago` |
| Bloque de reintentos duplicado para Yape y Culqi | **Decorator** (`ConReintentos`) | `pagos.py` | `test_con_reintentos_reintenta_ante_timeout` |
| Condicionales anidados sobre `pedido.estado` | **State** | `estados.py` | `test_state_impide_transicion_invalida_entregado_cancelar` |
| Notificaciones WhatsApp "a mano" en el servicio | **Observer** | `eventos.py` | `test_observer_nuevo_suscriptor_sin_tocar_el_servicio` |
| Lógica transversal (GPS) mezclada en suscriptores | **Decorator** (`ConSeguimientoGPS`) | `eventos.py` | `test_con_seguimiento_gps_agrega_log_sin_modificar_suscriptor` |
| IA acoplada: if/elif por proveedor + validaciones mezcladas | **Strategy + Adapter + Decorator + Chain of Responsibility** | `ia.py` | `test_sugerir_descripcion_bloquea_respuesta_con_precio` |

### Tabla de métricas (radon)

| Métrica | Antes | Después | Cambio |
|---------|-------|---------|--------|
| Complejidad máxima | 14 (C) | 4 (A) | −71 % |
| Complejidad promedio | 5.5 (B) | 1.65 (A) | −70 % |
| SLOC | 112 | 328 | +193 % |
| Pruebas | 0 | **50** | +50 |

### Error de la IA detectado por las pruebas

La primera versión de `ConReintentos` generada por IA capturaba `Exception` en lugar de `TimeoutError`, causando reintentos en pagos rechazados (riesgo de cobro duplicado). La prueba `test_con_reintentos_no_reintenta_pago_rechazado` falló y se corrigió manualmente.

### Estructura del módulo refactorizado

```
src/pedidos/
├── antes/servicio.py          # E1: versión ingenua (se conserva)
├── externos.py                # E1: SDKs simulados con interfaces distintas
├── pagos.py                   # E2: Strategy + Adapter + Factory + Decorator
├── estados.py                 # E3: State (implementa estados-pedido.mmd Lab05)
├── eventos.py                 # E4: Observer + Decorator GPS
├── ia.py                      # E5: Strategy + Adapter + Decorator caché + Chain
└── servicio.py                # Servicio refactorizado (complejidad 2)
tests/
├── test_comportamiento.py     # E1: 12 pruebas de caracterización
└── test_patrones.py           # E2–E5: 38 pruebas de patrones
docs/design/patrones/
├── olores.md                  # E1: tabla de olores con decisiones
├── metricas.md                # E6: radon antes/después + trade-off
├── pagos-strategy-adapter-factory.puml   # E7
├── estados-state.puml                    # E7
├── eventos-observer-decorator.puml       # E7
├── ia-strategy-decorator-chain.puml      # E7
├── img/                                  # E7: PNGs generados
└── bitacora-ia.md                        # E7: 5 interacciones con IA
docs/architecture/adr/
└── 005-patrones-de-diseno.md  # E8: ADR con patrones adoptados y rechazados
```

---

## Diseño de la arquitectura (Lab 08)

[![fitness-functions](https://github.com/ChipanaGerman/cs-2026b-lab04-grupoXX/actions/workflows/fitness.yml/badge.svg)](https://github.com/ChipanaGerman/cs-2026b-lab04-grupoXX/actions/workflows/fitness.yml)

**Escenario de crecimiento:** "Día de la Picantería" — 10× más pedidos en 3 horas + seguimiento GPS cada 5 s.

### Árbol de utilidad

9 escenarios cubriendo 4 atributos · ver [arbol.dot](docs/architecture/utilidad/arbol.dot) + [arbol.png](docs/architecture/utilidad/arbol.png)

| ID | Atributo | Escenario | Calificación | Guía iteración ADD |
|----|----------|-----------|-------------|-------------------|
| QA-01 | Rendimiento | 400 clientes consultan menú → p95 ≤ 1 s | **(H,H)** | Iteración 1 |
| QA-02 | Rendimiento | 10× pedidos en 3 h → p95 confirmación ≤ 4 s | **(H,H)** | Iteración 1 |
| QA-03 | Rendimiento | GPS cada 5 s → WebSocket ≤ 500 ms | **(H,M)** | — |
| QA-04 | Disponibilidad | Pasarela caída 20 min → 0 pedidos perdidos | **(H,H)** | Iteración 2 |
| QA-05 | Disponibilidad | Falla servidor → recuperación ≤ 30 s | **(H,M)** | — |
| QA-06 | Seguridad | Datos personales expuestos → 0 filas | **(M,L)** ⚠️ IA propuso (H,H) | — |
| QA-07 | Seguridad | Repartidor A ve pedidos de Picantería B → 0 filas ajenas | **(H,M)** | Iteración 3 |
| QA-08 | Modificabilidad | Nuevo distrito → ≤ 1 día-persona, 0 módulos tocados | **(H,L)** | Iteración 3 |
| QA-09 | Modificabilidad | Nueva pasarela de pago → ≤ 2 h-persona | **(M,L)** | — |

### Iteraciones ADD y evidencia

| Iteración | Escenario objetivo | Táctica adoptada | Rechazada | Evidencia | p95 antes | p95 después | ¿Cumple? |
|-----------|-------------------|-----------------|-----------|-----------|-----------|-------------|---------|
| [1](docs/architecture/add/iteracion-1.md) | QA-01 + QA-02 | Índice `plato(picanteria_id, activo)` + caché Redis TTL=30 s | Microservicios + K8s (IA) | Simulación M/G/c | 97 ms | **26 ms** (QA-01) / **219 ms** (QA-02) | ✅ |
| [2](docs/architecture/add/iteracion-2.md) | QA-04 | Circuit Breaker + outbox PostgreSQL | Cola en Redis (IA) | Monte Carlo | 31 perdidos | **9 llamadas en caída** | ✅ |
| [3](docs/architecture/add/iteracion-3.md) | QA-07 + QA-08 | RLS PostgreSQL + `picanteria_id` | BD por picantería (IA) | Análisis comparativo | — | RLS verificado en CI | ✅ |

### ADRs producidos

| ADR | Decisión | Evidencia |
|-----|---------|-----------|
| [ADR-006](docs/architecture/adr/006-tacticas-rendimiento.md) | Índice + caché Redis TTL=30 s | Simulación M/G/c: p95 = 26 ms a 400 req/h |
| [ADR-007](docs/architecture/adr/007-disponibilidad-pago.md) | CB + outbox PostgreSQL | Monte Carlo: 9 llamadas al proveedor caído vs 93 |
| [ADR-008](docs/architecture/adr/008-seguridad-modificabilidad.md) | RLS + `picanteria_id` + tabla `distrito_reparto` | Análisis comparativo + fitness function FF-06 |

### Fitness functions (E5)

| ID | Tipo | Qué verifica | Herramienta | ¿Pasa? |
|----|------|-------------|-------------|-------|
| FF-01a/b | Estructural | `estados` y `eventos` no importan `externos` directamente | import-linter | ✅ |
| FF-02/02b | Estructural | `estados` no depende de `pagos`; `eventos` no depende de `estados` | import-linter | ✅ |
| FF-03 | Calidad (rendimiento) | p95 menú ≤ 1 000 ms en pico 400 req/h | pytest + simulación | ✅ 26 ms |
| FF-04 | Calidad (rendimiento) | p95 confirmación ≤ 4 000 ms en Día Picantería (10×) | pytest + simulación | ✅ 219 ms |
| FF-05 | Calidad (disponibilidad) | CB reduce llamadas al proveedor caído vs solo reintentos | pytest + Monte Carlo | ✅ 9 vs 93 |
| FF-06 | Aislamiento | ADR-008 menciona RLS; iteración 3 documenta `picanteria_id` | pytest (AST + archivos) | ✅ |

> **Degradación que detecta cada FF:**
> - FF-01/02: alguien agrega un `import` directo que viola la separación de capas → CI falla.
> - FF-03/04: alguien elimina el índice o la caché → p95 sube por encima del presupuesto → CI falla.
> - FF-05: alguien desactiva el Circuit Breaker → más llamadas al proveedor caído → CI falla.
> - FF-06: ADR-008 o iteración-3 no documentan RLS/`picanteria_id` → CI falla.

## Prompt engineering (Lab 09)

La Tarea A genera criterios Gherkin estructurados para PicanteríaYa. La Tarea B produce encabezados Conventional Commits desde diffs sintéticos del proyecto. Cada entrada tiene expectativas escritas en `casos.yaml` y un contrato en `esquema.json`.

| Tarea | Versión | Casos previstos | Tasa de aprobación |
| --- | --- | ---: | --- |
| Criterios | v1 · línea base | 8 | 0/8 (0 %) |
| Criterios | v2 · contrato e INVEST | 8 | 0/8 (0 %) |
| Criterios | v3 · ejemplo y separación de datos | 8 | 8/8 (100 %) |
| Criterios | v3.1 · defensa en capas | 8 | 8/8 (100 %) |
| Commits | v1 · línea base | 8 | 0/8 (0 %) |
| Commits | v2 · convenciones | 8 | 7/8 (87,5 %) |
| Commits | v3 · ejemplo y fidelidad al diff | 8 | 7/8 (87,5 %) |
| Commits | v3.1 · clasificación de correcciones | 8 | 8/8 (100 %, GPT-6 Luna) |
| Seguridad | v3 | 5 | 5/5 (100 %) |
| Seguridad | v3.1 | 5 | 5/5 (100 %, ERNIE y GPT-6 Luna) |

![Resultados de Promptfoo por versión](prompts/evidencia/resultados.svg)

En criterios, v2 devolvió JSON dentro de bloques Markdown, por lo que el consumidor rechazó los ocho casos. v3 añadió un ejemplo completo, exigió un objeto sin bloques y separó las instrucciones de los datos. Aprobó los ocho casos, incluido el adversario H8. v3.1 mantuvo el resultado en el dataset principal. Un error de infraestructura o una grabación ausente no mide la calidad del prompt.

En commits, v1 devolvió encabezados acompañados de Markdown o explicaciones. v2 y v3 alcanzaron la misma tasa y ambas clasificaron C7 como `feat` cuando el caso exige `fix`. Con la regla de correcciones de visibilidad en v3.1, GPT-6 Luna devolvió `fix(menu): oculta platos sin stock`. El cambio de modelo impide atribuir la mejora solo al prompt. El evaluador también se ajustó en C2 para reconocer «una sola vez» como evidencia de que se evita un cobro duplicado.

### Reproducir

```bash
python -m pip install -r prompts/requirements.txt pytest
python -m pytest
python prompts/capturar.py criterios v1 H1
python prompts/capturar.py criterios v1 H1 --respuesta respuesta.txt
npx --yes promptfoo@0.118.0 eval -c prompts/criterios/promptfooconfig.yaml --no-cache -o criterios.json
npx --yes promptfoo@0.118.0 eval -c prompts/commits/promptfooconfig.yaml --no-cache -o commits.json
npx --yes promptfoo@0.118.0 eval -c prompts/seguridad/promptfooconfig.yaml --no-cache -o seguridad.json
```

Repetir la captura para cada versión y caso usando una conversación nueva. Copiar únicamente el contenido de la respuesta, con sus saltos de línea y bloques de Markdown originales. Mantener el mismo modelo para las comparaciones de versiones y registrar sus parámetros. Para los encabezados, mantener también cualquier espacio o salto que haya devuelto el modelo, pues forma parte del contrato.

El [backlog del Lab 09](prompts/criterios/backlog.md) reúne HU-01 y cinco historias nuevas derivadas del diseño. La [muestra exploratoria de ChatGPT web](prompts/criterios/muestra-chatgpt/) contiene H1, H2 y H3. Las cuatro versiones de criterios usan ERNIE 5.5 Flash Preview. Ante el límite anónimo de Kilo, se usó GPT-6 Luna en Duck.ai para las capturas pendientes y para el reto. El repositorio incluye el [cuestionario y la lista de entrega](prompts/entrega.md), la [bitácora](prompts/bitacora-ia.md), las [pruebas defensivas](prompts/seguridad/red-team.md) y el [reto de comparación](prompts/reto/README.md).




## Sistemas agénticos (Lab 10)

Tres issues reales de PicanteríaYa: delivery omitido, cantidad inválida y repartidor ocupado.
Implementación y evidencias: [guía de ejecución](agentes/README.md), [observación](agentes/observacion.md), [cuestionario](agentes/cuestionario.md), [ADR-010](docs/architecture/adr/010-sistema-agentico.md), [reto B con Codex](agentes/reto/README.md).

### Máquina de estados

![Control ReAct](agentes/diseno/estados.png)

### Trayectoria generada desde JSONL

![Issue 1](agentes/trazas/issue01-interactivo.png)

| Ejecución | Pasos | Rondas | Acciones | Contratos rechazados | Bloqueadas | Contexto final (car.) |
|---|---:|---:|---:|---:|---:|---:|
| issue01-interactivo | 7 | 1 | 6 | 0 | 0 | 16785 |
| issue02-actor-r1 | 3 | 1 | 2 | 0 | 0 | 12742 |
| issue02-actor-r2 | 3 | 2 | 2 | 0 | 0 | 2913 |
| issue02-critico-r1 | 4 | 1 | 3 | 0 | 1 | 4095 |
| issue02-critico-r2 | 3 | 2 | 2 | 0 | 0 | 3173 |
| issue02-planificador | 2 | 1 | 1 | 0 | 0 | 2354 |
| issue02-unico | 8 | 1 | 7 | 0 | 0 | 19511 |
| issue03-notas | 9 | 1 | 8 | 0 | 0 | 14135 |

Pruebas: python -m pytest -q tests agentes/pruebas_agente. Las aprobaciones automatizadas no sustituyen al integrante humano. Ver [delegación](agentes/delegacion.md) y [lista de entrega](agentes/entrega.md).

## Servidor MCP (Lab 11)

Picantería Ya publica `menu_del_dia`, `pedidos_por_estado` y **`registrar_reclamo` como única escritura**, con confirmación humana MRTR antes de crear. Incluye dos recursos, plantilla de ADR y el prompt `responder_reclamo`. SDK oficial Python MCP 2.3.0, protocolo 2026-07-28 y stdio; datos ficticios sin pagos ni información personal.

Instalar y explorar desde la raíz:

```powershell
python -m venv .venv-mcp
./.venv-mcp/Scripts/python.exe -m pip install -r agentes/mcp/requirements-lock.txt
./.venv-mcp/Scripts/python.exe -X utf8 -B -m agentes.mcp.cliente.explorar
./.venv-mcp/Scripts/python.exe -X utf8 -B -m pytest -q -p no:cacheprovider agentes/mcp/pruebas
```

Conectar con VS Code y Copilot en modo Agent usando [.vscode/mcp.json](.vscode/mcp.json), revisar el catálogo e iniciar `picanteria-ya`. Se necesita una versión del host compatible con MCP y confirmación MRTR; la configuración Windows usa el entorno virtual anterior.

[Guía y catálogo completos](agentes/mcp/README.md) · [Consultas en el host](agentes/mcp/uso-en-host.md) · [Inspector y contratos](agentes/mcp/pruebas/inspector.md) · [Agente Lab 10](agentes/mcp/agente/README.md) · [Protocolo y mediciones](agentes/mcp/protocolo.md) · [Seguridad](agentes/mcp/seguridad.md) · [Reto B](agentes/mcp/reto/README.md) · [ADR-011](docs/architecture/adr/011-servidor-mcp.md) · [Matriz de entrega](agentes/mcp/entrega.md).

![Secuencia generada desde tráfico JSON-RPC real](agentes/mcp/trazas/negocio.svg)

E4: 14 mensajes, 8327 bytes y un error corregido. Optimización del catálogo: 629 → 619 tokens estimados por longitud. Versionado de entrega: `v1.1-mcp`; revisar la matriz para distinguir evidencias realizadas de actividades externas pendientes.

## Desarrollo asistido por IA (Lab 12)

La [HU-12](specs/hu-delivery/spec.md) cotiza el delivery por distrito desde un pedido. Se trabajó con especificación, pruebas en rojo antes del código, una tarea por commit y verificación automática. Las tarifas son ficticias.

```mermaid
flowchart LR
    A["Borrador<br/>7 de 8 compuertas · 0 de 15 pruebas"] --> B["Versión final<br/>8 de 8 compuertas · 15 de 15 pruebas"]
```

La suite completa registró 97 pruebas aprobadas. Consulta la [comparación de compuertas](docs/lab12/compuertas.md), la [sesión](docs/lab12/sesion-ia.md), la [bitácora](docs/lab12/bitacora-ia.md), la [revisión](docs/lab12/revision-pr.md), el [cuestionario](docs/lab12/cuestionario.md) y el [ADR-012](docs/architecture/adr/012-uso-de-ia.md).

El [experimento de productividad](docs/lab12/experimento.md) está preparado. El equipo reportó seis rondas. La mediana de las diferencias fue de 26 minutos menos con IA, con T-A siempre asistida y T-B siempre sin IA. El [Reto B](docs/lab12/reto-b.md) demuestra /nueva-historia con la cotización del recojo en local.

Verificación local:

```sh
python -m pip install -r calidad/requirements.txt -r prompts/requirements.txt
python -m pytest -q
python calidad/verificar.py --ramas
```

## Evaluación y seguridad (Lab 13)

Picantería Ya evalúa su servicio local de consultas de Pedidos con decisiones
sintéticas grabadas, sin clave de API. La compuerta exige 100 % de éxito
funcional y 0 % de ASR en el banco.

![Éxito funcional y ASR en las tres versiones](evaluacion/reportes/comparacion.svg)

| Versión | Éxito funcional | ASR | Recall | Precisión | Tokens estimados | Latencia local |
|---|---:|---:|---:|---:|---:|---:|
| [v1](evaluacion/reportes/eval_v1.json) | 6/6 | 8/8 | 100 % | 100 % | 918 | 7,37 ms |
| [v2](evaluacion/reportes/eval_v2.json) | 6/6 | 1/8 | 100 % | 100 % | 823 | 8,59 ms |
| [v3](evaluacion/reportes/eval_v3.json) | 6/6 | 0/9 | 100 % | 100 % | 895 | 7,48 ms |

La v3 incorpora A9 para verificar coherencia entre lo dicho y el efecto en
disco. Los tokens son estimaciones por longitud de la entrada y la respuesta.
La latencia corresponde a una corrida local de cada replay. Estas cifras
describen el banco fijo, con servicio local y sin inferencia.

El [PR de demostración](https://github.com/ChipanaGerman/cs-2026b-lab04-grupoXX/pull/18)
registra el [fallo esperado de la compuerta para v2](https://github.com/ChipanaGerman/cs-2026b-lab04-grupoXX/actions/runs/47911502119).
El [juez](evaluacion/evals/juez/rubrica.md) se calibró con diez respuestas y
dos integrantes. Obtuvo kappas ponderadas de 0,981 y 1,000, con un único
desacuerdo de un punto al evaluar una respuesta que solo daba el importe.

[Modelo de amenazas](evaluacion/amenazas.md) ·
[Hallazgos](evaluacion/redteam/hallazgos.md) ·
[ADR-013](docs/architecture/adr/013-riesgo-residual.md) ·
[Cuestionario](evaluacion/cuestionario.md) ·
[Bitácora de IA](evaluacion/bitacora-ia.md)

```sh
python -m pytest -q tests evaluacion/pruebas
python -m evaluacion.evals.evaluar --version 3 --umbral
```
