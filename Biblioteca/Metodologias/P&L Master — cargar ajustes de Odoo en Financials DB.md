---
type: metodologia
temas: [pnl, odoo, cierre-mensual]
proyecto: "[[_P&L y Centros de Costo]]"
fuente: corrección del P&L Master 2026 del 5-nov-2026 (Claude Code con Joaquín)
fecha: 2026-11-05
---

# P&L Master — cargar ajustes de Odoo en Financials DB

Cómo modificar o agregar filas en la hoja Financials DB del P&L Master sin romper fórmulas ni contar nada dos veces. Sale de la corrección de diferencia de cambio, IMSS y Brex del 5-nov-2026: [[20261105-01 Diferencia de cambio y cashback en el P&L Master 2026 (F1003, F1004 y G4004)]] y [[20261105-02 IMSS y nómina de México en el P&L Master 2026]].

## Estructura de Financials DB
- **Columnas que se escriben (A a I):**
  - A Country, B Cost Center, C Code, D Detail.
  - E Amount, en moneda local, con el gasto en negativo. F Currency.
  - G Date: primer día del mes, formato «mmm yyyy».
  - H Comment («Monthly») e I Type («Real» o «Reservo»).
- **Columnas con fórmula (J en adelante):**
  - J: tasa de cambio, desde la pestaña «Exchange rates», que la trae por IMPORTRANGE.
  - K: monto en USD (E / J).
  - U y V: nombre de la cuenta y categoría del P&L, desde Mappings.
  - Estas columnas no se escriben a mano: se copian de una fila existente.
- **Cómo suman las hojas del P&L:** con SUMIFS sobre K, por categoría (V), fecha (G) y Type (I). P&L (current FX) toma «Real» y P&L (Reservo) toma «Reservo». P&L (AP+Reservo) también filtra solo «Real» (pendiente de revisar).
- **Códigos nuevos:** la categoría sale de Mappings. Un código nuevo (por ejemplo, F1004) necesita su fila en Mappings antes de cargar filas con él. Si no la tiene, la fila no cae en ninguna línea del P&L.

## Pasos
1. **Respaldar:** hacer una copia del archivo en Drive antes de tocar nada. La copia muestra los montos en USD solo después de dar «Permitir acceso» al IMPORTRANGE de «Exchange rates».
2. **Mappings primero,** si hay códigos nuevos o que cambian de categoría.
3. **Ir por etapas:** un país o un bloque por vez. Antes y después de cada etapa, medir en P&L (current FX) el EBITDA, Financial expenses, Taxes y Net income por mes. El cambio tiene que ser el esperado, con ±1 USD de redondeo, y 2021–2025 no se puede mover.
4. **Filas nuevas al final de la hoja:** escribir A a I y copiar formato y fórmulas desde una fila modelo **visible**.
   - Si hay un filtro activo (por ejemplo, el de Code) y la fila modelo está oculta, la copia falla: «no se admite en un intervalo con una fila filtrada».
   - Por API, el lote es atómico: si falla, no se aplica nada.
5. **Montos exactos:** el export de `agent_pl_export` redondea a entero los montos menores a 1.000. Para cuadrar al peso, tomar el monto de Odoo, no el del CSV.
6. **Ubicar las filas por país, detalle, fecha y monto, no por número.** Los números cambian cuando alguien inserta o borra filas.

## Antes de agregar líneas de Odoo: comparar el total por área
Comparar cuenta por cuenta engaña cuando el Master tiene una estructura de cuentas distinta a la de Odoo.

- **Ejemplo (México, julio 2026):** la nómina original trae las cargas del empleador dentro de las líneas de remuneraciones (601.01.05x). Por eso la 601.26.001 (IMSS) del Master parecía corta frente a Odoo, y agregar el IMSS por área lo contó dos veces.
- **Regla:** antes de agregar, sumar todas las cuentas de nómina por área y mes, en el Master y en Odoo. Solo se agrega lo que falta en el total.

## Si Odoo rehízo un asiento después del cierre, buscar en todos los meses
Lo que baja en el mes rehecho puede haberse movido a otro mes, no desaparecido.

- **Ejemplo (México, 2026):** al rehacer la nómina de julio el 1-sep, Sales e ISR bajaron 167.392 MXN. Esa diferencia apareció en mayo como finiquitos (SLR/2026/05/0002, creado 44 minutos antes). Si se deja julio igual a Odoo y no se toca mayo, el costo desaparece del Master. Se corrigió el 6-nov ([[20261105-02 IMSS y nómina de México en el P&L Master 2026]]).
- **Cómo:** en Odoo, buscar las líneas del área con `create_date` posterior al cierre del Master, en cualquier `date`, y agrupar por asiento y mes.
- **Cuidado:** en México las analíticas del plan Centros se llaman por su sigla (por ejemplo, «REV-ISR»). El G-code está en el campo `code` de `account.analytic.account`, no en `name`.

## Revisar la categoría antes de afirmar el efecto
Antes de decir si un código mueve el EBITDA o solo el resultado, hay que mirar su categoría en Mappings.

- G4009 (Impuesto sobre Nómina) está en Taxes, debajo del EBITDA, y mueve el Net income.
- F1003 y F1004 (diferencia de cambio) van en Financial expenses desde el 5-nov-2026.
- G4004 (cashback) y G4011 (otros ingresos) están los dos en Other Corporate, dentro del EBITDA. Mover algo entre ellos no cambia el EBITDA.
- F1005 (revaluación del saldo intercompañía) va fuera del resultado neto desde el 9-nov-2026; su categoría en Mappings está por confirmar ([[20261105-01 Diferencia de cambio y cashback en el P&L Master 2026 (F1003, F1004 y G4004)]]).
  - *Actualización 7-dic-2026:* F1003 y F1005 tienen categoría propia, «9- Intercompany balance revaluation», y ya no están en las pestañas P&L, ni siquiera en el Net income. Los registros siguen en Financials DB. Detalle en la tarjeta de Notion [Tipos de cambio y diferencia de cambio intercompañía](https://app.notion.com/p/431ab34c233b81e086a2ccd224207346).
  - *Taxes:* la columna W (P&L) de Financials DB se calcula con VLOOKUP sobre la tabla H:I de Mappings, no con la columna E. Antes del 7-dic, H:I no tenía «Taxes», así que los impuestos quedaban con P&L `#N/A`.

## Antes de agregar lo que «falta», descartar que esté dos veces (10-nov-2026)
Sale de la revisión de la página «Diferencias P&L Master vs Odoo 2026» ([[20261110-01 Diferencias P&L Master vs Odoo 2026 — qué aplicar]]). Que algo esté en Odoo y no en el Master no significa que falte en el Master. Hay tres casos en que agregarlo cuenta el gasto dos veces:

- **El Master lo tiene con otro código.** Pasa cuando se renombra una cuenta de Odoo después de que el mes se cargó al Master. Ejemplo: la 53051801 de Colombia (4×1000) se llamaba G4003 hasta el 3-sep y después G4013. Por eso el Master tiene mayo a agosto en G4003. Antes de agregar, buscar el mismo monto en el mismo país y mes con cualquier código. Si aparece, se reclasifica la fila; no se agrega otra.
- **Odoo lo tiene en dos sociedades.** Ejemplo: Google Ads de México de abril y mayo. Inc registró el consumo completo y México registró sus facturas, sin reversar nada en Inc. Si el Master ya lo tiene en una sociedad, solo cabe moverlo de país.
- **Odoo nunca reversa un devengo.** Ejemplo: Chargebee USA. El devengo mensual va contra la 2.4.0 y las facturas se cargan a gasto contra cuentas por pagar. Aquí «Odoo manda» no aplica: primero lo corrige Contabilidad.

**Prueba de «registrado después del cierre».** Si el `create_date` del asiento en Odoo es posterior al cierre del mes en el Master, la diferencia se explica por fecha: el Master no lo alcanzó a tomar. Fechas de cierre del Master en 2026:

| Mes | Cierre |
|---|---|
| Ene | 2026-02-05 |
| Feb | 2026-03-05 |
| Mar | 2026-04-05 |
| Abr | 2026-05-05 |
| May | 2026-06-05 |
| Jun | 2026-07-05 |
| Jul | 2026-08-05 |
| Ago | 2026-09-03 22:12 |
| Sep | 2026-10-01 22:00 |
| Oct | 2026-11-03 18:54 |

Que se haya registrado tarde explica la diferencia, pero no prueba que haya que agregarla: los tres casos de arriba se revisan igual.

## Ajustes de ingresos registrados en Odoo: no se cargan (9-dic-2026)
La Master toma el revenue del DWH, no de Odoo. Si Contabilidad corrige ingresos en Odoo, esa corrección no debe entrar a Financials DB, porque el ingreso que corrige nunca entró.

- **Caso PayPal México (nov-2026):** el ingreso duplicado de la migración de cobros (RECLA/2026/03/0022, +1,19 M MXN) se creó el 18-nov con fecha 31-mar. Marzo ya estaba cerrado, así que nunca llegó a la Master. Su reversa (MISC/2026/11/0064) sí entró en noviembre: −54,4k USD con código F0001, en la cuenta 702.04.002, que no tiene código. Se borró de Financials DB el 7-dic con el OK de [[Pablo Lucero]].
- **Queda una parte para diciembre:** MISC/2026/12/0009, +192.060 MXN (≈ USD 10k menos de resultado). Hay que excluirla de la carga de diciembre.
- **Cómo detectarlo:** que la reversa no tenga un ingreso que la compense en la Master; una cuenta de ingresos sin código; un `create_date` posterior al cierre del mes de su `date` (ver la tabla de cierres de arriba).
- **Pendiente con Contabilidad:** que los ajustes de ingresos lleven una marca para que la carga los excluya, y que avisen cuando registran un asiento con fecha de un mes cerrado.
- 2026-12-18 · **SOFTWARE RESERVO: la cuenta 401.01.001 I0000 no se suma al software de Reservo.** La fila de Odoo México «401.01.001 I0000 - Ingresos por Software (Ingresos Facturados Tasa 16 %)» son facturas de SOFTWARE RESERVO a clientes mexicanos que ya pagan por la plataforma. El Software Revenue de Reservo en la Master (`type = 'Reservo'`) ya calza con los pagos aplanados del DWH (`reservo.int_reservo_payments_flattened`), así que esa fila duplica la fila «Recurring» de México. En cada carga mensual de SOFTWARE RESERVO desde Odoo, hay que dejarla fuera del software. Caso de oct-26: se borró de la Master el 9-nov y se reconstruyó `finance.profit_and_loss`. Con eso, el software de Reservo quedó igual a los pagos aplanados. Fuente: [[Claude Code — Revenue de Reservo P&L vs pagos aplanados (fila Odoo MX)]]

