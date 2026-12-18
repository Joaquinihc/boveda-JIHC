@AGENTS.md

# CLAUDE.md — lo propio de Claude en esta bóveda

**Antes de seguir, lee `AGENTS.md` completo** (raíz de esta bóveda): tiene todas las reglas universales y manda sobre este archivo. Claude Code ya lo carga con la línea `@AGENTS.md` de arriba cuando abre esta carpeta; Cowork, las tareas programadas y cualquier sesión abierta desde otra carpeta deben leerlo a mano. Este archivo solo agrega lo que es específico de Claude.

## Dónde está la bóveda
- **Claude Code en el Mac**: `/Users/joaquinherreracabrejos/Vault-Obsidian` (está en los directorios adicionales globales de Claude Code, así que cualquier sesión puede leerla).
- **Cowork y tareas programadas de la app de Claude**: con device bash se monta bajo `~/mnt/`; es la carpeta que contiene `AGENTS.md`, `CLAUDE.md` y `Biblioteca/`. Si no está conectada, detente y dilo; no escribas en otro lado.

## Skills de Claude para la bóveda
- Fuente: `_sistema/skills/` → `recuperar-contexto`, `guardar-en-boveda` (v4, incluye el cierre de sesión), `preparar-traspaso` y `revisar-trabajo`. Cada una separa el procedimiento universal de lo propio de cada plataforma.
- La copia instalada en claude.ai («My Uploads») es un espejo que sube Joaquín. Si difiere de la bóveda, manda la de la bóveda.
- **`sync-tareas` está retirada y fuera de la arquitectura**: no la uses aunque aparezca disponible.
- La auditoría de la bóveda es el Mantenimiento mensual; para correrla a pedido, ejecuta los pasos 1 y 2 de `_sistema/tareas-locales/Tarea — Mantenimiento (mensual).md` sin crear el Resumen del mes y sin escribir en `Journal/`.

## Tareas programadas de Claude (en la app de Claude, con la carpeta de la bóveda asociada)
| Tarea | Cuándo (hora Chile) | Procedimiento |
|---|---|---|
| Reuniones → vault | mar y vie 09:40 | `_sistema/tareas-locales/Tarea — Reuniones (martes y viernes).md` |
| Mantenimiento | día 1, 10:00 | `_sistema/tareas-locales/Tarea — Mantenimiento (mensual).md` |

Ambas empiezan leyendo este archivo; por eso su primera instrucción es leer `AGENTS.md`. Requisitos: el Mac encendido, con internet y la app de Claude abierta.

## Registro
Al terminar, agrega al final de `_sistema/registro/AAAA-MM.md` una sección `## AAAA-MM-DD HH:MM · Claude Code (en conversación con Joaquín)` (o `· Cowork`, o el nombre de la tarea programada) con lo creado, lo actualizado y los errores.

## Supervisión y traspasos
- Cuando Claude supervisa a Grok Bot u otro agente, usa `revisar-trabajo`; cuando ejecuta para que otro supervise, usa `preparar-traspaso`. Tu código de agente en los ids de traspaso es `CL`.
- Como segundo revisor independiente de un trabajo de Claude, puede servir otra sesión o un subagente de Claude que no haya visto el razonamiento original.

## Git
Ningún agente ejecuta git en la bóveda: el respaldo lo hace el plugin Obsidian Git (ver `AGENTS.md` § 9).
