---
type: recurso
creado: 2026-12-18
actualizado: 2026-12-18
---

# Propuestas pendientes (dic-2026)

> Lo que sigue abierto después del cierre de Obsidian 2.0 (18-dic-2026). Se responde por número. Cuando todo esté resuelto, esta nota se archiva. Clasificación: profesional restringida (nombra notas sensibles sin reproducir sus datos; los nombres de personas en rutas van como «[…]»).

## Ya aplicado el 18-dic
Reglas en `AGENTS.md` (vocabulario con `cash-flow`, `reservo`, `verticales` y `hubspot`); Reuniones v6 y Mantenimiento v4.1 con filtro de información confidencial de personas; tratamiento sensible de 21 notas; hubs Cash Flow Odoo y New Merchants; Inbox de 83 a 23 notas (58 archivadas en `Archivo/Inbox 2026/` tras verificar que su contenido quedó en notas permanentes; 1 convertida en el análisis `Ad hoc/20261015-01`; 1 ficha vacía eliminada); `Claude outputs/` archivado; paquete `GROK_ONBOARDING.md` regenerado. Detalle: `_sistema/registro/2026-12.md`.

## 1. Respaldo (modelo confirmado; nada aplicado)
Modelo: GitHub cada 60 min, sin pull automático, el Mac como origen, y Time Machine en un destino autorizado por TI. **El respaldo independiente NO está resuelto** hasta que exista una copia recuperable fuera del disco del Mac.
1. **Joaquín, en Obsidian → Ajustes → Git**: «Auto commit-and-sync interval» de 120 a **60**; «Pull on commit-and-sync» (pull before push) **desactivado**; «Auto pull interval» 0 y «Pull on startup» desactivado (ya están así). Hazlo desde la interfaz, no editando el archivo.
2. **TI**: un destino autorizado para Time Machine (disco externo cifrado o volumen de red corporativo). Hoy el Mac tiene solo el disco interno y Time Machine no tiene destino.
3. **Después**: una prueba de restauración de una nota desde Time Machine y desde GitHub.

## 2. Inbox: las 23 notas que quedan
| Motivo | Notas |
|---|---|
| Decisión de negocio o verificación pendiente | Las 4 Deriva (E1, E2 y E4 esperan; E3 con propuesta a la skill en § 4) · Lead reconversiones (E5, propuesta en § 4) · DWH de Reservo y Evidence aparte (E7) · OKR KR1.5 (E8) · Reporte de OKRs: fórmula vs código (E9) · Definiciones para los tests del Board Book (E12) · Overage AI (E13) |
| Seguridad (S6), hasta tener evidencia de resolución | Parquet del P&L sin gate · PR 748 · PR 822 · PR 841 · PR 890 · PR 891 |
| Tratadas por sensibilidad, con una duda de conservación | Health sube / Beauty baja (renombrada sin el nombre; E14 no verificable) · Sales de octubre · Códigos G repetidos |
| Tratadas o de baja sensibilidad; se pueden consolidar en la próxima pasada (no estaban en los lotes aprobados) | CECOs de Reservo · Medspa octubre · Cap table vs Grants · MRR de IA de Health |

## 3. Decisiones E1 a E15 (estado al 18-dic)
| # | Estado |
|---|---|
| E1, E2, E4 | Aprobadas: esperar (definición única, fuente canónica y respuesta del comité). Las Deriva siguen en el Inbox |
| E3, E5 | Propuestas para la skill preparadas en § 4, sin aplicar |
| E6 | Borrador para DevOps en § 5 (S6) |
| E7 | Pendiente de confirmación de Data |
| E8 | **No confirmado**: la meta de noviembre se fijó (0,145) pero la medición con o sin carrusel no quedó definida; diciembre tiene meta 0,125 y aún sin valor (DWH, 18-dic). Sigue en el Inbox |
| E9 | **Verificado**: la fórmula publicada (con baseline) sigue sin coincidir con la del código, que calcula real/meta (copia local del repo de Evidence del 15-dic). Queda como pendiente real |
| E10 | Hecha: ficha vacía eliminada |
| E11 | Hecha: `Proyectos/Ad hoc/20261015-01 Total de comercios de Julio Guzmán (19.265 ago-26)`, marcada como no validada |
| E12 | **No confirmado**: el Board Book no usa la nueva definición de activación (copia local del 17-dic). No se incorporó |
| E13 | **No verificable** con fuentes locales: falta la página de pricing del Agente AI o el catálogo de Chargebee. Sigue en el Inbox |
| E14 | Tratada por sensibilidad; **no verificable** si la Master de jul–sep quedó corregida (hace falta la planilla Master o los asientos en Odoo). Sigue en el Inbox |
| E15 | Hecha: tratada y archivada; el centro REV-SALES-CL está dado de baja en el mapa de nómina de Odoo y sin personas desde abril de 2026 (falta confirmarlo en el catálogo de Buk y de Odoo) |

## 4. Propuestas para la skill `finance-metric-definitions` (sin aplicar)
**E3 · Card «Churn — Gross/Net × MRR/Logo»**
- Hoy dice: «`churn_onboarding` (pre-activation, < 3 months active MRR)».
- Cambio 1: quitar «< 3 months active MRR». El reparto depende de si la cuenta estaba graduada al cancelar, no de cuántos meses tuvo MRR activo.
- Cambio 2: etiquetar las dos clasificaciones que publican `revenue_waterfall_software` y `revenue_waterfall_saas` desde el 16-sep-2026 (PR 384 de dbt):
  - `change_category` / `is_graduated` = **publicada**: definición inicial (activación + marca de journey). La leen los tableros y es la base del Budget 2026.
  - `change_category_v2` / `is_graduated_v2` = **paralela**: alineada con CX. Es la base del Budget 2027.
- Cambios que arrastra: en «Churn voluntario vs involuntario», aclarar que el predicado usa la publicada. En la regla 9 del checklist, sumar «graduation: published vs `_v2`».
- Evidencia: `Inbox/Deriva — Churn - Gross-Net × MRR-Logo.md`; `Biblioteca/Metodologias/Metodología Churn B2B3.md` § «Serie publicada (inicial) y `_v2` de graduación»; hub Churn y Graduación (línea del 18-dic). Verificar contra `origin` antes de publicar.

**E5 · Card «Lead»**
- Hoy dice: «1 lead = 1 HubSpot contact, counted by the month of its first conversion». No dice que la lente de embudo y OKR (`dwh.fct_lead_conversions`) incluye reconversiones.
- Cambio: nombrar dos lentes.
  - **Productividad por ejecutivo**: la definición actual.
  - **Board Book / embudo / OKR**: `fct_lead_conversions`. Tiene una fila por contacto y fecha de conversión (la creación más las reconversiones de HubSpot desde feb-2025, con los contactos fusionados remapeados) y se cuenta con `COUNT(DISTINCT contact_id)` por mes.
- También: ajustar la regla 7 del checklist, porque el ancla de fecha depende de la lente.
- Por qué: el total de leads del Board Book y su CVR usan la lente con reconversiones. Un número contado por primera conversión no cuadra y parece un error.
- Evidencia: `Inbox/Claude Code — Lead: el board book cuenta reconversiones.md`; `Proyectos/Ad hoc/20261007-01 Leads con cuenta creada en t0 por país y canal.md` § Método; `Biblioteca/SQL/SQL — Leads efectivos × cuenta creada (t0 y ventanas).md`. Verificar contra `origin` antes de publicar.

## 5. Información sensible: inventario único (antes y después)
**Reconciliación.** El informe del 18-dic contaba 29 archivos, pero la tabla S1–S6 enumeraba 25. Faltaban 4 de severidad baja: una tarea con una acción derivada del feedback, el export 02 de Duet, la tarea «Cierre de mes noviembre» y esta misma nota. A esos 29 se suman 6 notas del Inbox marcadas en las revisiones de lotes y 10 archivos que el inventario dejó como «duda». **Total único: 45 archivos.**

| Estado después del 18-dic | n | Archivos (sin datos) |
|---|---|---|
| **Tratados** (S1, S3, S3b, S4, S5) | 21 | S1: `Reuniones/2026-11-11 Preparación de entrevistas…`, `2026-11-24`, `2026-11-30` y `2026-12-15 Entrevista de práctica…` · S3: `Proyectos/P&L…/20261105-02 IMSS…`, `20261007-01 Varianza…`; `Reuniones/2026-10-21 Kick Off…`, `2026-08-20 Revisión configuración Odoo`, `2026-11-02 New Merchants de Reservo…`; Inbox: Códigos G, Health sube (renombrada), Sales de octubre, CECOs de Reservo, Regla HQ-país (archivada), Carga del headcount de septiembre (archivada) · S3b: `Tareas/Payback Payments`, `Tareas/Distribuir por mercado las remuneraciones del equipo de soporte ([…])` · S4: `Reuniones/2026-11-26 Capacitación del seguro colectivo…` · S5: `Ad hoc/20260806-01 Leads B2B3 sin owner`, `Biblioteca/…/Desasignación real de leads — spec del fix`, `Personas/Sebastián Cr[…]` |
| **Sin cambios por decisión** (S2) | 1 | `Reuniones/2026-09-30 Feedback de desempeño`: espera una ubicación corporativa restringida; no va a la bóveda personal |
| **Seguimiento de seguridad** (S6) | 6 | Inbox: Parquet del P&L sin gate, PR 748, PR 822, PR 841, PR 890, PR 891 |
| **Revisados; se mantienen** (sin dato sensible tras revisar, o solo agregado) | 7 | Tarea con la acción derivada del feedback (contenido neutro) · export 02 de Duet (instrucción obsoleta, se archiva con la migración) · esta nota · Inbox: Medspa octubre, MRR de IA de Health, Cap table vs Grants (agregado) · `Márgenes…/20261119-01` (nómina de un equipo) |
| **Pendientes** (duda de conservación o fuera de lo autorizado) | 10 | `Tareas/Cierre de mes noviembre`, `Tareas/Payback AI` y `Tareas/Definir cómo clasificar a las personas de Reservo…` (Tareas fuera de la excepción) · hub P&L y Centros de Costo y `Guía clasificación de personas (headcount)` (nombres con centro de costo en documentación de uso corporativo) · `P&L…/20261110-01` (provisión de vacaciones de USA, sin saber cuántas personas cubre) · `Personas/Mario Alarcón` (registra una salida) · `Personas/Sebastián Concha` (id de una cuenta corporativa) · `Biblioteca/SQL/finance.headcount…` (ids de planillas con nómina; abrirlas pide permiso) · `Biblioteca/SQL/dwh_finance.acquisition_costs…` (describe con qué credenciales se lee una tabla restringida, sin el secreto) |

**Dudas que dejó el tratamiento (decides tú; ningún dato se reprodujo aquí)**
1. `Proyectos/P&L…/20261007-01 Varianza…`: se dejaron en USD los montos de un finiquito de una sola persona, porque el puente del EBITDA los necesita para cuadrar. ¿Se agregan a una línea mayor o se dejan?
2. `Proyectos/P&L…/20261105-02 IMSS…`: un finiquito centralizado de mayo que podría ser de una sola persona.
3. Inbox «Códigos G repetidos»: cifras de una recodificación de soporte que podrían ser de una sola persona.
4. Inbox «Sales de octubre»: una partida de Payroll que podría ser de una o dos personas.
5. `Tareas/Payback Payments`: un costo unitario por país que, con las unidades, permite calcular un sueldo, y una partida de junio que podría ser un finiquito.
6. **Nombres en nombres de archivo**: `Tareas/Distribuir por mercado las remuneraciones del equipo de soporte ([…])` lleva dos nombres ligados a remuneración. Renombrarla cambiaría sus relaciones, que no estaba autorizado. Lo mismo arrastra el enlace a ella desde la nota archivada «Regla HQ-país».

**Historial y respaldos**: el tratamiento cambió solo las versiones actuales. Las anteriores siguen en el historial de GitHub y en los respaldos `.tgz` locales (no se reescribió el historial ni se borró ningún respaldo). Acceso al repositorio: no verificado (revísalo en GitHub → Settings → Collaborators).

**Borrador para DevOps (S6 / E6; no enviado)** — por el canal corporativo de solicitudes a DevOps:
> Hola, equipo de DevOps. Revisando los tableros de Finanzas en Evidence vimos que algunos archivos de datos de páginas de Finanzas podrían estar quedando fuera del control de acceso de Finanzas (auth-guard en Lambda@Edge). El caso más importante son las extracciones del P&L, incluido el P&L por compañía; también aparecen los datos de las páginas de presupuesto, las notas de crédito de IA y el margen por compañía. Además, no tenemos confirmación de que la versión desplegada del paquete de control de acceso sea la última. ¿Nos ayudan a: (1) confirmar qué versión está desplegada y qué rutas cubre su configuración de permisos, (2) dejar esas rutas de datos detrás de la protección de Finanzas y (3) avisarnos cuando esté, para validarlo con ustedes? No hicimos pruebas de acceso; el detalle técnico de los archivos se lo paso por privado. Gracias.

## 6. Alerta de fallos de la carga del cash flow
Diseño y pruebas en un entorno controlado, fuera de la bóveda y sin tocar producción: `~/Documents/GitHub/_analisis/2026-12-alerta-cash-flow/`. Las 44 pruebas pasan con datos sintéticos; no se instaló nada.
- **Cómo funciona**: al terminar la carga, un script la clasifica (éxito, fallo de ejecución, carga incompleta, «Control» que no cuadra o restauración fallida) y guarda la última ejecución y el último éxito en un archivo de estado fuera de la carpeta de logs. Un vigilante aparte revisa a las 13:30 y a las 18:00, detecta días sin corrida o corridas colgadas y se salta fines de semana y feriados de Chile. Envía un aviso por día y por tipo de problema; los avisos llevan solo el estado, el tipo, la hora, el último éxito y dónde está el log, sin cifras.
- **Para desplegarlo (tu OK)**:
  1. Elegir el canal de aviso (recomiendo la notificación de macOS más el archivo).
  2. Validar la lista de feriados de Chile (`feriados_cl.txt`, que es un borrador).
  3. Aplicar el diff propuesto a `correr.sh` y copiar los scripts a la skill.
  4. Probar a mano y cargar el plist del vigilante.

## 7. Otros pendientes
1. **Joaquín**:
   - Reiniciar Obsidian (para que el plugin Base Board quede apagado y para comprobar Home).
   - En claude.ai: borrar `sync-tareas` y subir `guardar-en-boveda` v4 (y, si quieres, las 3 skills nuevas).
   - En la app de Claude: borrar las 2 tareas programadas antiguas de agosto.
   - Revisar quién tiene acceso al repo.
   - Configurar Grok con `GROK_ONBOARDING.md`.
2. **TI**: destino para Time Machine (§ 1). **DevOps**: el borrador del § 5.
3. **MDR AE Change**: no está terminado (quedan 3 pasos abiertos y el plan v3 nunca se aplicó), así que no se archivó. ¿Lo retomas o lo cierras?
4. **Tags restantes**: la normalización de los otros 36 tags antiguos sigue propuesta (sinónimos directos → reemplazar; personas o equipos → quitar). Hay que revisar cada nota antes de aplicar.
5. **Exports de Duet**: archivar `_sistema/migraciones/Duet a Grok bot/` cuando termine el piloto de Grok (primera semana de enero).
