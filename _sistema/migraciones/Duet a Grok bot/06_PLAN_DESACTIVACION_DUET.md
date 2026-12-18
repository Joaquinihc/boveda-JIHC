# 06 · Plan de desactivación de Claude Duet

**Nada de esto se ejecutó.** Es una propuesta para que la apliques tú, por etapas. Todas las rutinas, canales e integraciones siguen exactamente como estaban el 18-dic-2026.

---

## 1. Clasificación

Categorías: **Mantener** (sigue donde está) · **Migrar a Grok Bot** · **Consolidar** (se junta con otra pieza) · **Eliminar por redundancia** (ya no aporta o lo cubre otra cosa) · **Revisar conmigo** (falta una decisión tuya).

### Rutinas

| Ítem | Dónde vive | Clasificación | Por qué |
|---|---|---|---|
| R1 Morning brief | Duet | **Migrar a Grok Bot** | Es el núcleo del asistente ejecutivo |
| R2 Heartbeat (check-ins) | Duet | **Migrar a Grok Bot** | Seguimiento durante el día; mismo criterio «solo si es nuevo y accionable» |
| R3 Revisión diaria COBEC | Claude Code | **Mantener** | Usa DWH y termina sola después del 25-dic |
| R4 Revisión RIELA + 6 cuentas | Claude Code | **Mantener** | Usa DWH y termina sola después del 25-dic |
| R5 Bóveda — Mantenimiento mensual | Claude Code en tu Mac | **Mantener** | Trabaja sobre archivos locales |
| R6 Bóveda — Reuniones | Claude Code en tu Mac | **Revisar conmigo** | Si Grok Bot también resume reuniones, habrá dos fuentes de verdad. Decide cuál se queda |
| R7 Bóveda — Monitor (desactivada) | Claude Code | **Eliminar por redundancia** | El brief de Grok cubre lo mismo |
| R8 Bóveda — Slack (desactivada) | Claude Code | **Eliminar por redundancia** | Lo cubre el seguimiento de Slack de Grok |
| R9 Bóveda — PRs propios (desactivada) | Claude Code | **Revisar conmigo** | Grok probablemente no lee GitHub; decide si la reactivas en Claude Code |
| R10 Bóveda — Sync Notion ↔ Tareas (desactivada) | Claude Code | **Consolidar** | Con la skill `sync-tareas` y la revisión de tablero de Grok (C1) |
| R11 Precio de Dermi (apagada, no borrada) | Duet | **Eliminar por redundancia** | Cumplió su función; pediste eliminarla el 16-dic |
| R12 Watch Registros noviembre | Duet | **Eliminar por redundancia** | Su sesión está archivada |
| R13 Watch Remuneraciones noviembre | Duet | **Eliminar por redundancia** | Era para el cierre de noviembre |

### Comportamientos de canal

| Ítem | Clasificación | Por qué |
|---|---|---|
| C1 Tablero de prioridades | **Migrar a Grok Bot** | Seguimiento puro, con reglas claras |
| C2 Weekly con Pablo | **Consolidar** | En la revisión de los lunes de C1 (mismo tablero, misma fuente) |
| C3 Reservo | **Consolidar** | Los seguimientos de hilos van al seguimiento de Slack de Grok. La investigación en repo y DWH se queda en Claude Code |
| C4 Práctica de Finanzas | **Migrar a Grok Bot** | Seguimiento de un grupo de Slack y calendario |
| C5 Seguimiento del cierre | **Revisar conmigo** | Placeholders sin llenar ([hora], nombres); mezcla seguimiento (Grok) con análisis (Claude Code) |
| C6 Revisión del P&L | **Mantener** (en Claude Code/Cowork) | Trabajo analítico con archivos |
| C7 Clasificación de CECOs | **Mantener** (en Claude Code/Cowork) | Necesita DWH y toca datos de nómina; no debe pasar a Grok |
| C8 Monitor del Cash Flow de Odoo | **Revisar conmigo** | Los logs están en tu Mac; ni Duet ni Grok los leen. Opciones: que el propio job te notifique, o que Grok lea solo la hoja de respaldo |

### Otros elementos de Duet

| Ítem | Clasificación | Por qué |
|---|---|---|
| Memoria de Duet (canal principal y canales) | **Migrar** a Obsidian | Ver `05_CONTEXTO_PARA_OBSIDIAN.md` |
| Archivos `open_items/` diarios | **Migrar** a Notion u Obsidian | Ver `04_COMPROMISOS_ABIERTOS.md` |
| Tareas abiertas en Duet (8) | **Revisar conmigo** | Cerrar o pasar a Notion antes de apagar |
| Los 8 canales | **Eliminar por redundancia** (al final) | Una vez migradas sus reglas |
| Conectores | **Mantener** | Los usan Claude Code y Cowork; no tocarlos |

---

## 2. Plan por etapas

### Etapa 0 · Preparar (tú, antes de cambiar nada)

1. Revisa los documentos 01 a 05 y corrige lo que esté mal.
2. Llena los placeholders que quieras conservar: día y hora del weekly, hora del resumen de cierre, umbrales de revisión del P&L.
3. Confirma qué conectores tendrá Grok Bot: correo, calendario, Slack, Notion. Si no tiene alguno, la ficha que lo usa no se puede migrar tal cual.
4. Decide los ítems marcados «Revisar conmigo».

### Etapa 1 · Correr en paralelo

1. Configura en Grok Bot: brief de la mañana (R1), avisos durante el día (R2) y revisión del tablero (C1 con C2). Los prompts están en `02_RUTINAS_DUET.md` y `03_SEGUIMIENTO_PROFESIONAL.md`.
2. Deja Duet encendido y compara durante una semana hábil. Ojo: el 25-dic es feriado y la semana del 21 tiene poco volumen, así que la comparación puede quedar corta.
3. Anota qué detectó uno y no el otro.

### Etapa 2 · Pasar el estado

1. Lleva los compromisos de `04_COMPROMISOS_ABIERTOS.md` a Notion (tablero) u Obsidian.
2. Cierra o mueve las 8 tareas abiertas de Duet. Las que vencen pronto (Riverwood 22-dic, Javier 21-dic, Budget 21-dic) conviene resolverlas antes de apagar.
3. Copia a Obsidian el contexto de `05_CONTEXTO_PARA_OBSIDIAN.md`.

### Etapa 3 · Apagar Duet

1. Apaga el morning brief y los check-ins. Puedes pedirlo en el canal principal de Duet.
2. Borra la rutina horaria de Dermi (R11) y los dos watches (R12, R13), si ya no los quieres.
3. Archiva los canales que migraste.

### Etapa 4 · Lo que sigue funcionando sin Duet

- R3 y R4 en Claude Code terminan solas después del 25-dic.
- R5 (bóveda) corre el 1-ene-2027 si tu Mac está encendido.
- El job del Cash Flow sigue corriendo en tu Mac; sin C8 nadie te avisará si falla, salvo que decidas otra cosa en la Etapa 0.
- Recordatorio que solo tenía Duet: el último día hábil de diciembre hay que agregar en la hoja de control del Cash Flow la fila de enero 2027 (cambio de año).

---

## 3. Riesgos

| Riesgo | Mitigación |
|---|---|
| Compromisos que solo Duet seguía (el archivo diario) | Etapa 2: pasarlos a Notion antes de apagar |
| Grok Bot sin acceso al DWH o a GitHub | Esas piezas quedan en Claude Code (C3 investigación, C6, C7, R3, R4, R9) |
| Duplicar avisos durante el paralelo | Es temporal; anota cuál prefieres |
| Que Grok envíe mensajes en tu nombre | Los prompts lo prohíben; confírmalo también en la configuración de Grok |
| Perder la regla de no hacer acciones no-SELECT en el DWH | Está en `05_CONTEXTO_PARA_OBSIDIAN.md`; repítela en la configuración de Claude Code |

## 4. Vuelta atrás

Mientras no borres los canales ni la memoria, puedes volver a encender el brief y los check-ins de Duet y todo queda como estaba.
