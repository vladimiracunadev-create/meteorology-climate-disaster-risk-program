#!/usr/bin/env python3
"""Glosarios del programa: valida datos/glosario/*.json y genera la familia de glosarios.

Datos (fuente de verdad):
    datos/glosario/bloque-NN.json  términos: termino, simple, tecnica, ingles, bloques
                                   y opcionales confundir, falso_amigo, simbolo, unidad
    datos/glosario/siglas.json     sigla, significado, ambito, uso, bloques
    datos/glosario/pares.json      a, b, diferencia, bloques

Salidas (las escribe construir.py; no se editan a mano):
    docs/GLOSARIO.md                     portada de los glosarios
    docs/GLOSARIO_SIMPLE.md              definiciones en lenguaje cotidiano
    docs/GLOSARIO_TECNICO.md             definición técnica, símbolo, unidad, inglés y confusiones
    docs/glosarios/letra-X.md            diccionario por letra
    docs/glosarios/bloque-NN.md          términos de cada bloque con sus clases
    docs/glosarios/{magnitudes,pares,se-confunden,ingles,siglas,instituciones}.md

Uso:
    python herramientas/glosarios.py --validar            # valida todos los archivos
    python herramientas/glosarios.py --validar --bloque 7 # valida un archivo de bloque
Solo biblioteca estándar.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CARPETA = BASE / "datos" / "glosario"
AMBITOS = ["institución chilena", "organismo internacional", "técnica", "producto o modelo", "código operativo"]
EMOJI_AMBITO = {"institución chilena": "🇨🇱", "organismo internacional": "🌐", "técnica": "🔬",
                "producto o modelo": "🛰️", "código operativo": "📟"}
NUM_BLOQUES = 27
AVISO = ("> [!IMPORTANT]\n> **Material de estudio, no fuente oficial.** Las definiciones orientan el aprendizaje; para citar, "
         "consulta el [Vocabulario Meteorológico Internacional (OMM-N.° 182)](https://wmo.int/), la normativa vigente o la "
         "bibliografía del programa. Elaboradas con asistencia de IA; pendientes de revisión experta.\n")


# ---------------------------------------------------------------- utilidades
def palabras(s) -> int:
    return len(re.findall(r"\w+", s)) if isinstance(s, str) else 0


def clave(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9 ]+", " ", s).strip()


def letra(s: str) -> str:
    k = clave(s)
    return k[0].upper() if k[:1].isalpha() else "#"


def ancla(s: str) -> str:
    """Ancla que GitHub genera para un encabezado."""
    s = s.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def celda(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def miles(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def cargar_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def cargar():
    terminos = []
    for p in sorted(CARPETA.glob("bloque-*.json")):
        terminos += [dict(t, _archivo=int(p.stem[-2:])) for t in cargar_json(p)]
    siglas = cargar_json(CARPETA / "siglas.json") if (CARPETA / "siglas.json").is_file() else []
    pares = cargar_json(CARPETA / "pares.json") if (CARPETA / "pares.json").is_file() else []
    terminos.sort(key=lambda t: clave(t["termino"]))
    siglas.sort(key=lambda s: clave(s["sigla"]))
    pares.sort(key=lambda x: clave(x["a"]))
    return terminos, siglas, pares


# ---------------------------------------------------------------- validación
def validar(solo_bloque=None):
    err = []
    vistos = {}

    def bloques_ok(donde, x, propio=None):
        bs = x.get("bloques")
        if not isinstance(bs, list) or not bs or any(not isinstance(b, int) or not 1 <= b <= NUM_BLOQUES for b in bs):
            err.append(f"{donde}: 'bloques' debe ser una lista de enteros 1–{NUM_BLOQUES}")
        elif propio and propio not in bs:
            err.append(f"{donde}: 'bloques' debe incluir el bloque {propio} del archivo")

    for p in sorted(CARPETA.glob("bloque-*.json")):
        b = int(p.stem[-2:])
        try:
            datos = cargar_json(p)
        except json.JSONDecodeError as e:
            err.append(f"{p.name}: JSON inválido ({e})")
            continue
        for i, t in enumerate(datos):
            nombre = t.get("termino", "")
            d = f"{p.name} · {nombre or f'entrada {i + 1}'}"
            k = clave(nombre)
            if k in vistos and (solo_bloque is None or b == solo_bloque or vistos[k][0] == solo_bloque):
                err.append(f"{d}: término repetido (también en {vistos[k][1]})")
            vistos.setdefault(k, (b, p.name))
            if solo_bloque and b != solo_bloque:
                continue
            if not nombre or palabras(nombre) > 7:
                err.append(f"{d}: término vacío o demasiado largo")
            if not 8 <= palabras(t.get("simple")) <= 45:
                err.append(f"{d}: 'simple' debe tener entre 8 y 45 palabras")
            if not 15 <= palabras(t.get("tecnica")) <= 90:
                err.append(f"{d}: 'tecnica' debe tener entre 15 y 90 palabras")
            if not t.get("ingles"):
                err.append(f"{d}: falta 'ingles'")
            if "confundir" in t and palabras(t["confundir"]) < 6:
                err.append(f"{d}: 'confundir' demasiado breve")
            if "falso_amigo" in t and not isinstance(t["falso_amigo"], bool):
                err.append(f"{d}: 'falso_amigo' debe ser true o false")
            if ("unidad" in t) and not t["unidad"]:
                err.append(f"{d}: 'unidad' vacía")
            extra = set(t) - {"termino", "simple", "tecnica", "ingles", "bloques", "confundir", "falso_amigo", "simbolo", "unidad"}
            if extra:
                err.append(f"{d}: campos desconocidos {sorted(extra)}")
            bloques_ok(d, t, b)

    if solo_bloque is None:
        vs = set()
        for s in cargar_json(CARPETA / "siglas.json") if (CARPETA / "siglas.json").is_file() else []:
            d = f"siglas.json · {s.get('sigla', '?')}"
            k = clave(s.get("sigla", "")) + "|" + clave(s.get("significado", ""))
            if k in vs:
                err.append(f"{d}: repetida")
            vs.add(k)
            if not s.get("sigla") or palabras(s.get("significado")) < 2 or palabras(s.get("uso")) < 4:
                err.append(f"{d}: sigla, significado o uso insuficiente")
            if s.get("ambito") not in AMBITOS:
                err.append(f"{d}: ámbito debe ser uno de {AMBITOS}")
            bloques_ok(d, s)
        vp = set()
        for x in cargar_json(CARPETA / "pares.json") if (CARPETA / "pares.json").is_file() else []:
            d = f"pares.json · {x.get('a', '?')} / {x.get('b', '?')}"
            k = tuple(sorted((clave(x.get("a", "")), clave(x.get("b", "")))))
            if k in vp:
                err.append(f"{d}: par repetido")
            vp.add(k)
            if not x.get("a") or not x.get("b") or palabras(x.get("diferencia")) < 12:
                err.append(f"{d}: par incompleto o diferencia de menos de 12 palabras")
            bloques_ok(d, x)
    return err


# ---------------------------------------------------------------- enlaces con las clases
def clases_por_termino(terminos, catalogo, maximo=5):
    """Relaciona cada término con las clases de sus bloques que lo nombran en título o contenidos."""
    idx = {}
    for r in catalogo:
        texto = " " + clave(" ".join([r["titulo"], *r.get("contenidos", [])])) + " "
        idx.setdefault(r["bloque"], []).append((r, texto))
    out = {}
    for t in terminos:
        k = " " + clave(t["termino"]) + " "
        hits = [r for b in t["bloques"] for r, texto in idx.get(b, []) if k in texto]
        out[t["termino"]] = hits[:maximo]
    return out


# ---------------------------------------------------------------- renderizado
def cabecera(titulo, sub, prof):
    up = "../" * prof
    return (f"<div align=\"center\">\n\n# {titulo}\n\n**Meteorología, Clima y Riesgo de Desastres · glosarios**\n\n"
            f"[🏠 Inicio]({up}README.md) · [📖 Glosarios]({up}docs/GLOSARIO.md) · [📘 Simple]({up}docs/GLOSARIO_SIMPLE.md) · "
            f"[📕 Técnico]({up}docs/GLOSARIO_TECNICO.md) · [📋 Índice de clases]({up}curriculo/INDICE.md)\n\n</div>\n\n---\n\n{sub}\n\n{AVISO}\n")


def enlace_clase(r, prof):
    return f"[{r['id']}]({'../' * prof}{r['ruta']})"


def enlace_bloque(b, prof_docs):
    return f"[{b:02d}]({'../' * prof_docs}glosarios/bloque-{b:02d}.md)" if prof_docs == 0 else f"[{b:02d}](bloque-{b:02d}.md)"


def letras_nav(letras, base):
    return " · ".join(f"[{l}]({base.format(l.lower())})" for l in letras)


def ficha(t, clases, prof, tecnica=True, simple=True):
    L = [f"### {t['termino']}\n"]
    if tecnica:
        L.append(t["tecnica"] + "\n")
    meta = []
    if simple and tecnica:
        meta.append(f"- **En simple:** {t['simple']}")
    elif simple:
        L.append(t["simple"] + "\n")
    if tecnica and (t.get("simbolo") or t.get("unidad")):
        partes = [f"símbolo `{t['simbolo']}`" if t.get("simbolo") else "", f"unidad {t['unidad']}" if t.get("unidad") else ""]
        meta.append("- **Magnitud:** " + " · ".join(p for p in partes if p))
    meta.append(f"- **En inglés:** *{t['ingles']}*" + (" ⚠️ falso amigo" if t.get("falso_amigo") else ""))
    if tecnica and t.get("confundir"):
        meta.append(f"- **No confundir:** {t['confundir']}")
    bl = ", ".join(f"[{b:02d}]({'../' * prof}docs/glosarios/bloque-{b:02d}.md)" for b in t["bloques"])
    meta.append(f"- **Bloques:** {bl}")
    if clases:
        meta.append("- **Clases:** " + ", ".join(enlace_clase(r, prof) for r in clases))
    return "\n".join(L + meta) + "\n"


def por_letra(terminos):
    g = {}
    for t in terminos:
        g.setdefault(letra(t["termino"]), []).append(t)
    return dict(sorted(g.items()))


def render(programa, catalogo):
    terminos, siglas, pares = cargar()
    rel = clases_por_termino(terminos, catalogo)
    out = {}
    grupos = por_letra(terminos)
    letras = list(grupos)
    titulos = {b["n"]: b["titulo"] for b in programa["bloques"]}
    magn = [t for t in terminos if t.get("unidad") or t.get("simbolo")]
    conf = [t for t in terminos if t.get("confundir")]
    falsos = sum(1 for t in terminos if t.get("falso_amigo"))
    inst = [s for s in siglas if s["ambito"] in ("institución chilena", "organismo internacional")]

    # Simple
    L = [cabecera("📘 Glosario simple", f"**{miles(len(terminos))} términos** explicados en lenguaje cotidiano, para quien empieza. "
                  "La versión técnica de cada uno está en el [glosario técnico](GLOSARIO_TECNICO.md).", 1)]
    L.append(letras_nav(letras, "#{}") + "\n")
    for l, ts in grupos.items():
        L.append(f"## {l}\n")
        L += [ficha(t, [], 1, tecnica=False) for t in ts]
    out["docs/GLOSARIO_SIMPLE.md"] = "\n".join(L)

    # Técnico
    L = [cabecera("📕 Glosario técnico", f"**{miles(len(terminos))} términos** con definición técnica, símbolo y unidad cuando es una magnitud, "
                  "equivalente en inglés, confusiones frecuentes y las clases donde se estudian.", 1)]
    L.append(letras_nav(letras, "#{}") + "\n")
    for l, ts in grupos.items():
        L.append(f"## {l}\n")
        L += [ficha(t, rel[t["termino"]], 1) for t in ts]
    out["docs/GLOSARIO_TECNICO.md"] = "\n".join(L)

    # Por letra
    for i, (l, ts) in enumerate(grupos.items()):
        prev = f"[← {letras[i - 1]}](letra-{letras[i - 1].lower()}.md) · " if i else ""
        nxt = f" · [{letras[i + 1]} →](letra-{letras[i + 1].lower()}.md)" if i + 1 < len(letras) else ""
        L = [cabecera(f"🔤 Letra {l}", f"{prev}[📖 Todos los glosarios](../GLOSARIO.md){nxt}\n\n{letras_nav(letras, 'letra-{}.md')}\n\n"
                      f"**{len(ts)} términos**, con la versión técnica y la simple.", 2)]
        L += [ficha(t, rel[t["termino"]], 2) for t in ts]
        out[f"docs/glosarios/letra-{l.lower()}.md"] = "\n".join(L)

    # Por bloque
    cuenta_bloque = {}
    for b in range(1, NUM_BLOQUES + 1):
        ts = [t for t in terminos if b in t["bloques"]]
        cuenta_bloque[b] = len(ts)
        nav = []
        if b > 1:
            nav.append(f"[← Bloque {b - 1:02d}](bloque-{b - 1:02d}.md)")
        nav.append(f"[📖 Todos los glosarios](../GLOSARIO.md) · [Clases del bloque](../../curriculo/bloque-{b:02d}/README.md)")
        if b < NUM_BLOQUES:
            nav.append(f"[Bloque {b + 1:02d} →](bloque-{b + 1:02d}.md)")
        L = [cabecera(f"🧱 Bloque {b:02d} · {titulos[b]}", " · ".join(nav) + f"\n\n**{len(ts)} términos** del bloque.", 2)]
        L.append("| Término | En simple | Inglés | Clases |")
        L.append("|---|---|---|---|")
        for t in ts:
            cl = ", ".join(enlace_clase(r, 2) for r in rel[t["termino"]] if r["bloque"] == b) or "—"
            L.append(f"| [**{celda(t['termino'])}**](letra-{letra(t['termino']).lower()}.md#{ancla(t['termino'])}) | "
                     f"{celda(t['simple'])} | *{celda(t['ingles'])}* | {cl} |")
        sb = [s for s in siglas if b in s["bloques"]]
        if sb:
            L.append(f"\n## Siglas del bloque\n")
            L.append(", ".join(f"**{s['sigla']}** ({celda(s['significado'])})" for s in sb))
        out[f"docs/glosarios/bloque-{b:02d}.md"] = "\n".join(L) + "\n"

    # Magnitudes
    L = [cabecera("📏 Magnitudes, símbolos y unidades", f"**{len(magn)} magnitudes** con su símbolo habitual y su unidad del Sistema Internacional "
                  "o de uso meteorológico.", 2)]
    L.append("| Magnitud | Símbolo | Unidad | Definición | Bloques |")
    L.append("|---|:-:|:-:|---|---|")
    for t in magn:
        L.append(f"| [**{celda(t['termino'])}**](letra-{letra(t['termino']).lower()}.md#{ancla(t['termino'])}) | "
                 f"{('`' + celda(t['simbolo']) + '`') if t.get('simbolo') else '—'} | {celda(t.get('unidad', '—'))} | {celda(t['simple'])} | "
                 + ", ".join(f"[{b:02d}](bloque-{b:02d}.md)" for b in t["bloques"]) + " |")
    out["docs/glosarios/magnitudes.md"] = "\n".join(L) + "\n"

    # Pares
    L = [cabecera("🔀 Conceptos frente a frente", f"**{len(pares)} pares** que suelen usarse como si fueran lo mismo. "
                  "Ver también [términos que se suelen confundir](se-confunden.md).", 2)]
    L.append("| Concepto | Frente a | La diferencia | Bloques |")
    L.append("|---|---|---|---|")
    for x in pares:
        L.append(f"| **{celda(x['a'])}** | **{celda(x['b'])}** | {celda(x['diferencia'])} | "
                 + ", ".join(f"[{b:02d}](bloque-{b:02d}.md)" for b in x["bloques"]) + " |")
    out["docs/glosarios/pares.md"] = "\n".join(L) + "\n"

    # Se confunden
    L = [cabecera("⚠️ Términos que se suelen confundir", f"**{len(conf)} términos** con la advertencia de con qué no confundirlos.", 2)]
    L.append("| Término | No confundir |")
    L.append("|---|---|")
    for t in conf:
        L.append(f"| [**{celda(t['termino'])}**](letra-{letra(t['termino']).lower()}.md#{ancla(t['termino'])}) | {celda(t['confundir'])} |")
    out["docs/glosarios/se-confunden.md"] = "\n".join(L) + "\n"

    # Inglés
    ing = sorted(terminos, key=lambda t: clave(t["ingles"]))
    L = [cabecera("🌐 Inglés – español", f"**{len(ing)} equivalencias** para leer literatura, modelos y productos en inglés; "
                  f"**{falsos} falsos amigos** marcados con ⚠️.", 2)]
    L.append("| Inglés | Español | En simple |")
    L.append("|---|---|---|")
    for t in ing:
        L.append(f"| **{celda(t['ingles'])}**{' ⚠️' if t.get('falso_amigo') else ''} | "
                 f"[{celda(t['termino'])}](letra-{letra(t['termino']).lower()}.md#{ancla(t['termino'])}) | {celda(t['simple'])} |")
    out["docs/glosarios/ingles.md"] = "\n".join(L) + "\n"

    # Siglas
    L = [cabecera("🔤 Siglas y abreviaturas", f"**{len(siglas)} siglas** agrupadas por ámbito: instituciones, organismos, técnicas, "
                  "productos y modelos, y códigos operativos.", 2)]
    for a in AMBITOS:
        sa = [s for s in siglas if s["ambito"] == a]
        if not sa:
            continue
        L.append(f"## {EMOJI_AMBITO[a]} {a[0].upper() + a[1:]} ({len(sa)})\n")
        L.append("| Sigla | Significado | Uso | Bloques |")
        L.append("|---|---|---|---|")
        for s in sa:
            L.append(f"| **{celda(s['sigla'])}** | {celda(s['significado'])} | {celda(s['uso'])} | "
                     + ", ".join(f"[{b:02d}](bloque-{b:02d}.md)" for b in s["bloques"]) + " |")
        L.append("")
    out["docs/glosarios/siglas.md"] = "\n".join(L) + "\n"

    # Instituciones
    L = [cabecera("🏛️ Instituciones y organismos", f"**{len(inst)} instituciones chilenas y organismos internacionales** que aparecen "
                  "en el programa. Ninguna figura aquí como fuente de alertas: ante una emergencia, sigue a la autoridad competente.", 2)]
    L.append("| Sigla | Institución | Qué hace | Ámbito |")
    L.append("|---|---|---|---|")
    for s in inst:
        L.append(f"| **{celda(s['sigla'])}** | {celda(s['significado'])} | {celda(s['uso'])} | {EMOJI_AMBITO[s['ambito']]} {s['ambito']} |")
    out["docs/glosarios/instituciones.md"] = "\n".join(L) + "\n"

    # Portada
    con_clases = sum(1 for t in terminos if rel[t["termino"]])
    filas = [
        ("📘", "Glosario simple", "GLOSARIO_SIMPLE.md", "Quien empieza", "Definiciones en lenguaje cotidiano", len(terminos)),
        ("📕", "Glosario técnico", "GLOSARIO_TECNICO.md", "Estudiantes avanzados y profesionales", "Definición técnica, magnitud, inglés, confusiones y clases", len(terminos)),
        ("📏", "Magnitudes, símbolos y unidades", "glosarios/magnitudes.md", "Quien calcula", "Símbolo y unidad de cada magnitud", len(magn)),
        ("🔀", "Conceptos frente a frente", "glosarios/pares.md", "Quien repasa para una evaluación", "Pares que se confunden y su diferencia", len(pares)),
        ("⚠️", "Se suelen confundir", "glosarios/se-confunden.md", "Quien duda de un término", "Con qué no confundir cada uno", len(conf)),
        ("🌐", "Inglés – español", "glosarios/ingles.md", "Quien lee papers, modelos o productos", "Equivalencias y falsos amigos", len(terminos)),
        ("🔤", "Siglas y abreviaturas", "glosarios/siglas.md", "Consulta rápida", "Instituciones, técnicas, productos y códigos", len(siglas)),
        ("🏛️", "Instituciones y organismos", "glosarios/instituciones.md", "Quien necesita saber quién hace qué", "Organismos chilenos e internacionales", len(inst)),
    ]
    L = ["<div align=\"center\">\n\n# 📖 Glosarios\n\n**Meteorología, Clima y Riesgo de Desastres · 27 bloques · 6 etapas**\n\n"
         "[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [🗺️ Programa](PROGRAMA.md) · [📋 Índice](../curriculo/INDICE.md) · "
         "[📖 Docs](README.md) · [❓ FAQ](PREGUNTAS_FRECUENTES.md)\n\n</div>\n\n---\n"]
    L.append("![Los glosarios del programa](../assets/glosarios.svg)\n")
    L.append(f"**{miles(len(terminos))} términos** · {len(siglas)} siglas · {len(pares)} pares de conceptos · "
             f"{len(magn)} magnitudes con unidad · {miles(con_clases)} términos enlazados a sus clases\n")
    L.append("La meteorología habla varios lenguajes a la vez: el de la física, el de los instrumentos y los códigos, el de la "
             "gestión del riesgo y el inglés de la literatura y los modelos. **Elige según lo que buscas:**\n")
    L.append("| Glosario | Para quién | Qué contiene | Entradas |")
    L.append("|---|---|---|:-:|")
    for e, n, ruta, quien, que, c in filas:
        L.append(f"| {e} [{n}]({ruta}) | {quien} | {que} | {miles(c)} |")
    L.append("\n## 🔎 Diccionario por letra\n")
    L.append(letras_nav(letras, "glosarios/letra-{}.md") + "\n")
    L.append("## 🧱 Por bloque\n")
    L.append("El mismo término puede tener matices distintos en física, en pronóstico o en gestión del riesgo.\n")
    L.append("| Etapa | Bloque | Términos |")
    L.append("|---|---|:-:|")
    emoji = {1: "🔵", 2: "🟢", 3: "🟣", 4: "🟠", 5: "🟡", 6: "🩷"}
    for et in programa["etapas"]:
        for b in et["bloques"]:
            L.append(f"| {emoji[et['id']]} {et['nombre']} | [Bloque {b:02d} · {titulos[b]}](glosarios/bloque-{b:02d}.md) | {cuenta_bloque[b]} |")
    L.append("\n" + AVISO)
    L.append("## 🧠 Cómo estudiar con los glosarios\n")
    L.append("1. Tapa la definición técnica y reconstrúyela desde la versión simple.\n"
             "2. Escribe la magnitud con su símbolo y unidad, y estima un valor típico en Chile.\n"
             "3. Repasa los [conceptos frente a frente](glosarios/pares.md) antes de cada evaluación.\n"
             "4. Lee el término en inglés y búscalo en un producto real (un mapa del GFS, un METAR, un informe del IPCC).\n"
             "5. Repasa a los 7 y a los 30 días.\n")
    L.append("## 🛠️ Cómo se mantienen\n")
    L.append("Se **generan** con `python3 herramientas/construir.py` desde [`datos/glosario/`](../datos/glosario/); no se editan a mano. "
             "El validador (`python3 herramientas/glosarios.py --validar`) rechaza términos repetidos, campos vacíos o fuera de "
             "extensión, bloques inexistentes y siglas sin ámbito. Ver [cómo contribuir](../CONTRIBUTING.md).\n")
    out["docs/GLOSARIO.md"] = "\n".join(L)
    resumen = dict(terminos=len(terminos), siglas=len(siglas), pares=len(pares), magnitudes=len(magn),
                   confundir=len(conf), instituciones=len(inst), falsos=falsos, con_clases=con_clases)
    return out, rel, resumen


def main(argv):
    if "--validar" not in argv:
        print(__doc__)
        return 2
    solo = int(argv[argv.index("--bloque") + 1]) if "--bloque" in argv else None
    err = validar(solo)
    if err:
        print(f"{len(err)} errores:")
        for e in err[:80]:
            print("  -", e)
        return 1
    terminos, siglas, pares = cargar()
    print(f"OK glosario: {len(terminos)} términos, {len(siglas)} siglas, {len(pares)} pares" + (f" (bloque {solo} validado)" if solo else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
