---
type: query
temas: [dwh]
fuente: "Slack, DM con Pablo Marambio, 25 al 29-oct-2026 (https://agendapro.slack.com/archives/D095EKG3V37/p1793276108023609); agendapro-dbt PR #437, #447, #448, #450 y #520"
actualizado: 2026-12-18
---

# Capa PII del DWH — meta.pii, pii_tipo y espejos _sin_pii

**Propósito**: resumir la convención para clasificar PII por columna en `agendapro-dbt` (proyecto SPEC-277, de Pablo Marambio) y lo que se acordó en su despliegue. Las reglas completas y vigentes están en el repo: `CLAUDE.md` (§ Clasificación de PII por columna) y `scripts/pii/README.md`. Si esta nota difiere, manda el repo.

## Convención
- Cada columna declarada en un `.yml` lleva `meta: {pii: true|false}`. Con `pii: true`, `pii_tipo` es obligatorio (se acordó en F2b, 28-oct-2026).
- Lo que sigue en esta lista viene del `CLAUDE.md` y del `dbt_project.yml` del repo, leídos en una copia local del 11-dic-2026, no en origin:
  - Una columna sin clasificar cuenta como PII: los perfiles de acceso no la ven hasta que alguien la clasifique.
  - Valores de `pii_tipo`: nombre, email, email_hash, telefono, documento, direccion, nacimiento, ip, tarjeta, texto_libre, json, clinico.
  - Los esquemas `perfil_*` y las vistas `<nombre>_sin_pii` se generan; no se editan a mano.
- Ejemplo real (PR 520, registro de API keys): `api_key_name` y `team` son PII de tipo nombre. `api_key_id` no es PII: es el identificador de la consola, no el secreto.

```yaml
columns:
  - name: team
    meta: {pii: true, pii_tipo: nombre}
  - name: api_key_id
    meta: {pii: false}
```

## Despliegue (oct-2026)
| Fase | PR | Estado al 29-oct |
|---|---|---|
| F1 · solo metadatos | #437 | Aprobado por Joaquín el 25-oct y mergeado |
| F2a | — | En producción: Postgres 26-oct, Redshift 27-oct |
| F2b | #447 (Postgres), #448 (Redshift) | #447 aprobado el 28-oct; #448 mergeado |
| Sacar espejos de fuentes que Airbyte recrea | #450 (Postgres) | Aprobado el 29-oct; sin confirmación del merge ni del borrado manual |
| F3 y F4 · permisos | — | Esperan la aprobación de Joaquín antes del merge (pedido del 29-oct) |

## Acuerdos y trampas
- Acordado en F2b:
  - el mapa cliente Chargebee → compañía y las compañías se materializan;
  - el detector de T2.4 trabaja con límite y filas rotativas.
- Queda para un PR aparte:
  - deduplicar los chequeos T1 (hoy solo en Jinja);
  - extender el filtro de la capa a `no_existe_en_la_base`.
- El #450 saca de la capa de Postgres los espejos `_sin_pii` de 22 fuentes cuyo cargador de Airbyte recrea la tabla con DROP: tipos de cambio de google_sheets, kyc, intercom, ai_whatsapp, facebook, julia_core, churnkey y exclusiones de leads. El plan:
  1. Mergear antes del run de dbt de las 14:40.
  2. Borrar las 22 vistas a mano, **sin CASCADE**, antes de las syncs de 00:08, 00:31 y 06:31.

Fuente: [[Slack — Capa PII del DWH (agendapro-dbt 437, 447, 448 y 450), revisión de Joaquín y plan de despliegue]] · [[PR 520 — add AI API key registry seed (Jan-Oct 2026)]]
