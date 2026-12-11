---
type: analisis
proyecto:
estado: activo
fecha: 2026-12-10
temas: [mrr, ai, revenue, board]
metricas: ["[[AI Revenue (AI MRR run-rate)]]"]
---

# MBR noviembre — MRR de Reservo por suscripciones y planes con IA incluida

**Pregunta**: para la diapositiva 4 del MBR de noviembre 2026 («New MRR definition»), ¿cuánto cambia el ingreso reconocido de Reservo al pasar de pagos aplanados a MRR por suscripciones, y cuánto mueve de software a IA el reparto de los planes con IA incluida?

## Conclusión
> **Reservo:** con MRR por suscripciones, el software de Reservo queda en 248k USD de MRR en octubre y 245k en noviembre (sin Prisma, que va como IA). Con pagos aplanados quedaba en 240k y 221k. La diferencia es +8,2k en octubre y +24,0k en noviembre. Noviembre se aleja más porque lo pagado en el mes para el mismo mes bajó (213k → 195k USD) mientras las cuentas pagando no cambiaron (3.719 → 3.717): es el momento en que entran los pagos, no una caída de clientes.
>
> **Planes con IA incluida:** en noviembre, 35 compañías pasan 1.906 USD de MRR de software a IA, unos 22,9k USD de ARR. El ARR del grupo no cambia. Octubre no tiene efecto, porque los planes parten en noviembre.

## Método
- Carpeta: `GitHub/_analisis/2026-12-mbr-diapo4-nueva-definicion/` (`resultados.md`, consultas 01 a 03).
- **Reservo** (`01_reservo_suscripcion_vs_aplanado.sql`, corrida por el MCP porque el usuario de finanzas no lee el esquema `reservo`):
  - Software por suscripciones = `reservo.subscription_mrr` menos Prisma (`reservo.mrr_ai`).
  - Pagos aplanados = `reservo.int_reservo_payments_flattened`.
  - Todo en USD al tipo de cambio de cada mes (`dwh.int_exchange_rates_unpivoted`, mes en formato `YYYYMM`).
- **Planes con IA incluida** (Pro AI Beauty, Plan Pro AI, Individual Pro IA):
  - Consultas `02_planes_ia_incluida_reparto.sql` y `03_planes_ia_incluida_promedios.sql`, con la misma regla de la fuente `ai_bundled_plans_reclass` del Board Book.
  - Software = el menor entre lo pagado y la escalera de precio de software. En pesos argentinos: 9.900/1,21 el primero y 5.000/1,21 cada adicional. Equivalentes en CLP 9.900/5.000, MXN 199/100, COP 19.900/10.000 y USD 9/5.
  - IA = el resto de lo pagado.

## Evidencia

**Reservo: software por suscripciones contra pagos aplanados** (USD de MRR; corte 10-dic-2026):

| Mes | Suscripciones (total) | Prisma | Software por suscripciones | Software por pagos aplanados | Diferencia | Cuentas pagando |
|---|---:|---:|---:|---:|---:|---:|
| 2026-06 | 248.131 | 0 | 248.131 | 234.740 | +13.391 | 3.490 |
| 2026-07 | 247.647 | 0 | 247.647 | 240.213 | +7.434 | 3.564 |
| 2026-08 | 254.036 | 0 | 254.036 | 247.657 | +6.379 | 3.637 |
| 2026-09 | 253.241 | 0 | 253.241 | 240.529 | +12.712 | 3.698 |
| 2026-10 | 248.279 | 0 | 248.279 | 240.076 | +8.203 | 3.719 |
| 2026-11 | 249.852 | 5.188 | 244.664 | 220.677 | +23.987 | 3.717 |

- En ARR: +98k en octubre (+3,4 %) y +288k en noviembre (+10,9 %).

**Planes con IA incluida, noviembre 2026** (USD de MRR por suscripción; 36 suscripciones de 35 compañías; 35 en ARS y 1 en CLP):

| Familia | Suscripciones | Plan promedio | A software | A IA | Total a IA | % a IA |
|---|---:|---:|---:|---:|---:|---:|
| Pro AI Beauty | 34 | 80,5 | 28,2 | 52,2 | 1.776 | 64,9 % |
| Plan Pro AI (equipo) | 1 | 96,4 | 31,7 | 64,7 | 65 | 67,1 % |
| Individual Pro IA | 1 | 75,3 | 9,9 | 65,4 | 65 | 86,8 % |
| **Total** | **36** | **80,8** | **27,8** | **52,9** | **1.906** | **65,5 %** |

- Referencia: el SaaS de AgendaPro en `dwh.mrr_saas` es de 796.954 USD de MRR en noviembre, así que el reparto mueve un 0,24 % del software.

## Caveats
- Sobre la diapositiva 5 hay dos diferencias sin resolver. El efecto del tipo de cambio en el software de Reservo es −52k, pero la diapositiva implica −35k. Además, +449k no cuadra con 403 + 43 = 446.
- La diferencia de Reservo cambia de un mes a otro según cuándo pagan las cuentas: no es un ajuste fijo.
- Antecedente de la definición de Reservo: [[20261103-01 New Merchants y Merchants de Reservo — definiciones finales y cuadre con Pablo Saintard]].
