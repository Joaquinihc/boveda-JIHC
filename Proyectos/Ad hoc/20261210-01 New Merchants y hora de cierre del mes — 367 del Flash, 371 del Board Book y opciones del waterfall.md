---
type: analisis
proyecto:
estado: activo
fecha: 2026-12-10
temas: [definiciones, waterfall, adquisicion, board]
metricas: ["[[New Merchants (nuevas altas)]]"]
---

# New Merchants y hora de cierre del mes — 367 del Flash, 371 del Board Book y opciones del waterfall

**Pregunta**: ¿por qué los New Merchants B2B3 de noviembre 2026 pasaron de 367 (Flash) a 371 (Board Book), cuánto pesa la hora a la que se cierra el mes y qué haría falta para contarlos desde Revenue Waterfall sin reescribir meses cerrados?

## Conclusión
> **El 371 sube por ampliaciones de plan posteriores al cierre, no por altas nuevas.** La regla actual (Merchant Segments) cuenta los locales que el cliente tiene *hoy*. +3 son la ampliación de un cliente de Colombia el 3-dic (company 600958, de 1 a 4 locales) y +1 sigue sin identificar. En el MBR de noviembre se presentó 367, con acuerdo de Pablo (10-dic).
>
> **La hora de cierre pesa poco si es hora local o de México, y bastante si es UTC.** Entre hora local por país y hora de México hay ±1 local por mes. Con corte UTC noviembre da 354 en vez de 371, porque 14 compañías pagaron la noche del 30-nov. Revenue Waterfall hoy corta en UTC (349). Con la rama `feat/revenue-waterfall-mx-payment-date` da 353, y si además la foto mensual se corta en hora de México da 366.
>
> **Cambiar la foto mensual de Chargebee no es un cambio solo del waterfall.** De ella dependen 196 modelos, 99 de los cuales cambian cifras mes a mes. Al MRR lo mueve poco (−0,48 % a +0,09 %), pero reescribe meses ya reportados. Antes de mar-2026 la historia no está completa y la corrección queda a medias.
>
> **Pendiente:** la hora de cierre (opción A: hora local en CL, MX, AR y CO, y el resto en hora de México; opción B: el resto en UTC) se consultó al comité de adquisición el 10-dic. Joaquín espera la respuesta. Las dos opciones dan lo mismo salvo en 7 compañías. Seguimiento en Notion: [New Merchants desde Revenue Waterfall](https://app.notion.com/p/432ab34c233b81f7a26af264b7654684).

## Método
- Carpeta de trabajo: `GitHub/_analisis/2026-12-waterfall-hora-mx/`, consultas 40 a 44. La medición de la foto en hora de México está en `foto-mx/resultados.md`. La comparación Flash contra Board Book está en `GitHub/_analisis/2026-12-flash-vs-board-book-noviembre/`, archivo `resultados.md` con su anexo.
- **Regla oficial de hoy** (Evidence `country_new_merchants`, usada por el Flash y el Board Book):
  - locales = `dwh.merchants_segments.plan_quantity`, la cantidad actual;
  - mes = `date_trunc('month', start_date_pago_mx)`;
  - condición = `dwh.mrr.is_first_month_paying`;
  - segmento = `first_customer_segment_2`.
- **Revenue Waterfall** (`dwh.revenue_waterfall_software` / `_saas`): `change_category = 'new'`, `SUM(quantity_impact)` = locales del mes del alta. Hoy el mes sale del primer pago en UTC, más la condición de estar activa a fin de ese mes.
- **Hora local por país:** `t_utc AT TIME ZONE 'America/Santiago'`, y lo mismo para México, Argentina y Colombia. `convert_timezone` con `timestamptz` no funciona en Redshift.
- **Foto en hora de México:** aproximación con deltas por suscripción sobre `staging`. La versión exacta con el historial de versiones (`"raw".chargebee__subscriptions__snapshot`) requiere tablas temporales y no se corrió.

## Evidencia

**New Merchants B2B3 por mes según la hora de cierre** (locales; corte 10-dic-2026, `42_nm_b2b3_resumen_mensual.csv`):

| Mes | Oficial (hora MX) | Hora local por país | Corte UTC | Waterfall hoy | Waterfall rama | Rama + foto MX |
|---|---:|---:|---:|---:|---:|---:|
| 2025-01 | 387 | 387 | 382 | 360 | 363 | 370 |
| 2025-02 | 384 | 384 | 389 | 366 | 374 | 367 |
| 2025-03 | 346 | 345 | 343 | 335 | 340 | 343 |
| 2025-04 | 406 | 407 | 400 | 384 | 388 | 394 |
| 2025-05 | 422 | 422 | 424 | 402 | 413 | 407 |
| 2025-06 | 389 | 389 | 394 | 396 | 395 | 394 |
| 2025-07 | 435 | 435 | 433 | 410 | 420 | 424 |
| 2025-08 | 470 | 470 | 473 | 462 | 495 | 490 |
| 2025-09 | 465 | 465 | 464 | 453 | 456 | 457 |
| 2025-10 | 496 | 496 | 497 | 482 | 491 | 490 |
| 2025-11 | 517 | 517 | 517 | 506 | 513 | 514 |
| 2025-12 | 387 | 387 | 383 | 366 | 372 | 375 |
| 2026-01 | 554 | 554 | 556 | 544 | 554 | 553 |
| 2026-02 | 420 | 420 | 423 | 402 | 404 | 400 |
| 2026-03 | 570 | 569 | 561 | 556 | 569 | 578 |
| 2026-04 | 606 | 607 | 610 | 605 | 605 | 604 |
| 2026-05 | 495 | 494 | 499 | 493 | 492 | 486 |
| 2026-06 | 434 | 435 | 434 | 434 | 437 | 438 |
| 2026-07 | 367 | 367 | 358 | 351 | 354 | 361 |
| 2026-08 | 465 | 465 | 469 | 467 | 466 | 464 |
| 2026-09 | 448 | 448 | 448 | 444 | 444 | 443 |
| 2026-10 | 538 | 538 | 544 | 540 | 538 | 533 |
| 2026-11 | 371 | 371 | 354 | 349 | 353 | 366 |

**Opciones consultadas al comité, Revenue Waterfall 2026** (`44_wf_opciones_a_b_mensual.csv`):

| Mes | Board Book hoy | Waterfall hoy (UTC) | Todo en hora MX | A: local, resto MX | B: local, resto UTC |
|---|---:|---:|---:|---:|---:|
| 2026-01 | 554 | 544 | 553 | 553 | 553 |
| 2026-02 | 420 | 402 | 400 | 400 | 401 |
| 2026-03 | 570 | 556 | 578 | 577 | 577 |
| 2026-04 | 606 | 605 | 604 | 605 | 605 |
| 2026-05 | 495 | 493 | 486 | 485 | 485 |
| 2026-06 | 434 | 434 | 438 | 439 | 439 |
| 2026-07 | 367 | 351 | 361 | 361 | 361 |
| 2026-08 | 465 | 467 | 464 | 464 | 464 |
| 2026-09 | 448 | 444 | 443 | 443 | 442 |
| 2026-10 | 538 | 540 | 533 | 533 | 534 |
| 2026-11 | 371 | 349 | 366 | 366 | 365 |

- Las opciones A y B suman lo mismo en ene–nov 2026 (5.226). Solo 7 compañías de un local cambian de mes: cinco de «Other» (454706, 459757, 478797, 510951 y 536121), una de Chile (506318) y una de Argentina (528967). Detalle en `43_wf_opciones_2_3_desplazamientos.csv`.
- Las cifras con la foto en hora de México vienen de la medición aproximada.

**Qué pasa si se cambia la foto mensual** (`stg_chargebee__subscriptions_snapshot` y `stg_chargebee__subscriptions_monthly`):
- **Alcance:** 196 modelos con lógica, más 237 vistas espejo. 99 cambian cifras mes a mes y 97 solo por atributos de compañía (primer plan, primera cantidad de locales). En Evidence, 16 consultas leen la foto directamente. Árbol completo en `41_arbol_rio_abajo.md`.
- **MRR de `dwh.mrr`:** el efecto va de −0,48 % (may-2026: −4.098 USD, unas 100 cancelaciones del 1-jun entre las 00:00 y las 06:00 UTC que pasan a mayo) a +0,09 % (nov-2026: +788 USD). En 18 de 23 meses se mueve menos de 0,1 %.
- **Stock de merchants:** de −103 a +15 locales por mes.
- **Churn:** no cambia de tamaño, cambia de mes. Por ejemplo, may-2026 suma 77 logos y jun-2026 resta 67.
- **Límite de la historia:** el historial completo de versiones existe desde mar-2026. Antes hay una versión por mes UTC, que capta el 53 % de los cambios y el 57 % del MRR movido.

**Comisiones:** `finance.comisiones` corta el mes en UTC (`date_trunc('month', li.paid_at)` sobre las facturas de Chargebee). Según Carlos Rojas (10-dic), los vendedores cuentan sus ventas en la hora local de cada país. Falta confirmar con él cómo se cortan hoy en la práctica.

**Decisiones** (registradas en la tarjeta de Notion):
- 9-dic, Joaquín: el conteo pasa a Revenue Waterfall con los locales del alta. Una ampliación posterior queda como expansión en su mes.
- 10-dic, [[Pablo Lucero]]: el MBR de noviembre presenta 367.
- Por decidir:
  - D1, la hora de cierre: decide Pablo con el comité.
  - D2, si la hora se aplica a toda la foto o solo al primer pago del waterfall: decide Pablo.
  - D3, si cuenta como alta quien pagó en prueba a fin de mes: decide Joaquín, propuesta sí.

## Caveats
- Las cifras con la foto en hora de México son aproximadas: la conexión directa a Redshift cayó el 9-dic y el MCP no lee `"raw"`.
- El +1 de noviembre (371 contra 367 + 3) no se identificó: se descartaron cambios de cantidad y de segmento.
- La regla oficial reescribe meses cerrados con cada ampliación de plan, así que una nueva extracción puede mover meses pasados.
- La ficha [[New Merchants (nuevas altas)]] (de la definición oficial de Finanzas) dice que Merchant Segments y Revenue Waterfall son fuentes equivalentes. No lo son: difieren en la hora de corte, en los locales (los de hoy contra los del alta) y en los pagos hechos en prueba.
- Antecedente: [[20261022-01 New Merchants board book vs new del waterfall software]].
- El PR #513 de Pablo Marambio toca los mismos archivos de la rama: el que se mergee segundo tendrá conflictos.
