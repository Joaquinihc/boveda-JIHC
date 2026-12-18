# 07 · Análisis de la migración Duet → Grok Bot

Hecho por Claude Code el 18-dic-2026 sobre los documentos 01 a 06 de esta carpeta, contrastados con la bóveda (`AGENTS.md`, tareas locales, registro y skills) y la memoria de Claude. No se transfirió nada a Grok ni a otros servicios. Clasificación: profesional restringida (describe procesos internos y conectores).

**Resumen**: Grok asume un solo papel, el de asistente ejecutivo (brief, avisos, tablero y seguimiento). Todo lo que necesita el DWH, los repos, archivos locales o datos de personas se queda en Claude. Las reuniones siguen con un único proceso: la tarea Reuniones de Claude. `sync-tareas` queda fuera. El paquete para Grok son 4 documentos (~27 KB).

## 1. Inventario consolidado de responsabilidades
| Responsabilidad | Hoy | Destino | Por qué |
|---|---|---|---|
| Brief de la mañana (R1) | Duet | **Grok** | Núcleo del asistente ejecutivo |
| Avisos durante el día (R2) | Duet | **Grok** | Mismo criterio: solo lo nuevo y accionable |
| Revisión del tablero (C1) y weekly con Pablo (C2) | Canales de Duet, sin rutina | **Grok**, el weekly dentro de la revisión de los lunes | Misma fuente y mismo tablero |
| Seguimiento de hilos de Reservo (C3) | Canal de Duet | **Grok** (seguimiento) · **Claude** (investigación en DWH y repos) | Separar seguir de analizar |
| Práctica de Finanzas (C4) | Canal de Duet | **Grok** solo fechas y menciones · CVs y evaluaciones fuera de Grok y de la bóveda | Es información confidencial de personas |
| Seguimiento del cierre (C5) | Canal de Duet, valores sin llenar | **Grok** (sección «Cierre» del brief mientras la tarjeta de cierre no esté en Done) · análisis en **Claude** | Decidido el 18-dic |
| Revisión del P&L (C6) | Canal de Duet | **Claude** | Trabajo analítico con archivos |
| Clasificación de CECOs (C7) | Canal de Duet | **Claude** | DWH y datos de nómina |
| Monitor del job de cash flow (C8) | Canal de Duet | **Claude** (el job). El aviso de fallo debe salir del propio proceso de carga (cambio pendiente); Grok no infiere el resultado | Decidido el 18-dic; los logs están en el Mac |
| Revisiones diarias COBEC y RIELA (R3, R4) | Claude Code | **Claude**, terminan solas después del 25-dic | Usan el DWH; temporales |
| Reuniones → bóveda (R6) | Claude, mar y vie | **Claude**, único proceso | Decisión del 18-dic: una sola destilación |
| Mantenimiento mensual (R5) | Claude, día 1 | **Claude** | Archivos locales |
| Monitor, Slack, PRs y Sync (R7 a R10) | Claude, desactivadas desde el 26-nov | **Eliminar** | Retiradas; `sync-tareas` queda fuera de la arquitectura |
| Watches de Dermi, registros y remuneraciones (R11 a R13) | Duet, apagados | **Eliminar** (en Duet) | Cumplieron su función |
| Memoria de Duet (cómo trabajas, reglas, personas) | Duet | **Hecho**: `_sistema/agentes/` | Contexto portable con una sola copia por regla |
| Decisiones de métricas y contabilidad (doc 05 § 3) | Memoria de Duet | **Hubs y Biblioteca** de la bóveda (ver § 4) | Conocimiento permanente |
| Compromisos abiertos (doc 04, `open_items`) | Duet | **Notion** | Único tablero; la bóveda no guarda tareas |
| 8 tareas abiertas en Duet | Duet | **Joaquín**: cerrar o pasar a Notion antes de apagar | — |

## 2. Instrucciones obsoletas que Grok debe ignorar
- `sync-tareas` y la sincronización Notion ↔ `Tareas/` (incluida la «consolidación» que propone el doc 06 para R10).
- El Monitor de la bóveda y su canal #tablero-bóveda-jihc.
- Cualquier referencia a un «tablero personal de tareas de Obsidian»: `Tareas/` es archivo desde el 26-nov-2026.
- Usar el archivo diario `open_items` como lista de tareas: los compromisos viven en Notion.
- El formato de tarjeta de 5 capítulos (4-dic) y «cada tarjeta empieza con Pendientes y decisiones con Pablo»: rige la skill `registro-tareas-tablero` de Claude.
- Revisar «PRs propios» en el brief: Grok no lee GitHub.
- Las rutinas COBEC y RIELA después del 25-dic, y los watches R11 a R13.
- Resumir CVs o preparar resúmenes de postulantes (doc 02, C4).

## 3. Contradicciones con la bóveda actual
| Export | Dice | La bóveda dice | Resolución |
|---|---|---|---|
| 05 (ubicaciones sugeridas) | Crear `Decisiones/`, `Procedimientos/`, `Cómo trabajo.md`, `Reglas para agentes.md` y `Fuentes de datos.md` | Regla dura 8: no crear carpetas temáticas | Se usó `_sistema/agentes/` (ya existe) y las decisiones van a los hubs y a Biblioteca |
| 05 § 4 | `sync-tareas` es una skill vigente para guardar en la bóveda | Retirada el 26-nov | Fuera de la arquitectura |
| 06, R6 | «Revisar conmigo» si Grok también resume reuniones | Un solo proceso | Decidido el 18-dic: solo la tarea Reuniones de Claude |
| 06, R10 | Consolidar con `sync-tareas` | Excluida | Eliminar |
| 02, C4 | «Si llega un CV, hazme un resumen» | `AGENTS.md` § 10: confidencial de personas | Eliminado de `GROK.md` |
| 02, R1 vs R2 | El brief corre todos los días; los avisos, de lunes a viernes | — | Decidido el 18-dic: sin briefings ni seguimientos ordinarios en fines de semana ni feriados laborales de Chile |
| 03 § 1.2 | Formato de tarjeta con «Pendientes y decisiones con Pablo» | Skill `registro-tareas-tablero` | Rige la skill; la duda queda anotada en `Preferencias de trabajo.md` |
| 05 § 1 | «Estoy migrando el tablero a Notion» | Migrado el 26-nov | Obsoleta |

## 4. Conocimiento profesional que falta documentar en la bóveda
Decisiones del doc 05 § 3 sin rastro en la bóveda (búsqueda del 18-dic). Destino propuesto, con `guardar-en-boveda` y plan aprobado:
| Decisión (marca de Duet) | Destino propuesto |
|---|---|
| Speaknosis no es revenue de IA [Recordado] | Propuesta a la skill oficial (las fichas de `Biblioteca/Metricas` son su espejo) o línea en el hub Márgenes |
| CECO Reservo/SC3: AE → G1129 Payroll AE (26-nov) [Acordado] | `Guía clasificación de personas (headcount)` § 8 (G1107 ya aparece) |
| CECO MKP-ISR-CL en el seed de headcount, PR #553 [Recordado] | `finance.headcount — employer…` |
| Créditos promocionales de la pausa de IA de diciembre: se reconoce el revenue (11-dic) [Tuyo] | Hub Waterfall OTC o OKRs § Contexto |
| Congelamiento de dbt durante el cierre, con excepciones etiquetadas `cierre-excepcion` [Recordado] | `Biblioteca/Metodologias` (procedimiento de cierre) — confirmar primero que sigue vigente |
| Merchants = vigente + al menos un pago, en columnas nuevas y con meses cerrados congelados (8-dic) [Acordado] | `dwh.mrr — venues, is_active e is_active_and_paid` |

Parcialmente documentadas (verificar antes de duplicar): MRR 0 con suscripción viva = downgrade (2-dic); Vambe y Prisma como MRR de IA (1-dic); tipos de cambio del banco central vía Odoo (3-dic). Propuestas todavía sin aprobar (no se guardan como definitivas): revenue de IA = MRR + cobros únicos (18-dic) y corrección de merchants de meses cerrados (17-dic).

Procedimientos recurrentes del doc 05 § 4 sin nota propia: Flash Revenue mensual y entrega del Headcount Database (día 27). Basta una línea en el hub que corresponda; no requieren notas nuevas.

## 5. Automatizaciones que se simplifican
1. Brief, avisos y revisión del tablero: tres piezas de Duet pasan a ser **un solo asistente con tres momentos** en Grok.
2. Weekly con Pablo (C2): entra a la revisión de los lunes; no necesita una rutina propia.
3. Seguimiento de Reservo (C3): entra al seguimiento general de Slack de Grok.
4. R7 a R10: borrarlas de la app de Claude (desactivadas desde el 26-nov). Lo mismo con las 2 tareas antiguas de agosto que apuntan a una ruta vieja.
5. `sync-tareas`: borrarla de «My Uploads».
6. R11 a R13: borrarlas en Duet.
7. C8 (cash flow): lo más simple es que el propio job te avise si falla, sin otro agente vigilando. Decisión tuya.
8. Recordatorio del cambio de año en la hoja «Control» del cash flow (último día hábil de diciembre): proponerlo como ítem de la tarjeta de Notion del cash flow, no como rutina.

## 6. Funciones que siguen en Claude
Reuniones → bóveda · Mantenimiento mensual · `guardar-en-boveda` y `recuperar-contexto` · carga diaria del cash flow de Odoo · revisiones COBEC y RIELA hasta el 25-dic · revisión del P&L y del cierre · clasificación de CECOs y nómina · PRs de dbt y Evidence · carga de la planilla de OKR · costos de API keys · puente del EBITDA del mes · ejecución o supervisión de traspasos con acceso a datos.

## 7. Paquete mínimo de contexto para Grok Bot
Desde el 18-dic se pega un solo documento generado: `_sistema/agentes/GROK_ONBOARDING.md` (se regenera con `python3 _sistema/agentes/generar_grok_onboarding.py`). Contiene, sin duplicados:
1. `GROK.md`, secciones 1 a 6 (~6 KB)
2. `_sistema/agentes/Contexto profesional.md` (~7 KB)
3. `_sistema/agentes/Preferencias de trabajo.md` (~6 KB)
4. `_sistema/agentes/Protocolo multiagente.md` (~7 KB)

**No se pegan**: `AGENTS.md` (opera la bóveda, a la que Grok no accede), estos exports, la memoria de Claude, notas de la bóveda ni el doc 04 (los compromisos van a Notion). La primera exportación de memoria que ya importaste en Grok conviene revisarla contra este paquete: si trae reglas obsoletas (§ 2) o contradicciones (§ 3), corrígelas allá.

## 8. Pasos para Joaquín, en orden
1. Revisar en Grok la memoria ya importada contra los § 2 y 3, y confirmar sus conectores (correo, calendario, Slack, Notion).
2. Pegar `_sistema/agentes/GROK_ONBOARDING.md` (§ 7).
3. Una semana hábil en paralelo con Duet (la semana del 21-dic tiene poco volumen; quizá convenga extenderla).
4. Llevar a Notion los compromisos del doc 04 y cerrar o mover las 8 tareas abiertas de Duet (las que vencen el 21 y el 22-dic, antes).
5. Apagar el brief y los check-ins de Duet y archivar sus canales.
6. ~~Decidir C5, C8 y fines de semana~~: decidido el 18-dic (ver § 1 y § 3). Queda pendiente que el proceso de carga del cash flow avise sus propios fallos.
7. Guardar las decisiones del § 4 con `guardar-en-boveda`.
8. Archivar esta carpeta.
