---
type: recurso
actualizado: 2026-12-18
---

# Obsidian 2.0 — continuidad

> Para retomar sin reconstruir las conversaciones del 18-dic-2026. Lee esto y después [[Propuestas pendientes 2026-12]], donde están todas las decisiones abiertas. Este documento no repite reglas: apunta a donde viven. **La etapa de implementación está cerrada; desde aquí el sistema se usa en condiciones reales.**

## 1. Arquitectura vigente
| Pieza | Rol | Documento que manda |
|---|---|---|
| Notion FP&A Priorities | Único tablero laboral | [[AGENTS]] § 4 |
| Bóveda (el Mac es el origen de escritura) | Memoria y conocimiento profesional | [[AGENTS]] (fuente única de reglas) |
| Redshift · repos · `finance-metric-definitions` | Datos · SQL ejecutable · definiciones oficiales | [[Contexto profesional]] § 5 |
| GitHub privado `boveda-JIHC` | Respaldo con Obsidian Git (hoy 120 min y solo con Obsidian abierto; objetivo 60 min sin pull) | [[AGENTS]] § 9 |
| Claude (Code, Cowork y tareas programadas) | Agente analítico y técnico principal: bóveda, DWH, repos, Reuniones v6 y Mantenimiento v4.1 | `CLAUDE.md` y `_sistema/tareas-locales/` |
| Grok Bot (cuenta corporativa) | Asistente ejecutivo principal; no escribe en Obsidian | `GROK.md` → `_sistema/agentes/GROK_ONBOARDING.md` (generado) |
| Traspasos entre agentes | Registro técnico, intercambio manual | [[Protocolo multiagente]] |
| Bóveda personal | Separada, en la misma app; diseño conservado por Joaquín; no creada | Fuera de la bóveda profesional |

## 2. Qué quedó implementado (18-dic, tres rondas)
- **Reglas**: `AGENTS.md` como fuente única; `CLAUDE.md` delgado; `GROK.md`; clasificación de la información en 4 niveles; vocabulario con `cash-flow`, `reservo`, `verticales` y `hubspot`; ids de análisis únicos en toda la bóveda; ids de traspaso `TR-AAAAMMDD-HHMMSS-<AG>-<xxxx>` con comprobación de existencia.
- **Contexto portable y Grok**: `_sistema/agentes/` (Contexto profesional, Preferencias de trabajo, Protocolo multiagente) y `GROK_ONBOARDING.md`, generado con `generar_grok_onboarding.py`. El generador quita detalles técnicos que Grok no necesita, y su opción `--check` dice si el paquete quedó desactualizado.
- **Skills** (fuente en `_sistema/skills/`): `guardar-en-boveda` v4 (con el cierre de sesión), `recuperar-contexto`, `preparar-traspaso` y `revisar-trabajo`.
- **Automatizaciones**: Reuniones v6 y Mantenimiento v4.1 excluyen la información confidencial de personas.
- **Portada y proyectos**: Home con Bases; LEEME; plantilla de hub con `estado_al`; hubs Cash Flow Odoo y New Merchants; historial de Tareas en vista nativa; plugin Base Board deshabilitado (se apaga al reiniciar Obsidian).
- **Información sensible**: inventario único reconciliado de 45 archivos. Se trataron 21 versiones actuales; el feedback de desempeño quedó sin cambios por decisión; 6 notas siguen en seguimiento de seguridad; 10 están pendientes de criterio. El borrador para DevOps está listo, sin enviar.
- **Inbox**: de 83 a 23 notas. 58 se archivaron en `Archivo/Inbox 2026/`, cada una verificada contra su nota destino; 1 pasó a análisis Ad hoc y 1 ficha vacía se eliminó. Lo que quedaba suelto se consolidó en 24 notas permanentes, solo agregando texto. `Claude outputs/` se archivó.
- **Alerta del cash flow**: diseño y pruebas en `~/Documents/GitHub/_analisis/2026-12-alerta-cash-flow/`, sin desplegar.
- **Registro detallado**: `_sistema/registro/2026-12.md`, las secciones «Obsidian 2.0» del 18-dic.

## 3. Decisiones confirmadas por Joaquín (18-dic)
- Se mantienen Notion como único tablero, Obsidian como memoria, Redshift, los repos, `finance-metric-definitions`, GitHub privado, el Mac como origen, `Tareas/` como archivo (con una sola excepción, para retirar datos sensibles de dos notas), `Journal/` como escritura personal, y Reuniones y Mantenimiento.
- Grok es el asistente ejecutivo principal y Claude el agente analítico y técnico principal. Grok: sin seguimientos ordinarios en fines de semana ni en feriados de Chile; sí sigue el cierre mensual; no escribe en Obsidian; no infiere el resultado de la carga del cash flow, cuyos fallos debe avisar el propio proceso. Una sola destilación de reuniones (Claude). Piloto con Duet hasta la primera semana de enero, sujeto a una validación suficiente; después, pausa reversible de Duet.
- Respaldo: GitHub cada 60 min sin pull y Time Machine en un destino autorizado por TI. No se da por resuelto sin una copia fuera del disco del Mac.
- Nada de información corporativa en la bóveda personal; el feedback de desempeño espera una ubicación corporativa restringida.
- Reservo e IA siguen como tags.

## 4. Pruebas
**Hechas (OK)**, todas sintácticas o sobre archivos, no dentro de Obsidian:
- Consistencia de AGENTS, CLAUDE y GROK.
- Compatibilidad de `guardar-en-boveda` y de las tareas programadas.
- Ninguna referencia operativa al tablero viejo.
- YAML válido en todas las Bases.
- Historial de Tareas completo.
- `Journal/` sin cambios. En `Tareas/` y `Reuniones/`, solo las notas autorizadas.
- Ningún enlace roto nuevo en toda la bóveda, comparado contra los respaldos.
- Archivos movidos idénticos a los originales; consolidación que solo agrega texto.
- Sin datos personales en lo creado.
- Traspaso simulado con datos ficticios.
- Paquete de Grok al día, coherente con AGENTS y GROK, sin datos sensibles, rutas ni definiciones financieras.
- Respaldos `.tgz` verificados por restauración.

**Pendientes de verificación real**
| Qué | Cuándo o qué hace falta |
|---|---|
| Que Home y las vistas se vean bien y que el plugin quede apagado | Abrir y reiniciar Obsidian |
| Que una sesión abierta en la bóveda cargue `AGENTS.md` sola | Otra sesión de Claude Code en la bóveda |
| Filtro v6 en una corrida real (registro con «Saltada por sensibilidad» si corresponde) | Reuniones del martes 22-dic y viernes 26-dic |
| Mantenimiento v4.1 sin datos de personas en el Resumen | Corrida del 1-ene-2027 |
| Que Grok siga el paquete (días hábiles, feriados, cierre) | Piloto hasta la primera semana de enero |
| Que los cambios lleguen a GitHub | Próximo respaldo automático con Obsidian abierto |

## 5. Riesgos abiertos
- **Respaldo**: hasta que TI dé un destino para Time Machine, la única copia fuera del Mac es GitHub, y solo con Obsidian abierto.
- **Información sensible**: las versiones anteriores siguen en el historial de GitHub y en los respaldos locales. Quedan 10 archivos pendientes y 6 dudas del tratamiento. El acceso al repositorio no está verificado.
- **Seguridad de Evidence (S6)**: sigue sin evidencia de resolución.
- **`sync-tareas`**: sigue disponible en claude.ai.
- **Plugin**: si cambias algún plugin antes de reiniciar Obsidian, puede volver a habilitarse.
- **Hubs**: los estados nuevos salen de la memoria y del registro; falta confirmarlos en Notion.

## 6. Lo que requiere intervención manual
- **Joaquín**:
  - Ajustar Obsidian Git (60 min, sin pull).
  - Reiniciar Obsidian y revisar Home.
  - En claude.ai, borrar `sync-tareas` y subir `guardar-en-boveda` v4.
  - Borrar las 2 tareas programadas antiguas de la app de Claude.
  - Revisar quién tiene acceso al repo.
  - Enviar el borrador a DevOps.
  - Configurar Grok.
  - Decidir los pendientes de Propuestas § 5 y § 7.
- **TI**: un destino para Time Machine.
- **DevOps**: revisar el control de acceso de las páginas de Finanzas en Evidence (borrador en Propuestas § 5).

## 7. Dónde está cada documento
| Documento | Ruta |
|---|---|
| Reglas universales · Claude · Grok | `AGENTS.md` · `CLAUDE.md` · `GROK.md` |
| **Paquete definitivo de Grok** y su generador | `_sistema/agentes/GROK_ONBOARDING.md` · `_sistema/agentes/generar_grok_onboarding.py` |
| Contexto portable | `_sistema/agentes/` |
| Decisiones abiertas | `_sistema/Propuestas pendientes 2026-12.md` |
| Migración Duet → Grok | `_sistema/migraciones/Duet a Grok bot/` |
| Traspasos · plantillas · skills | `_sistema/traspasos/` · `_sistema/plantillas/` · `_sistema/skills/` |
| Procedimientos de las automatizaciones | `_sistema/tareas-locales/` |
| Registro de cambios | `_sistema/registro/2026-12.md` |
| Inbox archivado · Claude outputs archivado | `Archivo/Inbox 2026/` · `Archivo/Claude outputs/` |
| Respaldos del 18-dic | `_sistema/respaldo-2026-12-18-pre-obsidian-2.tgz`, `…-pre-cierre.tgz`, `…-pre-ronda3.tgz` |
| Alerta del cash flow (diseño y pruebas) | `~/Documents/GitHub/_analisis/2026-12-alerta-cash-flow/` |

## 8. Cómo empezar a trabajar con los dos agentes
1. **Grok**:
   1. Compara la memoria que importaste con la sección «Instrucciones obsoletas que debes ignorar» del paquete.
   2. Confirma que tiene correo, calendario, Slack y Notion.
   3. Corre `python3 _sistema/agentes/generar_grok_onboarding.py --check` y pega `GROK_ONBOARDING.md` en sus instrucciones.
   4. Desde el lunes 21-dic, brief y seguimiento en paralelo con Duet.
2. **Claude**: al empezar un trabajo en una sesión nueva, pide «recupera el contexto de <proyecto>»; al terminar, «guarda esto en la bóveda».
3. **Entre los dos**: cuando quieras una segunda opinión, pide a uno «prepara el traspaso» y pega el bloque «Para el supervisor» en el otro. El protocolo hace el resto: dos rondas como máximo, y la aprobación final es tuya.
4. **Primera semana de enero**: evalúa el piloto con el cierre de diciembre. Si Grok cumple, pausa Duet de forma reversible y archiva los exports de la migración.
