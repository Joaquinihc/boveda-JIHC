---
type: home
cssclasses: [wide]
---

# Bóveda FP&A

> Memoria y conocimiento profesional. El qué hacer vive en [FP&A Priorities](https://app.notion.com/p/agendapro/FP-A-Priorities-2abab34c233b806a9e0ae0c39fdc9506). Todo lo de abajo se arma solo desde el frontmatter de las notas.

**Accesos** · [FP&A Priorities (Notion)](https://app.notion.com/p/agendapro/FP-A-Priorities-2abab34c233b806a9e0ae0c39fdc9506) · [Transcripciones Meet (Notion)](https://app.notion.com/p/agendapro/Transcripciones-Meet-2b0ab34c233b804fb240d9b882320681) · [[Inbox/_acerca del Inbox|Inbox]] · [[AGENTS]] · [[LEEME]] · [[_sistema/Propuestas pendientes 2026-12|Propuestas pendientes]] · Journal: `Cmd+P → Open today's daily note`

## Proyectos activos
Ordenados por la fecha de su último estado conocido (`estado_al`): los de arriba son los que más necesitan ponerse al día.
```base
filters:
  and:
    - type == "proyecto"
    - estado == "activo"
    - file.inFolder("Proyectos")
views:
  - type: table
    name: Por estado más antiguo
    order:
      - file.name
      - estado_al
      - temas
      - file.mtime
    sort:
      - property: estado_al
        direction: ASC
  - type: table
    name: Actualizados recientemente
    order:
      - file.name
      - file.mtime
      - estado_al
    sort:
      - property: file.mtime
        direction: DESC
```

## Análisis recientes
```base
filters:
  and:
    - type == "analisis"
    - file.inFolder("Proyectos")
views:
  - type: table
    name: Últimos análisis
    order:
      - file.name
      - proyecto
      - fecha
    sort:
      - property: fecha
        direction: DESC
    limit: 10
```

## Decisiones recientes
Las decisiones cortas viven como líneas fechadas en el `## Contexto` de cada hub (ver «Actualizados recientemente»); aquí aparecen solo las que tienen nota propia.
```base
filters:
  and:
    - type == "decision"
    - file.inFolder("Proyectos")
views:
  - type: table
    name: Notas de decisión
    order:
      - file.name
      - fecha
      - temas
    sort:
      - property: fecha
        direction: DESC
    limit: 10
```

## Reuniones recientes
```base
filters:
  and:
    - type == "reunion"
    - file.inFolder("Reuniones")
views:
  - type: table
    name: Últimas reuniones
    order:
      - file.name
      - fecha
      - proyectos
    sort:
      - property: fecha
        direction: DESC
    limit: 8
```

## Pendiente de clasificación
```base
filters:
  or:
    - and:
        - file.inFolder("Inbox")
        - file.basename != "_acerca del Inbox"
    - and:
        - revisar == true
        - not:
            - file.inFolder("Tareas")
views:
  - type: table
    name: Inbox y dudas
    order:
      - file.name
      - type
      - revisar
      - creado
    sort:
      - property: creado
        direction: ASC
    limit: 15
```

## Derivas de métricas
Fichas de `Biblioteca/Metricas` que podrían diferir del código. La autoridad es la skill `finance-metric-definitions`.
```base
filters:
  and:
    - type == "deriva"
    - estado == "abierta"
views:
  - type: table
    name: Abiertas
    order:
      - file.name
      - metrica
      - creado
    sort:
      - property: creado
        direction: ASC
```

## Traspasos entre agentes
Registro técnico de colaboración ([[_sistema/agentes/Protocolo multiagente|protocolo]]). No es un tablero: lo accionable va a Notion.
```base
filters:
  and:
    - type == "traspaso"
    - file.inFolder("_sistema/traspasos")
    - estado != "cerrado"
views:
  - type: table
    name: Abiertos
    order:
      - id
      - file.name
      - proyecto
      - modo
      - ejecutor
      - supervisor
      - estado
      - ronda
      - decision_joaquin
    sort:
      - property: id
        direction: DESC
```

## Automatizaciones
Activas: **Reuniones** (mar y vie 09:40) y **Mantenimiento** (día 1, 10:00), ambas de Claude; procedimientos en `_sistema/tareas-locales/`. Respaldo: Obsidian Git a GitHub, solo con Obsidian abierto (ver [[AGENTS]] § 9). Cada corrida deja su sección en el registro del mes:
```base
filters:
  and:
    - file.inFolder("_sistema/registro")
views:
  - type: table
    name: Registro
    order:
      - file.name
      - file.mtime
    sort:
      - property: file.name
        direction: DESC
    limit: 2
```

## Archivo histórico
- Proyectos cerrados: [[Archivo/_acerca del Archivo|Archivo]].
- Tareas de Obsidian hasta el 26-nov-2026 (solo lectura): [[_sistema/Historial de Tareas.base|Historial de Tareas]] · reglas de entonces en [[_sistema/Tareas (archivo) — reglas históricas|reglas históricas]].
- Respaldos manuales: `_sistema/respaldo-*.tgz`.
