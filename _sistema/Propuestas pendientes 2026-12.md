---
type: recurso
creado: 2026-12-18
---

# Propuestas pendientes (dic-2026)

> Decisiones que esperan a Joaquín después de la implementación de Obsidian 2.0 (18-dic-2026). **Nada de esto se aplicó.** Cuando una sección se decida y aplique, se marca «Aplicada AAAA-MM-DD» y, al quedar todo resuelto, esta nota se archiva. Clasificación: profesional general (las notas sensibles se nombran sin reproducir su contenido).

## 1. Respaldo
**Situación verificada el 18-dic**: Obsidian Git hace commit y push cada 120 minutos, solo con Obsidian abierto y con pull antes de subir. Del 11 al 18-dic no hubo respaldo. GitHub coincidía con el último commit local (09:27 del 18-dic). Los 6 exports de Duet no estaban en ningún respaldo remoto (no figuran en el índice de git); suben en el próximo respaldo automático. Time Machine no tiene destino. Respaldo local previo a esta implementación: `_sistema/respaldo-2026-12-18-pre-obsidian-2.tgz` (503 archivos, restauración verificada por hash de contenido; sha256 `81684cbbc10b6142817965a84eb8f7ac2fd1551b9682417ce7a74ef7bc32218c`).

### 1.1 Obsidian Git (lo aplicas tú desde Obsidian)
Ajustes → Git (cambia solo esto):
| Opción en Obsidian | Clave en `data.json` | Hoy | Objetivo |
|---|---|---|---|
| Auto commit-and-sync interval (minutes) | `autoSaveInterval` | 120 | **60** |
| Pull on commit-and-sync / pull before push | `pullBeforePush` | true | **false** |
| Auto pull interval (minutes) | `autoPullInterval` | 0 | 0 (sin cambio) |
| Pull on startup | `autoPullOnBoot` | false | false (sin cambio) |
| Auto push interval / push separado | `autoPushInterval` · `differentIntervalCommitAndPush` | 0 · false | sin cambio (sube junto con el commit) |
| Disable push | `disablePush` | false | false (sin cambio) |

Hazlo desde la interfaz y no editando el archivo: con Obsidian abierto, el plugin podría pisar una edición externa. Efecto: si alguna vez GitHub tuviera cambios que el Mac no tiene, el push falla a la vista en vez de mezclarlos. Eso es lo esperado, porque el Mac es la única fuente.

### 1.2 Respaldo local independiente de Obsidian (elige una)
**Opción 1, recomendada (herramienta que ya viene en el Mac): Time Machine** a un disco externo o a un volumen de red. Hace una copia cada hora, guarda las horarias de 24 horas, las diarias de un mes y las semanales mientras haya espacio, y funciona sin Obsidian. El Mac es administrado por la empresa: confirma con TI que Time Machine está permitido. Prueba de restauración: entrar a Time Machine, restaurar una nota en una carpeta temporal y compararla.

**Opción 2, solo si no hay disco: copia horaria con launchd** a `~/Backups/Vault-Obsidian/` (fuera de la bóveda, sin sincronizar). Protege contra borrados y daños, no contra la pérdida del disco (para eso queda GitHub). Es una automatización nueva, por eso va segunda. Archivos exactos:

`~/Backups/respaldo-boveda.sh`
```zsh
#!/bin/zsh
# Copia local versionada de la bóveda. No usa git.
set -euo pipefail
SRC_PARENT="$HOME"; NAME="Vault-Obsidian"; DST="$HOME/Backups/Vault-Obsidian"
mkdir -p "$DST/horario" "$DST/diario"
OUT="$DST/horario/boveda-$(date +%Y%m%d-%H%M).tgz"
COPYFILE_DISABLE=1 tar --exclude="$NAME/.git" --exclude="$NAME/_sistema/respaldo-*.tgz" --exclude='*.DS_Store' \
  -czf "$OUT" -C "$SRC_PARENT" "$NAME"
tar -tzf "$OUT" >/dev/null                       # el archivo se puede leer
D="$DST/diario/boveda-$(date +%Y%m%d).tgz"; [ -f "$D" ] || cp "$OUT" "$D"
ls -1t "$DST/horario"/*.tgz | tail -n +49 | xargs -r rm -f   # retención: 48 horarias
ls -1t "$DST/diario"/*.tgz  | tail -n +31 | xargs -r rm -f   # retención: 30 diarias
```

`~/Library/LaunchAgents/cl.joaquin.respaldo-boveda.plist`
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>cl.joaquin.respaldo-boveda</string>
  <key>ProgramArguments</key><array><string>/bin/zsh</string><string>/Users/joaquinherreracabrejos/Backups/respaldo-boveda.sh</string></array>
  <key>StartInterval</key><integer>3600</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardErrorPath</key><string>/Users/joaquinherreracabrejos/Backups/respaldo-boveda.log</string>
</dict></plist>
```
Activación: `launchctl load ~/Library/LaunchAgents/cl.joaquin.respaldo-boveda.plist`. Peso: ~4 MB por copia, ~300 MB con la retención completa.

**Prueba de restauración (mensual, 2 minutos, cualquiera de las dos opciones)**: extraer la copia más reciente en una carpeta temporal y comparar el contenido con la bóveda por hash, con los nombres normalizados (los acentos de macOS pueden venir en otra forma Unicode). El script de esta sesión hace exactamente eso; si eliges una opción, lo dejo junto al respaldo.

## 2. Limpieza del Inbox (83 notas, por lotes)
Clasificación completa hecha el 18-dic en solo lectura (3 revisiones independientes con evidencia dentro de la bóveda y la memoria de Claude). **Destino «Archivar»** = mover a `Archivo/Inbox 2026/`, una subcarpeta nueva: requiere tu OK, porque `Archivo/` hoy es solo para proyectos. Alternativa sin carpeta nueva: dejarlas donde están y que la portada solo muestre las de 2026-12 en adelante. Mover desde Obsidian conserva los enlaces.

**Al consolidar notas con datos de personas** (marcadas con †), el texto consolidado va sin nombres ni montos individuales.

### Lote A — Duplicados confirmados (7) → archivar · confianza alta
| Nota | Ya está en |
|---|---|
| PR 481 | `P&L y Centros de Costo/20261109-01` y `Biblioteca/SQL/finance.headcount…` |
| PR 482 | `Biblioteca/SQL/finance.headcount…` y la Guía de clasificación de personas |
| PR 767 | `Biblioteca/Metodologias/Cash flow — estructura nueva vs formato Causal` (la enlaza) |
| PR 832 | Tarea archivada «Payback Payments» (versión final del PR) |
| Slack — Cash flow, períodos cerrados (Global66) | `Ad hoc/20261029-01 Inconsistencias del cash flow…` |
| Slack — Inconsistencias históricas cash flow vs Odoo | `Ad hoc/20261029-01` (los 27 ítems con su estado) |
| Slack — LTV self-serve por cohortes | `Ad hoc/20261008-01 LTV self-serve por cohortes` |

### Lote B — Ya incorporado (23) → archivar · confianza alta salvo indicación
| Nota | Evidencia de que ya está |
|---|---|
| PR 387 | `Waterfall One-Time Charges/20260903-01`: «PR 387 … eliminó las columnas del split 50/50» |
| PR 393 | `finance.headcount…`: «1 fila por (date, employer, persona)» |
| PR 412 | `Activación — fuentes y definiciones vigentes`: corren a diario desde el PR 412 |
| PR 414 | `Activación — fuentes…`: regla de reservas importadas y `bookings_count_demand` |
| PR 415 | `Activación — fuentes…`: «`bookings_count_demand` las excluye (PR 415)» |
| PR 475 | `Reservo en Evidence…`: `reservo_mrr`, dbt PR #475 |
| PR 521 | Hub Márgenes y `20261119-01` (la nota dice «abierto»; ya se mergeó) |
| PR 821 | `Evidence — prerender…`: 13 shards, tope de 90 min |
| PR 888 | `Reservo en Evidence…`: «dbt PR #475 y Evidence PR #888» |
| PR 890 | `Reservo en Evidence…`: filtro `type = 'Real'` |
| PR 891 | `Reservo en Evidence…`: tres vistas por compañía |
| PR 892 | `Reservo en Evidence…`: filtro `employer = 'AgendaPro'` |
| Slack — Activation Velocity PR 769 y 772 | Hub Activación § Contexto |
| Slack — Caja de septiembre cambia por Reservo | `Cash flow en Odoo (v2)…` · media |
| Slack — Cash Flow Causal a TC de cierre | `Cash flow — estructura nueva…` |
| Slack — Cash Flow nuevo formato, FCF | `Cash flow — estructura nueva…` § Qué cambia |
| Slack — MRR de IA de Health, octubre | `Reuniones/2026-11-13 Preparación de la presentación…` · media |
| Slack — POS, canal por deal (Ignacio) | `Payback mensual en Evidence` § 2026-10-28 · media |
| Slack — Reservo en Board Book, revenue y merchants | `Reservo en Evidence…` (IVA por país) |
| Slack — finance.headcount con employer | `finance.headcount — employer…` |
| Claude Code — Chile B2B3, 602394 con 56 sucursales | `Reuniones/2026-11-13 Preparación…` · media |
| Claude Code — Revenue de Reservo P&L vs pagos | `P&L y Centros de Costo/20261110-01` · media |
| Claude Code — fact_lead de Reservo y catálogo | `Biblioteca/SQL/reservo_ext…` § Cómo leer fact_lead · media |

### Lote D — Posiblemente obsoletas (19) → archivar
| Nota | Por qué | Conf. |
|---|---|---|
| PR 394, PR 395 | La v1 (PR 521) reemplazó esa cadena | alta |
| PR 407 | Se cerró sin merge; la reemplazó el PR 520 | alta |
| PR 413 | Cambio de tipo de una columna, sin regla de negocio | media |
| PR 748, PR 749 | Tablero rehecho (#918, #994) | media/alta |
| PR 830, PR 875 | Diseño de gráficos; no cambia cifras | alta |
| PR 874 | La semilla xlsx se reemplazó por el DWH (#888) y se borró (#978) | alta |
| PR 895 | El Board Book cambió después (#973, #976, #1002) | media |
| Slack — Carga headcount septiembre | Compromiso vencido; el proceso está documentado | alta |
| Slack — Tests del Board Book (Pablo Marambio) | Compromiso vencido; correcciones en Notion | media |
| Slack — Health sube, Beauty baja † | Varianza de un mes cerrado, ya reclasificada | media |
| Slack — Overage AI | El cobro pasó a mensajes | media |
| Slack — Payments septiembre (Haulmer) | Valor de un mes cerrado | media |
| Slack — Regla HQ-país de CECOs † | Superada el 11-nov | alta |
| Slack — Sales de octubre, provisión de comisiones † | Varianza de un mes cerrado | media |
| Claude Code — Conciliación AI revenue Beauty | Superada (PR 505, #588/#996, conciliación del 11-dic) | media |
| Claude Code — Decimales truncados en el DWH | Los PRs de decimales se mergearon | media |

### Lote C — Conocimiento reutilizable (24) → consolidar y archivar
Agrupado por nota de destino:
| Destino | Notas de origen | Qué falta escribir | Conf. |
|---|---|---|---|
| `Biblioteca/Metodologias/Metodología Churn B2B3` § Categorías de cambio | PR 384, PR 758 | La serie publicada es la inicial; `_v2` va en paralelo; dónde se comparan | alta/media |
| `Biblioteca/Metodologias/Metodología Churn B2B3` § 5 Vertical | PR 505; Slack — Clasificador IA de macro nicho | Los overrides de ruteo cambian la vertical en toda la historia; el clasificador no carga desde marzo | alta/media |
| Hub `Churn y Graduación` § Contexto | Slack — Graduación: inicial publicada + v2 | El hub sigue llamando «aprobada» a la regla móvil | alta |
| `Biblioteca/Metodologias/dwh.mrr — venues, is_active e is_active_and_paid` | PR 478; Slack — Chargebee subs borradas (PR 467) | Los 3x1 cuentan como New; sección nueva «Cambios que mueven meses cerrados» | alta |
| `Biblioteca/Metodologias/Imputación contable de costos de IA (API keys)` | PR 520 | El registro pasó a seed versionado; la nota cita el PR 407, que se cerró | media |
| `Biblioteca/Metodologias/Metodología ISI` § Recomendación de uso | PR 822 | La proyección por componente y su back-test | media |
| Nota nueva `Biblioteca/Metodologias/AI P&L by Vertical en Evidence — costo por API keys, notas de crédito y margen solo modelos` | PR 839, PR 841 | Fuentes y líneas del AI P&L; último evento antes del filtro de IA; parquet sin nombres | alta/media |
| `Biblioteca/Metodologias/Guía clasificación de personas (headcount)` § 8 | Slack — CECOs de Reservo †; Slack — Reglas de CECO en BUK | «Persona sola va al CECO de su jefe»; no reabrir meses; instructivo para Payroll | media |
| `Biblioteca/Metodologias/Reporte trimestral Riverwood` § Checklist | Slack — Cap table vs Grants Q3 | La trampa de las opciones terminadas que se repite cada trimestre | media |
| Nota nueva `Biblioteca/SQL/Capa PII del DWH — meta.pii, pii_tipo y espejos _sin_pii` | Slack — Capa PII (437–450) | La convención vigente | media |
| `Biblioteca/Metodologias/Metodología Dashboard Forecast` § 4.2 | Slack — Carga de Chargebee 05:00 | Por qué el cierre del día aparece a la mañana siguiente | media |
| Hub `P&L y Centros de Costo` § Contexto | Slack — Eventos de México a G1009; Slack — P&L by verticals mantiene sueldos | Dos decisiones vigentes (26-oct y 29-sep) | media |
| Nota nueva `Biblioteca/Metodologias/Pendo → PostHog: login, inactividad y NPS` | Slack — Inactividad: Pendo a PostHog; Slack — Pendo deja de cargarse | El cambio de fuente y el NPS congelado desde el 10-nov | alta/media |
| Hub `OKRs Finanzas` § Contexto | Slack — Medspa 240.946 vs 233.052 | La meta de IA por vertical es el OKR KR1.3; el setup explica la diferencia | media |
| Nota nueva `Biblioteca/Metodologias/Reservas y GMV reportados: company_sales_months vs fct_bookings_created_monthly` | Slack — Reservas: fct vs company_sales_months | El +31 % y por qué baja un mes cerrado | alta |
| Análisis nuevo `Proyectos/P&L y Centros de Costo/20261019-01 Códigos G repetidos — recodificación` | Claude Code — Códigos G repetidos † | El hub y la Guía ya lo citan como detalle. Lleva honorarios individuales: o se consolida sin montos ni nombres, o decides tú | alta |
| Análisis nuevo `Proyectos/Ad hoc/20261015-01 Total de comercios de Julio Guzmán (19.265 ago-26)` | Claude Code — Total de comercios de Julio Guzmán | Ya tiene formato de análisis; espera tu OK para quedar como definitivo | media |

### Lote E — Requieren tu criterio (10), una pregunta cada una
1. **Deriva — Activation**: ¿propones a la skill oficial contar enrollments, excluir importadas y quitar el corte en el primer pago, o esperas la definición única?
2. **Deriva — Activation Velocity**: ¿propones bookings y enrollments sin importadas, o primero defines si la fuente es Evidence o dbt?
3. **Deriva — Churn Gross-Net × MRR-Logo**: ¿propones quitar «< 3 meses» y etiquetar `change_category` (publicada) y `_v2` (paralela)?
4. **Deriva — New Merchants**: ¿propones ya que las dos fuentes no son equivalentes, o esperas al comité de adquisición?
5. **Claude Code — Lead: el Board Book cuenta reconversiones**: ¿se propone a la skill que la lente Board Book incluye reconversiones?
6. **Claude Code — Parquet del P&L sin gate**: ¿pides a DevOps la versión desplegada y eliges cómo proteger el parquet? (Es información de seguridad: ver § 5.)
7. **Slack — DWH de Reservo y Evidence aparte**: ¿sigue vigente el sitio Evidence separado para Reservo?
8. **Slack — OKR KR1.5 sin carrusel**: ¿se mide sin carrusel y la meta de diciembre queda en 12,5 % o 10,9 %?
9. **Slack — Reporte de OKRs: fórmula vs código**: ¿se corrigió la fórmula publicada (con baseline) o sigue pendiente?
10. **Jesús Ramírez** (archivo vacío, enlazado desde 2 reuniones en `personas:`): ¿ficha mínima en Personas/ o se borra y queda el enlace sin ficha?

Las Derivas (1 a 4) son propuestas a la skill oficial (repo de skills), no cambios en la bóveda.

## 3. Normalización de tags fuera del vocabulario
`cash-flow` y `reservo` ya entraron al vocabulario. Los otros 38 tags antiguos (en ~52 notas) **no se reemplazaron**. Propuesta, para revisar nota por nota antes de aplicar:
| Grupo | Tags (n.º de notas) | Propuesta |
|---|---|---|
| Sinónimos directos | `cashflow` (2) → `cash-flow` · `ia` (1) → `ai` · `cecos` (1) → `centros-de-costo` · `benchmarking` (1) → `benchmarks` · `reporting` (1) → `reportes` · `skill-definiciones` (2), `clasificaciones` (1) → `definiciones` | Reemplazar |
| Ya cubiertos por otro tag | `sot` (4) → `pos` · `google-ads` (1) → `marketing` · `market-share` (1) → `benchmarks` · `estacionalidad` (1) → `forecast` · `provisiones` (1) → `cierre-mensual` · `tokens` (1) → `ai` · `cupones` (2) → `pricing` · `tableros` (1) → `reportes` · `fpa-weekly` (3), `prioridades` (1) → `coordinacion` | Reemplazar tras ver la nota |
| Sin valor como tag | `otros` (6) · `ad-hoc` (1, la carpeta ya lo dice) · `fpa` (1) · `kpis` (1) · `auditoria` (1) | Quitar |
| Personas, equipos o proyectos (no son temas) | `charly` (2) · `pulse` (2) · `cx` (1) · `soporte` (1) · `producto` (1) · `valor-agendapro` (1) · `mexico` (2) · `b2b3` (1) | Quitar; si hace falta, enlace a la persona o al proyecto |
| Dudosos (decide tú) | `unit-economics` (6) · `hubspot` (5) · `volumen` (3) · `bookings` (1) · `r1` (1) · `folios` (1) · `verticales` (1) · `medspa` (1) | ¿Agregar `verticales` y `hubspot` al vocabulario? Los demás, revisar nota por nota |

## 4. Hubs nuevos (evaluación)
| Candidato | Evidencia en la bóveda | Recomendación |
|---|---|---|
| **Cash flow Odoo** | 2 notas en Biblioteca, 2 análisis en Ad hoc (29-oct, 19-nov), 6+ reuniones (oct–nov), la tarjeta de Notion «Cash flow en Odoo» citada en el registro (1-dic) y una carga diaria en producción | **Crear hub** `Proyectos/Cash flow/_Cash flow.md` y mover ahí sus 2 análisis de Ad hoc (con tu OK) |
| **New Merchants** | 3 análisis en Ad hoc (22-oct, 3-nov, 10-dic), una Deriva abierta, la tarjeta «New Merchants desde Revenue Waterfall» citada en el registro (11-dic) y la propuesta del 11-dic esperando tu decisión | **Crear hub** `Proyectos/New Merchants/_New Merchants.md` |
| **Reservo** | Mucho material, pero repartido en temas distintos (MRR, P&L, headcount, métricas del grupo) | **No crear hub general**: usar el tag `reservo`. Solo si confirmas que «Métricas en conjunto con Reservo» es un frente sostenido con tarjeta, un hub con ese nombre |
| **IA** | Repartido: costos de API keys (hub P&L), cobro único (hub Waterfall OTC), márgenes (hub Márgenes), metas (OKRs) | **No crear**: ya vive en hubs existentes; usar el tag `ai` |

Crear un hub no inventa tarjetas: el `## Tablero (Notion)` se llena con enlaces que ya están en el registro o queda «pendiente de confirmación».

## 5. Datos sensibles
### 5.1 Clasificación (ya vigente en `AGENTS.md` § 10)
Profesional general · Profesional restringida · Confidencial de personas · Personal.

### 5.2 Regla para las automatizaciones profesionales
Una automatización no importa evaluaciones de desempeño o feedback, entrevistas o evaluación de candidatos, remuneraciones individuales, información médica, beneficios personales ni información privada de terceros. Si el tema principal de una fuente es uno de esos, se salta entera y en el registro queda solo su id (sin título). Si es un tema de trabajo con un pasaje sensible, se importa sin ese pasaje y sin nombres asociados, con la línea «(se omitió un tema confidencial de personas)». La logística de un proceso (fechas, coordinación) sí se importa, sin nombres de candidatos.

### 5.3 Cambio exacto a la tarea Reuniones (no aplicado; `_sistema/tareas-locales/` no se tocó)
En `_sistema/tareas-locales/Tarea — Reuniones (martes y viernes).md`:

1. Encabezado. Reemplazar `# Tarea — Reuniones nuevas → vault · v5` por `# Tarea — Reuniones nuevas → vault · v6` y, al inicio de la línea de versiones, agregar: `Versión v6 (AAAA-MM-DD): no importa información confidencial de personas ni personal (paso 2b).`
2. Acceso. Reemplazar `(3) lee \`CLAUDE.md\` completo y respétalo:` por `(3) lee \`AGENTS.md\` y \`CLAUDE.md\` completos y respétalos:`.
3. Agregar entre los pasos 2 y 3:
```markdown
2b. **Filtro de sensibilidad** (AGENTS.md § 10). Antes de crear la nota, mira el tema principal de la reunión:
   - Si es una evaluación de desempeño o feedback, una entrevista o evaluación de candidatos, remuneraciones individuales, salud, beneficios personales (seguros, capacitaciones de beneficios) o un asunto privado de un tercero: **no crees la nota**. En el registro anota solo «Saltada por sensibilidad: <id de la página de Notion>», sin título ni contenido.
   - Si es una reunión de trabajo con un pasaje así: crea la nota **sin ese pasaje** y sin nombres asociados, y agrega al pie «(se omitió un tema confidencial de personas)».
   - La logística de un proceso (fechas, coordinación) sí se importa, sin nombres de candidatos.
   - Ante la duda, sáltala y márcala en el registro como «Saltada por sensibilidad (duda)».
```
4. Registro. En la lista de lo que se anota, agregar `saltadas por sensibilidad (solo ids)` después de `saltadas (ya existían / vacías)`.

Para el Mantenimiento basta una línea en su paso 3: «No copies al Resumen del mes información confidencial de personas.»

### 5.4 Notas sensibles que ya existen (recomendación, nada se borró)
Todas ya están en el historial de GitHub (privado). Sacarlas del historial exigiría reescribir el repo remoto, lo que no está autorizado y no recomiendo. Lo que sí se puede hacer es dejar de conservar el detalle desde ahora:
| Nota | Nivel | Recomendación |
|---|---|---|
| `Reuniones/2026-09-30 Feedback de desempeño` | Personal (sobre ti) | Pasarla a la bóveda personal cuando exista; en la profesional, nada o una línea neutra |
| `Reuniones/2026-11-26 Capacitación del seguro colectivo Bupa` | Personal (beneficios) | Igual que la anterior |
| `Reuniones/2026-11-24`, `2026-11-30` y `2026-12-15 Entrevista de práctica…` | Confidencial de personas | Reducirlas a la logística del proceso (sin nombre ni evaluación) o sacarlas de la bóveda |
| `Reuniones/2026-11-11 Preparación de entrevistas`, `2026-10-21 Kick Off`, `2026-11-20 Cuenta y computador…` | Profesional general (logística) | Mantener; revisar que no tengan evaluaciones |
| Inbox: Códigos G repetidos †, Health sube / Beauty baja †, Sales de octubre †, CECOs de Reservo †, Regla HQ-país † | Confidencial de personas | Al archivar o consolidar, sin nombres ni montos individuales |
| Inbox: Parquet del P&L sin gate | Profesional restringida (seguridad) | Resolver con DevOps y después reducir la nota a «resuelto el AAAA-MM-DD» |

Si decides sacar una nota de la bóveda, el camino es: moverla a la bóveda personal (cuando exista) o a una carpeta fuera de la bóveda, y agregar su ruta a `.gitignore` para que no vuelvan a subir versiones nuevas. Las versiones anteriores siguen en el historial.

## 6. Otros pendientes
1. **Retirar `sync-tareas` de claude.ai** («My Uploads»). Sigue disponible y, si se invoca, escribe en `Tareas/`, en Notion y en el Journal. Solo puedes hacerlo tú.
2. **Dos tareas programadas antiguas** en la app de Claude (`~/Documents/Claude/Scheduled/`: «cosecha semanal de PRs y reportes» y «sync de definiciones de métricas»), que apuntan a una ruta vieja de la bóveda. Confirma en la app que están desactivadas y bórralas.
3. **Subir `guardar-en-boveda` v4** a claude.ai («My Uploads») para reemplazar la v3, y subir las 3 skills nuevas si las quieres en Cowork.
4. **Reiniciar Obsidian** para que el plugin Base Board (Joaco) quede apagado.
5. **`Claude outputs/`** (2 artículos para la revista interna): ¿a `Archivo/` o fuera de la bóveda?
6. **MDR AE Change**: sin movimiento desde el 23-sep y sin tarjeta. ¿Lo cierras y lo archivas?
7. **Exports de Duet**: cuando termine la migración, pasar `_sistema/migraciones/Duet a Grok bot/` a `Archivo/` (son material de una vez, no conocimiento permanente).
