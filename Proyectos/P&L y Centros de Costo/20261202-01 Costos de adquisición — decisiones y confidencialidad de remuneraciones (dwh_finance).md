---
type: decision
fecha: 2026-12-02
temas: [adquisicion, cac, dwh, headcount]
proyectos: ["[[_P&L y Centros de Costo]]"]
fuente: https://app.notion.com/p/428ab34c233b813880d7f397d9d4e1eb
---

# Costos de adquisición — decisiones y confidencialidad de remuneraciones (dwh_finance)

**Decisión**: los costos de adquisición para Marketing se publican en `dwh_finance.acquisition_costs`, el esquema del directorio. Los sueldos van agrupados en líneas de al menos 2 personas según Buk, sin pagos por salida ni conteo de personas. La lógica vive en `finance.int_acquisition_costs_allocated`, que solo ve Finanzas.

**Por qué**: la tabla anterior, `dwh.acquisition_costs`, dejaba ver sueldos de personas: abría por país y centro de costo, en un esquema abierto, con líneas de 1 o 2 personas. Se bajó del DWH el 24-nov-2026. Marketing (Carlos Rojas) necesita costos de equipo por país, separados en fijo y variable, para su CAC y su payback, y no debe tener acceso a `finance`.

**Impacto en datos/reportes**: la tabla está en producción desde el 27-nov-2026 (PR #552). Al 2-dic tiene 1.251 filas, de ene-2022 a oct-2026, y se reconstruye en cada corrida de marts. No cuadra con el P&L porque no trae los pagos por salida. El dashboard «CAC y Payback» de Carlos todavía lee un CSV propio, y migrarlo le corresponde a él.

**Quién la tomó / dónde**: Joaquín, en conversación con Claude Code entre el 24 y el 27-nov. El esquema lo definió con [[Pablo Lucero]] el 25-nov, e Israel Gutiérrez dio los permisos. La documentación completa está en la tarjeta de Notion: un resumen y cuatro capítulos (qué trae, cómo se arma, confidencialidad, decisiones).

## Decisiones

| Código | Tema | Cómo quedó | Quién y cuándo |
|---|---|---|---|
| T1 | Esquema | `dwh_finance`, no `finance` ni `dwh` | Joaquín con Pablo (25-nov) |
| T2 | Lectura | `role_dwh_finance_readonly`, con SELECT sobre todo el esquema; Carlos es el único miembro | Creado por Israel (26-nov) |
| T3 | Construcción | En el flujo normal de marts, con `dbt_user` | Joaquín (25-nov); Israel dio USAGE y CREATE (27-nov) |
| T4 | Empresas | Columna `entity` (AgendaPro, Reservo). Se descartaron `company` (en el DWH son los clientes) y `employer` | Joaquín (24-nov) |
| T5 | Inicio | La publicada parte en ene-2022; la intermedia guarda desde ene-2021 | Joaquín (27-nov) |
| S1 | Detalle de sueldos | Marketing y Onboarding en total; Ventas por país más HQ | Acordado con Carlos (24-nov); Joaquín (25-nov) |
| S2 | Ventas HQ | Queda como HQ y no se reparte en la tabla | Joaquín (24-nov) |
| S3 | Mínimo de personas | 2 por línea de sueldos | Joaquín (25-nov); ratificado el 27-nov después del comentario de Israel |
| S4 | Línea que no llega al mínimo | Va a Ventas HQ; si HQ no llega, todo Ventas va en Total | Joaquín (25-nov) |
| S5 | Pagos por salida | Fuera de la tabla publicada | Joaquín (24-nov) |
| S6 | Fijo y variable | Ventas Chile, Colombia y México y Onboarding Colombia y México; estimado por cierres de nov-2025 a jul-2026 | Método pedido por Carlos (24-nov); Joaquín (25-nov) |
| S7 | «Asignaciones» de Ventas Chile | Van como fijo | Joaquín (24-nov); abierta para revisar |
| S8 | Diferencia entre meses | Se acepta | Joaquín (26-nov) |
| S9 | Salto de Ventas Colombia en feb-2026 | Se publica como está | Joaquín (27-nov) |
| S10 | Cierre por defecto | Filtro en la publicada, sin fallo duro | Joaquín (27-nov) |
| C1 | Clasificación | Por la columna `code` de la P&L Master; un código nuevo cuenta como sueldo | Al implementar (24–25-nov); aprobada con el merge del #552 |
| C2 | Marketplace | G1011 aparte, como `Marketplace marketing`; sin separar «otra pauta» por el texto del proveedor | Al implementar (25-nov); aprobada con el merge del #552 |
| C3 | Sueldos antes de nov-2025 | Un total por área, porque Buk no permite contar personas antes | Al implementar (25-nov); aprobada con el merge del #552 |

## Por qué las principales
- **T1**: darle a Carlos acceso a `finance` le habría mostrado sueldos de personas. `dwh_finance` es la capa intermedia del directorio, con tablas ya agregadas.
- **S1 y S2**: es lo que Carlos pidió en la reunión del 24-nov. Él reparte Marketing, Onboarding y HQ por cierres o merchants.
- **S3**: con un mínimo de 2, ninguna línea de AgendaPro tuvo que moverse entre nov-2025 y oct-2026, y se conserva el detalle por país. El costo es el riesgo que comentó Israel (ver abajo).
- **S5**: los pagos por salida no son costo operacional, y cada uno es el monto de una persona.
- **S6**: el P&L separa los conceptos de la nómina recién desde ago-2026. Para los meses anteriores, Carlos pidió estimar con los cierres.
- **S10**: el flujo recrea la tabla antes de correr los tests. Sin el filtro, el directorio vería la línea hasta que alguien la arreglara.

## Cinco protecciones de las remuneraciones
1. **Esquema restringido**: `dwh_finance`, que se lee solo con `role_dwh_finance_readonly`.
2. **Nada por persona**: sin nombres, cuentas ni detalle del P&L.
3. **Mínimo de 2 personas por línea de sueldos**, contadas cada mes en Buk desde nov-2025. La regla no arrastra meses: cada mes se evalúa por separado.
4. **Sin pagos por salida**: se detectan por el código G1102, por palabras en el concepto y por una lista manual. El test de saltos avisa los que se cuelan.
5. **Cierre por defecto**: una línea que quede bajo el mínimo se filtra y el test falla con error; un código desconocido cuenta como sueldo; un type nuevo del P&L no entra.

Así están las líneas (personas en Buk, nov-2025 a oct-2026):
- **AgendaPro**: Marketing 8–10, Onboarding 21–25, Ventas Argentina 6–7, Chile 6–13, Colombia 4–7, México 9–11 y HQ 3–7.
- **Reservo, oct-2026**: Ventas Argentina, Chile y México con 2 personas cada una. Onboarding tenía 1 persona y pasó a Ventas HQ, que quedó con 7.

## Riesgos aceptados
- **Mínimo de 2 y no de 3.** Con 2 personas, cada una puede deducir el sueldo de la otra. Israel lo comentó el 27-nov y dijo que lo usual es 3. Joaquín mantuvo 2. Hoy afecta a las tres líneas de Ventas de Reservo de oct-2026.
- **Diferencia entre meses.** Cuando alguien entra o sale de una línea, el cambio se acerca a su sueldo. Se aceptó el 26-nov para no llenar el reporte de restricciones.
- **Concentración en Ventas HQ de AgendaPro (ago–oct 2026).** Pocas personas pesan la mayor parte de la línea. Sin decisión.
- **Lectores del dashboard de Carlos.** Si el dashboard lee la tabla con su usuario de aplicación, quien lo abra verá los montos agregados, igual que hoy con el CSV.

## Descartado
- **Acceso de Carlos a `finance`** y **dejar la tabla en `dwh`**: ambos dejaban ver sueldos de personas.
- **Prorratear Ventas HQ a los países dentro de la tabla**: el prorrateo lo hace quien analiza.
- **Mínimo de 3**: se mantuvo 2.
- **Fallo duro del modelo**: basta con el filtro y el test con error.
- **Alerta por diferencias entre meses**: se aceptó el riesgo.
- **Publicar el número de personas por línea**: quedó solo en la tabla intermedia.
- **Al cerrar (2-dic)**: el cruce de Buk con el P&L persona a persona, porque era una validación opcional, y confirmar Onboarding de Reservo en noviembre, porque la regla se evalúa sola cada mes.

## Abierto (no bloquea el cierre)
- **Carlos**: que el dashboard «CAC y Payback» (repo `bizops-cx-apps`) lea la tabla en vez del CSV, y sacar el CSV del repo.
- **Pablo e Israel**: si el usuario de base de datos del dashboard puede leer `dwh_finance`.
- **Joaquín**: «Asignaciones» de Ventas Chile como variable (S7), porque hoy el variable de Chile queda bajo. También la concentración en Ventas HQ.
- **Pablo**: la propuesta de permisos de datos por perfil.
- **Joaquín y Pablo**: `finance.profit_and_loss.detail` trae nombres y está marcada sin PII, así que sale en el espejo `_sin_pii`. Está fuera de esta tabla; va en un PR aparte con el OK de Pablo, y hasta el 9-dic necesita una excepción de cierre con Israel.

## Relacionado
- Referencia técnica: [[dwh_finance.acquisition_costs — modelo intermedio, regla de mínimo 2 personas y permisos]]
- Revisión de la regla: [[20261126-02 Costos de adquisición — revisión de la regla de mínimo 2 personas por línea]]
- Tarea original (archivo): [[Tabla de costos de adquisición para Marketing (dwh_finance.acquisition_costs)]]
