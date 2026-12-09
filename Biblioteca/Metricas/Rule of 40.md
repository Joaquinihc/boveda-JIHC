---
type: metrica
fuente: skill finance-metric-definitions
temas: [pnl]
actualizado: 2026-09-22
---

# Rule of 40

- **Definition**: SaaS-health metric — revenue growth plus profitability margin should sum to ≥ 40%.
- **Formula**: `Rule of 40 = Revenue Growth YoY + EBITDA Margin YTD`, where
  `Revenue Growth YoY = MRR Total(month) / MRR Total(month − 12) − 1` (MRR-based, current FX) and
  `EBITDA Margin YTD = EBITDA_ytd / Revenue_ytd`.
- **Grain**: Monthly; YTD for the margin leg.
- **Key rules / filters**: A **snapshot** metric. The growth leg uses **MRR-based** ARR YoY, not P&L
  recognized-revenue growth — keep consistent across surfaces.
- **Source tables**: MRR sources (MRR/ARR card) + `finance.profit_and_loss`.

> [!info] Fuente canónica
> Esta ficha proviene de la skill `finance-metric-definitions` (construida desde `agendapro-dbt-redshift` y `agendapro-dashboards-evidence`). Ante cualquier duda, la skill y los repos son el árbitro. Solo metodología: nunca guardar cifras vivas aquí.

## Cómo la calcula la P&L Master (9-dic-2026)
La pestaña «P&L (current FX)» de la Master calcula su propia versión, distinta de la canónica en dos cosas:

| Parte | Canónica | P&L Master |
|---|---|---|
| Crecimiento | MRR del mes contra el mismo mes del año anterior | Revenue del P&L del mes contra el mismo mes del año anterior |
| Margen | EBITDA acumulado del año / revenue acumulado del año | EBITDA del mes / revenue del mes |

Por eso las dos cifras no cuadran, y la de la Master se mueve más de un mes a otro. Si se reporta un Rule of 40, hay que decir cuál de las dos es.
