# 01 · Inventario de Claude Duet

Auditoría de solo lectura hecha el 18-dic-2026 (hora de Santiago, UTC-3). No se cambió, pausó ni borró nada.

**Cómo leer las marcas**
- **[Verificado]**: lo vi hoy en la configuración (lista de rutinas, instrucciones de canal, memoria, Tasks, sesiones).
- **[Recordado]**: sale de lo que Duet o sus hilos hicieron y dejaron escrito en memoria o en mensajes, no de una configuración.
- **[No verificado]**: no tuve acceso; se explica qué falta.

---

## 1. Superficie de Duet

| Elemento | Qué es | Estado | Marca |
|---|---|---|---|
| Canal principal «Claude» | Chat principal, recibe el morning brief y los check-ins | Activo | [Verificado] |
| tablero-tareas | Seguimiento del tablero Notion «Prioridades» | Activo, sin rutina propia | [Verificado] |
| weekly-fpa-pablo | Preparar el resumen para la reunión semanal con Pablo | Activo, placeholders [día]/[hora] sin llenar | [Verificado] |
| reservo | Seguimiento de Christopher Lagos, Sebastián Hevia y Pablo sobre Reservo | Activo, 1 tarea abierta | [Verificado] |
| práctica-finanzas | Proceso de práctica de Finanzas | Activo, 1 tarea abierta | [Verificado] |
| cierre-seguimiento | Ventana de cierre mensual por sociedad | Activo, placeholders sin llenar | [Verificado] |
| revisión-pl | Revisión horizontal del P&L | Activo, umbrales sin llenar | [Verificado] instrucciones · [No verificado] su memoria |
| clasificación-cecos | Revisión de CECO y nómina | Activo | [Verificado] |
| cash-flow | Vigilar el job local que carga el Cash Flow de Odoo | Activo, sin rutina propia | [Verificado] |

Las instrucciones completas de cada canal están en `/mnt/project-files/canales-duet/canales-e-indicaciones.md` (creado el 18-dic) y resumidas en `03_SEGUIMIENTO_PROFESIONAL.md`.

No existe un canal «riverwood». En el chat del 30-nov («Cómo funciona Claude Duet») se diseñó uno, pero no está entre los 8 canales. [Verificado]

---

## 2. Rutinas programadas (13 en total)

Fuente: lista de rutinas de la cuenta, con las completadas incluidas, dos páginas. [Verificado]

| # | Nombre | Origen | Estado | Horario (TZ) | Última ejecución |
|---|---|---|---|---|---|
| R1 | Morning brief | Duet, servidor, canal principal | **Activa** | 08:00 Santiago diario (`6 11 * * *` UTC) | 18-dic 06:06 UTC, OK (corrió antes de hora) |
| R2 | Heartbeat (check-ins) | Duet, servidor, canal principal | **Activa** | Cada 3 h: `36 10,13,16,19,22 * * *` UTC = 07:36, 10:36, 13:36, 16:36, 19:36 Santiago. Horas de silencio 23 a 8, así que la de 07:36 probablemente no publica | 17-dic 22:36 UTC |
| R3 | Revisión diaria 64297 COBEC: merchants, POS y revenue por terminal | Claude Code (rutina web) | **Activa, termina 25-dic** | 08:00 Santiago, 18 a 25-dic | 18-dic 11:02 UTC, OK |
| R4 | Revisión diaria DWH: 6 cuentas de Pablo + lote cancelado por RIELA | Claude Code (rutina web) | **Activa, termina 25-dic** | 09:00 Santiago, 18 a 25-dic | 18-dic 12:06 UTC, OK |
| R5 | Bóveda — Mantenimiento mensual | Claude Code en su Mac | **Activa** | Día 1 de cada mes, 10:00 Santiago | 1-dic; próxima 1-ene-2027 |
| R6 | Bóveda — Reuniones | Claude Code en su Mac | **Activa** | Martes y viernes 09:40 Santiago | 18-dic 12:40 UTC, OK |
| R7 | Bóveda — Monitor | Claude Code en su Mac | Desactivada 26-nov | L-V 10:00 | — |
| R8 | Bóveda — Slack | Claude Code en su Mac | Desactivada 26-nov | Viernes 12:20 | — |
| R9 | Bóveda — PRs propios | Claude Code en su Mac | Desactivada 26-nov | Viernes 12:00 | — |
| R10 | Bóveda — Sync Notion ↔ Tareas | Claude Code en su Mac | Desactivada 26-nov | L-V 09:15 | — |
| R11 | Precio de Dermi en reservo.subscription_mrr | Duet, canal principal | Desactivada 16-dic (no borrada) | Cada hora 09:47 a 22:47 | 16-dic |
| R12 | Watch terminal «Registros noviembre 2026 en hoja Reservo» | Duet, canal principal | Desactivada 6-dic (se pausó sola al archivarse la sesión) | Cada hora 09 a 22 | 6-dic |
| R13 | Watch terminal «Revisión registro remuneraciones noviembre» | Duet, canal clasificación-cecos | Desactivada 2-dic | Cada hora | 2-dic |

Notas:
- La rutina de Claude Code «Reservo — Vigilancia precio Dermi (diaria 04:45)» se borró el 16-dic. [Verificado en el chat principal]
- No hay recordatorios únicos programados. [Verificado]
- Las rutinas Bóveda corren con Claude Code ligado a su MacBook, en la carpeta `Vault-Obsidian`, con todos los conectores. Cada una lee `CLAUDE.md` y un archivo `_sistema/tareas-locales/Tarea — <nombre>.md`. El contenido de esos archivos está en su Mac. [No verificado: no puedo leer su computador]
- El morning brief y el heartbeat tienen un prompt genérico («Brief version 107»); la lógica real vive en el servidor de Duet. Lo que hacen se documenta por lo que producen. [Verificado su resultado · No verificado su lógica interna]

---

## 3. Comportamientos sin rutina propia

Los 8 canales tienen cadencias escritas en sus instrucciones (por ejemplo tablero-tareas L-V 8:30, cash-flow 11:45), pero **ninguno tiene una rutina programada**. [Verificado: no aparecen en la lista de rutinas]

Su memoria de canal dice en varios casos que la cadencia «aún no está configurada». No pude confirmar si el heartbeat del canal principal cubre esas cadencias. [No verificado]

| Canal | Cadencia escrita | ¿Rutina? |
|---|---|---|
| tablero-tareas | L-V 8:30 resumen ≤5 líneas; lunes revisión con propuestas | No |
| weekly-fpa-pablo | Día hábil anterior a la reunión, 17:00 | No ([día]/[hora] sin llenar) |
| reservo | Seguimiento a 2+ días hábiles sin respuesta; investigación el [día] | No |
| práctica-finanzas | Cuando hay menciones, CVs o plazos | No |
| cierre-seguimiento | Diario a las [hora] en la ventana de cierre | No |
| revisión-pl | Al llegar cada P&L | No |
| clasificación-cecos | Cada cierre de nómina | No |
| cash-flow | L-V 11:45 (log) y 12:15; último día hábil y lunes | No |

---

## 4. Trabajo en curso dentro de Duet

**Tareas abiertas (Tasks)** [Verificado]

| Tarea | Canal | Estado |
|---|---|---|
| Repartir costos de IA por conversaciones | principal | Esperando su revisión |
| Revisar el skill del Budget 2027 para Pablo | principal | Esperando su revisión |
| Explicar los márgenes negativos al comité | principal | Lista para cerrar |
| Preparar la data de Riverwood | principal | Esperando su revisión, vence 22-dic |
| Cuadrar con Carlos las sedes nuevas B2B3 | principal | Esperando su revisión, venció 15-dic, sin movimiento desde 4-dic |
| Auditar mis funciones en Claude Duet (esta) | principal | En curso |
| Preparar la llegada de Javier el lunes | práctica-finanzas | Bloqueada, vence 21-dic |
| Validar el cierre de noviembre de Vambe | reservo | Necesita su decisión |

**Tareas sugeridas** (no aceptadas): hay al menos 9, según el brief del 18-dic. [No verificado: no pude leer la lista de sugeridas]

**Hilos de trabajo del canal principal**: 5 bloqueados (Costos IA, Riverwood, Budget, Carlos B2B3, GeoPagos) y 9 completados. [Verificado]

**Sesiones de Claude Code y Cowork** (primeras 40; hay más) [Verificado parcial]
- Budget 2027: bloqueada, espera su OK.
- Riverwood data request: bloqueada.
- Board Book regla nueva, churn IA y Rule of 40: completada 18-dic; DMs enviados a Pablo e Israel.
- Sesión cloud de réplicas `zz_tmp_ia_*`: bloqueada; las réplicas siguen en `dwh_finance`.
- Cowork «Agentes para finanzas análisis»: bloqueada desde 9-dic.
- Cowork «Bóveda de contexto mejoras»: siguiente paso escribir «Cómo trabajo.md».

---

## 5. Conectores visibles desde Duet

[Verificado: conectores disponibles en esta sesión. Duet no los usa todos de forma programada.]

| Conector | Uso en Duet | Permisos observados |
|---|---|---|
| Gmail | Brief y check-ins leen correo; borradores | Lectura, borradores, envío con aprobación |
| Google Calendar | Brief lee agenda | Lectura y escritura |
| Google Drive / Sheets / Slides | Lectura de hojas (cash_flow_odoo, Headcount) | Lectura y escritura |
| Slack | Brief y check-ins leen DMs y canales; DMs en su nombre con aprobación | Lectura y envío |
| Notion | Lectura del tablero «Prioridades»; propuestas | Lectura y escritura (bloqueado por seguridad en tarjetas compartidas con Pablo) |
| agendapro-dwh (Redshift) | Consultas SELECT | Solo SELECT por su regla |
| Chargebee Data Lookup | Consultas de suscripciones | Lectura |
| AgendaPro Code Explorer / GitHub | Revisión de PRs (dbt, Evidence) | Lectura; PR solo con su permiso |
| Meetings | Notas de reuniones | Lectura |
| Claude Docs / artifacts | Documentos y páginas | Escritura |
| GetonBrd | — | Requiere volver a autorizar |
| Basecamp | — | No conectado |

---

## 6. Memorias

| Almacén | Contenido | Marca |
|---|---|---|
| Memoria del canal principal (`MEMORY.md` + archivos) | Metas, proyectos, personas, pendientes, temas conversados | [Verificado] |
| `open_items/AAAA-MM-DD.md` | Lista diaria del brief (10 al 18-dic) | [Verificado] el del 18-dic; los anteriores no se leyeron |
| Memoria de cada canal | Reglas y estado de cada canal | [Verificado] 7 de 8 · revisión-pl [No verificado] |
| Memoria personal de claude.ai | Perfil, preferencias, áreas, personas | [Verificado] |

---

## 7. Lo que no pude verificar

1. **Memoria del canal revisión-pl**: la herramienta rechazó la lectura.
2. **Tareas sugeridas**: no tengo herramienta para listarlas.
3. **Tareas programadas locales de Cowork** (app de escritorio): no aparecen en la lista de rutinas.
4. **Archivos de procedimiento de la bóveda** (`CLAUDE.md`, `_sistema/tareas-locales/*.md`) y el job `com.joaquinherrera.cargar-cash-flow-odoo`: están en su Mac.
5. **Lógica interna del morning brief y del heartbeat**: vive en el servidor.
6. **Sesiones de Claude Code más allá de las primeras 40.**
7. **Sus proyectos de Claude** (claude.ai Projects): el administrador los tiene desactivados para lectura.
8. **Basecamp**: no conectado.
9. **Si las cadencias de los canales realmente se ejecutan**: no hay rutina que lo garantice.
