---
type: metodologia
temas: [dwh, mrr, definiciones]
fuente: agendapro-dbt-redshift · origin/refactor/postgres-to-redshift (models/mrr.sql, models/venues.sql, models/mrr/customer_revenue_by_month.sql)
fecha: 2026-10-22
---

# dwh.mrr — venues, is_active e is_active_and_paid

Qué significa cada columna de `dwh.mrr` que se usa para contar merchants y filtrar MRR, y por qué no coinciden entre sí. Verificado el 22-oct-2026 contra la rama de Redshift.

## Las tres columnas

| Columna | Definición en dbt | Para qué sirve |
|---|---|---|
| `venues` | `plan_quantity` de la suscripción Chargebee del mes (estados `active` y `non_renewing`), forzado a **0 cuando el MRR del mes es 0**. Meses previos a Chargebee salen de `stg_agendapro__venues_historical`. | Contar sucursales (Total Merchants, New Merchants). |
| `is_active` | **MRR del mes > 0** a nivel company (`customer_revenue_by_month`: `jf.mrr > 0`). | Gate del **conteo** de merchants. |
| `is_active_and_paid` | `chargebee_status in ('active','non_renewing')` **y** `start_date_pago` no nulo con mes ≤ mes actual **y** no es cuenta test (`is_test_company` de `stg_chargebee__customers`, emails @agendapro / @yopmail). | Gate del **MRR** (`dwh.mrr_saas`, `dwh.mrr_ai` lo heredan). |
| `venues_active_and_paid` | `plan_quantity` cuando se cumple `is_active_and_paid`, aunque el MRR sea 0. | Contar sucursales pagando incluyendo cortesías y descuentos del 100 %. |

## Por qué `venues` ≠ `plan_quantity`
1. MRR del mes = 0 (cortesía, cupón del 100 %): `venues` se fuerza a 0 aunque la suscripción siga activa.
2. Suscripción fuera de `active` / `non_renewing` ese mes: no hay fila en `venues` y queda 0, aunque el MRR siga positivo por la convención del mes de cancelación.
3. Meses previos a Chargebee: vienen de la tabla histórica, no de `plan_quantity`.

Además, `dwh.merchants_segments.plan_quantity` (el que usa `country_new_merchants` del board book) es el valor **vigente hoy** (atributo `plan_quantity` de `company_values`), no el del mes del alta.

## Por qué hay cuentas que «pagan sin estar activas»
Los dos flags tienen lógica distinta y ninguno es subconjunto del otro:
- Suscripción `active` con MRR 0 (cupón del 100 %, cortesía) → `is_active_and_paid = true`, `is_active = false`. Es el caso de ~1.7k filas company-mes (comentario en `sources/dwh/merchants/country_merchants.sql`).
- Cancelada en el mes con MRR aún > 0 → `is_active = true`, `is_active_and_paid = false`.

## Regla práctica
- Stock de merchants: `SUM(venues) WHERE is_active` (board book, Total Merchants).
- MRR: `WHERE is_active_and_paid` sobre `dwh.mrr_saas` / `dwh.mrr_ai`.
- Si se quiere contar sucursales pagando con cortesías incluidas: `venues_active_and_paid`.

Relacionado: [[Total Merchants (EOM stock)]], [[New Merchants (nuevas altas)]], [[20261022-01 New Merchants board book vs new del waterfall software]].

## Cambios que mueven meses cerrados (consolidado el 2026-12-18)
Cambios de modelo que reescribieron meses ya reportados. Antes de comparar contra una cifra enviada antes de la fecha de merge, revisar esta lista.

### Promo 3x1: altas con MRR 0 cuentan como New (agendapro-dbt PR 478, mergeado el 9-nov-2026, solo Redshift)
- La promo 3x1 de oct-2026 aplica un cupón del 100 % (`1X3-SAAS-MES2Y3-FREE`) en los dos meses que siguen al primer pago, así que el MRR de Chargebee queda en 0. Antes, `first_active_month` exigía MRR > 0, y esas compañías no entraban a `dwh.mrr` ni al gate de New Merchants del Board Book (`is_first_month_paying`).
- Ahora `first_active_month` es el primer mes con MRR > 0 **o** con la suscripción pagada y activa (la misma condición que `is_active_and_paid`, sin cuentas de prueba). `is_active` sigue siendo MRR > 0, así que **el stock de merchants y el churn no cambian**.
- Cuando termina el cupón y el MRR pasa a > 0 sin cancelación, el mes se clasifica `upgrade`, no `reactivation`.
- Efecto declarado en el PR: entran 87 compañías a `dwh.mrr` y 112 adelantan su mes `new`. Venues B2B3 de New Merchants del Board Book: oct-26 pasa de 471 a 533, ene-26 suma 2 y feb-26 suma 1.
- Efectos aguas abajo que el PR dejó por revisar:
  - El payback de Evidence (`mbr_new_mrr_payback`) toma el MRR del mes `is_first_month_paying`, así que quedan cohortes con new MRR 0.
  - Las cohortes NRR (`nrr`, `nrr_cohorts`) asignan esas 112 compañías a una cohorte anterior con MRR inicial 0.

### Suscripciones borradas en Chargebee (agendapro-dbt PR 467, mergeado el 12-nov-2026)
- `staging.stg_chargebee__subscriptions_monthly` arrastraba el último snapshot sin mirar `deleted`. Una suscripción borrada seguía viva y, por el dedup, tapaba a la real: churn en el mes equivocado y downgrades falsos. Ahora el modelo corta en el borrado, filtra `not coalesce(deleted, false)` antes del dedup y tiene dos tests singulares. Postgres (`master`) no tiene el modelo.
- Joaquín lo aprobó el 9-nov, con la condición de no mergear antes del 11-nov para que calzara el Board Book ya enviado.
- Rebuild histórico con `lookback=71` el 12-nov, sin `--full-refresh` para no botar la vista `dwh.chargebee_subscriptions_snapshot_addons`. Llegó a `dwh.mrr` y a los waterfalls el 13-nov.
- Efecto estimado en el PR: oct-26, mes ya cerrado, +1.548 USD de MRR (+0,17 %, 19 empresas).
- Pendiente según DWH al 13-nov: sacar del staging 80 suscripciones de prueba de ene-2021. Las 3 fuentes de Evidence que leen el staging directo pierden ~192 customers al mes.

Fuente: [[PR 478 — count paid-and-active companies with zero MRR in dwh.mrr]] · [[Slack — Chargebee, el mensual deja de arrastrar suscripciones borradas (agendapro-dbt 467) y mueve dwh.mrr de meses cerrados]]
