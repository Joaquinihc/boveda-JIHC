# 05 · Contexto para documentar en Obsidian

Lo que Duet sabe y que conviene que viva en tu bóveda, para que cualquier agente (Grok Bot, Claude Code, Cowork) lo encuentre.

Marcas: **[Tuyo]** lo dijiste tú · **[Acordado]** decisión con otra persona, según mensajes · **[Recordado]** Duet lo anotó trabajando · **[Propuesto]** aún sin aprobar.

No incluye sueldos, montos de clientes, credenciales ni datos personales sensibles.

Sugerencia de ubicación entre paréntesis; ajústala a la estructura de tu `CLAUDE.md`.

---

## 1. Cómo trabajo (→ `Cómo trabajo.md`)

- Escribo en español con asistentes; con personas externas, en inglés. [Tuyo]
- Prefiero entregables visuales (gráficos) por sobre reportes escritos. [Tuyo]
- Quiero aprobar antes de cualquier acción externa o de compartir algo. [Tuyo]
- Trabajo iterativo y detallista; me gustan varias variantes de un borrador. [Tuyo]
- Quiero ver la metodología detrás de cada número. [Tuyo]
- Entrega por etapas, con aprobación antes de compartir. [Tuyo]
- **Regla**: preguntarme antes de abrir PRs, ejecutar modelos dbt o hacer cualquier acción que no sea SELECT en el Data Warehouse. [Tuyo]
- Herramientas: DBeaver, Notion, Google Sheets/Excel, Obsidian como registro y memoria, Claude Code (VS Code), Claude Cowork. [Tuyo]
- Estoy migrando mi tablero personal de tareas de Obsidian a Notion. [Tuyo]
- Quiero un reporte semanal personal con gráficos y un agente que me diga qué revisar. [Tuyo]

## 2. Reglas de trabajo con agentes (→ `Reglas para agentes.md`)

- Nunca escribir a nadie en mi nombre sin mi aprobación. [Tuyo]
- No tocar tarjetas de Notion de otras personas; no tocar el Notion de Espe. [Tuyo]
- No entrar a #comité-fintech (no soy miembro); para temas de márgenes, DM directo. [Tuyo, 17-dic]
- Seguimiento de Reservo: si un hilo con Christopher o Sebastián lleva más de 2 días sin respuesta, proponerme un mensaje; nunca enviarlo sin aprobación. [Tuyo, 30-nov]
- Las correcciones al P&L Master no van a Nicolás: las hacemos Pablo y yo. [Tuyo, 27-nov]
- Tablero: una tarjeta = un frente; máximo 3 In progress + «Cierre de mes»; propuestas numeradas que respondo «1 sí, 2 no». [Tuyo]

## 3. Decisiones de métricas y contabilidad (→ `Decisiones/`)

| Decisión | Fecha | Con quién | Marca |
|---|---|---|---|
| Reservo software cuenta como MRR de suscripción en el Flash | 1-dic | Pablo, Julio | [Recordado] |
| Vambe y Prisma cuentan como MRR de IA | 1-dic | Pablo, Julio | [Recordado] |
| Speaknosis no es revenue de IA | — | — | [Recordado] |
| MRR en 0 con suscripción viva = downgrade, no churn; el revenue waterfall usa el estado de la suscripción | 2-dic | Pablo, Julio | [Recordado] |
| Merchants = vigente + al menos un pago, en columnas nuevas (sin cambiar is_active), congelando meses cerrados | 8-dic | Felipe | [Acordado] |
| CECO Reservo/SC3: MDR → G1107 Payroll MDR; AE → G1129 Payroll AE | 26-nov | Pablo | [Acordado] |
| CECO MKP-ISR-CL en el seed de headcount (PR #553) | 30-nov | — | [Recordado] |
| Tipos de cambio: pasar a tasas del banco central vía Odoo | 3-dic | Nicolás | [Acordado] |
| Créditos promocionales de la pausa de IA de diciembre (Sabrina): se reconoce el revenue porque vuelven en enero | 11-dic | Gerencia, según lo que contaste | [Tuyo] |
| Metas de la página Rule of 40 están en MRR recurrente | 11-dic | Página de Pablo (sep) | [Recordado] |
| Revenue de IA = MRR recurrente + cobros únicos, sin doble conteo | 18-dic | Pablo (pendiente) | [Propuesto] |
| Corregir merchants y MRR de meses cerrados mirando todas las suscripciones de cada compañía | 17-dic | Pablo («suena bien», «adelante», a confirmar) | [Propuesto] |
| Congelamiento de dbt durante el cierre (≈30-nov a 9-dic); excepciones con label `cierre-excepcion` | nov | — | [Recordado] |

## 4. Procedimientos recurrentes (→ `Procedimientos/`)

| Proceso | Cuándo | Resumen | Marca |
|---|---|---|---|
| Flash Revenue mensual | Primeros días del mes | Se envía a Pablo y Julio; Julio revisa antes de que salga a inversionistas; Pablo lo envía | [Recordado] |
| Entrega Headcount Database | Día 27, 16:30 | Con Pablo y Gabriela Ríos; Gabriela actualiza «Headcount - Raw» | [Recordado] |
| Reporte a Riverwood | Trimestral | Cap table y ESOP details; además data para talleres de retención y pricing | [Tuyo] |
| Revisión del cierre (P&L y Cash Flow) | Cierre mensual | Por sociedad: CL, CO, AR, MX, USA; skill que genera `*_con_motivos.xlsx` vs export crudo | [Recordado] |
| Carga del Cash Flow de Odoo | L-V 11:30 | Job local en tu Mac; logs en `~/Library/Logs/cargar-cash-flow-odoo/`; respaldo en hoja `cash_flow_odoo` | [Recordado] |
| Weekly report del CFO | Semanal | Skill `weekly-report`: 3 métricas + riesgo + pedido, publicado en el Weekly Reports Ledger de Notion | [Recordado] |
| Revisión del tablero Notion | L-V y lunes | Ver `03_SEGUIMIENTO_PROFESIONAL.md` | [Tuyo] |
| Guardar en bóveda | A demanda | Skills `guardar-en-boveda` y `sync-tareas` | [Recordado] |

## 5. Fuentes de datos (→ `Fuentes de datos.md`)

- DWH Redshift (agendapro-dwh): esquemas `finance`, `dwh_finance`, `reservo`, `staging`. Solo SELECT. [Recordado]
- `finance.headcount` es la taxonomía de CECO. [Recordado]
- `reservo.subscription_mrr` y `dwh.mrr` para MRR. [Recordado]
- Repos: agendapro-dbt (modelos y seeds) y agendapro-dashboards-evidence (board book, métricas, `docs/RESERVO_COVERAGE.md`, `METRIC_DEFINITIONS.md`). [Recordado]
- Chargebee para suscripciones; Odoo como ERP contable; Buk para nómina. [Recordado]
- Notion «Prioridades» para el tablero FP&A. [Tuyo]
- Skill `finance-metric-definitions` con las definiciones oficiales. [Recordado]

## 6. Personas (→ `Personas/`)

Solo lo que aparece en mensajes o memoria. Donde no conozco el rol, lo digo.

| Persona | Relación de trabajo | Marca |
|---|---|---|
| Pablo Lucero | CFO; reunión semanal FP&A contigo; decide CECO, board book y definiciones; mantiene contigo el P&L Master | [Tuyo] |
| Julio | Participa en el Budget 2027 y revisa el Flash antes de inversionistas. Rol no confirmado | [Recordado] |
| Nicolás Astudillo | Contabilidad; registra en Odoo, incluida la nómina; aprueba PRs | [Tuyo] |
| Rafael Rodríguez | Contabilidad | [Tuyo] |
| Israel | Datos; revisor de PRs de dbt; tablero de tickets de datos | [Recordado] |
| Felipe | Define métricas de merchants contigo. Rol no confirmado | [Recordado] |
| Gabriela Ríos | Headcount y Buk | [Recordado] |
| Christopher Lagos | Reservo; definiciones de métricas del grupo | [Tuyo] |
| Sebastián Hevia | CTO | [Tuyo] |
| Alex | Finanzas, cobranza y facturación; proceso de práctica | [Tuyo] |
| Josefina Brito, Espe Vergara | Proceso de práctica | [Tuyo] |
| Javier | Practicante, empieza el 21-dic | [Recordado] |
| Sabrina | IA de Beauty (créditos y cupones) | [Tuyo] |
| Carlos | Sedes B2B3 y payback. Rol no confirmado | [Recordado] |
| Rodri | Costos de IA por conversaciones, junto a Israel. Rol no confirmado | [Recordado] |
| Ignacio Embry | Márgenes / comité fintech | [Recordado] |
| Alexander Orellana | Finanzas; recibe la revisión diaria COBEC | [Recordado] |
| Karla | SDR de Reservo (CECO pendiente) | [Recordado] |
| Rob (RWCM) | Contacto externo | [Tuyo] |

## 7. Proyectos activos (→ una nota por proyecto)

- Budget 2027 (cierre con Julio el 21-dic).
- Riverwood: data request (vence 22-dic).
- Revenue de IA: definición con cobros únicos, PRs dbt #606 y Evidence #1016.
- Corrección de merchants y MRR históricos (dos PRs dbt en borrador).
- Costos de IA por vertical y por conversaciones.
- Cash flow por país y consolidado (FCF proforma), pedido de Pablo el 18-dic.
- Práctica de Finanzas (ene-2027).
- Definiciones AgendaPro–Reservo.
- Add-on escalonado en Chargebee.

El estado de cada uno está en `04_COMPROMISOS_ABIERTOS.md`.
