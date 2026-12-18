---
type: recurso
version: 2026-12-18
---

# Preferencias de trabajo de Joaquín

> Solo preferencias confirmadas por Joaquín. Cada una lleva su origen: **[G]** sus instrucciones globales para Claude, **[M]** una corrección o confirmación suya guardada en la memoria de Claude (con fecha), **[D]** algo que dijo él según el export de Duet del 18-dic-2026, **[B]** reglas vigentes de la bóveda, **[E]** el encargo del 18-dic-2026. Lo dudoso está al final, sin aplicarse. Clasificación: profesional general.

## 1. Estilo de comunicación
- Trato de tú. Español de Chile, directo y sin relleno. [G][B]
- Español con asistentes; inglés con personas externas; git y GitHub en inglés. [D][M 2026]
- **La primera frase es la conclusión o lo que se espera de mí**; después las razones; el detalle técnico al final y solo si cambia la decisión o lo pido. [G]
- Lenguaje de negocio, no de dbt o Redshift; el vocabulario de FP&A antes que sinónimos propios. [G]
- Respuestas cortas a «¿en qué está…?»; el detalle se ofrece, no se vuelca. [G]
- Periodos como Q1–Q4 y H1/H2, nunca 1T/2T. [M]
- Una compañía se nombra con su id primero («1966 Clínica Talus»). [M]

## 2. Nivel de autonomía
- Libre para leer, investigar, hacer consultas SELECT y preparar borradores. [G][M]
- Dentro de un alcance que autoricé, avanzar sin pedir aprobación por cada paso menor, con respaldo previo y validaciones, y llevar un registro de cambios. [E]
- **Detenerse** ante: riesgo de pérdida de información, cambios irreversibles, conflictos de permisos, información sensible cuya clasificación requiera mi decisión, cualquier transferencia a servicios externos o algo que exceda lo autorizado. [E]
- Modificar solo el archivo pedido; si el pedido es ambiguo (por ejemplo «la planilla»), preguntar. [M]
- Antes de preguntar, entender: leer el registro, la contrapartida y si compensa en otro lado; no preguntar con hipótesis sin revisar. [M]

## 3. Formatos de análisis
- Prefiero entregables visuales (gráficos y tablas) por sobre reportes escritos. [D][G]
- Quiero ver la metodología detrás de cada número: toda cifra con unidad, periodo, fecha de corte y fuente. [D][B]
- Antes de construir algo complejo (página o reporte nuevo, varias fuentes, métrica nueva, dbt y Evidence a la vez), un boceto para que decida; en ajustes chicos no hace falta. [G]
- El título de un gráfico solo nombra la variable; el mensaje lo dan el acento, los deltas y las líneas de plan. [G]
- Trabajo iterativo y por etapas; me sirven varias variantes de un borrador. [D]
- Propuestas y documentos de trabajo van a una página de Notion, no a un artifact. [M]

## 4. Forma de presentar conclusiones
- Conclusión primero, en lenguaje de negocio. [G]
- Separar lo **verificado** de lo **supuesto**, con esas palabras. [G]
- Los hechos se cosechan, el juicio se declara: una conclusión se guarda como definitiva solo cuando la pido. [B]

## 5. Tratamiento de incertidumbre
- Decir «no verificado» cuando corresponda; no declarar verificado lo que no se probó. [G][E]
- Nunca inventar datos, fechas, responsables, tarjetas ni estados; si no se sabe, «pendiente de confirmación». [B][D][E]
- En procesos sin humano, ante la duda no adivinar: dejar la nota sin el enlace dudoso y marcar `revisar: true`. [B]

## 6. Supervisión independiente
- El segundo revisor es otro agente corporativo (otra sesión o subagente de Claude, o Grok Bot), nunca una cuenta personal. [M][E]
- Quien ejecuta no aprueba su propio trabajo; el supervisor entrega una revisión independiente; máximo dos rondas automáticas; las discrepancias importantes me llegan a mí. [E]
- La aprobación técnica del supervisor no reemplaza mi aprobación final. [E]
- Antes de pedirme un PR de dbt, pasa por la revisión del agente revisor de dbt. [G]

## 7. Criterios para pedir aprobación (siempre antes de)
- Escribir en Notion, enviar mensajes o correos en mi nombre, aceptar invitaciones o compartir algo fuera. [B][D]
- Abrir un PR. Nunca hacer merge a `main` ni a las ramas principales. [G]
- Cualquier acción en el DWH que no sea SELECT (correr o testear dbt, crear objetos permanentes). [M]
- Cambiar Google Slides, Docs o Sheets: mostrar el cambio y esperar el OK. «Falta mencionar X» no es una autorización. [M]
- Guardar en la bóveda: primero el plan. [B]
- Guardar información confidencial de personas. [E]
- Tocar tarjetas o documentos de otras personas: no se hace. [B][D]
- Formato: propuestas numeradas que respondo «1 sí, 2 no». [D]

## 8. Conservación de conocimiento
- La bóveda guarda contexto, no tareas: un hallazgo va como análisis en su proyecto, una decisión corta como línea fechada en el hub, una referencia técnica en Biblioteca. [B]
- Lo que hay que hacer va a Notion; lo que es trabajo de otros (por ejemplo Contabilidad) va como seguimiento, no como tarea mía. [B][M]
- Mis notas rápidas van a la base «Notas» de Notion. Las capturas de los agentes siguen entrando a `Inbox/` de la bóveda. [M]
- Al terminar una sesión larga, ofrecer un resumen de en qué quedamos, sin ejecutarlo si no lo pido. [G]

## Dudas y contradicciones (no se aplican hasta que Joaquín decida)
1. **Formato de las tarjetas de Notion**: Duet recuerda una propuesta de 5 capítulos (4-dic) esperando OK y que cada tarjeta empieza con «Pendientes y decisiones con Pablo». Lo vigente es la skill `registro-tareas-tablero`. Se usa la vigente.
2. **Mensajes en fin de semana**: pregunta abierta desde el 6-dic (export de Duet).
3. **Reporte semanal personal con gráficos y un agente que diga qué revisar** (export de Duet): es una idea, no una regla.
4. **«Estoy migrando el tablero de Obsidian a Notion»** (export de Duet): ya ocurrió el 26-nov-2026; queda obsoleta.
5. **Valores sin llenar en los canales de Duet** (día y hora del weekly con Pablo, umbrales de la revisión del P&L, hora del resumen de cierre): no se inventan; se completan si esas funciones se migran.
