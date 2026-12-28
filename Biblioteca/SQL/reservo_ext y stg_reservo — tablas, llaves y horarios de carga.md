---
type: recurso
temas: [dwh, leads]
autor: "[[Joaquín Herrera]]"
fecha: 2026-11-19
---

# reservo_ext y stg_reservo — tablas, llaves y horarios de carga

**Propósito**: dónde vive la data de Reservo en el DWH de AgendaPro, cómo se cruzan sus tablas y cuándo se actualiza. Vale al 19-nov-2026. Cómo se usa en el Board Book: [[Reservo en Evidence — semilla xlsx, merchants, revenue y consolidación]]. La documentación de Reservo es el repo `reservo-dw-modelo` (privado; sin acceso nuestro al 19-nov) y el STTM de Christopher Lagos.

## Cadena y horarios
1. Base de Reservo (MySQL `reservov2`) → proceso DW de Reservo (19 tablas). `dim_centro` carga a las 06:00 UTC y la foto `fact_clientes_diario` se genera a las 06:15 UTC.
2. Copia a S3 (`s3://ap-dwh-reservo/reservo/`) 4 veces al día: 00:55, 06:55, 12:55 y 18:55 UTC.
3. Carga de AgendaPro a las 04:10 y 23:10 (hora de Chile) → Redshift Spectrum `reservo_ext` (17 tablas externas) → dbt `staging.stg_reservo__*` (17) → `reservo.int_reservo_payments_flattened` y `reservo.reservo_mrr` → Evidence.

- Solo en S3/Athena, no en Redshift: `fact_citas` (pedida a Israel Gutiérrez el 17-nov) y `fact_cobros_online` (no sirve).
- Alertas de carga: desde el 12-nov, llaves únicas, relaciones y llegada de la foto; desde el 18-nov (dbt #509), frescura por tabla, y la carga se detiene si un texto excede el largo de la columna.
- Réplica MySQL de Reservo: acceso de solo lectura desde el 18-nov, por túnel. No se lee desde Redshift ni entra al DWH (datos de salud).

## Desde cuándo hay datos
| Tabla | Desde |
|---|---|
| `fact_cambios_estado` | jul-2012 |
| `fact_pagos` | ago-2014 |
| `fact_lead` | jul-2016 |
| `fact_cambios_mensualidad` | jul-2020 |
| `fact_demos` | dic-2023 |
| `fact_ventas` | abr-2026 |
| `fact_clientes_diario` (foto diaria) | 9-nov-2026 (la del 9-nov se corrió a mano y no se puede regenerar) |

## Llaves
- Cuenta = `stg_reservo__dim_centro.id`. `id_cliente` (entero) es único por centro y es la llave que usa Pipedrive.
- `fact_pagos.id_dim_centro` → `dim_centro.id`. Solo trae pagos con estado 1; el estado 0 no es revenue (Christopher, 18-nov). `es_primer_pago` marca el new merchant. `medio_de_pago` dejó de llenarse en 2018.
- `fact_cambios_estado`: columnas `id`, `id_dim_centro`, `id_dim_tiempo`, `tipo`, `razon_baja`, `fecha_hora` (no existe `tipo_cambio`).
- `fact_lead` (Pipedrive): la llave a la cuenta es `cliente_id` (texto) = `dim_centro.id_cliente`. **No usar** `id_dim_centro` (siempre 9347, «No informado»), `id_dim_rubro` (siempre 8) ni `id_reservo` (casi no cruza). `fact_ventas` apunta al centro −1.

```sql
-- Negocio ganado de Pipedrive → cuenta de Reservo
-- Validado el 19-nov-2026: cruzan 1.589 de 1.640 ganados de 2026 (96,9 %)
select l.id                      as id_lead,
       l.fecha_primer_ganado_utc,
       l.embudo,
       l.canal,
       c.id                      as id_dim_centro
from staging.stg_reservo__fact_lead l
left join staging.stg_reservo__dim_centro c
  on l.cliente_id ~ '^[0-9]+$'
 and c.id_cliente = l.cliente_id::int
where l.fecha_primer_ganado_utc >= '2026-01-01';
-- Para el primer pago: join staging.stg_reservo__fact_pagos p
--   on p.id_dim_centro = c.id and p.es_primer_pago
```

## Cómo leer fact_lead
- Desde abr-2026, ganado = new merchant: el primer pago cae el mismo mes de `fecha_primer_ganado_utc`. Antes de abril, cerca de un tercio se marcaba ganado después de pagar.
- Los ganados pasan del embudo «Ventas» a «Clientes: Onboarding / Vigentes / Riesgo Alto». Para conversión por cohorte hay que sumar esos embudos (lectura sin confirmar con Christopher).
- Las fechas de calificado y demo existen solo desde abr-2026. `canal` siempre viene lleno en los ganados («Nueva sede» = sucursal nueva de una cadena). `cantidad_profesionales` viene en 0 o vacío en la mayoría de los B2B3: no sirve para B2B2.
- Campos con datos personales (url, gclid, razón de pérdida): usarlos solo agregados.
- 2026-12-18 · Israel Gutiérrez cuenta los leads solo con `embudo = 'Ventas'`. Por eso su conteo queda bajo la suma de los embudos «Ventas» y «Clientes» descrita arriba. Fuente: [[Claude Code — fact_lead de Reservo y catálogo de métricas del grupo]]
- 2026-12-18 · Detalle (cifras al 2026-11-19 del embudo de la cohorte sep-26 y de los New Merchants por canal entre abr y oct 2026): [[Claude Code — fact_lead de Reservo y catálogo de métricas del grupo]]


## 2026-12-09 · Tablas de dbt en `reservo`
Las construye dbt encima de `staging.stg_reservo__*`. Corren con el flujo `run-dbt-reservo-redshift`, que toma los modelos por su ruta (`models/*/reservo`); los nombres en dbt llevan el prefijo `reservo_`. `reservo` es el esquema de producción: no correr `dbt run --target redshift` a mano. El usuario `finance_dbt_user` no puede leer este esquema. Cómo se usan en Evidence: [[Reservo en Evidence — semilla xlsx, merchants, revenue y consolidación]].

| Tabla | PR | Grano | Columnas clave |
|---|---|---|---|
| `reservo.subscription_mrr` | dbt #571 (4-dic) | cuenta (`client_id`) × mes | `mrr_list`, `discount_factor`, `mrr` (= lista × factor), `discount_type`, `is_chain_covered` (sucursal cubierta por su cadena, MRR 0), `is_first_month_paying`, `plan_name`, `segment` (plan del mes), `currency_code`, `mrr_usd` / `mrr_usd_constant` / `mrr_usd_budget_2026`, `month_status`, `data_through` |
| `reservo.mrr_ai` | dbt #566 (3-dic) | cadena (`chain_id`) × mes, desde ago-25 | `mrr_vambe` (revenue share neto), `mrr_prisma`, `mrr`, `companies_vambe` / `companies_prisma` (Prisma solo con valor > 0: en 0 son pruebas, Pablo Saintard 27-nov), `vertical`, `macro_niche`, las mismas bases USD; misma forma que `dwh.mrr_ai` |
| `reservo.client_attributes` | dbt #566 (3-dic) | cuenta | `industry` (rubro), `vertical` y `macro_niche` (mapeo de rubro elegido por Joaquín el 2-dic, falta validarlo para reportar por vertical), primer y actual segmento, `ever_paid`, `first_paying_date` |

- Cuidado: `subscription_mrr.mrr` incluye Prisma. Para separar software de IA hay que restar `mrr_ai.mrr_prisma`, como hacen el Flash y el Board Book.
- `mrr_ai` no tiene fila de feb-26, porque la planilla de Vambe no trae ese mes. Nov-26 de Vambe es una estimación de FP&A (1-dic) hasta que llegue el archivo real (reemplazada el 23-dic, ver la línea siguiente).
- 2026-12-28 · Nov-26 ya es el cierre real de Vambe. Para repetirlo con dic-26 a mediados de enero: (1) cargar el mes con un script como `_analisis/2026-11-reservo-vambe-monto/18b_aplicar_cierre_vambe_noviembre.py`, que en una sola transacción deshace la extensión de agendas de la estimación, borra el mes, inserta el archivo real y vuelve a extender `ultimo_mes_servicio` a los activos (`--dry-run` primero; lo corre Joaquín); (2) `dbt build --target redshift -s stg_vambe__clientes_mes stg_vambe__clientes_agendas reservo_mrr_ai` desde un worktree al día de `refactor/postgres-to-redshift`; (3) sumar `mrr_vambe` por `currency_code` de `reservo.mrr_ai` y llevarlo a la planilla de conciliación (hoja Reservo, S:W) y a las filas «AI Revenue - Vambe» del mes en Financials DB (columna E). Detalle y cifras: [[20261105-01 Revenue share de Vambe y comisiones de Mercado Pago en el cierre de octubre de Reservo]].
- La tabla anterior, `reservo.reservo_mrr` (pagos aplanados), sigue existiendo, pero no sirve para el stock.
