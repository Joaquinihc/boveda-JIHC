---
type: deriva
metrica: "[[New Merchants (nuevas altas)]]"
estado: abierta
temas: [definiciones, dwh, mrr, waterfall]
fuente: https://github.com/agendapro/agendapro-dbt/pull/478
creado: 2026-12-01
revisar: false
---

# Deriva — New Merchants (nuevas altas)

> Detectada por el mantenimiento mensual (1-dic-2026). La ficha [[New Merchants (nuevas altas)]] es idéntica a la card de la skill `finance-metric-definitions`; la diferencia es contra el modelo dbt (`agendapro/agendapro-dbt`, rama `refactor/postgres-to-redshift`) desde el PR 478 (mergeado el 9-nov-2026). No se tocó la ficha. Si corresponde, actualizar primero la skill y luego la ficha.

## Qué dice la ficha (= skill)
- «New paying merchants» del mes, en grano venue.
- Dos fuentes que trata como **equivalentes**: `SUM(quantity_impact)` de `dwh.revenue_waterfall_saas` con `change_category = 'new'`, y los conteos de primer mes pagando de `dwh.merchants_segments` (`plan_quantity`, `is_first_month_paying`).
- No dice qué pasa con una compañía que paga y está activa pero tiene MRR 0 (cupón del 100 %).

## Qué dice el modelo desde el PR 478
- `first_active_month` (y con él `is_first_month_paying` / `is_first_month`) = primer mes con MRR > 0 **o** pagada y activa (`active`/`non_renewing` con pago exitoso, la condición de `is_active_and_paid`; sin cuentas de prueba). Antes era solo MRR > 0.
- Efecto: los merchants de la promo 3x1 de oct-26 (cupón `1X3-SAAS-MES2Y3-FREE`, MRR 0 dos meses) cuentan como New Merchants por la vía `is_first_month_paying`; 87 compañías entran a `dwh.mrr` y 112 adelantan su mes `new`.
- Cuando una de esas compañías llega a MRR > 0 sin cancelar, el mes queda como `upgrade` (no `reactivation`) en `dwh.mrr`.
- `is_active` sigue siendo MRR > 0: el stock de [[Total Merchants (EOM stock)]] y el churn no cambian.

## Por confirmar
- Si `dwh.revenue_waterfall_saas` cuenta a esas compañías como `new` en el mismo mes. El PR toca `customer_revenue_by_month` y `mrr.sql`, no el waterfall; en [[2026-11-05 Diferencia de tipo de cambio y cierre del P&L de octubre (Pablo)]] se habló de una excepción en la query del Waterfall solo para octubre. Si no lo hace, las dos fuentes de la ficha dejan de ser equivalentes para los merchants con cupón del 100 %.

## Efectos aguas abajo (según el PR, no son derivas de esta ficha)
- [[Payback (Mensual)]]: el payback de Evidence (`mbr_new_mrr_payback`) toma el MRR del mes `is_first_month_paying`, que para estas compañías es 0; el arreglo va aparte en Evidence.
- [[NRR (Net Revenue Retention) - TWO constructs, label them]]: `nrr` y `nrr_cohorts` asignan las 112 compañías a una cohorte anterior con MRR inicial 0.

## Relacionado
- `Inbox/PR 478 — count paid-and-active companies with zero MRR in dwh.mrr` (borrador de la tarea PRs).
- [[dwh.mrr — venues, is_active e is_active_and_paid]].
