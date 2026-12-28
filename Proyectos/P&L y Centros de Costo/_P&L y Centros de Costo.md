---
type: proyecto
estado: activo
temas: [pnl, centros-de-costo, odoo, board]
inicio: 2026
responsable: "[[Joaquín Herrera]]"
estado_al: 2026-12-09
---

# P&L y Centros de Costo

**Objetivo**: Reestructurar el P&L (visión SaaS multiproducto), dejar los CECOs de Odoo consistentes y llevar P&L por vertical al Board Book.

## Contexto
- CECOs: división+área en el CECO, país aparte; PIT-TEC (G2100) / PIT-PRO (G2000); Revenue Sales (G1100); regla de privacidad (ningún CECO de 1 persona). Retroactivo enero→hoy vía agente de Mario.
- Provisiones/ingresos diferidos: impacto P&L = delta de provisión; tokens IA se redistribuyen por vertical con el informe de tarjetas (asiento mensual de Juanjo).
- 2026-10-02 · Costos de IA por API key: cuentas G nuevas G0030–G0035 (servicio por equipo, Platform), G0205 (soporte Marketplace) y G2112–G2116 (tecnología por vertical, Development). Reglas y aprobación en [[Imputación contable de costos de IA (API keys)]]; montos en [[20261002-01 Reclasificación contable de costos de API keys de IA]].
- P&L SaaS: benchmarkear Shopify/Fresha; armar Notion estructura actual vs propuesta; costos de vendedores hoy castigan margen.
- Guía: [[Guía clasificación de personas (headcount)]]. Tareas Notion: Restructurar P&L, P&L verticales a Board Book, Headcount + clasificación, costos API Keys.
- 2026-10-29 · Reservo entró a Odoo el 19-oct-2026 como dos sociedades, SC3 SpA (Chile) y SOFTWARE RESERVO (México), con planes de cuentas clonados de AgendaPro Chile y México y cargadas por [[Nicolás Astudillo]] el 22 y 23-oct; sin nómina 2026 ni cost center HQ/país, y varias cuentas cajón con criterio distinto. Detalle en [[20261029-01 Revisión del P&L de Reservo en Odoo vs estructura AgendaPro]]; seguimiento en [[Revisar P&L de Reservo gasto por gasto (cuentas Odoo)]].
- 2026-11-02 · Costos de IA en Odoo: desde octubre, servicio y desarrollo van separados. El desarrollo usa la analítica de su vertical sobre 5.2.25 G2104, y septiembre se queda con G2104 ([[Imputación contable de costos de IA (API keys)]]). Para los códigos de remuneraciones repetidos, la Master quedó recodificada con G1207–G1210 y G1128, a la espera de los que defina Contabilidad en Odoo ([[Claude Code — Códigos G repetidos en la Master del P&L]]).
- 2026-11-03 · Contabilidad ([[Nicolás Astudillo]]) renombró en Odoo las cuentas y analíticas de remuneraciones de verticales con los códigos propuestos (G1207–G1210 y G1128); la Master ya cuadra, sin recodificar de nuevo. El G-code de la nómina llega desde la analítica del plan Centros, no desde la cuenta contable. Descuadres menores y pendientes en [[Claude Code — Códigos G repetidos en la Master del P&L]].
- 2026-11-05 · Revenue de Reservo en la planilla de conciliación y el P&L: tres flujos, por moneda en que Reservo cobra. Software = pagos de suscripción por moneda de pago; Vambe = 25 % de los planes activos al día 1 del mes siguiente, factura en CLP con IVA dentro, neto por mes de servicio; Mercado Pago = solo Chile, variación del saldo total de la cuenta mientras no haya liquidaciones. Detalle y pendientes en [[20261105-01 Revenue share de Vambe y comisiones de Mercado Pago en el cierre de octubre de Reservo]].
- 2026-11-09 · Desde el 9-nov `finance.profit_and_loss` trae también `type = 'Reservo'` (Splits de la Master abiertos). Todo lo de AgendaPro en Evidence y en la skill de definiciones lee `type = 'Real'`; los P&L de Reservo y de AgendaPro + Reservo salen de `profit_and_loss_by_company`, con el consolidado desde oct-26. Detalle en [[Reservo en Evidence — semilla xlsx, merchants, revenue y consolidación]].
- 2026-11-09 · Reservo (52 personas, nómina Chile) ya está en `finance.headcount` con la columna `employer` (AgendaPro | Reservo); REV-SUPP-AR y REV-SUPP-MX entraron al mapping. Octubre venía roto por un separador nuevo de la planilla (162 filas sin área y business falso) y una persona duplicada entre países; corregido con el PR #481 y los tests del modelo pasan a error. Detalle en [[20261109-01 Auditoría del informe de cierre sobre finance.headcount (octubre 2026)]]; cómo funciona hoy la carga en [[finance.headcount — employer, clave de persona y carga desde la planilla]].
- 2026-11-04 · Criterios de la revisión del P&L de octubre:
  - Las terminales POS de México se difieren a 6 meses como costo de venta, igual que la compra anterior. Lo aprobó Julio Guzmán: BILL/2026/10/0020, 6 cuotas de 23.600 MXN de oct-26 a mar-27 en 501.08.003 G0012.
  - Marketplace Chile: la 4.0.00.11 Ingresos Marketplace queda en 0 por diseño, porque el cofinanciamiento del banco se compensa en la misma cuenta. G1011 Marketing Marketplace es el costo por fraude en la alianza con bancos.
- 2026-11-05 · Diferencia de cambio y cashback (decisión de [[Pablo Lucero]]):
  - La diferencia de cambio va siempre debajo del EBITDA, en Financial expenses, con F1003 (intercompañía) y F1004 (terceros, código nuevo). Las comisiones bancarias, los cashbacks y otros van dentro del EBITDA.
  - G4004 vuelve a «Cashback tarjetas corporativas» (Other Corporate), que es su uso en el Master desde 2021. G4005 nunca se usó.
  - [[Nicolás Astudillo]] alineó Odoo el 5-nov, y el Master quedó alineado el mismo día: diferencia de cambio, IMSS y nómina de México, y Brex. El 6-nov se agregaron en mayo los finiquitos de México (272.140 MXN) que Odoo había pasado de julio a mayo, más dos registrados el 2-oct. Efecto enero–octubre, en USD: EBITDA +17.495, Financial expenses −146.900, Taxes −6.895 y Net income −136.295. IMSS y finiquitos en [[20261105-02 IMSS y nómina de México en el P&L Master 2026]]; para el equipo, en Notion: [Ajustes P&L cierre octubre](https://app.notion.com/p/agendapro/Ajustes-P-L-cierre-octubre-40fab34c233b803f8850e2432b10ee9c).
  - Criterio general (Pablo, 4-nov, a propósito del IMSS de México): cuando el Master y Odoo difieren, manda Odoo.
  - Detalle en [[20261105-01 Diferencia de cambio y cashback en el P&L Master 2026 (F1003, F1004 y G4004)]].
- 2026-11-09 · Diferencia de cambio intercompañía en dos códigos (acordado con [[Pablo Lucero]]):
  - **F1003** lleva los movimientos del mes y se queda en Financial expenses.
  - **F1005**, código nuevo, lleva la revaluación del saldo de la deuda y sale del resultado neto.
  - Odoo quedó listo el 10-nov, con enero a octubre reclasificados por [[Nicolás Astudillo]]. Falta aplicarlo en el Master. Detalle en [[20261105-01 Diferencia de cambio y cashback en el P&L Master 2026 (F1003, F1004 y G4004)]].
- 2026-11-17 · CECOs desde la nómina de noviembre: la carga de noviembre de Headcount - Raw trajo aplicados los cambios acordados con [[Pablo Lucero]] el 11-nov (Janet Lara, Silcris Jaramillo, Karla Lucero, Carla Revello, Sabrina Orellana, Catalina Orbez y todo Reservo: MDR a REV-MDR-HQ, AE a REV-AE-CL/AR/MX, post-venta a REV-ONB). Quedan Ángel Díaz (se queda en PAY-OPS-CL), Aucan Sierra (PAY-OPS-CL, por confirmar), la baja de Romero Figueredo, Ruelas y Saintard. Seed de dbt con los 4 códigos nuevos en el PR #507. Seguimiento en [[Cierre de mes noviembre]]; reglas nuevas en [[Guía clasificación de personas (headcount)]] §8.
- 2026-11-17 · Las páginas de Notion «Cambios CECOS noviembre 2026» (lo que rige para cierres por venir, con estado por cambio) y «Cambios CECOS hasta octubre 2026» (propuestas sobre julio a octubre, en espera por decisión de Joaquín del 16-nov) son el registro de cambios de CECO. En la segunda está la propuesta de migrar en el seed los 23 códigos de julio 2026 que Buk renombró en agosto; los 7 códigos que se usaron hasta octubre no se migran porque son reclasificaciones de personas.
- 2026-11-26 · Tipos de cambio: Odoo pasó a tasas oficiales en las 7 sociedades (PR #1086 de [[Nicolás Astudillo]], abierto); DWH y Evidence siguen con Google Finance hasta definir quién cambia la hoja y la fuente de EUR, PEN, CRC, PYG y UYU (D8). Diferencia chica: revenue −0,07 % ene–oct 2026. Detalle en [[20261126-01 Tipos de cambio — Google Finance vs banco central (ene–oct 2026)]].
- 2026-11-26 · Costos de adquisición para Marketing (`dwh_finance.acquisition_costs`): los sueldos se publican por línea (área + BU) con mínimo 2 personas; si no, van a Sales HQ o a Total. La diferencia de sueldos entre meses se acepta (decisión de Joaquín). Referencia en [[dwh_finance.acquisition_costs — modelo intermedio, regla de mínimo 2 personas y permisos]]; revisión en [[20261126-02 Costos de adquisición — revisión de la regla de mínimo 2 personas por línea]].
- 2026-12-02 · Costos de adquisición cerrada: `dwh_finance.acquisition_costs` en producción desde el 27-nov (PR #552 y #557), se actualiza en cada corrida de marts y Carlos la lee con `role_dwh_finance_readonly`. Mínimo de 2 personas por línea (Israel sugirió 3; Joaquín mantuvo 2). Migrar el dashboard «CAC y Payback» del CSV a la tabla le corresponde a Carlos. Decisiones en [[20261202-01 Costos de adquisición — decisiones y confidencialidad de remuneraciones (dwh_finance)]]; referencia técnica en [[dwh_finance.acquisition_costs — modelo intermedio, regla de mínimo 2 personas y permisos]].
- 2026-12-03 · Impuestos no recuperables dentro del EBITDA. Lo decidió [[Pablo Lucero]] por DM y en el P&L Review con Julio. Sube a Other Corporate G4009 (Ingresos Brutos, Ley 25.413, impuesto sobre nómina, ICA y franchise tax) y G4008 (multas de seguridad social) baja a Taxes. Al 9-dic no está aplicado, y siguen abiertos el acumulado de la Ley 25.413 en noviembre y la línea de G4013. Detalle y base normativa en la hoja de Notion [Impuestos no recuperables sobre el EBITDA?](https://app.notion.com/p/42fab34c233b8065a025f28a8222612a). Traspaso técnico en `GitHub/_analisis/2026-12-impuestos-ebitda/CONTEXTO-para-implementar.md`.
- 2026-12-07 · Diferencia de cambio intercompañía fuera del Net income. F1003 y F1005 pasan a una categoría propia («9- Intercompany balance revaluation») y salen de las tres pestañas P&L; los registros siguen en Financials DB y en el DWH. Pablo dijo que la revaluación de la deuda «nunca debería aparecer en el consolidado». Ojo: como la revaluación es de un solo lado, sacarla es una decisión de presentación, no una eliminación. Sigue en la tarjeta de Notion [Tipos de cambio y diferencia de cambio intercompañía](https://app.notion.com/p/431ab34c233b81e086a2ccd224207346). La fila de PayPal México (−54,4k, una reversa de ingresos de Odoo) se borró el mismo día; cómo tratar esos ajustes está en [[P&L Master — cargar ajustes de Odoo en Financials DB]].
- 2026-12-09 · GeoPagos: la propuesta es diferir el Hito 1 a 36 meses en G0018 y no provisionar las cuotas. Falta el OK de Pablo, y hay que actuar antes del 31-dic. Ver [[20261209-01 GeoPagos — cómo contabilizar el set-up (propuesta)]].
- 2026-12-18 · Decisión del 26-oct-2026: los gastos de eventos de marketing de México (evento Dermocosmética CDMX, cerrado en septiembre) van a **G1009 Marketing other expenses**, dentro del CAC. Estaban en G1006 Google Ads, donde contaminaban la pauta de Google. Llegaron ahí porque 601.61.003 «Publicidad y Propaganda», que mapea a G1006, es la única cuenta de marketing del plan de México; antes estaban en G4006 Eventos Corporativos (Corporate Costs). La reclasificación se hizo en Odoo y en la Master el 26-oct (anotada en `_sistema/registro/2026-10.md`). Quedó sin usar la alternativa de abrir una cuenta propia de eventos de marketing en el plan de México. Fuente: [[Slack — Eventos de México salen de Google Ads y pasan a Marketing other expenses (CAC)]]
- 2026-12-18 · Decisión del 29-sep-2026 ([[Pablo Lucero]]): el reporte P&L by verticals de Evidence sigue mostrando los sueldos. Se habían quitado por un acuerdo anterior, el PR 752 los volvió a agregar y Pablo resolvió dejarlos. Fuente: [[Slack — P&L by verticals mantiene los sueldos (PR 752)]]
- 2026-12-28 · Vambe de Reservo: cuando la factura real de Vambe llega después del cierre, se corrige el mes cerrado en la Master y en la planilla de conciliación, sin reenviar el Flash (decisión de [[Pablo Lucero]], 28-dic). Noviembre bajó de 13,5 a 12,4 mil USD. Diciembre se cierra estimado con el registro de noviembre y se corrige a mediados de enero. Ver [[20261105-01 Revenue share de Vambe y comisiones de Mercado Pago en el cierre de octubre de Reservo]].



## Tablero (Notion)
- [Cierre de mes noviembre](https://app.notion.com/p/424ab34c233b8128bb92d968c8b00fcd) · Done (15-dic)
- [Pisar el P&L costos de API Keys, distribuir entre equipos](https://app.notion.com/p/3d6ab34c233b801599b2fcb1a686c710) · In progress
- [Agregar P&L verticales a Board Book](https://app.notion.com/p/39dab34c233b80629d2de60f8c9ef019) · Blocked
- [Costos de adquisición para Marketing (dwh_finance.acquisition_costs)](https://app.notion.com/p/428ab34c233b813880d7f397d9d4e1eb) · Done (2-dic; antes T-128; tabla en producción, migrar el dashboard le toca a Carlos)
- [Tipos de cambio y diferencia de cambio intercompañía](https://app.notion.com/p/431ab34c233b81e086a2ccd224207346) · (creada el 9-dic en otra sesión)
- [GeoPagos: contabilización del set-up](https://app.notion.com/p/431ab34c233b81878610df1e853036cf) · In progress (creada el 9-dic; analizada el 4-dic, espera decisión de Pablo)
- Estado al 2026-12-09: el EBITDA de noviembre sigue sin cerrar. Falta aplicar los impuestos no recuperables y decidir el acumulado de la Ley 25.413. La revaluación intercompañía ya salió de las pestañas P&L. GeoPagos tiene que estar resuelto antes del 31-dic, y en la carga de diciembre hay que excluir el resto de la reversa de PayPal (MISC/2026/12/0009).

## Próximos pasos
- [ ] Notion con estructura actual del P&L vs propuesta + benchmark de públicos.
- [ ] Cerrar distribución de costos de plataforma entre verticales (G-1000).
- [ ] Seguimiento del P&L retroactivo con nuevos CECOs (agente de Mario).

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
    - proyecto.contains("_P&L y Centros de Costo")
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
