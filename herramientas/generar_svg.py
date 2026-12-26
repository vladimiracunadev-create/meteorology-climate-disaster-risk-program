#!/usr/bin/env python3
"""Genera las figuras SVG de assets/ a partir del catálogo real.

Uso:
    python herramientas/generar_svg.py          # escribe assets/*.svg
    python herramientas/generar_svg.py --check  # falla si alguna figura está desactualizada

Solo biblioteca estándar. Las cifras salen de datos/programa.json, curriculo/catalogo.json
y los archivos del repositorio; nunca se escriben a mano. Se evita sum() sobre flotantes
porque su resultado cambió en Python 3.12 y las figuras deben ser idénticas en 3.11 y 3.13.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import glosarios  # noqa: E402

BASE = Path(__file__).resolve().parents[1]
ASSETS = BASE / "assets"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"

BG = "#0b1f33"
BG2 = "#11304d"
INK = "#ffffff"
MUTED = "#cbd5e1"
SKY = "#7dd3fc"
AMBAR = "#fbbf24"

COLOR_ETAPA = {1: "#38bdf8", 2: "#34d399", 3: "#a78bfa", 4: "#fb923c", 5: "#fbbf24", 6: "#f472b6"}


def miles(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def t(x, y, s, size=16, fill=INK, weight=400, anchor="start", extra=""):
    return (f"<text x='{x}' y='{y}' font-size='{size}' font-weight='{weight}' "
            f"fill='{fill}' text-anchor='{anchor}'{extra}>{escape(str(s))}</text>")


def svg(w, h, title, desc, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' "
            f"font-family='{FONT}' role='img' aria-labelledby='t d'>"
            f"<title id='t'>{escape(title)}</title><desc id='d'>{escape(desc)}</desc>"
            f"<defs><linearGradient id='g' x1='0' y1='0' x2='0' y2='1'>"
            f"<stop offset='0' stop-color='{BG2}'/><stop offset='1' stop-color='{BG}'/>"
            f"</linearGradient>"
            f"<marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
            f"<path d='M0 0 L10 5 L0 10 z' fill='{SKY}'/></marker></defs>"
            f"<rect width='{w}' height='{h}' rx='14' fill='url(#g)'/>" + "".join(body) + "</svg>\n")


def flecha(x1, y1, x2, y2):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{SKY}' stroke-width='2.5' marker-end='url(#a)'/>"


def leyenda_etapas(etapas, y, size=13):
    textos = [(e["nombre"], COLOR_ETAPA[e["id"]]) for e in etapas]
    while True:
        anchos = [round(16 + len(s) * size * 0.56 + 18) for s, _ in textos]
        total = 0
        for a in anchos:
            total += a
        if total <= 900 or size <= 9:
            break
        size -= 1
    x = 480 - total // 2
    out = []
    for (s, c), a in zip(textos, anchos):
        out.append(f"<rect x='{x}' y='{y - 10}' width='11' height='11' rx='2' fill='{c}'/>")
        out.append(t(x + 16, y, s, size, MUTED))
        x += a
    return "".join(out)


def tabla_rutas():
    filas = []
    for l in (BASE / "rutas/RUTAS.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("| ") and not l.startswith("| Ruta") and not l.startswith("|---"):
            c = [x.strip() for x in l.strip("|").split("|")]
            filas.append((c[0], c[1]))
    return filas


def expandir(spec):
    out = set()
    for parte in spec.replace("–", "-").split(","):
        parte = parte.strip()
        if "-" in parte:
            a, b = parte.split("-")
            out.update(range(int(a), int(b) + 1))
        elif parte:
            out.add(int(parte))
    return out


def datos():
    programa = json.loads((BASE / "datos/programa.json").read_text(encoding="utf-8"))
    rows = json.loads((BASE / "curriculo/catalogo.json").read_text(encoding="utf-8"))
    etapa_bloque = {b: e["id"] for e in programa["etapas"] for b in e["bloques"]}
    titulo = {b["n"]: b["titulo"] for b in programa["bloques"]}
    terminos, siglas, pares = glosarios.cargar()
    minutos = 0
    for r in rows:
        minutos += r["duracion_min"]
    return dict(
        programa=programa, rows=rows, etapas=programa["etapas"], etapa_bloque=etapa_bloque, titulo=titulo,
        por_bloque=Counter(r["bloque"] for r in rows),
        modulos=len({(r["bloque"], r["modulo"]) for r in rows}),
        mod_bloque=Counter(b for b, _ in {(r["bloque"], r["modulo"]) for r in rows}),
        niveles=Counter(r["nivel"] for r in rows),
        formulas=sum(1 for r in rows if r["tiene_formula"]),
        desarrolladas=sum(1 for r in rows if r["estado"] == "desarrollada"),
        contenidos=sum(len(r["contenidos"]) for r in rows),
        legado=sum(1 for r in rows if r["legado"]),
        horas=round(minutos / 60),
        terminos=miles(len(terminos)),
        glos=dict(terminos=terminos, siglas=siglas, pares=pares),
        labs=len(list((BASE / "laboratorios").glob("L0*.md"))) + len(list((BASE / "laboratorios/avanzados").glob("LAB-*.md"))),
        amenazas=sorted(p.stem for p in (BASE / "emergencias").glob("*.md") if p.stem[0].islower() and not p.stem.startswith("00")),
        rutas=tabla_rutas(),
        simulacros=sum(1 for l in (BASE / "emergencias/SIMULACROS.md").read_text(encoding="utf-8").splitlines() if l.startswith("### Escenario")),
        bib=len(json.loads((BASE / "datos/bibliografia.json").read_text(encoding="utf-8"))),
    )


def portada(d):
    n = len(d["rows"])
    cards = [(miles(n), "clases"), (str(d["modulos"]), "módulos"), (str(len(d["por_bloque"])), "bloques"), (str(len(d["rutas"])), "rutas por rol")]
    body = [
        "<g opacity='.85' transform='translate(-44 -14) scale(.8)'><ellipse cx='120' cy='74' rx='46' ry='26' fill='#334e68'/>"
        "<ellipse cx='150' cy='60' rx='36' ry='30' fill='#486581'/><ellipse cx='92' cy='80' rx='30' ry='20' fill='#486581'/>"
        f"<path d='M128 96 L114 126 L128 126 L118 152 L146 116 L132 116 L142 96 Z' fill='{AMBAR}'/></g>",
        "<g opacity='.85' transform='translate(196 -8) scale(.8)'><path d='M800 70 q20 -22 40 0 t40 0 t40 0' stroke='#38bdf8' stroke-width='4' fill='none'/>"
        "<path d='M800 92 q20 -22 40 0 t40 0 t40 0' stroke='#7dd3fc' stroke-width='4' fill='none'/>"
        "<path d='M800 114 q20 -22 40 0 t40 0 t40 0' stroke='#bae6fd' stroke-width='4' fill='none'/></g>",
        t(480, 62, "Meteorología, Clima y Riesgo de Desastres", 31, weight=700, anchor="middle"),
        t(480, 102, "Programa integral de aprendizaje en español · enfoque Chile e internacional", 19, SKY, anchor="middle"),
        t(480, 132, "Ciencia atmosférica → observación → predicción → gestión del riesgo", 17, MUTED, anchor="middle"),
    ]
    x = 40
    for val, lab in cards:
        body.append(f"<rect x='{x}' y='164' width='208' height='100' rx='12' fill='#fff' fill-opacity='.07' stroke='{SKY}' stroke-opacity='.45'/>")
        body.append(t(x + 104, 216, val, 44, weight=700, anchor="middle"))
        body.append(t(x + 104, 248, lab, 19, MUTED, anchor="middle"))
        x += 222
    acc = 40.0
    for e in d["etapas"]:
        k = 0
        for b in e["bloques"]:
            k += d["por_bloque"][b]
        ww = 880 * k / n
        body.append(f"<rect x='{acc:.1f}' y='292' width='{ww:.1f}' height='16' fill='{COLOR_ETAPA[e['id']]}'/>")
        acc += ww
    body.append(leyenda_etapas(d["etapas"], 338, 12))
    body.append(t(480, 384, f"{miles(d['horas'])} horas estimadas · {d['terminos']} términos de glosario · {d['labs']} laboratorios · "
                  f"{d['simulacros']} simulacros · {len(d['amenazas'])} guías por amenaza · {d['bib']} referencias", 14, MUTED, anchor="middle"))
    body.append(t(480, 412, "Material educativo: no emite pronósticos, alertas ni órdenes de evacuación", 14, AMBAR, 600, "middle"))
    return svg(960, 440, "Meteorología, Clima y Riesgo de Desastres",
               f"Portada: {miles(n)} clases, {d['modulos']} módulos, {len(d['por_bloque'])} bloques y {len(d['rutas'])} rutas por rol.", body)


def mapa_bloques(d):
    top, rowh = 96, 26
    nb = len(d["por_bloque"])
    H = top + nb * rowh + 50
    body = [t(40, 46, f"Mapa de los {nb} bloques", 26, weight=700),
            t(40, 74, "Barra = número de clases; entre paréntesis, módulos. El color indica la etapa.", 15, MUTED)]
    mx = max(d["por_bloque"].values())
    for i in range(1, nb + 1):
        y = top + (i - 1) * rowh
        c = COLOR_ETAPA[d["etapa_bloque"][i]]
        if i % 2:
            body.append(f"<rect x='28' y='{y - 2}' width='904' height='{rowh}' fill='#fff' fill-opacity='.03'/>")
        body.append(f"<rect x='40' y='{y + 3}' width='32' height='18' rx='4' fill='{c}'/>")
        body.append(t(56, y + 17, f"{i:02d}", 12, BG, 700, "middle"))
        body.append(t(84, y + 17, d["titulo"][i], 13))
        bw = 300 * d["por_bloque"][i] / mx
        body.append(f"<rect x='560' y='{y + 5}' width='{bw:.1f}' height='14' rx='3' fill='{c}' fill-opacity='.85'/>")
        body.append(t(round(568 + bw, 1), y + 17, f"{d['por_bloque'][i]} ({d['mod_bloque'][i]})", 12, MUTED, 600))
    body.append(leyenda_etapas(d["etapas"], H - 20, 12))
    return svg(960, H, "Mapa de bloques", "Bloques del programa con su número de clases, módulos y etapa.", body)


def caja(x, y, w, h, color, titulo, sub, num):
    out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{color}' stroke-width='2'/>",
           f"<circle cx='{x + 20}' cy='{y + 20}' r='12' fill='{color}'/>", t(x + 20, y + 25, num, 12, BG, 700, "middle"),
           t(x + w // 2, y + h // 2 + 2, titulo, 15, INK, 700, "middle")]
    for k, linea in enumerate(sub.split("\n")):
        out.append(t(x + w // 2, y + h // 2 + 22 + k * 16, linea, 12, MUTED, anchor="middle"))
    return "".join(out)


def ciclo_clase(d):
    pasos = [("Pregunta", "y objetivos\nobservables"), ("Conceptos", "definiciones\nclave"), ("Desarrollo", "mecanismo,\nsupuestos, límites"),
             ("Fórmula", "y esquema\ncausal"), ("Ejemplo", "resuelto\npaso a paso"), ("Práctica", "segura con\nproducto"),
             ("Ejercicios", "3 niveles con\nsolución"), ("Fuentes", "verificables\ny cierre")]
    colores = ["#38bdf8", "#34d399", "#a78bfa", "#fb923c", "#fbbf24", "#f472b6", "#38bdf8", "#34d399"]
    n = len(d["rows"])
    body = [t(40, 46, "Cómo está construida cada clase", 26, weight=700),
            t(40, 74, "Estándar de clase desarrollada: ocho componentes; se aprueba con 70/100 y ninguna falla crítica de seguridad.", 15, MUTED)]
    w, h, gap, y = 98, 112, 13, 104
    for i, (tit, sub) in enumerate(pasos):
        x = 40 + i * (w + gap)
        body.append(caja(x, y, w, h, colores[i], tit, sub, i + 1))
        if i < len(pasos) - 1:
            body.append(flecha(x + w + 1, y + h // 2, x + w + gap - 1, y + h // 2))
    nv = d["niveles"]
    body.append(t(480, y + h + 44, f"Nivel inicial {nv['inicial']} · intermedio {nv['intermedio']} · avanzado {nv['avanzado']} · "
                  f"{miles(d['contenidos'])} contenidos específicos definidos", 14, INK, 600, "middle"))
    body.append(t(480, y + h + 70, f"Plan de {miles(n)} clases: {d['desarrolladas']} desarrolladas con el estándar completo; el resto con ficha de plan pendiente de redacción.", 13, MUTED, anchor="middle"))
    return svg(960, 320, "Ciclo de cada clase", "Secuencia de ocho componentes del estándar de clase.", body)


def caja_simple(x, y, w, h, color, titulo, sub):
    out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{color}' stroke-width='2'/>",
           t(x + w // 2, y + h // 2 - 2, titulo, 16, INK, 700, "middle")]
    for k, linea in enumerate(sub.split("\n")):
        out.append(t(x + w // 2, y + h // 2 + 18 + k * 16, linea, 12, MUTED, anchor="middle"))
    return "".join(out)


def riesgo(d):
    body = [t(40, 46, "Del fenómeno a la protección de las personas", 26, weight=700),
            t(40, 74, "Marco conceptual de la etapa «Riesgo y protección» (bloques 21 a 26).", 15, MUTED)]
    body.append(caja_simple(40, 100, 200, 84, "#38bdf8", "Amenaza", "lluvia intensa, calor,\nmarejada, ceniza…"))
    body.append(caja_simple(40, 200, 200, 84, "#34d399", "Exposición", "personas, viviendas,\nservicios en el lugar"))
    body.append(caja_simple(40, 300, 200, 84, "#a78bfa", "Vulnerabilidad", "susceptibilidad y\ncapacidad de respuesta"))
    for y in (142, 242, 342):
        body.append(flecha(242, y, 318, 242))
    body.append(caja_simple(322, 196, 160, 92, AMBAR, "Riesgo", "se gestiona antes\nde que ocurra"))
    body.append(flecha(484, 242, 548, 242))
    pilares = [("1 · Conocimiento del riesgo", "#38bdf8"), ("2 · Vigilancia y pronóstico", "#34d399"),
               ("3 · Difusión y comunicación", "#a78bfa"), ("4 · Preparación y respuesta", AMBAR)]
    body.append(t(740, 108, "Cuatro pilares · Alertas Tempranas para Todos (OMM)", 14, SKY, 600, "middle"))
    for i, (p, c) in enumerate(pilares):
        y = 122 + i * 66
        body.append(f"<rect x='552' y='{y}' width='376' height='54' rx='10' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(t(740, y + 33, p, 16, INK, 700, "middle"))
    body.append(t(480, 420, "Las alertas y órdenes reales las emiten SENAPRED, DMC, SHOA, SERNAGEOMIN u otra autoridad competente.", 14, AMBAR, 600, "middle"))
    return svg(960, 446, "Cadena del riesgo", "Amenaza, exposición y vulnerabilidad forman el riesgo; cuatro pilares de alerta temprana.", body)


def rutas(d):
    filas = d["rutas"]
    nb = len(d["por_bloque"])
    top, rh = 104, 30
    H = top + len(filas) * rh + 50
    body = [t(40, 46, f"{len(filas)} rutas por rol", 26, weight=700),
            t(40, 74, f"Itinerarios no habilitantes: cada casilla marca un bloque prioritario (01–{nb:02d}).", 15, MUTED)]
    gx, cw = 318, 22
    for b in range(1, nb + 1):
        body.append(t(gx + (b - 1) * cw + cw // 2, top - 8, f"{b:02d}", 10, COLOR_ETAPA[d["etapa_bloque"][b]], 700, "middle"))
    for i, (nombre, spec) in enumerate(filas):
        y = top + i * rh
        if i % 2 == 0:
            body.append(f"<rect x='28' y='{y}' width='904' height='{rh}' fill='#fff' fill-opacity='.03'/>")
        body.append(t(40, y + 20, nombre, 13))
        sel = expandir(spec)
        for b in range(1, nb + 1):
            x = gx + (b - 1) * cw + 2
            if b in sel:
                body.append(f"<rect x='{x}' y='{y + 6}' width='{cw - 4}' height='{rh - 12}' rx='4' fill='{COLOR_ETAPA[d['etapa_bloque'][b]]}'/>")
            else:
                body.append(f"<rect x='{x}' y='{y + 6}' width='{cw - 4}' height='{rh - 12}' rx='4' fill='#fff' fill-opacity='.06'/>")
    body.append(leyenda_etapas(d["etapas"], H - 20, 12))
    return svg(960, H, "Rutas por rol", "Matriz de rutas por rol y bloques prioritarios.", body)


def estado(d):
    n = len(d["rows"])
    nv = d["niveles"]
    body = [t(40, 46, "Estado honesto del programa", 26, weight=700),
            t(40, 74, "Lo que hay, lo que no es y lo que falta antes de una versión estable.", 15, MUTED)]
    acc = 40.0
    for k, c in (("inicial", "#38bdf8"), ("intermedio", "#a78bfa"), ("avanzado", "#f472b6")):
        ww = 880 * nv[k] / n
        body.append(f"<rect x='{acc:.1f}' y='96' width='{ww:.1f}' height='34' fill='{c}'/>")
        etiqueta = f"{nv[k]} clases de nivel {k}" if ww > 230 else f"{nv[k]} {k}"
        if ww > 70:
            body.append(t(round(acc + ww / 2, 1), 119, etiqueta, 14, BG, 700, "middle"))
        acc += ww
    cols = [
        ("✓ Hay", "#34d399", [f"plan de {miles(n)} clases en {d['modulos']} módulos", f"{miles(d['contenidos'])} contenidos específicos", f"glosario de {d['terminos']} términos",
                             "950 clases previas integradas", "validación automática en CI"]),
        ("✗ No es", "#f87171", ["un servicio de pronóstico", "un emisor de alertas", "una titulación acreditada",
                                "una habilitación profesional", "un sustituto de la autoridad"]),
        ("… Falta", "#fbbf24", [f"redactar {miles(n - d['desarrolladas'])} clases", "revisión experta por bloque", "laboratorios con datos reales",
                                "auditoría de enlaces oficiales", "versión accesible y PDF"]),
    ]
    for i, (tit, c, items) in enumerate(cols):
        x = 40 + i * 300
        body.append(f"<rect x='{x}' y='152' width='280' height='222' rx='12' fill='#fff' fill-opacity='.06' stroke='{c}' stroke-width='2'/>")
        body.append(t(x + 20, 184, tit, 19, c, 700))
        for k, it in enumerate(items):
            body.append(t(x + 20, 216 + k * 32, "• " + it, 14, MUTED))
    body.append(t(480, 402, "Plan elaborado con asistencia de IA y validado estructuralmente; pendiente de aprobación y revisión científica humana.", 13, AMBAR, 600, "middle"))
    return svg(960, 424, "Estado del programa", "Composición por nivel y estado de desarrollo.", body)


def arquitectura(d):
    carpetas = [
        ("datos/", "programa, clases y\nbibliografía (fuente)", "#38bdf8"),
        ("curriculo/", f"{miles(len(d['rows']))} clases generadas\n+ índice y catálogo", "#34d399"),
        ("docs/", "programa, guías,\nglosario y FAQ", "#a78bfa"),
        ("rutas/", f"{len(d['rutas'])} itinerarios\npor rol", "#fb923c"),
        ("laboratorios/", f"{d['labs']} prácticas\nintegradoras", "#34d399"),
        ("emergencias/", f"{len(d['amenazas'])} guías por amenaza\n+ {d['simulacros']} simulacros", "#fbbf24"),
        ("herramientas/", "constructor, validadores\ny pruebas (stdlib)", "#f472b6"),
        ("auditoria/", "edición 950 archivada\ny SHA-256 de originales", "#f87171"),
    ]
    body = [t(40, 46, "Arquitectura del repositorio", 26, weight=700),
            t(40, 74, "Los datos en JSON son la fuente de verdad; el Markdown y las figuras se generan y se validan en CI.", 15, MUTED)]
    w, h = 205, 92
    for i, (nom, sub, c) in enumerate(carpetas):
        x = 40 + (i % 4) * (w + 20)
        y = 100 + (i // 4) * (h + 22)
        body.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(t(x + 16, y + 30, nom, 16, c, 700, extra=" font-family='Consolas, monospace'"))
        for k, linea in enumerate(sub.split("\n")):
            body.append(t(x + 16, y + 56 + k * 18, linea, 13, MUTED))
    pasos = [("datos/*.json", "#38bdf8"), ("construir.py", "#34d399"), ("validar_curriculo.py", "#a78bfa"),
             ("generar_svg.py", "#fbbf24"), ("CI verde en main", "#34d399")]
    anchos = [round(len(p) * 7.4 + 26) for p, _ in pasos]
    total = 0
    for a in anchos:
        total += a
    gap = (880 - total) // (len(pasos) - 1)
    x, y = 40, 344
    for i, (p, c) in enumerate(pasos):
        ww = anchos[i]
        body.append(f"<rect x='{x}' y='{y}' width='{ww}' height='40' rx='20' fill='{c}' fill-opacity='.18' stroke='{c}'/>")
        body.append(t(x + ww // 2, y + 25, p, 12, INK, 600, "middle", " font-family='Consolas, monospace'"))
        if i < len(pasos) - 1:
            body.append(flecha(x + ww + 3, y + 20, x + ww + gap - 3, y + 20))
        x += ww + gap
    return svg(960, 410, "Arquitectura del repositorio", "Carpetas principales y flujo de construcción y validación.", body)


def amenazas(d):
    nombres = {
        "aluvion": ("Aluvión", "#a16207"), "calor-extremo": ("Calor extremo", "#f97316"), "frio-nieve": ("Frío y nieve", "#7dd3fc"),
        "incendios-forestales": ("Incendios forestales", "#ef4444"), "inundacion": ("Inundación", "#38bdf8"), "marejadas": ("Marejadas", "#0ea5e9"),
        "sequias": ("Sequías", "#eab308"), "tormenta-electrica": ("Tormenta eléctrica", "#facc15"), "tormenta-polvo": ("Tormenta de polvo", "#d6a46b"),
        "tsunami": ("Tsunami", "#2563eb"), "vientos-tornados": ("Vientos y tornados", "#94a3b8"), "volcan-ceniza": ("Volcán y ceniza", "#a8a29e"),
    }
    body = [t(40, 46, f"{len(d['amenazas'])} guías por amenaza", 26, weight=700),
            t(40, 74, "Preparación y conducta segura con enlace a la fuente oficial de cada protocolo.", 15, MUTED)]
    w, h = 205, 64
    for i, a in enumerate(d["amenazas"]):
        nom, c = nombres.get(a, (a, SKY))
        x = 40 + (i % 4) * (w + 20)
        y = 100 + (i // 4) * (h + 16)
        body.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(f"<rect x='{x}' y='{y}' width='10' height='{h}' rx='5' fill='{c}'/>")
        body.append(t(x + 26, y + 38, nom, 16, INK, 700))
    y = 100 + ((len(d["amenazas"]) + 3) // 4) * (h + 16) + 16
    body.append(t(480, y, "Ante señales naturales de tsunami (sismo fuerte que impide mantenerse en pie): evacuar sin esperar mensaje.", 14, AMBAR, 600, "middle"))
    return svg(960, y + 30, "Guías por amenaza", "Amenazas con guía de preparación en el repositorio.", body)


def figura_glosarios(d):
    g = d["glos"]
    ts = g["terminos"]
    magn = sum(1 for x in ts if x.get("unidad") or x.get("simbolo"))
    conf = sum(1 for x in ts if x.get("confundir"))
    falsos = sum(1 for x in ts if x.get("falso_amigo"))
    inst = sum(1 for x in g["siglas"] if x["ambito"] in ("institución chilena", "organismo internacional"))
    tarjetas = [
        ("Glosario simple", "lenguaje cotidiano", len(ts), "#38bdf8"),
        ("Glosario técnico", "definición, inglés y clases", len(ts), "#34d399"),
        ("Magnitudes y unidades", "símbolo y unidad SI", magn, "#a78bfa"),
        ("Frente a frente", "pares que se confunden", len(g["pares"]), "#fb923c"),
        ("Se suelen confundir", "con qué no confundir", conf, "#fbbf24"),
        ("Inglés – español", f"{falsos} falsos amigos", len(ts), "#f472b6"),
        ("Siglas", "instituciones, técnicas, códigos", len(g["siglas"]), "#38bdf8"),
        ("Instituciones", "Chile y organismos", inst, "#34d399"),
    ]
    body = [t(40, 46, "Los glosarios del programa", 26, weight=700),
            t(40, 74, f"{miles(len(ts))} términos con versión simple y técnica, enlazados a sus bloques y clases.", 15, MUTED)]
    w, h = 205, 92
    for i, (tit, sub, n, c) in enumerate(tarjetas):
        x = 40 + (i % 4) * (w + 20)
        y = 100 + (i // 4) * (h + 18)
        body.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(t(x + 18, y + 40, miles(n), 28, c, 700))
        body.append(t(x + 18, y + 64, tit, 15, INK, 700))
        body.append(t(x + 18, y + 82, sub, 12, MUTED))
    y0 = 100 + 2 * (h + 18) + 14
    body.append(t(40, y0 + 4, "Términos por etapa", 15, INK, 700))
    por_etapa = Counter()
    for x in ts:
        por_etapa[d["etapa_bloque"][min(x["bloques"])]] += 1
    total = len(ts) or 1
    acc = 40
    anchos = {}
    for e in d["etapas"]:
        anchos[e["id"]] = round(880 * por_etapa[e["id"]] / total)
    for e in d["etapas"]:
        ww = anchos[e["id"]]
        body.append(f"<rect x='{acc}' y='{y0 + 16}' width='{ww}' height='28' fill='{COLOR_ETAPA[e['id']]}'/>")
        if ww > 50:
            body.append(t(acc + ww // 2, y0 + 35, str(por_etapa[e["id"]]), 13, BG, 700, "middle"))
        acc += ww
    body.append(leyenda_etapas(d["etapas"], y0 + 70, 12))
    return svg(960, y0 + 92, "Glosarios", "Familia de glosarios del programa y número de entradas.", body)


FIGURAS = {
    "portada.svg": portada, "mapa-bloques.svg": mapa_bloques, "ciclo-clase.svg": ciclo_clase,
    "cadena-riesgo.svg": riesgo, "rutas.svg": rutas, "estado.svg": estado,
    "arquitectura.svg": arquitectura, "amenazas.svg": amenazas, "glosarios.svg": figura_glosarios,
}


def main(argv):
    check = "--check" in argv
    d = datos()
    ASSETS.mkdir(exist_ok=True)
    viejas = []
    for nombre, fn in FIGURAS.items():
        contenido = fn(d)
        ruta = ASSETS / nombre
        if check:
            if not ruta.exists() or ruta.read_text(encoding="utf-8") != contenido:
                viejas.append(nombre)
        else:
            ruta.write_text(contenido, encoding="utf-8")
    if viejas:
        print("Figuras desactualizadas (ejecuta herramientas/generar_svg.py):", ", ".join(viejas))
        return 1
    print(("OK: figuras al día: " if check else "Escritas: ") + ", ".join(FIGURAS))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
