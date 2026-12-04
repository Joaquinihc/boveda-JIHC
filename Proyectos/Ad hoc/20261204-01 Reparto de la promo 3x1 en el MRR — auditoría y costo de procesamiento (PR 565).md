---
type: analisis
proyecto:
estado: activo
fecha: 2026-12-04
temas: [mrr, waterfall, dwh, definiciones]
metricas: ["[[MRR - ARR (MRR Total, ARR Total)]]", "[[Payback (Mensual)]]"]
---

# Reparto de la promo 3x1 en el MRR — auditoría y costo de procesamiento (PR 565)

**Pregunta**: el PR #565 de agendapro-dbt reparte la mensualidad de la promo 3x1 en los meses que cubre. ¿Cambia solo lo que debe? ¿A qué suscripciones y addons afecta? ¿Cuánto le suma a cada corrida de dbt?

## Conclusión
> **La regla está bien implementada.** Con datos de producción al 4-dic-2026 cambian 253 filas de `int_subscription_mrr_breakdown`, todas de las 91 suscripciones con el cupón `1X3-SAAS-MES2Y3-FREE`, y solo en `mrr` y `mrr_software`.
>
> **Se reparte lo que el cupón deja gratis en Chargebee:** el plan y los 21 addons de prestadores extra que lista el cupón. IA, POS y WhatsApp quedan como los informa Chargebee.
>
> **Costo:** tal como venía, el PR le sumaba ~57 s de CPU a cada corrida, y uno de sus tests volcaba ~1 GB a disco. Con el commit `388f0bfb`, que filtra a las suscripciones de la promo antes de los joins grandes, el output es idéntico y el extra baja a ~5 s.
>
> **Estado al 4-dic:** aprobado por Felipe Blanlot y con el CI en verde, pero sin merge por el freeze del cierre de noviembre (hasta ~9-dic). Antes del merge siguen abiertos dos puntos: el mes 4 (aparece un upgrade de 2/3 de la mensualidad desde ene-27) y la reexpresión de octubre y noviembre.

## Método
- **Revisión:** leí el diff del PR y probé sus supuestos con SELECT en Redshift (MCP `agendapro-dwh` y `redshift_connector`, profile `redshift-finance`).
- **Comparación de output:** compilé cuatro versiones del breakdown con `dbt compile --target redshift` (base, PR y dos variantes optimizadas) y las corrí como SELECT entre corridas de producción. Comparé fila a fila con un md5 de las 14 columnas por (`subscription_id`, `month`, `customer_id`).
- **Costo:** CPU y spill sacados de `stl_query` + `svl_query_metrics_summary`.
- **Dónde está todo:**
  - El método: [[Redshift — medir el costo de un modelo dbt y comparar su output fila a fila]].
  - Los scripts y la salida: `GitHub/_analisis/2026-12-promo-3x1-mrr/costo-pr565/`.
  - La simulación original de la regla (2-dic): `GitHub/_analisis/2026-12-promo-3x1-mrr/resultados.md`.
- **Seguimiento del frente:** tarjeta de Notion [Cierre de mes noviembre](https://app.notion.com/p/424ab34c233b8128bb92d968c8b00fcd), subhoja «Rediseño revenue_waterfall y recuento de merchants activos» → «2. Plan», sección PR 3.

## Evidencia

### Regla del PR
- **Cupones:** los de la var `mrr_promo_nx1_coupons`; hoy solo `1X3-SAAS-MES2Y3-FREE`, que cubre 3 meses. Se leen con las macros `mrr_promo_nx1_coupon_ids()` y `mrr_promo_nx1_months()`.
- **Ventana:** el mes de entrada y los N−1 siguientes. El mes de entrada es el anterior al primer mes con cupón si en ese mes la suscripción ya tenía MRR > 0; si no, es el primer mes con cupón.
- **Base y cuota:** la base es lo que el cupón cubre, a precio de lista. La cuota es `round(base / N)`, igual en los N meses.
- **Dónde se calcula:** una sola vez, en `int_subscription_mrr_breakdown` (bloque «PARTE 3.6»). Dos modelos toman ese valor:
  - `monthly_subscriptions`, y de ahí `customer_revenue_by_month` → `dwh.mrr`.
  - `int_subscription_mrr_breakdown_changes`, y de ahí los `revenue_waterfall_*` y `mrr_saas`.
- **Lectores que no cambian:** `mrr_ai` e `int_pos_terminals_monthly` también leen el breakdown, pero sus valores quedan iguales.
- **Dependencia nueva:** `monthly_subscriptions` ahora lee el breakdown. Hoy los dos corren en paralelo, así que la cadena de `dwh.mrr` espera ~1 min más por corrida, sin costo de CPU.
- **Efecto en dwh.mrr (simulación del 2-dic):** locales con `is_active` entre las suscripciones de la promo: oct 15 → 79, nov 4 → 93, dic 3 → 93. New Merchants no cambia: ya contaba a estos comercios desde el [[PR 478 — count paid-and-active companies with zero MRR in dwh.mrr]]. Columnas de `dwh.mrr` en [[dwh.mrr — venues, is_active e is_active_and_paid]].

### Qué se reparte
**El cupón en Chargebee:** 100 %, `apply_on = each_specified_item`, plan `all`, addons `specific` (21 ids de prestadores extra), 2 períodos. El modelo lee la definición del cupón desde Chargebee en cada corrida: si alguien edita el cupón, el reparto lo sigue y reexpresa los meses.

| Componente | ¿Lo cubre el cupón? | Qué hace el modelo | Suscripciones de la promo que lo tienen |
|---|---|---|---|
| Plan (cualquiera) | Sí | Lo reparte | 91 |
| Prestadores extra (21 ids) | Sí | Lo reparte | 77 |
| IA (agente_AI) | No | Queda como lo informa Chargebee | 2 |
| POS | No | Igual | 2 |
| WhatsApp | No | Igual (34 de 40 con precio 0) | 40 |

**Peso de los prestadores extra en lo que se reparte:** MXN 12 %, CLP 20 %, COP 24 %, ARS 30 %.

**Catálogo:** quedan fuera del cupón todos los addons de IA (48), POS (18), WhatsApp (22) y otras familias (136). También quedan fuera 106 variantes de prestadores extra:
- de planes 2020–2024;
- de los planes nuevos 2026q4: `proaibeauty`, `beautyseismas`, `medspaseismas`, `iaequipo`, `plusequipo`, entre otros.

Hoy ninguna suscripción de la promo tiene una de esas variantes.

**Suscripciones por plan (91):** basico2025q4-co 25, premium2024-mx 21, premium2025q4-co 16, basico2024-mx 16, basico2024-cl 6, premium2026q3-ar 5, premium2024-cl 1, basico2026q3-ar 1.

**Ejemplo en COP:** una suscripción con plan premium (150.000), 3 prestadores extra (60.000) y agente IA (400.000).
- Meses 1–3: Chargebee muestra 400.000; el modelo, 470.000 (la IA más 210.000 / 3).
- Mes 4: 610.000, que el waterfall muestra como un upgrade de 140.000.

### Controles con datos (4-dic-2026)
- **Sin doble conteo.** En los meses en que el cupón está vigente (64 filas en oct, 87 en nov y 90 en dic), Chargebee ya trae descontada la base. Las 4 excepciones tienen addons que el cupón no cubre (IA, WhatsApp).
- **Ninguna suscripción de la promo parte en trial.**
- **Cambio de fuente en `monthly_subscriptions`:** para la promo, `int_chargebee_subscriptions_monthly_combined` = `stg_chargebee__subscriptions_monthly` (0 diferencias). Fuera de la ventana no cambia nada.
- **PR vs base:** de 719.990 filas cambian 253 (91 suscripciones), 0 fuera de la promo. `mrr_ai` y `mrr_pos_rent_sale` quedan iguales.
- **Tests nuevos:** los 3 devuelven 0 filas sobre las tablas de producción.

### Costo por corrida (CPU en Redshift, 4-dic-2026)
| Pieza | Base | PR | Optimizado (`388f0bfb`) |
|---|---|---|---|
| `int_subscription_mrr_breakdown` | 72 s | 106 s | 71 s |
| `monthly_subscriptions` | 3 s | 4 s | 4 s |
| test `assert_mrr_promo_nx1_lineages_match` | — | 19–20 s, ~1,1 GB a disco | 1 s, sin disco |
| Otros 2 tests | — | ~3 s | ~3 s |
| **Extra por corrida** | | **≈ +57 s** | **≈ +5 s** |

- **De dónde venía el costo del PR:** `promo_nx1_months` cruzaba la tabla completa de addons ya expandidos (`addons_with_catalog`) para calcular la base de ~90 suscripciones.
- **Qué hace el commit `388f0bfb`:**
  - En el breakdown, filtra los addons a las suscripciones de la promo antes del cruce.
  - En el test, filtra `monthly_subscriptions` y `changes` a esas suscripciones antes del join.
- **Output idéntico:** 719.990 filas, 0 distintas. El join completo del test da 256 filas, con el mismo hash.
- **La mayor palanca de costo está fuera del PR:** expandir el JSON de addons (`addons_with_catalog`) se lleva ~59 s de los ~70 s de CPU del breakdown, y ya pasaba antes del PR. Se puede bajar en un PR aparte.

## Caveats
- **Mes 4 sin etiqueta.** Desde ene-27 el fin de la promo aparece como un upgrade de 2/3 de la mensualidad; Felipe Blanlot lo advirtió al aprobar. Si no se etiqueta, infla los upgrades y el NRR.
- **Se reexpresan meses cerrados:**
  - 10 suscripciones pagaron en octubre y recibieron el cupón en noviembre: su ventana pasa a partir en octubre.
  - 2 suscripciones pagaron el 30-oct y el 30-nov y recibieron el cupón en diciembre: noviembre les baja a un tercio.
  - Para estas 2 recomendé la regla estricta. La decisión sigue pendiente.
- **Payback:** `mbr_discount_amount` en Evidence sigue sumando los meses gratis del 3x1, así que la promo se cuenta dos veces mientras no haya un PR en Evidence. La base del reparto (precio de lista o lo pagado) la decide [[Pablo Lucero]].
- **Tipo de cupón:** nada impide agregar a la var un cupón de monto fijo, y la base saldría mal sin aviso. Falta un filtro `discount_type = 'percentage'` o un test.
- **Test `assert_mrr_promo_nx1_window_sums_one_fee`:** busca la promo solo en el snapshot de cupones, no también en el cupón de la suscripción viva. Hoy no tiene efecto.
- **Prestadores extra de los planes 2026q4:** si el 3x1 se vende sobre esos planes, Chargebee cobra sus prestadores extra durante la promo y el modelo no los reparte, igual que Chargebee. Es una observación, no una tarea.
- **El modelo completo no se ha corrido con `dbt run`.** El CI (SQLFluff y canario, y dbt-validation) pasó el 4-dic sobre `388f0bfb`.
- **Conflicto con el PR #513:** reescribe el select final del breakdown, así que se espera un conflicto textual.
- **Precisión de las cifras:** los tiempos de reloj varían con la carga del cluster; las cifras de CPU salieron consistentes en dos rondas.
