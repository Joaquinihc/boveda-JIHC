---
type: proyecto
estado: activo
temas: [pos, payments, ventas, sot]
inicio: 2026
responsable: "[[Joaquín Herrera]]"
estado_al: 2026-11-26
---

# SoT Ventas POS

**Objetivo**: Una fuente de verdad única para ventas, activación y reactivación de POS (HubSpot como fuente primaria).

## Contexto
- Decisiones del 7-sep: dos métricas de venta en paralelo (unidades y Company ID); activación = 30 transacciones; dos reactivaciones (comercial 60 días / financiera GPV); fecha de venta = emisión de factura.
- HubSpot fuente de verdad desde octubre (agosto/septiembre en paralelo con planilla). Regla del mínimo locations×POS se mantiene.
- Documento base: [[SoT Ventas POS (documento base)]] · Queries: [[SQL — SoT Ventas POS]], [[SQL — Recalculo tableros POS]].
- Tablas nuevas de Ignacio (24-sep): [[Tablas SoT de ventas POS (pos_sales_sot, pos_ncro, pos_resales)]] · explicadas en [[2026-09-24 Reunión — Tablas SoT de ventas POS (Ignacio)]]. Su reporte (todavía con la SoT anterior): [[Reporte SoT ProPay de Ignacio (board book recalculado)]].
- Análisis: [[20260909-01 POS activated per week — board book vs deck de Ignacio]] · [[20260910-01 Cuadre ventas POS ISR jul–sep 2026]] · [[20260924-01 Métricas POS del board book vs tablas SoT]] · [[20260924-02 Auditoría de casos borde de las tablas SoT de ventas POS]].
- Para repetir la auditoría cuando cambien las tablas: [[Prompt — Auditoría de casos borde de las tablas SoT de ventas POS]].
- Migración del board book a `pos_sales_sot` v9 (6-oct, sin PR): [[20261006-01 Board book sobre pos_sales_sot — impacto en ventas, attachment y payback]] · definición con diagramas en Notion: [Definición venta de POS Ignacio Embry](https://app.notion.com/p/3f1ab34c233b80a0b057fa52491c7b36).
- 8-oct · Decisión de Joaquín: el board book cuenta **unidades** de POS sin tope por sedes. El tope por sedes del plan queda para un reporte aparte de utilización de terminales. Base: [[20261006-02 POS vs sedes del plan — tope de unidades y POS de respaldo]].
- Repos en el Mac (copias locales): `~/Documents/GitHub/agendapro-dashboards-evidence/` (board book; en su raíz, `POS_VENTAS_SOT.md/.sql`, `POS_SALES_DBT_HANDOFF.md`, `POS_RECALCULO_TABLEROS.sql`, `POS_WEEKLY_DASHBOARD.md`) y `~/Documents/GitHub/agendapro-dbt-redshift/` (copia de `agendapro/agendapro-dbt`; los modelos de Ignacio están en la rama `refactor/postgres-to-redshift`).
- 28-oct · **Evidence ya lee `pos_sales_sot`** en el payback mensual y el board book: PRs #856 (payback cuenta solo ISR), #860 (`pos_sold_monthly` sobre la SoT, desde 2024-01, con Others aparte) y #832 (board book: unidades, Key Metrics, attachment y payback) mergeados en `main`. Siguen en legacy 15 extracciones (OKR, MBR, CEO dashboard, Payments Weekly, cohortes): [[Migrar el resto de Evidence a pos_sales_sot]]. Detalle y cifras en [[Payback Payments]].
- 2026-12-18 · Validación de [[Ignacio Embry]] (29-oct-2026): revisó los PRs #832, #856 y #860 y confirmó que el canal por deal de `pos_sales_sot` es la definición correcta: ISR → New, KAM → Stock, sin deal → Others. Pidió que la nota del #856 diga «New POS = POS de la venta de adquisición (deal ISR)», sin el argumento de los 30 días. Se comprometió, sin fecha, a crear los deals ISR que faltan. Hoy esas ventas caen en Others, sobre todo en México entre ene y abr 2026; cuando los cree, subirán las unidades ISR de México y cambiará el payback. Queda una pregunta abierta, sin respuesta al 30-oct: si las 38 compañías `new` de 2026 con canal Others pasan por el onboarding de POS y deben contar en la dimensión de onboarder de las cohortes de Evidence. Los permalinks están en la nota de origen. Fuente: [[Slack — POS, canal por deal validado por Ignacio (New POS = venta de adquisición ISR) y deals ISR faltantes en México]]


## Tablero (Notion)
- [Locations POS y reactivaciones](https://app.notion.com/p/3ceab34c233b8075b476f3e8047975ba) · In progress
- Estado al 2026-11-26: el siguiente paso es migrar el resto de Evidence a `pos_sales_sot` (3 PRs, uno por grupo).

## Próximos pasos
- [ ] Auditar facturas emitidas pendientes de pago (criterio oficial de registro) — mío.
- [ ] Cuadrar la cifra de 104 POS entre reportes.
- [ ] Separar en reportes la reactivación comercial de la financiera.
- 2026-11-10 · En pausa: reporte de utilización de terminales POS en Evidence (Payments). Diseño en [[Reporte de utilización de terminales POS en Evidence (Payments)]] (T-096) y fuentes en [[SQL — SoT Ventas POS#Terminales POS: stock, uso y proveedor]].

## Notas de este proyecto
Los análisis viven en esta carpeta con ID de fecha (`YYYYMMDD-NN Título`). Las reuniones relacionadas se linkean desde `Reuniones/` vía frontmatter `proyectos:`.


## Tareas de este proyecto (archivo de Obsidian, hasta el 26-nov-2026)
```base
filters:
  and:
    - type == "tarea"
    - file.inFolder("Tareas")
    - estado != "hecho"
    - estado != "descartada"
    - proyecto.contains("_SoT Ventas POS")
formulas:
  orden_prioridad: if(prioridad == "alta", 1, if(prioridad == "media-alta", 2, if(prioridad == "media", 3, if(prioridad == "media-baja", 4, if(prioridad == "baja", 5, 6)))))
  orden_tiempo: if(tiempo == 1, 1, if(tiempo == 2, 2, if(tiempo == 3, 3, if(tiempo == 4, 4, if(tiempo == 5, 5, 9)))))
  tiempo_txt: if(tiempo == 1, "⏱ ≤2 h", if(tiempo == 2, "⏱ ½ día", if(tiempo == 3, "⏱ 1 día", if(tiempo == 4, "⏱ 2–3 días", if(tiempo == 5, "⏱ 1 sem+", "")))))
properties:
  formula.tiempo_txt:
    displayName: Tiempo
views:
  - type: table
    name: Vivas
    order:
      - id
      - file.name
      - estado
      - prioridad
      - formula.tiempo_txt
      - fecha_limite
    sort:
      - property: formula.orden_prioridad
        direction: ASC
      - property: formula.orden_tiempo
        direction: ASC
```
