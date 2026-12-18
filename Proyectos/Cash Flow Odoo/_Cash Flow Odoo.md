---
type: proyecto
estado: activo
temas: [cash-flow, odoo, dwh, evidence]
inicio: 2026-10-26
responsable: "[[Joaquín Herrera]]"
estado_al: 2026-12-15
---

# Cash Flow Odoo

**Objetivo**: Cash flow desde Odoo: su estructura, la carga diaria al DWH, la conciliación con la planilla y con Evidence, y cómo reproducirlo.

## Contexto
- 2026-10-26 · Diferencias del cash flow de Odoo con Evidence y conciliación por país: [[2026-10-26 Cash flow en Odoo — diferencias con Evidence (Rafa y Pablo)]], [[2026-10-26 Conciliación del cash flow por país, partiendo por Chile (Rafa)]], [[2026-10-27 Cash flow en Odoo — FCF, estructura y Payments (Rafa)]].
- 2026-10-29 · Inconsistencias históricas y criterio de períodos cerrados: [[20261029-01 Inconsistencias del cash flow — respuestas de Rafa y caso Global66 ago-26]].
- 2026-11-19 · Comparación ene–oct 2026 y auditoría: [[20261119-01 Cash flow Odoo v2 vs Evidence — comparación ene–oct 2026 y auditoría]].
- 2026-11-30 · Carga diaria al DWH en producción; estructura, mapa a Evidence y cómo reproducir: [[Cash flow en Odoo (v2) — estructura, mapa a Evidence y cómo reproducir]]. Formato anterior: [[Cash flow — estructura nueva vs formato Causal]].
- Historial de la tarea en Obsidian (archivo): [[Cash flow en Odoo]] (T-100).
- 2026-12-18 · Paso a tipo de cambio de cierre en la planilla «Cash flow (Causal)» (24-sep-2026): la regla ya está en [[Cash flow — estructura nueva vs formato Causal]]. Quedó abierta la diferencia entre el Balance Sheet y el cash flow al 30-jun-2026, que se explica por fuentes distintas y por saldos de pasarelas que faltan. El 25-sep Joaquín propuso a [[Pablo Lucero]] y [[Nicolás Astudillo]] un plan: un solo perímetro de caja, remapeos en la consolidación y un control mensual. A esa fecha esperaba la decisión del CFO. Las cifras y los permalinks al 2026-09-25 están en la nota de origen. Fuente: [[Slack — Cash Flow (Causal) pasa a tipo de cambio de cierre mensual]]
- 2026-12-18 · Free cash flow del formato nuevo (DM con Pablo Lucero, 8-oct-2026): el criterio de dejar fuera del FCF el Loan y el Equity financing ya está en [[Cash flow — estructura nueva vs formato Causal]]. En el mismo hilo se discutió excluir además el efecto del tipo de cambio, el pago de deuda y los intereses ganados; según el hilo, Pablo haría esos cambios al pasar el cash flow a Odoo. Cómo quedó el FCF en Odoo: [[Cash flow en Odoo (v2) — estructura, mapa a Evidence y cómo reproducir]]. Los permalinks del FCF y de la caja de cierre de Q3'26 están en la nota de origen. Fuente: [[Slack — Cash Flow nuevo formato, FCF excluye Loan y Equity y caja Q3 cuadra a 12,64M]]
- 2026-12-18 · Planilla «Cash flow (Causal)» del 4-nov-2026 (llega cada hora a `finance.cash_flow`): ese día trajo tres cambios a la vez. Uno, la columna `Company` (razón social). Dos, los movimientos de SC3 SpA y Software Reservo desde sep-26. Tres, unas 950 filas de saldos por banco desde 2021, que vienen de la pestaña Pasarelas porque la QUERY «Para Abacum» la exporta completa. Ese bloque de bancos no mueve el saldo final ni el FCF, pero cae en «Finance» y rompe el estado de flujo, los saldos por país y los tests. Rafael Rodríguez corrigió la razón social y la moneda de los bancos de Reservo en oct-26. Joaquín propuso tres cosas: separar AgendaPro, Reservo y Consolidado con la razón social publicada en dbt (no con la regla «cuenta que nace con saldo inicial»), sacar el M&A del FCF y revisar el DAP BICE, que aparece duplicado desde ene-24. Quedó abierto desde qué mes se consolida Reservo en la caja; al 13-nov Pablo no había respondido en el hilo. La caja de oct-26 incluye los pagos de la compra de Reservo, que Rafa confirmó como tres pagos distintos. Los montos, las cifras de septiembre y el permalink están en la nota de origen. Fuente: [[Slack — Caja de septiembre cambia solo por Reservo (planilla Cash flow Causal del 4-nov)]]
- 2026-12-18 · Incidente del 5-nov-2026 en la carga de la planilla de caja al DWH: al sumar Reservo a la pestaña cash_flow de «2026 DWH Loading» se perdió la columna `amount_usd` y apareció la columna `company`. Los tableros de caja del Board Book quedaron sin USD desde el 4-nov a las 16:27. Joaquín repuso la columna. Israel Gutiérrez pidió ampliar el IMPORTRANGE de `Dataset!A1:H25000` a `Dataset!A1:H`, porque con el rango cerrado quedaban sin USD casi todo México, Inc, SC3 y Reservo. En el hilo no quedó confirmado que se haya corregido. Los permalinks están en la nota de origen. Fuente: [[Slack — finance.headcount suma a Reservo con columna employer (y la carga del cash flow pierde amount_usd)]]


## Tablero (Notion)
- [Cash flow en Odoo](https://app.notion.com/p/401ab34c233b80e59ec2d863538e559e) · Status pendiente de confirmación (enlace citado en el registro del 1-dic).
- Estado al 2026-12-15: la carga diaria al DWH corre desde el 30-nov; en el FP&A Weekly del 15-dic quedó pendiente terminar la comparación entre la planilla y la tabla del DWH con unas cinco explicaciones de las diferencias ([[2026-12-15 FP&A Weekly]]). Lo demás, pendiente de confirmación en Notion.

## Notas de este proyecto
Los análisis de este frente anteriores al 18-dic-2026 siguen en `Proyectos/Ad hoc/` y se enlazan arriba. Los nuevos van en esta carpeta con id `AAAAMMDD-NN Título` (NN único en toda la bóveda para ese día).
