---
type: resumen-mensual
mes: 2026-11
creado: 2026-12-01
---

# Resumen 2026-11

> Generado por el mantenimiento mensual. Las decisiones salen de las notas de reunión destiladas (borradores de la tarea Reuniones): verificar en la fuente antes de citar.

## Análisis creados (11)
- **P&L y Centros de Costo** (6): [[20261105-01 Diferencia de cambio y cashback en el P&L Master 2026 (F1003, F1004 y G4004)]] · [[20261105-02 IMSS y nómina de México en el P&L Master 2026]] · [[20261109-01 Auditoría del informe de cierre sobre finance.headcount (octubre 2026)]] · [[20261110-01 Diferencias P&L Master vs Odoo 2026 — qué aplicar]] · [[20261126-01 Tipos de cambio — Google Finance vs banco central (ene–oct 2026)]] · [[20261126-02 Costos de adquisición — revisión de la regla de mínimo 2 personas por línea]]
- **Márgenes por Cliente y Producto** (2): [[20261118-01 Costos por stream — hallazgos versión 1]] · [[20261119-01 Llaves de Software, país y ejecución — hallazgos versión 1]]
- **Ad hoc** (3): [[20261103-01 New Merchants y Merchants de Reservo — definiciones finales y cuadre con Pablo Saintard]] · [[20261105-01 Revenue share de Vambe y comisiones de Mercado Pago en el cierre de octubre de Reservo]] · [[20261119-01 Cash flow Odoo v2 vs Evidence — comparación ene–oct 2026 y auditoría]]

## Decisiones
- **Tablero de tareas**: desde el 26-nov vive solo en Notion (FP&A Priorities); `Tareas/` queda como archivo y se desactivaron Sync, Monitor, PRs y Slack (registro del 26-nov).
- **Prioridades de FP&A**: 1) cash flow, 2) métricas de Reservo (MRR primero), 3) el resto, incluido el margen por cliente ([[2026-11-24 FP&A Weekly]]). El cash flow de Odoo no se sigue cuadrando contra el de Evidence y se carga al DWH en paralelo a la planilla antigua ([[2026-11-26 Agente de consolidación y carga semanal del cash flow de Odoo (Rafa)]]; PR 551 de dbt, 27-nov).
- **New Merchants**: los merchants de la promo 3x1 (MRR 0) cuentan como New Merchants ([[2026-11-05 Diferencia de tipo de cambio y cierre del P&L de octubre (Pablo)]]; PR 478, 9-nov). Los de Reservo se cuentan por primer pago, abierto a las sucursales de la cadena ([[2026-11-02 Conciliación de clientes e ingresos de Reservo (Christopher)]]). Los leads del día 1 cuentan en su propio mes en `leads_cierre` (PR 527, 23-nov).
- **Reporte**: desde octubre los resultados se reportan en conjunto con Reservo ([[2026-11-13 Preparación de la presentación de resultados de octubre (Pablo)]]).
- **Verticales**: se mantiene la definición vigente; los cambios van por PR en dbt, compañía por compañía, y Company Management queda solo de lectura ([[2026-11-17 FP&A Weekly]]).
- **Margen por cliente v1**: en el esquema de Finanzas, con costos solo desde el P&L y la expansión fuera de alcance ([[2026-11-17 FP&A Weekly]], [[2026-11-24 FP&A Weekly]]); en producción desde el 20-nov (PR 521).
- **CAC**: los costos de ventas, marketing y onboarding se entregan agregados, sin personas solas por línea ([[2026-11-24 Desglose de costos de marketing, ventas y onboarding para el CAC (Carlos Rojas)]]; `dwh_finance.acquisition_costs`, PR 552, 27-nov). Se desescala paid social en México y Argentina ([[2026-11-24 Presupuesto de marketing, CAC por canal y sinergias con Reservo]]).

## Proyectos que avanzaron
- **P&L y Centros de Costo**: 6 análisis; cierre de octubre (diferencia de cambio, IMSS, headcount) y cierre de noviembre en curso.
- **Márgenes por Cliente y Producto**: 2 análisis y v1 en producción; el tablero que la lee está en revisión.
- **OKRs Finanzas**: valores de octubre cargados el 17-nov; los OKR quedaron cerrados.
- **Reservo** (sin hub; en Ad hoc): New Merchants, Merchants y revenue (Vambe, Mercado Pago) cuadrados para el cierre de octubre.
- Sin movimiento en el mes: **Activación** (desde el 7-oct), **Churn y Graduación**, **SoT Ventas POS**, **Waterfall One-Time Charges** (desde el 20-oct), **Vertical Fitness**, **MDR AE Change** y **Presupuesto 2027** (sin partir).

## Pendientes que se repiten
- **Tipo de cambio**: Google Finance vs bancos centrales sigue abierto y «movería bastante los números» (reunión con Rafa del 26-nov); además, decimales truncados en tipos de cambio, Chargebee y MRR histórico (PRs 538, 541 y 550).
- **Reservo**: el MRR de Reservo es la prioridad 2 y recién parte (acceso a la réplica desde el 24-nov).
- **Marketing spend / CAC**: tres reuniones del 24 y 27-nov tocan CAC y payback, y la del 27-nov dejó 4 acciones sin dueño claro.
- **Inbox**: 82 notas (53 con más de 21 días) y 37 notas con `revisar: true`; la mayoría son borradores de PR y Slack anteriores al 26-nov.
- **Definiciones**: 4 notas Deriva abiertas (Activation, Activation Velocity, Churn y New Merchants, nueva).
