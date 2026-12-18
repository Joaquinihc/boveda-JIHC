---
type: metodologia
temas: [dwh]
creado: 2026-12-04
---

# Redshift — medir el costo de un modelo dbt y comparar su output fila a fila

**Para qué sirve:** comparar dos versiones de un modelo (base vs PR, o PR vs optimizado) sin `dbt run` y sin escribir tablas. Todo es SELECT, con el usuario del profile `redshift-finance`.

**Dónde se usó:** en el PR #565, el 4-dic-2026 ([[20261204-01 Reparto de la promo 3x1 en el MRR — auditoría y costo de procesamiento (PR 565)]]). Los scripts están en `GitHub/_analisis/2026-12-promo-3x1-mrr/costo-pr565/`, con un README.

## Pasos
1. **Un árbol por versión.** Puede ser una copia o un worktree. En cada uno corre `dbt compile --target redshift --select <modelo y tests>`; el SQL queda en `target/compiled/agendapro/…`. `dbt_packages` puede ser un symlink a la copia principal.
2. **No competir con producción.** Corre fuera de las corridas de dbt (0, 7, 11, 14 y 18 h Chile). Antes de empezar, espera a que esta consulta dé 0 durante tres minutos seguidos:
   `select count(*) from stv_recents where status = 'Running' and trim(user_name) = 'dbt_user'`
3. **Preparar la sesión:**
   - Corre `set enable_result_cache_for_session to off`.
   - Guarda `pg_backend_pid()`.
   - Anota `getdate()` antes y después de cada consulta: son las marcas de cada paso.
4. **Comparar el output.** Corre
   `select <llave>, md5(coalesce(col1::varchar,'~') || '|' || …) from (<SQL compilado>) x`
   con todas las columnas del modelo. En Python, compara por llave tres conjuntos: filas solo en A, filas solo en B y filas con distinto hash.
5. **Tests:**
   - Para saber cuántas filas devuelve un test: `select count(*) from (<SQL del test>) x`.
   - Para comparar el join completo de dos versiones: quita el `where` final y suma un hash de las filas.
6. **CPU por paso.** Saca las métricas por pid y suma por etiqueta las consultas que caen entre las marcas de cada paso:

```sql
select q.query, q.starttime, q.endtime,
       m.query_cpu_time,             -- segundos de CPU
       m.query_blocks_read,
       m.query_temp_blocks_to_disk   -- MB volcados a disco (spill)
from stl_query q
left join svl_query_metrics_summary m on m.query = q.query
where q.pid = <pid>
  and q.querytxt not like 'padb_fetch_sample%'
order by q.starttime;
```

## Lo que hay que saber
- **Un CTE que se lee más de una vez no está en el plan del SELECT final.** Redshift lo guarda antes en una tabla temporal (`volt_tt_*`), con consultas propias en `stl_query` bajo el mismo pid.
  - Si mides solo el SELECT final, subestimas el costo: en `int_subscription_mrr_breakdown`, ~2 de los ~3 min de reloj estaban en esos pasos previos.
  - Un `EXPLAIN` también crea esas tablas; por eso tarda.
- **Mide CPU, no tiempo de reloj.** El reloj cambia con la carga del cluster: el mismo paso, idéntico en tres versiones, tomó entre 79 y 116 s. `query_cpu_time` y `query_temp_blocks_to_disk` salieron estables entre rondas.
- **Conexión:**
  - Usa `redshift_connector` con `timeout=900, tcp_keepalive=True`. Sin eso, el cliente puede quedar esperando aunque la consulta ya haya terminado en Redshift.
  - El MCP `agendapro-dwh` corta por tiempo en los joins grandes de las tablas del sistema.
- **Python:** usa `/usr/bin/python3` sin `-I`. Con `-I` no carga `yaml` ni `redshift_connector`, que están instalados para el usuario.
- **Filtra antes del join cuando la regla toca pocas filas.** En el PR #565 la regla aplicaba a ~90 suscripciones, y filtrar la tabla grande a esas llaves antes del join bajó el breakdown de 106 a 71 s de CPU y un test de 20 s a 1 s, con el mismo output.

### Tipos numéricos (consolidado el 2026-12-18)
- **Un `numeric` o `decimal` sin escala trunca los decimales.** En Redshift, `::numeric` o `::decimal` sin precisión equivale a `numeric(18,0)`, así que corta los decimales; en Postgres el mismo código sí los conserva. Por eso hay que poner siempre precisión y escala explícitas (los tipos de cambio usan `numeric(18,4)`). En la comparación fila a fila de esta nota, un cambio de tipo aparece como filas con distinto hash.
- **En un modelo incremental no basta con cambiar el cast.** Hay que hacer un full refresh para reescribir las filas que ya quedaron truncadas. Según la auditoría del 26-nov-2026 registrada en la memoria de Claude Code, `on_schema_change` no cambia el tipo de una columna que ya existe. El full refresh escribe en producción, así que lo coordina quien opera dbt.
- **Casos de nov-2026:**
  - Tipos de cambio que vienen de Google Sheets: pasaron a `numeric(18,4)` con el PR #538, mergeado. Cambiar el tipo no recupera decimales si la hoja o la sincronización los traen con dos, y pegar datos a mano en la hoja puede perder el formato 0.0000.
  - `stg_chargebee__invoices.exchange_rate` con `::decimal`: dejaba EUR en 0 y truncaba MXN y PEN. Afecta DSO, cuentas por cobrar, cobranza y salud de pagos, pero no MRR ni Board Book. El arreglo es el PR #541: abierto al 26-nov según la nota de origen; la memoria de Claude Code lo registra mergeado el 27-nov, con el full refresh pendiente.
  - Facebook spend: también truncado. Es gasto de adquisición (CAC). Al 18-dic no hay PR ni cierre registrado en la bóveda.
Fuente: [[Claude Code — Decimales truncados en el DWH (tipos de cambio, Chargebee y Facebook spend)]]
