---
type: recurso
temas: [adquisicion, cac, dwh, marketing, centros-de-costo]
proyecto: "[[_P&L y Centros de Costo]]"
autor: "[[Joaquín Herrera]]"
fecha: 2026-11-26
---

# dwh_finance.acquisition_costs — modelo intermedio, regla de mínimo 2 personas y permisos

**Propósito**: referencia de la tabla de costos de adquisición que se le prepara a Carlos Rojas (Marketing) en el DWH: dónde vive el código, qué hace cada capa y cómo se protege el sueldo de una persona. Estado al 2-dic-2026: **en producción desde el 27-nov** (ver «Estado final (2-dic-2026)» al final; las secciones de arriba son del 26-nov). Decisiones en [[20261202-01 Costos de adquisición — decisiones y confidencialidad de remuneraciones (dwh_finance)]]; tarjeta de Notion [Costos de adquisición para Marketing](https://app.notion.com/p/428ab34c233b813880d7f397d9d4e1eb) (cerrada); tarea original (archivo) en [[Tabla de costos de adquisición para Marketing (dwh_finance.acquisition_costs)]]; revisión de la regla en [[20261126-02 Costos de adquisición — revisión de la regla de mínimo 2 personas por línea]].

## Código
- Repo `agendapro-dbt`, rama `feat/dwh-finance-acquisition-costs` (commit `fd3b4c71`). Reemplaza al PR #531, que se cerró.
- El trabajo técnico vive en la sesión de Claude Code «Tabla acquisition costs en Redshift».

## Dos capas
- **`finance.int_acquisition_costs_allocated`** (modelo intermedio, esquema restringido, no se publica): concentra toda la lógica (mínimo de 2 personas por línea, reparto fijo/variable, pagos por salida) y guarda cuántas personas hay detrás de cada línea de sueldos.
- **`dwh_finance.acquisition_costs`** (tabla publicada): el intermedio sin pagos por salida y sin número de personas.

## Regla de mínimo 2 personas por línea
- Cada mes, por separado, cuenta personas de Buk por línea (área + BU).
- Si una línea tiene menos de 2, su sueldo se suma a **Sales HQ** de la misma empresa. Si Sales HQ sigue bajo 2, todo Ventas de esa empresa va en una línea **Total**.
- La línea de destino nunca queda con 1 persona.
- **No es pegajosa**: el código no mira el mes anterior. Si una línea tiene 1 persona un mes (va a HQ) y 2 al siguiente, esas 2 vuelven juntas a su propia línea.
- No verificado: que Buk (por BU) y el P&L (por centro de costo) coincidan persona a persona.

## Decisiones
- 2026-11-26 · La diferencia de remuneraciones entre un mes y otro, que en teoría podría revelar un sueldo, **no es una preocupación**: se asume, porque si no habría demasiadas restricciones para reportar. Se descartaron una alerta mes a mes y agregar más gente a Reservo (decisión de Joaquín).

## Mejoras propuestas (pendiente decidir)
1. **Personas por línea**: publicar el número de personas en la tabla final, para costo por vendedor y CAC por país.
2. **Marca de reasignación**: columna sí/no cuando una línea incluye gente de otra (ej. Sales HQ de Reservo en oct-26 incluye a Onboarding).
3. **Prueba unitaria en dbt**: casos sintéticos (1 persona un mes, 2 al siguiente) para que la regla no se vuelva pegajosa.

## Permisos
- Propuesta de [[Pablo Lucero]] «Permisos de datos por perfil» (en estado propuesta al 26-nov): no abrir `finance`; usar `dwh_finance` como capa intermedia con tablas agregadas; permisos por grupo de perfil (Carlos en Dirección).
- 2026-11-26 13:08 · Joaquín le pidió a Israel (Data Engineer) por DM en Slack lectura de Carlos sobre `dwh_finance`, cubriendo también tablas futuras. Sin respuesta al 26-nov.

## Estado final (2-dic-2026)

### Código
- **Dónde:** repo `agendapro-dbt` (copia local `agendapro-dbt-redshift`), rama `refactor/postgres-to-redshift`.
  - PR #552 (27-nov): la tabla.
  - PR #557 (30-nov): el comentario de acceso en `dbt_project.yml`.
  - Joaquín mergeó los dos.
- **Archivos:**
  - `models/intermediate/finance/int_acquisition_costs_allocated.sql`
  - `models/marts/dwh_finance/acquisition_costs.sql`
  - sus `.yml`
  - `tests/assert_acquisition_costs_{match_pl,min_persons,salary_jumps}.sql`
- **Parámetros fijos** (variables de `dbt_project.yml`):
  - `acquisition_costs_detail_start` = 2025-11-01
  - `acquisition_costs_min_persons` = 2
  - `acquisition_costs_publish_start` = 2022-01-01
  - Dentro del modelo: la ventana del variable por cierre (ago–oct 2026) y la lista manual de pagos por salida (`manual_exit_payments`, hoy un caso).

### Dos tablas (corte 2-dic)
- `finance.int_acquisition_costs_allocated`: 1.423 filas desde ene-2021. Trae `persons` (personas de Buk por línea de sueldos desde nov-2025) y las filas `Exit payments`. Solo Finanzas.
- `dwh_finance.acquisition_costs`: 1.251 filas desde ene-2022. AgendaPro tiene 1.212 y Reservo 39, desde ene-2026; los sueldos de Reservo empiezan en oct-2026. Sin salidas ni personas.
  - Columnas: `month`, `entity`, `area`, `cost_type`, `bu`, `compensation_type`, `is_estimated`, `amount_usd`.

### Tipos de costo (por `code` de la P&L Master)
| `cost_type` | Códigos | `bu` |
|---|---|---|
| Salaries | G1000, G1001, G1100, G1101, G1107–G1109, G1111, G1115–G1118, G1127, G1200, G1201 y cualquier código nuevo | Ventas por país + HQ desde nov-2025; Total en el resto |
| Google Ads / Facebook Ads | G1006 / G1005 | CECO = mercado pautado; Other y HQ |
| Marketplace marketing | G1011 | Total |
| Platforms | G1004, G1104, G1105, G1204 | Total |
| Commission provision adjustment | G1103 (se reversa; negativa en 18 de 40 meses) | Total, Variable |
| Other expenses | G1007–G1010, G1106, G1112, G1119, G1120, G0013, G0016, G0017, G1205 | Total |
| Exit payments (solo intermedio) | G1102 + palabras en el concepto + lista manual | — |

### Cómo se arma, en corto
1. **Filas que entran:** `p_l = '3- Acquisition Costs'` y `type` en ('Real', 'Reservo'). Es una lista cerrada.
2. **Clasificación:** por `code`, aunque la cuenta del detalle diga otra cosa.
3. **Pagos por salida:** fuera de la publicada.
4. **BU de Ventas:**
   - El CECO del país.
   - El CECO Other que paga Colombia va a Colombia.
   - El resto va a HQ.
5. **Fijo y variable** (Ventas CL/CO/MX y Onboarding CO/MX de AgendaPro):
   - Real desde ago-2026: comisiones, bonos, incentivos y semana corrida.
   - De nov-2025 a jul-2026, estimado: cierres B2B3 del país × variable por cierre de ago–oct 2026, con tope en el total.
6. **Regla del mínimo:** ver arriba.
7. **Publicación:** desde ene-2022, con un filtro de cierre que deja fuera las líneas bajo el mínimo.

### Actualización y tests
- Tag `redshift_marts`. El flujo `run-dbt-marts-redshift` (0, 7, 11, 14 y 18 h de Chile) la reconstruye con `+tag:redshift_marts`. La primera corrida automática fue el 30-nov.
- Después corren los tests `tag:canary`:
  - cuadre con el P&L, ±1 USD por mes y empresa, sobre el intermedio (error);
  - mínimo de personas (error);
  - llave única (error);
  - saltos de sueldos (warn). Avisa si la línea sube 1,5× la mediana de 6 meses sin que aumenten las personas, o 1,25× si bajan. Calibrado en 6 avisos en 12 meses. Para revisar toda la historia: `--vars '{acquisition_costs_jump_all_months: true}'`.
- Controles al publicar (27-nov): cuadre 0, ninguna línea bajo el mínimo, ningún duplicado.

### Permisos
- **Lectura:** `role_dwh_finance_readonly`, que da SELECT sobre todo el esquema. Lo creó Israel el 26-nov; Carlos es el único miembro.
- **Construcción:** `dbt_user` tiene USAGE y CREATE sobre `dwh_finance` desde el 27-nov.
- **Default privileges:** `dwh_finance` no tiene.
- **MCP:** el usuario del MCP `agendapro-dwh` (`app_claude_code_prod_ro`) solo tiene USAGE y no puede leer la tabla. Para consultarla, usar `redshift_connector` con el target `redshift` de `~/.dbt/profiles.yml`, solo SELECT.
- **Cierre de mes:** hasta el 9-dic, los cambios en `dbt_project.yml` o en modelos de finanzas se avisan antes a Israel para pasarlos como excepción.

### Las 3 mejoras propuestas el 26-nov
1. **Personas por línea:** no se publican; quedan solo en el intermedio.
2. **Marca de reasignación:** no se implementó.
3. **Prueba unitaria en dbt:** no hay. La regla se probó con datos sintéticos el 26-nov y en producción la vigilan los tests del mínimo y del cuadre.

### Equivalencias con el CSV del dashboard «CAC y Payback» de Carlos
El dashboard (repo `bizops-cx-apps`, `apps/marketing-dashboards-app/data/cac/cac_costos_finanzas.csv`, armado el 25-nov desde la planilla v1) todavía no lee la tabla. Migrarlo le corresponde a Carlos. La comparación cubre nov-2025 a oct-2026; el script está en `~/Documents/GitHub/_analisis/2026-11-acquisition-costs-carlos/comparar_csv_carlos.py`.

| Componente del CSV | Desde la tabla | Calza |
|---|---|---|
| Ventas Colombia y México, fijo y variable | Salaries, Sales, `bu` país | Sí |
| Ventas Argentina | Salaries, Sales, Argentina (Not split) | El total sí; Carlos lo separa con un criterio propio |
| Ventas Chile | Salaries, Sales, Chile | El total sí; el CSV trae varias veces más variable |
| Ventas «central» | Salaries Sales HQ + Platforms + Other expenses de Sales | Sí, todos los meses |
| Marketing «fijo» | Salaries + Platforms + Other expenses de Marketing | El CSV trae un 3 % más (parte de G1011) |
| Onboarding por país | Salaries Onboarding (Total) | El total sí; la tabla no trae país |
| — | Commission provision adjustment | No está en el CSV |

```sql
-- Sueldos de Ventas de AgendaPro por país, desde nov-2025
select month, bu, compensation_type, sum(amount_usd) as usd
from dwh_finance.acquisition_costs
where entity = 'AgendaPro' and area = 'Sales' and cost_type = 'Salaries'
  and month >= '2025-11-01'
group by 1, 2, 3
order by 1, 2, 3;
```

### Trampas
- **Test de saltos sobre el modelo:** con el modelo inline, Redshift se queda sin memoria. Con 323 `union all` de literales no compila en 10 minutos. Lo que funcionó: una sola cadena con `split_part` y un `statement_timeout`, en `_analisis/2026-11-acquisition-costs-carlos/revision_27nov_select.py`, acción `saltos_sql`.
- **Archivo viejo:** el `.sql` de la tabla anterior estaba sin trackear en la copia principal y chocaba por nombre con el modelo nuevo. Se movió el 30-nov a `_analisis/2026-11-acquisition-costs-carlos/acquisition_costs_modelo_viejo_2026-09-07.sql`.
