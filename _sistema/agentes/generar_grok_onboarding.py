#!/usr/bin/env python3
"""Genera _sistema/agentes/GROK_ONBOARDING.md desde las fuentes vigentes de la bóveda.

Uso (desde la raíz de la bóveda o desde cualquier carpeta):
    python3 _sistema/agentes/generar_grok_onboarding.py           # regenera el archivo
    python3 _sistema/agentes/generar_grok_onboarding.py --check   # dice si está al día (sale con 1 si no)

El documento generado no se edita a mano: se cambian las fuentes y se vuelve a correr este script.
Si una sección de origen cambia de título, el script se detiene y dice cuál; se corrige la tabla SECCIONES.
"""
import datetime
import hashlib
import os
import re
import sys

VAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SALIDA = os.path.join(VAULT, '_sistema', 'agentes', 'GROK_ONBOARDING.md')

FUENTES = {
    'grok': 'GROK.md',
    'agents': 'AGENTS.md',
    'contexto': '_sistema/agentes/Contexto profesional.md',
    'preferencias': '_sistema/agentes/Preferencias de trabajo.md',
    'protocolo': '_sistema/agentes/Protocolo multiagente.md',
    'migracion': '_sistema/migraciones/Duet a Grok bot/07_ANALISIS_MIGRACION.md',
    'plantilla_traspaso': '_sistema/plantillas/Traspaso.md',
    'plantilla_revision': '_sistema/plantillas/Revisión de traspaso.md',
}

# (categoría del documento final, fuente, título exacto de la sección de origen, filtro opcional)
CATEGORIAS = [
    ('Memoria permanente', 'Quién es Joaquín, qué hace, con quién trabaja y cómo prefiere trabajar.'),
    ('Fuentes de verdad', 'Dónde vive cada cosa.'),
    ('Responsabilidades', 'Qué hace Grok Bot y qué queda en Claude.'),
    ('Instrucciones operativas', 'Seguimiento diario, cierre mensual, reglas del tablero de Notion.'),
    ('Permisos y datos', 'Qué información puede recibir y usar Grok Bot.'),
    ('Procedimiento de supervisión', 'Cómo revisar el trabajo de otro agente.'),
    ('Procedimiento de traspaso', 'Cómo pasar trabajo entre agentes sin compartir conversaciones.'),
    ('Instrucciones obsoletas que debes ignorar', 'Correcciones a la memoria importada desde Claude Duet.'),
]


def solo_tabla_y(prefijos):
    """Filtro: conserva las líneas de tabla y las viñetas que empiezan con alguno de los prefijos."""
    def f(texto):
        out = []
        for linea in texto.splitlines():
            if linea.startswith('|') or any(linea.startswith(p) for p in prefijos) or linea.startswith('#'):
                out.append(linea)
        return '\n'.join(out)
    return f


def filas_tabla(claves):
    """Filtro: conserva el encabezado de la tabla y solo las filas cuyo primer campo contiene alguna clave."""
    def f(texto):
        out = []
        for linea in texto.splitlines():
            if linea.startswith('#'):
                out.append(linea)
            elif linea.startswith('|'):
                celdas = [c.strip() for c in linea.strip('|').split('|')]
                es_cabecera = celdas[0] in ('Agente',) or set(linea.replace('|', '').strip()) <= set('-: ')
                if es_cabecera or any(k in celdas[0] for k in claves):
                    out.append(linea)
        return '\n'.join(out)
    return f


SECCIONES = [
    ('Memoria permanente', 'contexto', '## 1. Quién soy', None),
    ('Memoria permanente', 'contexto', '## 2. Qué hago (responsabilidades permanentes)', None),
    ('Memoria permanente', 'contexto', '## 3. Personas con las que trabajo (solo su rol)', None),
    ('Memoria permanente', 'contexto', '## 4. Herramientas', None),
    ('Memoria permanente', 'preferencias', '## 1. Estilo de comunicación', None),
    ('Memoria permanente', 'preferencias', '## 2. Nivel de autonomía', None),
    ('Memoria permanente', 'preferencias', '## 3. Formatos de análisis', None),
    ('Memoria permanente', 'preferencias', '## 4. Forma de presentar conclusiones', None),
    ('Memoria permanente', 'preferencias', '## 5. Tratamiento de incertidumbre', None),
    ('Memoria permanente', 'preferencias', '## 6. Supervisión independiente', None),
    ('Memoria permanente', 'preferencias', '## 7. Criterios para pedir aprobación (siempre antes de)', None),
    ('Memoria permanente', 'preferencias', '## 8. Conservación de conocimiento', None),
    ('Fuentes de verdad', 'contexto', '## 5. Fuentes de verdad', None),
    ('Responsabilidades', 'grok', '## 2. Para qué sirve Grok Bot', None),
    ('Responsabilidades', 'grok', '## 3. Lo que Grok Bot no hace', None),
    ('Responsabilidades', 'migracion', '## 6. Funciones que siguen en Claude', None),
    ('Instrucciones operativas', 'grok', '## 4. Seguimiento diario', None),
    ('Instrucciones operativas', 'contexto', '## 6. Reglas del tablero de Notion (para cualquier agente que proponga cambios)', None),
    ('Instrucciones operativas', 'contexto', '## 8. Cómo se documenta el trabajo', None),
    ('Permisos y datos', 'agents', '## 10. Clasificación de la información', solo_tabla_y(('- Ante la duda', '- En conversación'))),
    ('Permisos y datos', 'agents', '## 11. Permisos por agente', filas_tabla(('Grok Bot', 'Cualquier agente'))),
    ('Permisos y datos', 'contexto', '## 7. Qué información puedes usar', None),
    ('Procedimiento de supervisión', 'grok', '## 5. Traspasos con Claude', None),
    ('Procedimiento de supervisión', 'protocolo', '## 1. Roles', None),
    ('Procedimiento de supervisión', 'protocolo', '## 5. Cuándo se eleva a Joaquín', None),
    ('Procedimiento de supervisión', 'protocolo', '## 6. Reglas', None),
    ('Procedimiento de traspaso', 'protocolo', '## 2. Modos de trabajo', None),
    ('Procedimiento de traspaso', 'protocolo', '## 3. Identificadores', None),
    ('Procedimiento de traspaso', 'protocolo', '## 4. Ciclo de un traspaso', None),
    ('Procedimiento de traspaso', 'protocolo', '## 7. Intercambio manual (hoy)', None),
    ('Instrucciones obsoletas que debes ignorar', 'migracion', '## 2. Instrucciones obsoletas que Grok debe ignorar', None),
]

PLANTILLAS = [('Plantilla de traspaso', 'plantilla_traspaso'), ('Plantilla de revisión', 'plantilla_revision')]

# Detalles técnicos que Grok no necesita (se quitan solo en la exportación; las fuentes no cambian).
REEMPLAZOS = [
    (r' \(`agendapro-dbt-redshift`, rama `refactor/postgres-to-redshift`\)', ''),
    (r' \(`agendapro-dashboards-evidence`\)', ''),
    (r'^- \*\*Archivos\*\*:.*\n', ''),
    (r' · revisiones COBEC y RIELA hasta el 25-dic', ''),
    (r'Las rutinas COBEC y RIELA después del 25-dic, y los watches R11 a R13\.', 'Las rutinas temporales de revisión diaria del DWH y los watches antiguos de Duet.'),
    (r'`_sistema/agentes/Protocolo multiagente\.md`', 'el protocolo multiagente (sección «Procedimiento de traspaso» de este documento)'),
    (r'`_sistema/agentes/Preferencias de trabajo\.md`', 'la sección «Memoria permanente» de este documento'),
    (r' \(`_sistema/agentes/GROK_ONBOARDING\.md`\)', ' (este documento)'),
    (r' o `_sistema/agentes/`', ' o los documentos de contexto'),
    (r' \(plantilla `_sistema/plantillas/Traspaso\.md`\)', ' (plantilla de traspaso, al final de esa sección)'),
    (r' \(plantilla `_sistema/plantillas/Revisión de traspaso\.md`\)', ' (plantilla de revisión, al final de esa sección)'),
    (r'`_sistema/traspasos/`', 'la carpeta de traspasos de la bóveda'),
]


def leer(clave):
    return open(os.path.join(VAULT, FUENTES[clave]), encoding='utf-8').read()


def seccion(texto, titulo, clave):
    lineas = texto.splitlines()
    idx = [i for i, l in enumerate(lineas) if l.strip() == titulo]
    if len(idx) != 1:
        sys.exit(f'ERROR: en {FUENTES[clave]} el título «{titulo}» aparece {len(idx)} veces. Corrige SECCIONES en este script.')
    nivel = len(titulo) - len(titulo.lstrip('#'))
    fin = len(lineas)
    for j in range(idx[0] + 1, len(lineas)):
        m = re.match(r'^(#+) ', lineas[j])
        if m and len(m.group(1)) <= nivel:
            fin = j
            break
    return '\n'.join(lineas[idx[0]:fin]).strip()


def limpiar(texto):
    texto = re.sub(r'^(#+) \d+\. ', r'\1 ', texto, flags=re.M)            # sin numeración de origen
    texto = re.sub(r'(?: ?\[(?:G|M|D|B|E)(?: [^\]]*)?\])+', '', texto)       # sin marcas de origen [G][M]…
    texto = re.sub(r'^(#+)', lambda m: '#' * min(len(m.group(1)) + 1, 6), texto, flags=re.M)  # un nivel más abajo
    return texto


def version(clave):
    t = leer(clave)
    m = re.search(r'^version:\s*(\S+)', t, re.M)
    return (m.group(1) if m else '—'), hashlib.sha256(t.encode('utf-8')).hexdigest()[:12]


def generar(fecha):
    partes = []
    origen = '\n'.join(f'- `{FUENTES[k]}` · versión {version(k)[0]} · huella {version(k)[1]}' for k in FUENTES)
    partes.append(f"""# Grok Bot · paquete de incorporación

> **Versión {fecha}.** Documento generado; no se edita a mano. Se regenera con `python3 _sistema/agentes/generar_grok_onboarding.py` cuando cambia alguna fuente. Clasificación: profesional general. No contiene credenciales, datos de candidatos ni información personal sensible.
>
> Grok Bot no tiene acceso a la bóveda de Obsidian: las referencias a `AGENTS.md`, `GROK.md` o `_sistema/…` remiten a las secciones incluidas aquí. Si algo de tu memoria contradice este documento, manda este documento.

**Documentos de origen**
{origen}
""")
    for cat, desc in CATEGORIAS:
        bloques = []
        for c, clave, titulo, filtro in SECCIONES:
            if c != cat:
                continue
            s = seccion(leer(clave), titulo, clave)
            if filtro:
                s = filtro(s)
            bloques.append(limpiar(s))
        if cat == 'Procedimiento de traspaso':
            for nombre, clave in PLANTILLAS:
                bloques.append(f'### {nombre}\n```markdown\n{leer(clave).strip()}\n```')
        partes.append(f'## {cat}\n_{desc}_\n\n' + '\n\n'.join(bloques))
    salida = '\n\n'.join(partes).rstrip() + '\n'
    for patron, reemplazo in REEMPLAZOS:
        salida = re.sub(patron, reemplazo, salida, flags=re.M)
    return salida


def sin_fecha(texto):
    return re.sub(r'\*\*Versión \S+\.\*\*', '**Versión X.**', texto)


if __name__ == '__main__':
    hoy = datetime.date.today().isoformat()
    nuevo = generar(hoy)
    if '--check' in sys.argv:
        actual = open(SALIDA, encoding='utf-8').read() if os.path.exists(SALIDA) else ''
        if sin_fecha(actual) == sin_fecha(nuevo):
            print('GROK_ONBOARDING.md está al día.')
            sys.exit(0)
        print('GROK_ONBOARDING.md está DESACTUALIZADO: regenéralo y vuelve a pegarlo en Grok.')
        sys.exit(1)
    open(SALIDA, 'w', encoding='utf-8').write(nuevo)
    print(f'Generado {os.path.relpath(SALIDA, VAULT)} ({len(nuevo.encode("utf-8"))} bytes).')
