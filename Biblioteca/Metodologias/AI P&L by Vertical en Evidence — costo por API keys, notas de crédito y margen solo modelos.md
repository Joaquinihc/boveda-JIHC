---
type: metodologia
temas: [ai, pnl, margenes, evidence]
fuente: "agendapro-dashboards-evidence PR #839 y #841, mergeados el 20-oct-2026: https://github.com/agendapro/agendapro-dashboards-evidence/pull/839 · https://github.com/agendapro/agendapro-dashboards-evidence/pull/841"
actualizado: 2026-12-18
---

# AI P&L by Vertical en Evidence — costo por API keys, notas de crédito y margen solo modelos

**Propósito**: explicar de dónde salen el costo de modelos, los créditos y el margen del P&L de IA por vertical (`/finance/pl-by-vertical/` y su consolidado). Vale al 20-oct-2026. Si el código cambió, manda el repo de Evidence.

## Costo de modelos IA: registro de API keys
- Fuente: `finance.ai_api_key_usage_monthly` (consumo de consola por key y mes, IVA incluido). Reemplazó la serie de costo que se tipeaba a mano. Cómo se carga e imputa cada key: [[Imputación contable de costos de IA (API keys)]]. Desde el 20-nov-2026 la tabla es un seed versionado (PR dbt #520).
- Las keys de **servicio** van a la línea AI Cost. Las de **desarrollo** van a una línea propia, **AI Dev Keys**, bajo Net Result, y en el P&L Consolidado también se restan en AI Direct Contribution.
- Las keys de Beauty se reparten por consumo solo hasta ago-2026. Desde sep-2026 cada vertical atiende a sus comercios con sus propias keys.
- La extracción `sources/dwh/finance/ai_api_key_usage_monthly.sql` agrega por mes × equipo × uso × plataforma, sin nombres de key.

## Refunds & Credit Notes: en vivo desde Chargebee
- Sale de `sources/dwh/finance/ai_credit_notes_detail.sql`, que lee el log de eventos de Chargebee en `staging` (columna `content`, tipo SUPER) y deja una fila por nota × línea IA. Reemplazó el bloque `credits` tipeado a mano y se cuadró nota a nota contra `raw.chargebee__credit_note`.
- **Regla de selección (PR 841)**, en este orden:
  1. Desanidar todas las líneas de cada evento `credit_note_*`, con `LEFT JOIN … ON TRUE` para ver también los eventos sin líneas.
  2. Elegir el **último evento de cada nota**.
  3. Recién entonces quedarse con las líneas IA.

  Si se filtra IA antes, un update que ya no trae línea IA deja en pie un evento anterior y un crédito obsoleto. Con este orden salen también las notas anuladas y borradas.
- **Sin nombres**: la extracción publica `company_id` y montos, no `company_name`. El hover del drawer muestra ID · n.º de notas · crédito. Para volver a mostrar nombres, primero hay que asegurar que ese archivo de datos quede protegido por el acceso de Finanzas (tarea de DevOps).
- Tiempo de ejecución: Evidence corre la query dos veces por extracción, ~200 s cada una sobre los eventos de 2026. Está bajo el timeout de 300 s del conector y no tiene caché de respaldo. Si crece, acotar la ventana o materializar el estado de la nota en dbt.

## Margen bruto solo modelos
- Filas `AI Gross Margin (models only)` y `AI Margin % (models only)` en los tres estados. Antes del par de gráficos de costo total va un par de costo y margen solo modelos. Ficha de la métrica: [[AI Gross Margin - AI Margin %]].

## Al comparar con cifras anteriores
- Los Net Results se movieron levemente contra los créditos tipeados por dos razones: reclasificaciones de vertical en `dwh.mrr_ai` y dos notas borradas después de congelar el bloque (ene Medspa y sep Beauty).
- Las columnas de mes, los divisores YTD y las etiquetas salen de los datos, así que la página no necesita ediciones mensuales.

Fuente: [[PR 839 — registry-based costs, live credit notes, models-only margin (AI P&L)]] · [[PR 841 — pick a note's latest event before the AI filter; publish ids, not names]]
