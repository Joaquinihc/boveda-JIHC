---
type: metodologia
temas: [gmv, dwh, definiciones, board, reportes]
fuente: "Slack #data, hilo de abr-2026 retomado el 20-nov-2026 (https://agendapro.slack.com/archives/C029RSSC69X/p1775237852058589)"
actualizado: 2026-12-18
---

# Reservas y GMV reportados — company_sales_months vs fct_bookings_created_monthly

**Resumen**:
- El Informasayuno y el Board Book cuentan reservas y GMV desde `dwh.company_sales_months`, que solo considera las reservas creadas en el mes que hoy siguen vigentes y agendadas.
- `dwh.fct_bookings_created_monthly` cuenta todas las creadas, en cualquier estado, y da ~31 % más.
- `company_sales_months` sigue bajando en meses ya cerrados durante ~90 días.

## Los dos conteos
| Tabla | Qué cuenta | Quién la usa |
|---|---|---|
| `dwh.company_sales_months` | Reservas creadas en el mes que **hoy** siguen vigentes y agendadas (reservada, confirmada, asiste, en espera) | GMV y reservas del Informasayuno y del Board Book |
| `dwh.fct_bookings_created_monthly` | Todas las reservas creadas en el mes, en cualquier estado, incluidas las sesiones de paquete sin agendar | Propuesta del equipo DWH (abr-2026) |

- Puente oct-2026, con corte al 19-nov-2026: 5,20 M en `fct_bookings_created_monthly` contra 3,98 M en `company_sales_months` (+31 %). La diferencia se explica por canceladas 660k, sesiones sin agendar 266k, no asiste 222k, pendientes 49k y filtro de ticket alto 26k, menos importadas 23k.
- Paquetes: un servicio con sesiones crea, al venderse, una reserva por sesión con la fecha de compra. En oct-2026 fueron ~550 mil reservas de sesión, la mitad sin agendar.

## Por qué baja un mes cerrado
- Cada reserva se cuenta con su estado de hoy, y dbt recalcula los últimos 90 días. Las reservas creadas en el mes con cita posterior salen cuando se cancelan o quedan en «no asiste». El GMV baja por lo mismo.
- Ejemplos: oct-2026 pasó de 4,01 M (Informasayuno del 13-nov) a 3,98 M (19-nov). Jun-2026 bajó 4,2 % en reservas y 4,7 % en GMV, y jul-2026 bajó 3,4 % y 4,6 %, antes de congelarse.

## Pendiente (sin decisión al 20-nov-2026)
- Propuesta de Joaquín: guardar una foto al cierre por compañía y mes (reservas, GMV y GPV) y reportar esa.
- Falta definir con [[Pablo Lucero]] qué número va al Board Book. No tiene fecha.

Fuente: [[Slack — Reservas, fct_bookings_created_monthly cuenta 31 % más que el Informasayuno y company_sales_months baja después del cierre]]
