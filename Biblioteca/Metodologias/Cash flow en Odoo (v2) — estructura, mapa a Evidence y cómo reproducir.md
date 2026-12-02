---
type: metodologia
temas: [odoo, evidence, definiciones, reportes, cierre-mensual]
fuente: agendapro/finance-odoo-mcp (PRs #1006, #1010 y #1023; YAML cash_flow_management.yaml y payments_position.yaml) · agendapro-dashboards-evidence sources/dwh/finance/ · lectura del 2026-11-19 · carga al DWH: finance-odoo-mcp PRs #1092 y #1098, agendapro-dbt-redshift PR #551, agendapro-dashboards-evidence PR #938, skill ~/.claude/skills/cargar-cash-flow-odoo (2026-12-01)
actualizado: 2026-12-01
---

# Cash flow en Odoo (v2) — estructura, mapa a Evidence y cómo reproducir

Cómo está armado el reporte «Cash flow management» de Odoo desde el 17-nov-2026 (versión 2, de [[Pablo Lucero]]), cómo se traduce cada línea al cash flow de Evidence y cómo sacar las dos fotos para compararlas. Sin cifras: están en [[20261119-01 Cash flow Odoo v2 vs Evidence — comparación ene–oct 2026 y auditoría]]. La estructura del lado de Evidence está en [[Cash flow — estructura nueva vs formato Causal]].

## Cómo está armado en Odoo
- **Dos reportes**: «Cash flow management» (`account.report` 47) y «Payments position» (48).
- **Dos cajas**, definidas por la etiqueta de la cuenta: operacional (etiqueta 205, `CFM: Cash & Banks`) y Fintech (etiqueta 220, `CFM: Fintech Cash`). La plata de comercios de ProPay vive en la caja Fintech y no entra al Free cash flow.
- **Clasificación**: cada movimiento de caja va a la línea que indica la etiqueta `CFM:` de la cuenta contrapartida. Una cuenta debe tener una sola etiqueta.
- **Free cash flow = Cash from Operations**, con Capex dentro. Los pagos de facturas de POS y de activo fijo se rastrean hasta la factura y salen de Suppliers hacia POS y Capex.
- **Investing & Financing** es una sola sección: intercompany, M&A, financing repayment, Loan, ESOP, Working capital – Propay y Other.
- **Tapones**: Other (caja operacional sin clasificar) y Other (Fintech). Deben dar 0 por sociedad y mes.
- **Cuenta suspense de bancos**: los abonos sin conciliar suman como Software (7 cuentas, por id) y los cargos van a Other. Un banco sin conciliar infla Software.
- **Fecha**: la contable de la cartola. Una nómina pagada el último día puede caer al mes siguiente.

## Mapa de líneas: planilla → Evidence → Odoo

| Cuenta de la planilla | Línea en Evidence | Línea en Odoo | Qué cambia |
|---|---|---|---|
| Ingreso Plan AgendaPro / Reservo | Software revenue | Software | Planilla: cuando la liquidación llega al banco. Odoo: cuando entra a la pasarela, si el saldo de esa pasarela es caja |
| Ingreso por Propay | Propay margin | Payments margin | En Odoo son tres hijas: traspasos y tarjetas desde Fintech, comisiones de partners POS y gastos pagados desde Fintech |
| Remuneraciones | Payroll | Payroll | Fecha contable de la cartola |
| Pago Previsional, Finiquitos, Impuestos, Comisiones Bancarias | Payroll taxes, Severance, Taxes, Bank fees | Igual | — |
| Pago a Proveedores | Suppliers | Suppliers + POS + Capex | Comparar la suma de las tres |
| POS Purchase | POS Purchase (Cash from Finance) | POS (Cash out) | Cambia de sección |
| Intereses Ganados | Financial income (Cash from Finance) | Financial income (Cash in) | En Odoo entra al Free cash flow |
| Movimiento Intercompany | Intercompany flows | Intercompany flows | El fondeo a la cuenta Propay va a Payments (Fintech) |
| Pago de Financiamiento, Financiamiento, Financiamiento capital, Inversiones SC3 / Reservo | Financing Repayment, Loan, ESOP, M&A | Igual, en Investing & Financing | — |
| Tranferencia entre Cuentas | Transfer between bank accounts | No aparece | Traspaso dentro de la caja; si una punta es Fintech, cae en Payments margin |
| Compra/Venta de divisas | Currency exchange | Exchange rate effect | — |
| (variación del saldo de pasarelas) | Payment gateways | Payment gateways | Evidence: todas las pasarelas. Odoo: solo las que no son caja |
| (variación de fondos e inversiones) | Línea con el nombre del fondo | No aparece | Son caja en ambos lados |
| — | — | Working capital – Propay, Other, Payments (Fintech) | Sin equivalente en la planilla |

El mapa completo, cuenta por cuenta, está en `datos/mapa_categorias.csv` de la carpeta de análisis.

## Mapa país → sociedad
La planilla lleva país; Odoo lleva sociedad.

| En la planilla | Sociedad en Odoo |
|---|---|
| Chile | AgendaPro Chile SpA |
| cuentas con sufijo `(CL.R)` | SC3 SpA |
| Mexico | SOFTWARE AGENDAPRO MEXICO |
| cuentas con sufijo `(MX.R)` | SOFTWARE RESERVO |
| Argentina | AGENDA PRO ARGENTINA S.A. |
| Colombia | AGENDAPRO COLOMBIA SAS |
| USA | AgendaPro Inc |

Excepción: dLocal USD (XB) está en Chile en la planilla y en AgendaPro Inc en Odoo.

## Cómo sacar las dos fotos
**Odoo**
- La copia local de `mcp-odoo-agendapro` está cientos de commits atrás: usar un worktree de `origin/main`, con el `.venv` de la copia principal y un enlace a su `.env`.
- Export:

```bash
python -m agents.fpa.agent_cash_flow_export.orchestrator \
  --desde 2026-01 --hasta 2026-10 --formato excel --comparar-odoo todos
```

- Tarda unos 35 minutos para 7 sociedades y 10 meses. La hoja del xlsx se llama «1 - Datos».
- Columnas: `Country, Company, Section, Group, Line, Order, Type (Flujo|Saldo), Account, Account Name, Partner, Amount Local Currency, Currency, Date, Subsection`.

**Evidence**
- `/usr/bin/python3` tiene `redshift_connector`, `duckdb` y `pandas` (sin `pyarrow`: guardar en CSV).
- Leer `finance.cash_flow` con el target `redshift` de `~/.dbt/profiles.yml`.
- Aplicar las consultas de `sources/dwh/finance/` (`cash_flow_detail`, `cash_flow_monthly`, `cash_holdings`, `intercompany_legs`) de `origin/main`.
- El bloque `fp_cash_flow_table` del Board Book corre tal cual en DuckDB reemplazando `${cash_ref_month}`.

Scripts de la sesión del 19-nov (no versionados): `~/Documents/GitHub/_analisis/2026-11-cash-flow-odoo-v2/scripts/` (`comun.py` tiene los cargadores y los mapas de líneas).

## Trampas
- **Permiso**: `finance_dbt_user` (target `redshift-finance`) no puede leer `finance.cash_flow`; el target `redshift` sí.
- **Monedas mezcladas**: Chile, Argentina, México y SC3 tienen cuentas en USD. Llevarlas a moneda local con la tasa implícita del mes antes de sumar; si no, aparecen diferencias falsas en divisas.
- **Tasas de AgendaPro Inc**: Odoo no tiene tasas de cambio de esa sociedad antes del 9-jul-2026. El consolidado en USD de Odoo no sirve para meses anteriores; convertir con la tasa de la planilla.
- **Pantalla de México**: el cuadre contra la pantalla puede dar timeout (marzo-2026 no respondió).
- **Sociedades sin fecha de bloqueo** (SC3 y SOFTWARE RESERVO): sus meses cerrados pueden seguir cambiando.
- **Filas de saldo repetidas** en `finance.cash_flow`: la extracción de Evidence las filtra; una lectura directa de la tabla las duplica.
- **Reservo en la planilla**: aparece desde sep-2026 y Evidence lo consolida desde oct-2026; en Odoo están todos los meses.
- **`read_group` por XML-RPC** falla con `groupby` vacío: agrupar por `account_id`.

## Carga al DWH (diseño al 26-nov-2026; lo vigente está en la sección siguiente)
- **Cadena**: agente FP&A en el repo de Odoo, con la Rule 96 de Rafael Rodríguez → tarea programada en el Mac de Joaquín → Google Sheet «cash_flow_odoo» → «2026 DWH Loading» (IMPORTRANGE) → Airbyte → dbt → Evidence.
- **Frecuencia (opción B)**: cada lunes recalcula el mes en curso y el anterior; la primera corrida del mes revisa todo el año y deja los cambios en la hoja «Pendientes» en vez de pisarlos. Horario propuesto 11:30. *Quedó de lunes a viernes (ver abajo).*
- **Trampa**: la Rule 96 falla si falta la tasa de cambio de la fecha (ej. 31-dic-2025 en México y Reservo México). Probar con dry-run antes de cargar.
- Estado y pendientes: tarjeta de Notion [Cash flow en Odoo](https://app.notion.com/p/401ab34c233b80e59ec2d863538e559e). La nota [[Cash flow en Odoo]] es el archivo de la tarea hasta el 26-nov.

## Carga al DWH en producción (desde el 30-nov-2026)
- **Piezas**: Rule 96 (PR #1092) y agente diario Rule 97 `agents/fpa/agent_cash_flow_dwh` (PR #1098) en `agendapro/finance-odoo-mcp`, los dos mergeados el 30-nov por Nicolás; tabla `finance.cash_flow_odoo` en dbt (PR #551, 27-nov); página «Cash Flow» de Financial Performance con planilla y Odoo lado a lado (PR #938, 29-nov).
- **Cómo corre**: launchd de lunes a viernes a las 11:30 en el Mac de Joaquín (`com.joaquinherrera.cargar-cash-flow-odoo`) → `~/.claude/skills/cargar-cash-flow-odoo/correr.sh` → `claude -p` con la skill `cargar-cash-flow-odoo` → agente Rule 97 → sube el `.xlsx` del agente a la hoja «cash_flow_odoo» (sin transcribir montos) → verifica la pestaña «Control» contra el archivo → recién ahí confirma. Si el Mac dormía a las 11:30, corre al despertar; sábado y domingo no corre.
- **Qué se actualiza solo**: el mes en curso y el anterior. Si cambia un mes más viejo, el cambio queda en la pestaña «Pendientes»; Joaquín escribe «Aprobar» o «Rechazar» en la columna `decision` y la corrida siguiente lo aplica.
- **Primera corrida de cada mes**: relee el año completo (revisión completa). Las demás reutilizan lo leído el mismo día si se relanzan.
- **Si algo no cuadra**: no confirma, deja publicada la versión aceptada anterior y termina con `RESULTADO: FALLO <motivo>`.
- **Mes en curso (decisión de Joaquín, 1-dic-2026)**: no se guarda una foto diaria; del mes en curso queda el acumulado a la fecha, que se reemplaza cada día.
- **Dónde mirar**: log `~/Library/Logs/cargar-cash-flow-odoo/AAAA-MM-DD.log` (última línea `RESULTADO: OK <id>` o `RESULTADO: FALLO <motivo>`). Estado aceptado en `mcp-odoo-agendapro/exports/cash_flow_odoo/` (`aceptada.json`, `aceptada.xlsx` y `aceptada.anterior.json` de respaldo). Apagar, correr a mano y ver estado: `LEEME.md` de la skill.
- **Primera corrida (30-nov)**: la de las 17:09 falló por permisos (ver trampas) y no publicó; la de las 17:42 salió OK: enero a noviembre publicados y «Control» cuadrado.
- **Primera relectura completa (1-dic, 11:30–14:54)**: `RESULTADO: FALLO odoo`, sin publicar (la hoja quedó con la versión del 30-nov). Tres intentos del agente: el 1.º lo cortó a los 20 min el límite de tareas de fondo de `claude -p`; el 2.º cayó porque Odoo cortó la lectura de AgendaPro Chile SpA de enero (`psycopg2.InterfaceError: cursor already closed`); el 3.º guardó enero y febrero y lo cortó el límite de 2 h leyendo SOFTWARE AGENDAPRO MEXICO de marzo. México tardó unos 24 min solo en enero con el Mac despierto (el 27-nov el año completo tomó 24 min); causa sin confirmar. Joaquín decidió relanzarla a mano a las 21:30 del mismo día (las lecturas guardadas solo sirven ese día) y no tocar la tarea diaria por ahora.
- **Relectura a mano (1-dic, noche)**: un job de launchd de una sola vez (`caffeinate -is`, script fuera de `~/Documents`) corrió el agente a las 21:30 y retomó desde marzo; los 12 meses quedaron leídos a las 21:44 (14 min; México sin demora). Después lanzó la tarea diaria para publicar. 1.º intento de publicación: el Mac se durmió a las 21:44:52 (el `caffeinate` murió con el script) y al despertar a las 22:01 el conector de Google Sheets no cargó → `FALLO conector`, y `correr.sh` no reintentó (ver trampas). 2.º (22:03): `FALLO control NO CUADRA` porque «Control» no tenía fila para diciembre. Con OK de Joaquín se agregó la fila `2026-12-01` (mismas fórmulas) y el Total pasó a la fila 14 (`SUM` de 2 a 13). 3.º (22:31): `RESULTADO: OK 75dfdc350346`, 12 meses y 2.678 filas, «Control» cuadrado, 27 pendientes nuevos (Chile SpA, Inc y Colombia SAS, enero a octubre) para que Joaquín los apruebe o rechace.

**Trampas de la tarea**
- **Inicio de sesión de la CLI**: la tarea usa el inicio de sesión normal de Claude Code, que vence en una fecha fija. Cuando vence, la corrida termina en `FALLO autenticación` hasta correr `claude auth login`. Un token de `claude setup-token` no sirve: con él no cargan los conectores de Google (probado el 30-nov con la CLI 2.1.332).
- **Permisos de escritura en `claude -p`**: una regla `Write(ruta)` no la leen los controles de archivos; el permiso se da con `Edit(ruta)`. Además, un `Edit` negado a secas anula cualquier `Edit(ruta)` concedido. Eso hizo fallar la corrida de las 17:09 del 30-nov.
- **Ruta de `claude`**: está en la carpeta de node de nvm; si cambia la versión de node, hay que actualizar `correr.sh` y el plist.
- **Límite de tareas de fondo en `claude -p`** (1-dic): la sesión lanza el agente en segundo plano y Claude Code lo corta a los 20 min si no se pide otro límite, y a las 2 h como máximo. Una relectura completa lenta no cabe.
- **El Mac se duerme** (1-dic): el reposo está a 1 min de inactividad, aun enchufado, y la tarea no lo impide; mientras duerme, la lectura de Odoo se congela. `caffeinate -is` lo evita.
- **El tope de 2,5 h de `correr.sh` no corta la sesión** (1-dic): usa `alarm` de perl, que sí termina a `sleep` y a `node`, pero la sesión de `claude` atrapa esa señal y sigue.
- **launchd no puede leer scripts dentro de `~/Documents`** (1-dic): un job que ejecuta `bash ~/Documents/…/script.sh` sale con código 126. El mismo script fuera de `~/Documents` sí puede leer el repo y correr el agente.
- **«Control» tiene los meses escritos a mano** (1-dic): una fila por mes (`2026-01-01` … como texto) y el Total con `SUM` de rango fijo. La primera corrida de un mes nuevo falla con `NO CUADRA: <mes>: no está en Control` hasta agregar la fila del mes y ampliar el Total. El mes va como texto (`'2026-12-01`); escrito como fecha no calza con `Dataset!A`.
- **El reintento por conector no funciona en español** (1-dic): `correr.sh` busca `no est[aá] disponible`, pero bajo launchd `/bin/bash` corre con locale C y la `á` (dos bytes) no calza con el corchete; la sesión dijo «no está disponible» y no se relanzó. En una terminal con UTF-8 sí calza, por eso no se vio al probar.
- **El `caffeinate` debe cubrir la publicación** (1-dic): si envuelve solo la lectura, el Mac se duerme apenas empieza la sesión que publica, y al despertar los conectores pueden no cargar.
- **Propuesta pendiente** (1-dic; Joaquín la dejó para después): `caffeinate` en `correr.sh` para toda la corrida, la lectura de Odoo fuera de `claude -p` (que `correr.sh` la haga antes y la sesión solo suba, verifique y confirme), un tope que de verdad corte la corrida, el reintento por conector con `LC_ALL` UTF-8 o un patrón sin tilde, y que «Control» incluya solo el mes nuevo (enero de 2027 trae además el cambio de año).
