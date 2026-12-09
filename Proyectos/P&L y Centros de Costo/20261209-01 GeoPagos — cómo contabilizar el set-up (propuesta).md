---
type: analisis
proyecto: "[[_P&L y Centros de Costo]]"
estado: activo
fecha: 2026-12-09
temas: [payments, pnl, odoo, cierre-mensual]
metricas: []
---

# GeoPagos — cómo contabilizar el set-up (propuesta)

**Pregunta**: ¿cómo se reconocen en el P&L los pagos a GeoPagos? Son el Hito 1, las Cuotas 1 y 2, el fijo mensual, los variables y las terminales. Hay que definir con qué código de la Master, en qué país y desde cuándo.

## Conclusión
> **Propuesta de FP&A, sin decidir: falta el OK de [[Pablo Lucero]].**
> - El Hito 1 (USD 75k: 37,5k Chile y 37,5k México) se difiere a 36 meses en G0018 (Payment Processing), dentro del EBITDA.
> - Las Cuotas 1 y 2 no se provisionan: se registran cuando GeoPagos las facture.
> - El fijo y los variables van a gasto del mes, con devengo.
>
> **Hay que actuar antes del 31-dic.** Odoo tiene provisionadas las Cuotas 1 y 2 en México y Argentina, y sus amortizaciones se publican solas ese día. Con eso, diciembre carga ≈ −5,3k USD en G0018, en vez de ≈ −2,1k.
>
> Seguimiento en la tarjeta de Notion [GeoPagos: contabilización del set-up](https://app.notion.com/p/431ab34c233b81878610df1e853036cf).

## Método
- Se leyó el contrato de México firmado (cláusulas 2.1, 6, 9.1 y 12.4, y Anexo III) y el resumen de [[Miguel Cárdenas]] del 24-nov.
- En Odoo, solo lectura, se revisaron cuentas, analíticas y diferidos el 4-dic, y se volvió a leer el 9-dic con el script `estado_geopagos.py`. Estaba igual.
- En la Master se revisaron Mappings (G0018) y Financials DB.
- En Evidence se revisaron las listas de códigos del margen bruto.

**Traspaso completo:** `GitHub/_analisis/2026-12-geopagos-contabilizacion/CONTEXTO-para-continuar.md`. Tiene contrato, fechas, opciones con montos, la lectura IFRS y el borrador para Nicolás en la sección 12. Los scripts están en `scripts/` de la misma carpeta. La planilla de trabajo es [GeoPagos: contrato, propuesta contable y estado en Odoo](https://docs.google.com/spreadsheets/d/12AZmsVIiQv2jC8EyBxvIhHyPFXbOctZB7obf4F1x7tA), y sus supuestos están en la pestaña Supuestos.

## Evidencia

**Odoo al 9-dic:**

| Sociedad | Qué tiene |
|---|---|
| México | La factura A 788 del Hito 1, diferida a 36 meses (diferido 466). Su amortización de noviembre, MXN 19.394,58, ya está en la Master. También tiene provisionadas la Cuota 1 y la Cuota 2 (MISC/2026/12/0003 y 0004, diferidos 469 y 470). |
| Argentina | Cuotas 1 y 2 provisionadas (MISC/2026/12/0001 y 0002, diferidos 472 y 473), aunque no hay contrato firmado. |
| Chile | Nada. La A 3098 no está registrada, y la provisión que se había hecho el 1-dic ya no existe. |

**Lo que pasa el 31-dic si nadie interviene:** se publican solas las amortizaciones en borrador (`auto_post = at_date`), que suman MXN 60.492 y ARS 3.343.750. Eso da ≈ −5,3k USD en G0018, de los cuales ≈ 4,3k son cuotas que hoy no se deben.

**Por qué no se activa como intangible:**
- Es un SaaS: GeoPagos aloja la plataforma y se queda con la propiedad intelectual (cláusula 12.4). Según la decisión de agenda del IFRIC de abril de 2021 sobre configuración en la nube, no hay intangible.
- Las cuotas futuras no cumplen IAS 37: dependen de la salida a producción, la Cuota 2 se perdona si se llega a un volumen y Argentina no tiene contrato.

**Opciones para Pablo:**
- (b): la propuesta.
- (b′): igual a (b), pero amortizando desde la salida a producción. Es lo más cercano a lo que él pidió en la reunión del 3-dic.
- (b) con un ajuste de gestión visible en el Board Book.
- Se descartó la opción (c), intangible bajo el EBITDA, porque no calza con IFRS.

**Evidence:** las listas de Payment Processing del margen bruto no tienen G0018 ni G0019. Sin ese cambio, desde la salida a producción el payback subestimará el costo de Payments en ≈ 20k USD al mes.

## Caveats
- La lectura IFRS falta confirmarla con el auditor en cuatro puntos: que el set-up no es separable, el plazo de amortización, que no corresponde provisionar las cuotas y cómo se tratan las terminales.
- La salida a producción en mar-27 es una estimación de Miguel, sin confirmar.
- Los montos en USD están al tipo de cambio de noviembre de la Master.
- Los temas tributarios vienen del resumen de Miguel, sin asesor: IVA de servicios digitales de la A 3098 y retención al pago a Uruguay.
- Las terminales, el pago de la A 3098 (vence el 16-dic) y Argentina los llevan otras personas. Van como seguimiento en la tarjeta.
