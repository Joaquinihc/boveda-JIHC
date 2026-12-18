---
type: recurso
---

# Cómo funciona esta bóveda (versión humana)

**La regla de oro**: las carpetas dicen *qué tipo de cosa* es una nota o *a qué proyecto pertenece*. Los temas (churn, pos, cash-flow, reservo…) van como tags en el frontmatter, nunca como carpetas.

- **Qué hacer** → Notion, [FP&A Priorities](https://app.notion.com/p/agendapro/FP-A-Priorities-2abab34c233b806a9e0ae0c39fdc9506). La bóveda no guarda tareas: guarda lo que sabemos y por qué.
- Algo nuevo y dudoso → **Inbox/**. Se revisa en la pasada semanal (10 minutos, desde la portada).
- Lo que escribo yo, día a día → **Journal/**. Los agentes no escriben ahí (salvo el resumen mensual del mantenimiento).
- Un análisis con nombre y fecha → carpeta de su proyecto en **Proyectos/**, con id `AAAAMMDD-NN`. Sin proyecto → `Proyectos/Ad hoc/`.
- Cada proyecto tiene su hub `_Nombre.md`: objetivo, contexto, enlace a su tarjeta de Notion y la línea «Estado al …» con la propiedad `estado_al`. Es lo primero que se lee al retomar.
- **Biblioteca/** es lo reutilizable: fichas de métricas (metodología, sin cifras; espejo de la skill oficial), SQL de referencia, metodologías, recursos.
- **Reuniones/** guarda solo el destilado (≤5 acuerdos + mis acciones + enlace a Notion). Lo crea una tarea automática los martes y viernes.
- Proyecto terminado → arrastrar su carpeta a **Archivo/**.
- **Tareas/** es el archivo del tablero de Obsidian hasta el 26-nov-2026: solo lectura. Se consulta en [[_sistema/Historial de Tareas.base|Historial de Tareas]].

**Home.md** se arma solo con Bases: si el frontmatter está bien, la portada está bien.

**Agentes** (Claude, Grok Bot): sus reglas están en [[AGENTS]] (fuente única); `CLAUDE.md` y `GROK.md` agregan lo propio de cada uno. El contexto portable para un agente nuevo está en `_sistema/agentes/`.

**Respaldo**: Obsidian Git sube la bóveda a un repo privado de GitHub solo mientras Obsidian está abierto (hoy cada 2 horas). Los detalles y el respaldo objetivo están en [[AGENTS]] § 9.

Las plantillas están en `_sistema/plantillas/` (Cmd+P → *Templates: Insert template*) y los procedimientos de las tareas automáticas en `_sistema/tareas-locales/`.
