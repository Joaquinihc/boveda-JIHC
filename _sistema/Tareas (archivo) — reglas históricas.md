---
type: recurso
---

# Tareas (archivo) — reglas históricas

Referencia para leer el archivo `Tareas/` (tablero de Obsidian hasta el 26-nov-2026). **No describe nada vigente**: desde esa fecha las tareas viven en Notion FP&A Priorities y ningún agente crea ni edita notas en `Tareas/`. Se sacó de `CLAUDE.md` el 18-dic-2026 para que las reglas vigentes no se mezclen con las históricas. La descripción del tablero y su flujo está en `Tareas/_acerca de Tareas.md`; el CLAUDE.md anterior a Notion, en `_sistema/respaldo-2026-11-26-pre-notion.tgz`.

## Vocabulario de tipo de trabajo (cerrado, histórico)
Toda nota `type: tarea` llevaba `tipo:` con uno de: `analisis, reporte, tabla-dwh, definicion, cuadratura, presupuesto, presentacion, automatizacion, gestion, otro`. Ante la duda, `tipo: otro` + `revisar: true`.

## Propiedades que gestionaba el plugin Base Board (Joaco)
- El orden manual de las tarjetas se guardaba en `.obsidian/plugins/base-board-joaco/data.json`, no en las notas.
- El `id` de las tareas (`T-NNN`) lo asignaba el plugin a toda nota de `Tareas/` con `type: tarea` sin id (siguiente número, por fecha `creado`; solo en escritorio). **Nadie escribe, cambia ni borra `id`.**
- `kanban_order`, `prio`, `subtareas_hechas` y `subtareas_total` quedaron obsoletas en sep-2026.
- La antigüedad de una tarea se leía de `file.mtime`; por eso las notas no se reescriben sin cambios.

## Estado del plugin
- El plugin Base Board (Joaco) quedó deshabilitado el 18-dic-2026. Su código, su configuración y sus respaldos se conservan (`.obsidian/plugins/base-board-joaco/` y `_sistema/plugin-base-board-joaco/`).
- El historial completo se consulta con vistas nativas de Bases: `_sistema/Historial de Tareas.base` (todas, hechas, descartadas y abiertas al cierre). `Tareas/Tablero de Tareas.base` conserva sus vistas de tabla; su primera vista (tablero del plugin) no se dibuja con el plugin apagado.
- Para volver a habilitarlo: Ajustes → Plugins de la comunidad → «Base Board (Joaco)».
