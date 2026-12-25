#!/usr/bin/env python3
"""Genera las figuras SVG de assets/ a partir del catálogo real.

Uso:
    python herramientas/generar_svg.py          # escribe assets/*.svg
    python herramientas/generar_svg.py --check  # falla si alguna figura está desactualizada

Solo biblioteca estándar. Las cifras salen de curriculo/catalogo.json y de los
archivos del repositorio, nunca se escriben a mano.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

BASE = Path(__file__).resolve().parents[1]
ASSETS = BASE / "assets"
FONT = "Segoe UI, Helvetica, Arial, sans-serif"

BG = "#0b1f33"
BG2 = "#11304d"
INK = "#ffffff"
MUTED = "#cbd5e1"
SKY = "#7dd3fc"

NIVELES = {
    "Fundamentos": "#38bdf8",
    "Observación y análisis": "#34d399",
    "Predicción y modelos": "#a78bfa",
    "Riesgos y protección": "#fbbf24",
    "Investigación aplicada": "#f472b6",
}

BLOQUES = [
    "Introducción a la meteorología y ciencias de la Tierra",
    "Matemáticas aplicadas a la atmósfera",
    "Física, energía y termodinámica",
    "Composición y estructura atmosférica",
    "Humedad, nubes y precipitaciones",
    "Vientos y dinámica atmosférica",
    "Instrumentos y observación meteorológica",
    "Satélites, radares y teledetección",
    "Meteorología sinóptica y sistemas frontales",
    "Oceanografía y climatología",
    "Estadística, datos y programación científica",
    "Modelos numéricos de predicción",
    "Inteligencia artificial aplicada a meteorología",
    "Fenómenos meteorológicos extremos",
    "Hidrometeorología, inundaciones y aluviones",
    "Incendios forestales, sequías y calor extremo",
    "Catástrofes multiamenaza y efectos en cadena",
    "Sistemas de alerta temprana y respuesta",
    "Gestión territorial, resiliencia y recuperación",
    "Investigación y proyecto integrador profesional",
]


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
            f"</linearGradient></defs>"
            f"<rect width='{w}' height='{h}' rx='14' fill='url(#g)'/>" + "".join(body) + "</svg>\n")


def datos():
    rows = json.loads((BASE / "curriculo/catalogo.json").read_text(encoding="utf-8"))
    por_bloque = Counter(r["bloque"] for r in rows)
    nivel_bloque = {r["bloque"]: r["nivel"] for r in rows}
    procedencia = Counter(r["procedencia"] for r in rows)
    practicas = Counter(r["tipo_practica"] for r in rows)
    labs = len(list((BASE / "laboratorios").glob("L0*.md"))) + len(list((BASE / "laboratorios/avanzados").glob("LAB-*.md")))
    amenazas = sorted(p.stem for p in (BASE / "emergencias").glob("*.md")
                      if p.stem[0].islower() and not p.stem.startswith("00"))
    rutas = sum(1 for l in (BASE / "rutas/RUTAS_950.md").read_text(encoding="utf-8").splitlines()
                if l.startswith("| ") and not l.startswith("| Ruta") and not l.startswith("|---"))
    simulacros = sum(1 for l in (BASE / "emergencias/SIMULACROS_950.md").read_text(encoding="utf-8").splitlines()
                     if l.startswith("### Escenario"))
    return dict(rows=rows, por_bloque=por_bloque, nivel_bloque=nivel_bloque, procedencia=procedencia,
                practicas=practicas, labs=labs, amenazas=amenazas, rutas=rutas, simulacros=simulacros)


def portada(d):
    n = len(d["rows"])
    cards = [(miles(n), "clases"), (str(len(d["por_bloque"])), "bloques"),
             (str(d["labs"]), "laboratorios"), (str(d["rutas"]), "rutas por rol")]
    body = [
        # nube y rayo estilizados
        "<g opacity='.85' transform='translate(-44 -14) scale(.8)'><ellipse cx='120' cy='74' rx='46' ry='26' fill='#334e68'/>"
        "<ellipse cx='150' cy='60' rx='36' ry='30' fill='#486581'/>"
        "<ellipse cx='92' cy='80' rx='30' ry='20' fill='#486581'/>"
        f"<path d='M128 96 L114 126 L128 126 L118 152 L146 116 L132 116 L142 96 Z' fill='{NIVELES['Riesgos y protección']}'/></g>",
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
    # barra de niveles
    total = n
    x0, w = 40, 880
    acc = 0
    cnt = Counter(r["nivel"] for r in d["rows"])
    for nivel, color in NIVELES.items():
        ww = w * cnt[nivel] / total
        body.append(f"<rect x='{x0 + acc:.1f}' y='292' width='{ww:.1f}' height='16' fill='{color}'/>")
        acc += ww
    body.append(f"<rect x='40' y='292' width='880' height='16' rx='3' fill='none' stroke='{BG}' stroke-width='0'/>")
    etiquetas = [(nv, c) for nv, c in NIVELES.items()]
    anchos = [round(16 + len(e) * 7.0 + 24) for e, _ in etiquetas]  # enteros: sum() de floats varía entre versiones
    lx = 480 - sum(anchos) / 2
    for (e, color), aw in zip(etiquetas, anchos):
        body.append(f"<rect x='{lx:.1f}' y='327' width='11' height='11' rx='2' fill='{color}'/>")
        body.append(t(round(lx + 16, 1), 337, e, 13, MUTED))
        lx += aw
    body.append(t(480, 384, f"{d['procedencia']['original_400']} fichas originales con huella SHA-256 · "
                  f"{d['procedencia']['ampliacion_550']} de ampliación · {d['simulacros']} simulacros de mesa · "
                  f"{len(d['amenazas'])} guías por amenaza", 15, MUTED, anchor="middle"))
    body.append(t(480, 412, "Material educativo: no emite pronósticos, alertas ni órdenes de evacuación", 14,
                  NIVELES["Riesgos y protección"], 600, "middle"))
    return svg(960, 440, "Meteorología, Clima y Riesgo de Desastres",
               f"Portada: {miles(n)} clases, 20 bloques, {d['labs']} laboratorios y {d['rutas']} rutas por rol.", body)


def mapa_bloques(d):
    W, top, rowh = 960, 96, 30
    H = top + 20 * rowh + 40
    body = [t(40, 46, "Mapa de los 20 bloques", 26, weight=700),
            t(40, 74, "Longitud de barra = número de clases. El color indica el nivel de progresión.", 15, MUTED)]
    mx = max(d["por_bloque"].values())
    for i, nombre in enumerate(BLOQUES, start=1):
        y = top + (i - 1) * rowh
        color = NIVELES[d["nivel_bloque"][i]]
        n = d["por_bloque"][i]
        if i % 2:
            body.append(f"<rect x='28' y='{y - 2}' width='904' height='{rowh}' fill='#fff' fill-opacity='.03'/>")
        body.append(f"<rect x='40' y='{y + 4}' width='34' height='20' rx='4' fill='{color}'/>")
        body.append(t(57, y + 19, f"{i:02d}", 13, BG, 700, "middle"))
        body.append(t(86, y + 19, nombre, 14))
        bw = 330 * n / mx
        body.append(f"<rect x='540' y='{y + 6}' width='{bw:.1f}' height='16' rx='3' fill='{color}' fill-opacity='.85'/>")
        body.append(t(548 + bw, y + 19, n, 13, MUTED, 600))
    y = H - 22
    lx = 40
    for nivel, color in NIVELES.items():
        body.append(f"<rect x='{lx}' y='{y - 11}' width='12' height='12' rx='2' fill='{color}'/>")
        body.append(t(lx + 18, y, nivel, 13, MUTED))
        lx += 18 + len(nivel) * 7.2 + 26
    return svg(W, H, "Mapa de bloques", "Los 20 bloques del programa con su número de clases y nivel.", body)


def caja(x, y, w, h, color, titulo, sub=None, num=None):
    out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{color}' stroke-width='2'/>"]
    if num is not None:
        out.append(f"<circle cx='{x + 22}' cy='{y + 22}' r='13' fill='{color}'/>")
        out.append(t(x + 22, y + 27, num, 13, BG, 700, "middle"))
    out.append(t(x + w / 2, y + (h / 2 if sub is None else h / 2 - 4) + 6, titulo, 16, INK, 700, "middle"))
    if sub:
        for k, linea in enumerate(sub.split("\n")):
            out.append(t(x + w / 2, y + h / 2 + 20 + k * 17, linea, 12, MUTED, anchor="middle"))
    return "".join(out)


def flecha(x1, y1, x2, y2, color=SKY):
    return (f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='2.5' marker-end='url(#a)'/>")


MARCA = (f"<defs><marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
         f"<path d='M0 0 L10 5 L0 10 z' fill='{SKY}'/></marker></defs>")


def ciclo_clase(d):
    pasos = [
        ("Pregunta", "qué se quiere\nentender"),
        ("Objetivos", "4 verificables"),
        ("Desarrollo", "concepto,\nmecanismo, límites"),
        ("Laboratorio", "datos con licencia\no sintéticos"),
        ("Evaluación", "rúbrica de\n100 puntos"),
        ("Riesgo", "conducta\nresponsable"),
        ("Fuentes", "autor · versión\nfecha · URL"),
    ]
    colores = list(NIVELES.values()) + ["#38bdf8", "#34d399"]
    body = [MARCA, t(40, 46, "Cómo está construida cada clase", 26, weight=700),
            t(40, 74, "Las 950 fichas siguen la misma secuencia; se aprueba con 70/100 y evidencia trazable.", 15, MUTED)]
    w, h, gap, y = 118, 110, 14, 110
    for i, (tit, sub) in enumerate(pasos):
        x = 40 + i * (w + gap)
        body.append(caja(x, y, w, h, colores[i], tit, sub, i + 1))
        if i < len(pasos) - 1:
            body.append(flecha(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2))
    body.append(f"<path d='M{40 + 6 * (w + gap) + w / 2} {y + h + 4} v28 H{40 + w / 2} v-24' stroke='{SKY}' "
                f"stroke-width='2' stroke-dasharray='6 5' fill='none' marker-end='url(#a)'/>")
    body.append(t(480, y + h + 52, "Se reitera: lo aprendido alimenta la pregunta de la clase siguiente (prerrequisitos explícitos)", 14, MUTED, anchor="middle"))
    bonitos = {"cartografica": "cartográfica", "comunicacion": "comunicación", "diagnostico": "diagnóstico"}
    tipos = " · ".join(f"{bonitos.get(k, k)} {v}" for k, v in sorted(d["practicas"].items()))
    body.append(t(480, y + h + 90, "8 tipos de práctica repartidos en el catálogo:", 14, INK, 600, "middle"))
    body.append(t(480, y + h + 112, tipos, 13, MUTED, anchor="middle"))
    return svg(960, 350, "Ciclo de cada clase", "Secuencia de siete pasos que sigue cada ficha de clase.", body)


def riesgo(d):
    body = [MARCA, t(40, 46, "Del fenómeno a la protección de las personas", 26, weight=700),
            t(40, 74, "Marco conceptual que recorre los bloques 14 a 19.", 15, MUTED)]
    am = NIVELES["Riesgos y protección"]
    body.append(caja(40, 100, 200, 84, "#38bdf8", "Amenaza", "lluvia intensa, calor,\nmarejada, ceniza…"))
    body.append(caja(40, 200, 200, 84, "#34d399", "Exposición", "personas, viviendas,\nservicios en el lugar"))
    body.append(caja(40, 300, 200, 84, "#a78bfa", "Vulnerabilidad", "susceptibilidad y\ncapacidad de respuesta"))
    for y in (142, 242, 342):
        body.append(flecha(242, y, 318, 242))
    body.append(caja(322, 196, 160, 92, am, "Riesgo", "se gestiona antes\nde que ocurra"))
    body.append(flecha(484, 242, 548, 242))
    pilares = [("1 · Conocimiento del riesgo", "#38bdf8"), ("2 · Vigilancia y pronóstico", "#34d399"),
               ("3 · Difusión y comunicación", "#a78bfa"), ("4 · Preparación y respuesta", am)]
    body.append(t(740, 108, "Cuatro pilares · Alertas Tempranas para Todos (OMM)", 14, SKY, 600, "middle"))
    for i, (p, c) in enumerate(pilares):
        y = 122 + i * 66
        body.append(f"<rect x='552' y='{y}' width='376' height='54' rx='10' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(t(740, y + 33, p, 16, INK, 700, "middle"))
    body.append(t(480, 420, "Las alertas y órdenes reales las emiten SENAPRED, DMC, SHOA, SERNAGEOMIN u otra autoridad competente.", 14, am, 600, "middle"))
    return svg(960, 446, "Cadena del riesgo", "Amenaza, exposición y vulnerabilidad forman el riesgo; cuatro pilares de alerta temprana.", body)


def rutas(d):
    filas = []
    for l in (BASE / "rutas/RUTAS_950.md").read_text(encoding="utf-8").splitlines():
        if l.startswith("| ") and not l.startswith("| Ruta") and not l.startswith("|---"):
            c = [x.strip() for x in l.strip("|").split("|")]
            filas.append((c[0], c[1]))
    W, top, rh = 960, 100, 34
    H = top + len(filas) * rh + 30
    body = [t(40, 46, f"{len(filas)} rutas por rol", 26, weight=700),
            t(40, 74, "Itinerarios de estudio no habilitantes: cada casilla marca un bloque prioritario (01–20).", 15, MUTED)]
    gx = 380
    cw = 27
    for b in range(1, 21):
        color = NIVELES[d["nivel_bloque"][b]]
        body.append(t(gx + (b - 1) * cw + cw / 2, top - 6, f"{b:02d}", 11, color, 700, "middle"))

    def expand(spec):
        out = set()
        for parte in spec.replace("–", "-").split(","):
            parte = parte.strip()
            if "-" in parte:
                a, b = parte.split("-")
                out.update(range(int(a), int(b) + 1))
            elif parte:
                out.add(int(parte))
        return out

    for i, (nombre, spec) in enumerate(filas):
        y = top + i * rh
        if i % 2 == 0:
            body.append(f"<rect x='28' y='{y}' width='904' height='{rh}' fill='#fff' fill-opacity='.03'/>")
        body.append(t(40, y + 22, nombre, 14))
        sel = expand(spec)
        for b in range(1, 21):
            x = gx + (b - 1) * cw + 3
            if b in sel:
                body.append(f"<rect x='{x}' y='{y + 7}' width='{cw - 6}' height='{rh - 14}' rx='4' fill='{NIVELES[d['nivel_bloque'][b]]}'/>")
            else:
                body.append(f"<rect x='{x}' y='{y + 7}' width='{cw - 6}' height='{rh - 14}' rx='4' fill='#fff' fill-opacity='.06'/>")
    return svg(W, H, "Rutas por rol", "Matriz de rutas por rol y bloques prioritarios.", body)


def estado(d):
    o, a = d["procedencia"]["original_400"], d["procedencia"]["ampliacion_550"]
    n = o + a
    body = [t(40, 46, "Estado honesto del programa", 26, weight=700),
            t(40, 74, "Lo que hay, lo que no hay y lo que falta antes de una versión estable.", 15, MUTED)]
    w = 880 * o / n
    body.append(f"<rect x='40' y='96' width='{w:.1f}' height='34' rx='6' fill='#38bdf8'/>")
    body.append(f"<rect x='{40 + w:.1f}' y='96' width='{880 - w:.1f}' height='34' rx='6' fill='#a78bfa'/>")
    body.append(t(40 + w / 2, 119, f"{o} fichas originales (huella SHA-256)", 15, BG, 700, "middle"))
    body.append(t(40 + w + (880 - w) / 2, 119, f"{a} fichas de ampliación", 15, BG, 700, "middle"))
    cols = [
        ("✓ Hay", "#34d399", [f"{miles(n)} guías de clase estructuradas", "catálogo CSV/JSON verificable",
                              f"{d['labs']} laboratorios · {d['simulacros']} simulacros", "validación automática en CI"]),
        ("✗ No es", "#f87171", ["un servicio de pronóstico", "un emisor de alertas", "una titulación acreditada",
                                "950 manuales desarrollados"]),
        ("… Falta", "#fbbf24", ["revisión experta por bloque", "ecuaciones y problemas resueltos",
                                "pruebas con datos históricos", "auditoría de enlaces oficiales"]),
    ]
    for i, (tit, c, items) in enumerate(cols):
        x = 40 + i * 300
        body.append(f"<rect x='{x}' y='152' width='280' height='196' rx='12' fill='#fff' fill-opacity='.06' stroke='{c}' stroke-width='2'/>")
        body.append(t(x + 20, 184, tit, 19, c, 700))
        for k, it in enumerate(items):
            body.append(t(x + 20, 218 + k * 32, "• " + it, 14, MUTED))
    return svg(960, 372, "Estado del programa", "Composición del catálogo y estado de desarrollo.", body)


def arquitectura(d):
    carpetas = [
        ("curriculo/", "950 fichas en 20 bloques\n+ catálogo CSV/JSON", "#38bdf8"),
        ("laboratorios/", f"{d['labs']} prácticas con\ndatos sintéticos", "#34d399"),
        ("emergencias/", f"{len(d['amenazas'])} guías por amenaza\n+ {d['simulacros']} simulacros", "#fbbf24"),
        ("rutas/", f"{d['rutas']} itinerarios\npor rol", "#a78bfa"),
        ("evaluaciones/", "rúbrica 100 pts\n+ matriz OMM", "#f472b6"),
        ("fuentes/", "fuentes oficiales\ny referencias", "#7dd3fc"),
        ("herramientas/", "validadores, scripts\ny pruebas (stdlib)", "#34d399"),
        ("auditoria/", "línea base 400 y\nmanifiesto SHA-256", "#f87171"),
    ]
    body = [MARCA, t(40, 46, "Arquitectura del repositorio", 26, weight=700),
            t(40, 74, "Contenido en Markdown, datos en CSV/JSON y control automático con Python estándar.", 15, MUTED)]
    w, h = 205, 92
    for i, (nom, sub, c) in enumerate(carpetas):
        x = 40 + (i % 4) * (w + 20)
        y = 100 + (i // 4) * (h + 22)
        body.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='#fff' fill-opacity='.07' stroke='{c}' stroke-width='2'/>")
        body.append(t(x + 16, y + 30, nom, 16, c, 700, extra=" font-family='Consolas, monospace'"))
        for k, linea in enumerate(sub.split("\n")):
            body.append(t(x + 16, y + 56 + k * 18, linea, 13, MUTED))
    y = 344
    pasos = [("catalogo.json", "#38bdf8"), ("validar_curriculo.py", "#34d399"), ("unittest", "#a78bfa"),
             ("validar_documentacion.py", "#fbbf24"), ("CI verde en main", "#34d399")]
    anchos = [round(len(p) * 7.4 + 26) for p, _ in pasos]
    gap = (880 - sum(anchos)) // (len(pasos) - 1)
    x = 40
    for i, (p, c) in enumerate(pasos):
        ww = anchos[i]
        body.append(f"<rect x='{x:.1f}' y='{y}' width='{ww:.1f}' height='40' rx='20' fill='{c}' fill-opacity='.18' stroke='{c}'/>")
        body.append(t(round(x + ww / 2, 1), y + 25, p, 12, INK, 600, "middle", " font-family='Consolas, monospace'"))
        if i < len(pasos) - 1:
            body.append(flecha(round(x + ww + 3, 1), y + 20, round(x + ww + gap - 3, 1), y + 20))
        x += ww + gap
    return svg(960, 410, "Arquitectura del repositorio", "Carpetas principales y flujo de validación.", body)


def amenazas(d):
    nombres = {
        "aluvion": ("Aluvión", "#a16207"), "calor-extremo": ("Calor extremo", "#f97316"),
        "frio-nieve": ("Frío y nieve", "#7dd3fc"), "incendios-forestales": ("Incendios forestales", "#ef4444"),
        "inundacion": ("Inundación", "#38bdf8"), "marejadas": ("Marejadas", "#0ea5e9"),
        "sequias": ("Sequías", "#eab308"), "tormenta-electrica": ("Tormenta eléctrica", "#facc15"),
        "tormenta-polvo": ("Tormenta de polvo", "#d6a46b"), "tsunami": ("Tsunami", "#2563eb"),
        "vientos-tornados": ("Vientos y tornados", "#94a3b8"), "volcan-ceniza": ("Volcán y ceniza", "#a8a29e"),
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
    body.append(t(480, y, "Ante señales naturales de tsunami (sismo fuerte que impide mantenerse en pie): evacuar sin esperar mensaje.", 14,
                  NIVELES["Riesgos y protección"], 600, "middle"))
    return svg(960, y + 30, "Guías por amenaza", "Amenazas con guía de preparación en el repositorio.", body)


FIGURAS = {
    "portada.svg": portada, "mapa-bloques.svg": mapa_bloques, "ciclo-clase.svg": ciclo_clase,
    "cadena-riesgo.svg": riesgo, "rutas.svg": rutas, "estado.svg": estado,
    "arquitectura.svg": arquitectura, "amenazas.svg": amenazas,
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
