---
type: metodologia
temas: [retencion, churn, dwh, okrs, board]
fuente: "Slack #data, 11-nov-2026 (https://agendapro.slack.com/archives/C029RSSC69X/p1794406359046749); DM con Pablo Marambio, 17-nov-2026 (https://agendapro.slack.com/archives/D095EKG3V37/p1794968002220279)"
actualizado: 2026-12-18
---

# Pendo → PostHog — login, inactividad y NPS

**Estado al 20-nov-2026**: Pendo está dado de baja y su historia quedó congelada. La medición de inactividad se está pasando a PostHog, y el NPS no tiene fuente.

## Qué dejó de cargarse
- Pendo se dio de baja y su conexión de Airbyte se deshabilitó. Desde el 10-nov-2026 no llegan datos (el último es del 9-nov); la historia queda, pero sin actualizarse.
- Tablas afectadas: `raw.pendo__poll_events` (Redshift), el schema `pendo` (Postgres), `dwh.nps_responses`, y el NPS dentro de `dwh.company_churn_features` y del health score por empresa.
- Si un tablero (Board Book, OKR) muestra el NPS plano desde el 10-nov, es por la baja, no por una falla.

## Inactividad (sin login en 30 días)
- Métrica que usa Evidence: el % del MRR de empresas pagadoras cuyo equipo no entró a AgendaPro en 30 días. La idea es medirla con PostHog.
- % del MRR sin login, Pendo / PostHog, con corte al 20-nov-2026: ago 2,5 % / 2,9 % · sep 2,8 % / 2,9 % · oct 3,5 % / 3,0 %. Hasta septiembre coinciden en el 98 % de las empresas.
- **El salto de octubre en Pendo no es real.** Al parecer Pendo dejó de registrar la app móvil (iOS desde mediados de octubre, Android desde fines de mes), y PostHog sí la registra. Además, Pendo solo guarda la última visita: octubre se midió como sin login a fin de mes y sin volver a entrar hasta el 9-nov.
- Como la última visita quedó congelada al 9-nov, Pendo ya no sirve para medir los meses siguientes.

## Preguntas abiertas a Pablo Marambio (sin respuesta al 20-nov)
- Desde cuándo la app móvil dejó de usar Pendo.
- Qué eventos de PostHog usar para «usó AgendaPro».
- Si el rol de usuario en PostHog es confiable.
- Si el NPS (Board Book y OKR) se puede medir con encuestas de PostHog. Según Data (11-nov), PostHog cubre product analytics y no reemplaza el NPS de Pendo. Hay una pieza en construcción para volver a tener NPS, sin fecha.

Fuente: [[Slack — Pendo deja de cargarse al DWH y el NPS queda congelado desde el 10-nov]] · [[Slack — Inactividad de clientes pasa de Pendo a PostHog; Pendo dejó de registrar la app móvil en octubre]]
