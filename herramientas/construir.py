#!/usr/bin/env python3
"""Construye el currículo a partir de los datos.

Fuentes de verdad:
    datos/programa.json          etapas, bloques, alcance y clases heredadas asignadas
    datos/bibliografia.json      referencias citables (solo estas)
    datos/clases/bloque-XX/*.json  módulos y clases de cada bloque

Salidas (no se editan a mano):
    curriculo/bloque-XX/README.md, curriculo/bloque-XX/clase-NNN.md
    curriculo/INDICE.md, curriculo/catalogo.json, curriculo/catalogo.csv
    docs/GLOSARIO.md, auditoria/MAPEO_950.md

Uso:
    python herramientas/construir.py                 # valida y escribe todo
    python herramientas/construir.py --check         # falla si las salidas no están al día
    python herramientas/construir.py --bloque 7      # valida solo un bloque, sin escribir
    python herramientas/construir.py --parcial       # permite bloques aún sin datos
Solo biblioteca estándar.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATOS = BASE / "datos"
CURR = BASE / "curriculo"
REPO = "https://github.com/vladimiracunadev-create/meteorology-climate-disaster-risk-program"

NIVELES = {"inicial", "intermedio", "avanzado"}
NIVELES_EJ = ["básico", "intermedio", "desafío"]
EMOJI_ETAPA = {1: "🔵", 2: "🟢", 3: "🟣", 4: "🟠", 5: "🟡", 6: "🩷"}


# ---------------------------------------------------------------- utilidades
def palabras(s: str) -> int:
    return len(re.findall(r"\w+", s or ""))


def norm(s: str) -> str:
    s = "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)


def cargar(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def mid(b: int, n: int) -> str:
    return f"MET-{b:02d}-{n:03d}"


def md_escape_cell(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def mermaid_text(s: str) -> str:
    return s.replace('"', "'").replace("[", "(").replace("]", ")")


# ---------------------------------------------------------------- validación
class Errores(list):
    def add(self, donde, msg):
        self.append(f"{donde}: {msg}")


def texto_req(e, donde, obj, campo, min_pal=1):
    v = obj.get(campo)
    if not isinstance(v, str) or not v.strip():
        e.add(donde, f"falta '{campo}'")
        return
    if palabras(v) < min_pal:
        e.add(donde, f"'{campo}' demasiado breve ({palabras(v)} < {min_pal} palabras)")


def lista_req(e, donde, obj, campo, mn, mx=None):
    v = obj.get(campo)
    if not isinstance(v, list) or len(v) < mn or (mx and len(v) > mx):
        e.add(donde, f"'{campo}' debe tener entre {mn} y {mx or '∞'} elementos")
        return []
    return v


def validar_clase(e, b, c, ns_bloque, bib, legado_bloque):
    d = f"bloque {b} clase {c.get('n')}"
    texto_req(e, d, c, "titulo")
    if c.get("nivel") not in NIVELES:
        e.add(d, f"nivel inválido {c.get('nivel')!r}")
    if not isinstance(c.get("duracion_min"), int) or not 30 <= c["duracion_min"] <= 240:
        e.add(d, "duracion_min debe ser entero entre 30 y 240")
    texto_req(e, d, c, "pregunta", 6)
    texto_req(e, d, c, "proposito", 15)
    for o in lista_req(e, d, c, "objetivos", 3, 6):
        if not isinstance(o, str) or palabras(o) < 4:
            e.add(d, "objetivo vacío o demasiado breve")
    for p in c.get("prerrequisitos", []):
        if p not in ns_bloque or p >= c["n"]:
            e.add(d, f"prerrequisito {p} no existe o no es anterior")
    for lg in c.get("legado", []):
        if lg not in legado_bloque:
            e.add(d, f"legado {lg} no está asignado a este bloque")
    for k in lista_req(e, d, c, "conceptos", 3, 8):
        if not (isinstance(k, dict) and k.get("termino") and palabras(k.get("definicion", "")) >= 6):
            e.add(d, "concepto sin término o con definición demasiado breve")
    total = 0
    for s in lista_req(e, d, c, "desarrollo", 3, 6):
        if not (isinstance(s, dict) and s.get("titulo")):
            e.add(d, "sección de desarrollo sin título")
            continue
        n = palabras(s.get("texto", ""))
        total += n
        if n < 50:
            e.add(d, f"sección «{s['titulo']}» demasiado breve ({n} < 50 palabras)")
    if total < 220:
        e.add(d, f"desarrollo total demasiado breve ({total} < 220 palabras)")
    f = c.get("formula")
    if f is not None:
        if not (isinstance(f, dict) and f.get("expresion") and isinstance(f.get("variables"), list) and f["variables"]):
            e.add(d, "formula incompleta (expresion y variables)")
        else:
            for v in f["variables"]:
                if not (isinstance(v, dict) and v.get("simbolo") and v.get("significado") and "unidad" in v):
                    e.add(d, "variable de fórmula incompleta")
    ej = c.get("ejemplo")
    if not (isinstance(ej, dict) and ej.get("enunciado") and isinstance(ej.get("pasos"), list) and len(ej["pasos"]) >= 2 and ej.get("resultado")):
        e.add(d, "ejemplo incompleto (enunciado, ≥2 pasos, resultado)")
    es = c.get("esquema")
    if not (isinstance(es, dict) and isinstance(es.get("nodos"), list) and 3 <= len(es["nodos"]) <= 8):
        e.add(d, "esquema con 3 a 8 nodos requerido")
    texto_req(e, d, c, "chile", 25)
    lista_req(e, d, c, "errores", 2, 5)
    pr = c.get("practica")
    if not (isinstance(pr, dict) and pr.get("titulo") and isinstance(pr.get("pasos"), list) and len(pr["pasos"]) >= 3
            and pr.get("producto") and pr.get("seguridad")):
        e.add(d, "práctica incompleta (titulo, ≥3 pasos, producto, seguridad)")
    ejs = lista_req(e, d, c, "ejercicios", 3, 5)
    for x in ejs:
        if not (isinstance(x, dict) and x.get("nivel") in NIVELES_EJ and palabras(x.get("enunciado", "")) >= 5
                and palabras(x.get("solucion", "")) >= 8):
            e.add(d, "ejercicio incompleto (nivel básico/intermedio/desafío, enunciado, solución razonada)")
    if ejs and not {x.get("nivel") for x in ejs if isinstance(x, dict)} >= set(NIVELES_EJ):
        e.add(d, "los ejercicios deben cubrir básico, intermedio y desafío")
    lista_req(e, d, c, "recuperacion", 3, 6)
    for fid in lista_req(e, d, c, "fuentes", 2, 6):
        if fid not in bib:
            e.add(d, f"fuente desconocida {fid!r} (usar IDs de datos/bibliografia.json)")
    texto_req(e, d, c, "cierre", 15)


def cargar_bloque(b: int):
    """Plan del bloque (datos/plan/bloque-XX.json) + clases desarrolladas (datos/clases/bloque-XX/*.json) por número."""
    plan = DATOS / "plan" / f"bloque-{b:02d}.json"
    if not plan.is_file():
        return [], []
    x = cargar(plan)
    modulos = sorted(x["modulos"], key=lambda m: m["n"])
    clases = sorted(x["clases"], key=lambda c: c["n"])
    for c in clases:
        c["estado"] = "planificada"
    carpeta = DATOS / "clases" / f"bloque-{b:02d}"
    desarrolladas = {}
    for a in sorted(carpeta.glob("*.json")) if carpeta.is_dir() else []:
        for c in cargar(a)["clases"]:
            desarrolladas[c["n"]] = c
    for c in clases:
        if c["n"] in desarrolladas:
            d = desarrolladas[c["n"]]
            modulo, legado, contenidos = c["modulo"], c.get("legado", []), c.get("contenidos", [])
            c.clear()
            c.update(d)
            c.update({"modulo": modulo, "legado": legado, "contenidos": contenidos, "estado": "desarrollada"})
    return modulos, clases


def validar_plan(e, b, c, ns_bloque, legado_bloque, nmods):
    d = f"bloque {b} clase {c.get('n')}"
    texto_req(e, d, c, "titulo")
    if c.get("nivel") not in NIVELES:
        e.add(d, f"nivel inválido {c.get('nivel')!r}")
    if not isinstance(c.get("duracion_min"), int) or not 30 <= c["duracion_min"] <= 240:
        e.add(d, "duracion_min debe ser entero entre 30 y 240")
    if c.get("modulo") not in range(1, nmods + 1):
        e.add(d, "modulo inexistente")
    for k in lista_req(e, d, c, "contenidos", 3, 6):
        if not isinstance(k, str) or palabras(k) < 2:
            e.add(d, "contenido vacío o de una sola palabra")
    for p in c.get("prerrequisitos", []):
        if p not in ns_bloque or p >= c["n"]:
            e.add(d, f"prerrequisito {p} no existe o no es anterior")
    for lg in c.get("legado", []):
        if lg not in legado_bloque:
            e.add(d, f"legado {lg} no está asignado a este bloque")


def validar(programa, bib, solo=None, parcial=False):
    e = Errores()
    datos = {}
    titulos = {}
    for bl in programa["bloques"]:
        b = bl["n"]
        if solo and b != solo:
            continue
        modulos, clases = cargar_bloque(b)
        if not clases:
            if not parcial and not solo:
                e.add(f"bloque {b}", "sin clases")
            continue
        legado_bloque = {x["id"] for x in bl["legado"]}
        ns = [c.get("n") for c in clases]
        if ns != list(range(1, len(ns) + 1)):
            e.add(f"bloque {b}", "la numeración de clases debe ser 1..N sin huecos ni repeticiones")
        if [m["n"] for m in modulos] != list(range(1, len(modulos) + 1)):
            e.add(f"bloque {b}", "la numeración de módulos debe ser 1..M")
        for m in modulos:
            if not m.get("titulo") or palabras(m.get("descripcion", "")) < 10:
                e.add(f"bloque {b} módulo {m.get('n')}", "título o descripción insuficiente")
        mods_en_orden = [c["modulo"] for c in clases]
        if mods_en_orden != sorted(mods_en_orden):
            e.add(f"bloque {b}", "las clases deben seguir el orden de los módulos")
        minimo = round(bl["meta_clases"] * 0.9)
        if len(clases) < minimo and not solo and not parcial:
            e.add(f"bloque {b}", f"{len(clases)} clases; mínimo {minimo} (meta {bl['meta_clases']})")
        for c in clases:
            validar_plan(e, b, c, set(ns), legado_bloque, len(modulos))
            if c["estado"] == "desarrollada":
                validar_clase(e, b, c, set(ns), bib, legado_bloque)
            t = norm(c.get("titulo", ""))
            if t in titulos:
                e.add(f"bloque {b} clase {c.get('n')}", f"título repetido con {titulos[t]}")
            titulos[t] = mid(b, c.get("n", 0))
        cubiertos = {lg for c in clases for lg in c.get("legado", [])}
        faltan = sorted(legado_bloque - cubiertos)
        if faltan and (solo or parcial) and "--final" not in sys.argv:
            print(f"  aviso bloque {b}: {len(faltan)} clases heredadas aún sin destino")
        elif faltan:
            e.add(f"bloque {b}", f"clases heredadas sin destino: {', '.join(faltan)}")
        datos[b] = (modulos, clases)
    return e, datos


# ---------------------------------------------------------------- renderizado
def nav_clase(b, n, total, titulo_bloque):
    prev = f"[← {mid(b, n - 1)}](clase-{n - 1:03d}.md)" if n > 1 else "—"
    sig = f"[{mid(b, n + 1)} →](clase-{n + 1:03d}.md)" if n < total else "—"
    return f"{prev} · [Bloque {b:02d}: {titulo_bloque}](README.md) · [Índice](../INDICE.md) · {sig}"


def render_clase(bl, etapa, modulo, c, total, bib, legado_tit):
    b, n = bl["n"], c["n"]
    L = []
    L.append(f"# {mid(b, n)} · {c['titulo']}\n")
    L.append(f"<sub>{nav_clase(b, n, total, bl['titulo'])}</sub>\n")
    pre = ", ".join(f"[{mid(b, p)}](clase-{p:03d}.md)" for p in c.get("prerrequisitos", [])) or "ninguno dentro del bloque"
    L.append("| Bloque | Módulo | Nivel | Duración estimada | Prerrequisitos |")
    L.append("|---|---|---|---|---|")
    L.append(f"| {EMOJI_ETAPA[etapa['id']]} {b:02d} · {bl['titulo']} | {modulo['n']} · {modulo['titulo']} | {c['nivel']} | {c['duracion_min']} min | {pre} |\n")
    L.append(f"> **Pregunta guía:** {c['pregunta']}\n")
    L.append(f"{c['proposito']}\n")
    L.append("## 🎯 Objetivos\n")
    L.append("Al terminar esta clase podrás:\n")
    L += [f"{i}. {o}" for i, o in enumerate(c["objetivos"], 1)]
    L.append("\n## 🔑 Conceptos clave\n")
    L.append("| Concepto | Definición |")
    L.append("|---|---|")
    L += [f"| **{md_escape_cell(k['termino'])}** | {md_escape_cell(k['definicion'])} |" for k in c["conceptos"]]
    L.append("\n## 📖 Desarrollo\n")
    for s in c["desarrollo"]:
        L.append(f"### {s['titulo']}\n")
        L.append(f"{s['texto']}\n")
    f = c.get("formula")
    if f:
        L.append("## 🧮 Formulación\n")
        L.append(f"$$\n{f['expresion']}\n$$\n")
        L.append("| Símbolo | Significado | Unidad |")
        L.append("|---|---|---|")
        L += [f"| ${v['simbolo']}$ | {md_escape_cell(v['significado'])} | {md_escape_cell(v['unidad']) or '—'} |" for v in f["variables"]]
        if f.get("nota"):
            L.append(f"\n{f['nota']}")
        L.append("")
    es = c["esquema"]
    L.append("## 🗺️ Esquema\n")
    if es.get("titulo"):
        L.append(f"{es['titulo']}\n")
    L.append("```mermaid\nflowchart LR")
    for i, nodo in enumerate(es["nodos"]):
        L.append(f'    N{i}["{mermaid_text(nodo)}"]')
    for i in range(len(es["nodos"]) - 1):
        L.append(f"    N{i} --> N{i + 1}")
    L.append("```\n")
    if es.get("lectura"):
        L.append(f"{es['lectura']}\n")
    ej = c["ejemplo"]
    L.append("## ✍️ Ejemplo resuelto\n")
    L.append(f"**Enunciado.** {ej['enunciado']}\n")
    L += [f"{i}. {p}" for i, p in enumerate(ej["pasos"], 1)]
    L.append(f"\n**Resultado.** {ej['resultado']}\n")
    L.append("## 🇨🇱 En Chile\n")
    L.append(f"{c['chile']}\n")
    L.append("## ⚠️ Errores frecuentes\n")
    L += [f"- {x}" for x in c["errores"]]
    pr = c["practica"]
    L.append(f"\n## 🧪 Práctica: {pr['titulo']}\n")
    if pr.get("materiales"):
        L.append(f"**Materiales:** {pr['materiales']}\n")
    L += [f"{i}. {p}" for i, p in enumerate(pr["pasos"], 1)]
    L.append(f"\n**Producto:** {pr['producto']}\n")
    L.append(f"> [!WARNING]\n> **Seguridad:** {pr['seguridad']}\n")
    L.append("## 📝 Ejercicios\n")
    for i, x in enumerate(c["ejercicios"], 1):
        L.append(f"**{i}. ({x['nivel']})** {x['enunciado']}\n")
        L.append(f"<details><summary>Ver solución razonada</summary>\n\n{x['solucion']}\n\n</details>\n")
    L.append("## 🔁 Recuperación activa\n")
    L.append("Responde sin mirar el texto; luego compara.\n")
    L += [f"- {q}" for q in c["recuperacion"]]
    L.append("\n## ✅ Evaluación\n")
    L.append("Se aprueba con **70/100** y ninguna falla crítica de seguridad, según la [rúbrica](../../evaluaciones/RUBRICA.md): "
             "fundamentos 30 · método 25 · evidencia 20 · incertidumbre 15 · seguridad y comunicación 10. "
             "La evidencia es el producto de la práctica y los tres ejercicios resueltos con su razonamiento.\n")
    L.append("## 📚 Fuentes\n")
    L += [f"- {bib[fid]['cita']}" for fid in c["fuentes"]]
    L.append(f"\nCatálogo completo de referencias: [bibliografía](../../fuentes/BIBLIOGRAFIA.md).\n")
    L.append("## 🔚 Cierre\n")
    L.append(f"{c['cierre']}\n")
    if c.get("legado"):
        ref = "; ".join(f"`{lg}` {legado_tit[lg]}" for lg in c["legado"])
        L.append(f"<sub>Integra temas de la edición de 950 clases: {ref}. Ver [mapeo](../../auditoria/MAPEO_950.md).</sub>\n")
    L.append("---\n")
    L.append(f"<sub>{nav_clase(b, n, total, bl['titulo'])}</sub>\n")
    L.append("<sub>Material educativo. No es pronóstico, alerta ni orden de evacuación: ante una amenaza real sigue a SENAPRED y a la autoridad competente.</sub>")
    return "\n".join(L) + "\n"


def render_ficha_plan(bl, etapa, modulo, c, total, legado_tit):
    b, n = bl["n"], c["n"]
    L = [f"# {mid(b, n)} · {c['titulo']}\n", f"<sub>{nav_clase(b, n, total, bl['titulo'])}</sub>\n"]
    pre = ", ".join(f"[{mid(b, p)}](clase-{p:03d}.md)" for p in c.get("prerrequisitos", [])) or "ninguno dentro del bloque"
    L.append("| Bloque | Módulo | Nivel | Duración estimada | Prerrequisitos | Estado |")
    L.append("|---|---|---|---|---|---|")
    L.append(f"| {EMOJI_ETAPA[etapa['id']]} {b:02d} · {bl['titulo']} | {modulo['n']} · {modulo['titulo']} | {c['nivel']} | {c['duracion_min']} min | {pre} | 🗂️ planificada |\n")
    L.append("> [!NOTE]\n> **Ficha de plan.** Define el lugar de la clase en el programa y sus contenidos. "
             "La redacción completa (desarrollo, ejemplo resuelto, práctica y ejercicios) está pendiente de aprobación del plan; "
             "ver el [estándar de clase](../../docs/ESTANDAR_DE_CLASE.md).\n")
    L.append("## 📌 Contenidos\n")
    L += [f"- {x}" for x in c["contenidos"]]
    L.append(f"\n## 🧭 Lugar en el programa\n\n**Módulo {modulo['n']} · {modulo['titulo']}:** {modulo['descripcion']}\n")
    L.append(f"**Resultado de aprendizaje del bloque:** {bl['objetivo']}\n")
    if c.get("legado"):
        L.append("## 📂 Material de la edición anterior\n")
        L.append("Guías de estudio previas que cubren este tema (archivadas, consultables):\n")
        for lg in c["legado"]:
            ob, oc = int(lg[4:6]), int(lg[7:9])
            L.append(f"- [`{lg}` · {legado_tit[lg]}](../../auditoria/edicion_950_curriculo/bloque-{ob:02d}/clase-{oc:02d}.md)")
        L.append("")
    L.append("---\n")
    L.append(f"<sub>{nav_clase(b, n, total, bl['titulo'])}</sub>\n")
    L.append("<sub>Material educativo. No es pronóstico, alerta ni orden de evacuación: ante una amenaza real sigue a SENAPRED y a la autoridad competente.</sub>")
    return "\n".join(L) + "\n"


def etapa_de(programa, b):
    for et in programa["etapas"]:
        if b in et["bloques"]:
            return et
    raise KeyError(b)


def render_bloque(programa, bl, modulos, clases):
    b = bl["n"]
    et = etapa_de(programa, b)
    L = [f"# Bloque {b:02d} · {bl['titulo']}\n"]
    L.append(f"<sub>[🏠 Inicio](../../README.md) · [📋 Índice de clases](../INDICE.md) · [🗺️ Programa](../../docs/PROGRAMA.md)"
             + (f" · [← Bloque {b - 1:02d}](../bloque-{b - 1:02d}/README.md)" if b > 1 else "")
             + (f" · [Bloque {b + 1:02d} →](../bloque-{b + 1:02d}/README.md)" if b < len(programa["bloques"]) else "") + "</sub>\n")
    horas = sum(c["duracion_min"] for c in clases) / 60
    L.append(f"| Etapa | Módulos | Clases | Horas estimadas | Bloques previos |")
    L.append("|---|:-:|:-:|:-:|---|")
    prev = ", ".join(f"[{p:02d}](../bloque-{p:02d}/README.md)" for p in bl["bloques_previos"]) or "ninguno"
    L.append(f"| {EMOJI_ETAPA[et['id']]} {et['nombre']} | {len(modulos)} | {len(clases)} | {horas:.0f} | {prev} |\n")
    L.append(f"## 🎯 Resultado de aprendizaje\n\n{bl['objetivo']}\n")
    if bl.get("fuera_de_alcance"):
        L.append(f"**Fuera de alcance aquí:** {bl['fuera_de_alcance']}.\n")
    L.append("## 🗺️ Mapa de módulos\n")
    L.append("```mermaid\nflowchart LR")
    for m in modulos:
        L.append(f'    M{m["n"]}["{m["n"]} · {mermaid_text(m["titulo"])}"]')
    for i in range(1, len(modulos)):
        L.append(f"    M{i} --> M{i + 1}")
    L.append("```\n")
    for m in modulos:
        cs = [c for c in clases if c["modulo"] == m["n"]]
        L.append(f"## Módulo {m['n']} · {m['titulo']}\n")
        L.append(f"{m['descripcion']}\n")
        L.append("| Clase | Título | Contenidos | Nivel | Min |")
        L.append("|---|---|---|---|:-:|")
        L += [f"| [{mid(b, c['n'])}](clase-{c['n']:03d}.md){' ✅' if c['estado'] == 'desarrollada' else ''} | {md_escape_cell(c['titulo'])} | "
              f"{md_escape_cell('; '.join(c.get('contenidos', [])))} | {c['nivel']} | {c['duracion_min']} |" for c in cs]
        if m.get("proyecto"):
            L.append(f"\n**Producto integrador del módulo:** {m['proyecto']}\n")
        else:
            L.append("")
    lab = BASE / "laboratorios" / "avanzados"
    L.append("## 🧪 Recursos del bloque\n")
    L.append(f"- [Laboratorios del programa](../../LABORATORIOS.md)")
    L.append(f"- [Rutas por rol](../../rutas/RUTAS.md)")
    L.append(f"- [Rúbrica](../../evaluaciones/RUBRICA.md) · [Glosario](../../docs/GLOSARIO.md) · [Bibliografía](../../fuentes/BIBLIOGRAFIA.md)\n")
    return "\n".join(L) + "\n"


def render_indice(programa, datos):
    total = sum(len(v[1]) for v in datos.values())
    L = ["# 📋 Índice de clases\n"]
    L.append(f"<sub>[🏠 Inicio](../README.md) · [🗺️ Programa](../docs/PROGRAMA.md) · [🧭 Rutas](../rutas/RUTAS.md)</sub>\n")
    L.append(f"**{total:,} clases** en **{len(datos)} bloques** y **{sum(len(v[0]) for v in datos.values())} módulos**. "
             "Generado desde `datos/` por `herramientas/construir.py`.\n".replace(",", "."))
    for et in programa["etapas"]:
        L.append(f"## {EMOJI_ETAPA[et['id']]} Etapa {et['id']} · {et['nombre']}\n")
        for b in et["bloques"]:
            if b not in datos:
                continue
            bl = programa["bloques"][b - 1]
            modulos, clases = datos[b]
            L.append(f"### [Bloque {b:02d} · {bl['titulo']}](bloque-{b:02d}/README.md)\n")
            for m in modulos:
                cs = [c for c in clases if c["modulo"] == m["n"]]
                enlaces = " · ".join(f"[{c['n']:03d} {c['titulo']}](bloque-{b:02d}/clase-{c['n']:03d}.md)" for c in cs)
                L.append(f"- **{m['n']}. {m['titulo']}:** {enlaces}")
            L.append("")
    return "\n".join(L) + "\n"


def catalogo(programa, datos):
    filas = []
    for b, (modulos, clases) in sorted(datos.items()):
        bl = programa["bloques"][b - 1]
        et = etapa_de(programa, b)
        mt = {m["n"]: m["titulo"] for m in modulos}
        for c in clases:
            filas.append({
                "id": mid(b, c["n"]), "etapa": et["id"], "bloque": b, "bloque_titulo": bl["titulo"],
                "modulo": c["modulo"], "modulo_titulo": mt[c["modulo"]], "clase": c["n"], "titulo": c["titulo"],
                "nivel": c["nivel"], "duracion_min": c["duracion_min"],
                "ruta": f"curriculo/bloque-{b:02d}/clase-{c['n']:03d}.md",
                "prerrequisitos": [mid(b, p) for p in c.get("prerrequisitos", [])],
                "estado": c["estado"], "contenidos": c.get("contenidos", []),
                "conceptos": [k["termino"] for k in c.get("conceptos", [])],
                "tiene_formula": bool(c.get("formula")), "ejercicios": len(c.get("ejercicios", [])),
                "fuentes": c.get("fuentes", []), "legado": c.get("legado", []),
            })
    return filas


def catalogo_csv(filas):
    buf = io.StringIO()
    cols = list(filas[0].keys()) if filas else []
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for f in filas:
        w.writerow({k: (" | ".join(v) if isinstance(v, list) else v) for k, v in f.items()})
    return buf.getvalue()


def render_glosario(datos):
    entradas = {}
    for k in cargar(DATOS / "glosario_base.json"):
        entradas[norm(k["termino"])] = {"termino": k["termino"], "definicion": k["definicion"], "clases": []}
    for b, (_, clases) in sorted(datos.items()):
        for c in clases:
            for k in c.get("conceptos", []):
                clave = norm(k["termino"])
                if clave not in entradas:
                    entradas[clave] = {"termino": k["termino"], "definicion": k["definicion"], "clases": []}
                entradas[clave]["clases"].append((b, c["n"]))
    orden = sorted(entradas.values(), key=lambda x: norm(x["termino"]))
    L = ["<div align=\"center\">\n", "# 📖 Glosario\n",
         f"**{len(orden):,} términos** del glosario base y de las clases desarrolladas\n".replace(",", "."),
         "[🏠 Inicio](../README.md) · [📋 Índice](../curriculo/INDICE.md) · [📖 Docs](README.md)\n", "</div>\n", "---\n",
         "Definiciones didácticas. Para uso técnico consulta el *International Meteorological Vocabulary* (OMM-N.° 182) "
         "y la terminología de la UNDRR. Se genera automáticamente: cada término enlaza a la primera clase que lo define y a las demás que lo usan.\n"]
    letra = None
    for x in orden:
        ini = norm(x["termino"])[:1].upper() or "#"
        if ini.isdigit():
            ini = "0–9"
        if ini != letra:
            letra = ini
            L.append(f"\n## {letra}\n")
            L.append("| Término | Definición | Clases |")
            L.append("|---|---|---|")
        cl = ", ".join(f"[{mid(b, n)}](../curriculo/bloque-{b:02d}/clase-{n:03d}.md)" for b, n in x["clases"][:4]) or "—"
        if len(x["clases"]) > 4:
            cl += f" +{len(x['clases']) - 4}"
        L.append(f"| **{md_escape_cell(x['termino'])}** | {md_escape_cell(x['definicion'])} | {cl} |")
    return "\n".join(L) + "\n", len(orden)


def render_mapeo(programa, datos):
    destino = {}
    for b, (_, clases) in datos.items():
        for c in clases:
            for lg in c.get("legado", []):
                destino[lg] = (b, c["n"], c["titulo"])
    L = ["# Mapeo de la edición de 950 clases a la edición actual\n",
         "<sub>[🏠 Inicio](../README.md) · [Notas de revisión](NOTAS_DE_REVISION_950.md)</sub>\n",
         "Cada clase de la edición anterior (conservada intacta en [`edicion_950_curriculo/`](edicion_950_curriculo/) y verificada por SHA-256) "
         "tiene un destino en la edición actual. Varias clases heredadas pueden integrarse en una sola cuando trataban el mismo tema.\n",
         f"**Cubiertas:** {len(destino)} de {sum(len(bl['legado']) for bl in programa['bloques'])}.\n",
         "| ID 950 | Título 950 | Clase actual |", "|---|---|---|"]
    for bl in programa["bloques"]:
        for lg in bl["legado"]:
            if lg["id"] in destino:
                b, n, t = destino[lg["id"]]
                dest = f"[{mid(b, n)} · {md_escape_cell(t)}](../curriculo/bloque-{b:02d}/clase-{n:03d}.md)"
            else:
                dest = "pendiente"
            L.append(f"| `{lg['id']}` | {md_escape_cell(lg['titulo'])} | {dest} |")
    return "\n".join(L) + "\n"


def render_programa(programa, datos):
    total = sum(len(v[1]) for v in datos.values())
    mods = sum(len(v[0]) for v in datos.values())
    horas = sum(c["duracion_min"] for v in datos.values() for c in v[1]) / 60
    L = ["<div align=\"center\">\n", "# 🗺️ El programa completo\n",
         f"**{programa['titulo']} · {miles(total)} clases · {mods} módulos · {len(datos)} bloques · {len(programa['etapas'])} etapas**\n",
         "[🏠 Inicio](../README.md) · [👋 Empieza aquí](EMPIEZA-AQUI.md) · [📋 Índice](../curriculo/INDICE.md) · [🧭 Rutas](../rutas/RUTAS.md) · [📖 Docs](README.md)\n",
         "</div>\n", "---\n", "![Mapa de los bloques](../assets/mapa-bloques.svg)\n",
         f"Unas **{miles(round(horas))} horas** de estudio estimadas, sin semestres ni plazos obligatorios. Generado desde `datos/` por `herramientas/construir.py`.\n",
         "## Etapas\n", "```mermaid", "flowchart LR"]
    for et in programa["etapas"]:
        bs = et["bloques"]
        L.append(f'    E{et["id"]}["{et["id"]} · {mermaid_text(et["nombre"])} · bloques {rango_bloques(et)}"]')
    for i in range(1, len(programa["etapas"])):
        L.append(f"    E{i} --> E{i + 1}")
    L.append("```\n")
    L.append("| Etapa | Bloques | Módulos | Clases | Horas |")
    L.append("|---|:-:|:-:|:-:|:-:|")
    for et in programa["etapas"]:
        bs = [b for b in et["bloques"] if b in datos]
        nm = sum(len(datos[b][0]) for b in bs)
        nc = sum(len(datos[b][1]) for b in bs)
        h = sum(c["duracion_min"] for b in bs for c in datos[b][1]) / 60
        L.append(f"| {EMOJI_ETAPA[et['id']]} {et['nombre']} | {rango_bloques(et)} | {nm} | {nc} | {h:.0f} |")
    L.append("\n## Bloques\n")
    L.append("| # | Bloque | Módulos | Clases | Resultado de aprendizaje |")
    L.append("|:-:|---|:-:|:-:|---|")
    for bl in programa["bloques"]:
        b = bl["n"]
        if b not in datos:
            continue
        L.append(f"| {b:02d} | [{bl['titulo']}](../curriculo/bloque-{b:02d}/README.md) | {len(datos[b][0])} | {len(datos[b][1])} | {md_escape_cell(bl['objetivo'])} |")
    L.append("\n## Módulos de cada bloque\n")
    for bl in programa["bloques"]:
        b = bl["n"]
        if b not in datos:
            continue
        modulos, clases = datos[b]
        partes = [f"{m['n']}. {m['titulo']} ({sum(1 for c in clases if c['modulo'] == m['n'])})" for m in modulos]
        L.append(f"- **[{b:02d} · {bl['titulo']}](../curriculo/bloque-{b:02d}/README.md):** " + " · ".join(partes))
    niveles = {k: sum(1 for v in datos.values() for c in v[1] if c["nivel"] == k) for k in ("inicial", "intermedio", "avanzado")}
    formulas = sum(1 for v in datos.values() for c in v[1] if c.get("formula"))
    L.append("\n## Composición\n")
    L.append("| Indicador | Valor |")
    L.append("|---|---|")
    L.append(f"| Clases de nivel inicial / intermedio / avanzado | {niveles['inicial']} / {niveles['intermedio']} / {niveles['avanzado']} |")
    L.append(f"| Clases con formulación matemática | {formulas} |")
    des = sum(1 for v in datos.values() for c in v[1] if c["estado"] == "desarrollada")
    L.append(f"| Clases desarrolladas / planificadas | {des} / {total - des} |")
    L.append(f"| Contenidos específicos definidos | {sum(len(c.get('contenidos', [])) for v in datos.values() for c in v[1])} |")
    L.append(f"| Clases que integran material de la edición anterior | {sum(1 for v in datos.values() for c in v[1] if c.get('legado'))} |")
    L.append("\n## Estándar de una clase desarrollada\n")
    L.append("Pregunta guía · objetivos observables · conceptos clave · desarrollo · formulación (si corresponde) · esquema · ejemplo resuelto · contexto chileno · errores frecuentes · práctica segura · tres ejercicios con solución · recuperación activa · evaluación · fuentes · cierre. Ver [estándar de clase](ESTANDAR_DE_CLASE.md).\n")
    return "\n".join(L) + "\n"


def render_bibliografia(bib, datos):
    uso = {k: 0 for k in bib}
    for v in datos.values():
        for c in v[1]:
            for f in c.get("fuentes", []):
                uso[f] += 1
    L = ["# 📚 Bibliografía\n",
         "<sub>[🏠 Inicio](../README.md) · [Fuentes oficiales](FUENTES_OFICIALES.md) · [📋 Índice](../curriculo/INDICE.md)</sub>\n",
         f"**{len(bib)} referencias** verificables. Las clases solo pueden citar estas obras, por su ID. "
         "La columna «Clases» indica cuántas clases la citan. Generado por `herramientas/construir.py` desde `datos/bibliografia.json`.\n",
         "| ID | Referencia | Tipo | Clases |", "|---|---|---|:-:|"]
    for k in sorted(bib, key=lambda x: (bib[x]["tipo"], x)):
        L.append(f"| `{k}` | {md_escape_cell(bib[k]['cita'])} | {bib[k]['tipo']} | {uso[k]} |")
    return "\n".join(L) + "\n"


def rango_bloques(et):
    b = et["bloques"]
    return f"{b[0]:02d}" if len(b) == 1 else f"{b[0]:02d}–{b[-1]:02d}"


def miles(n):
    return f"{n:,}".replace(",", ".")


def bloques_readme(programa, datos):
    filas = [c for v in datos.values() for c in v[1]]
    total = len(filas)
    mods = sum(len(v[0]) for v in datos.values())
    horas = round(sum(c["duracion_min"] for c in filas) / 60)
    contenidos = sum(len(c.get("contenidos", [])) for c in filas)
    cifras = (f"## **{miles(total)} clases · {mods} módulos · {len(datos)} bloques · {len(programa['etapas'])} etapas**\n\n"
              f"[![Clases](https://img.shields.io/badge/clases-{miles(total)}%20·%20{mods}%20módulos-0284c7?style=for-the-badge)](curriculo/INDICE.md)\n"
              f"[![Contenidos](https://img.shields.io/badge/contenidos%20específicos-{miles(contenidos)}-0f766e?style=for-the-badge)](curriculo/INDICE.md)\n"
              f"[![Horas](https://img.shields.io/badge/estudio-≈{miles(horas)}%20h-7c3aed?style=for-the-badge)](docs/PROGRAMA.md)")
    L = ["| Etapa | Bloques | Módulos | Clases | Qué se aprende |", "|---|:-:|:-:|:-:|---|"]
    for et in programa["etapas"]:
        bs = [b for b in et["bloques"] if b in datos]
        nm = sum(len(datos[b][0]) for b in bs)
        nc = sum(len(datos[b][1]) for b in bs)
        temas = ", ".join(programa["bloques"][b - 1]["titulo"].split(":")[0] for b in et["bloques"])
        rango = f"{et['bloques'][0]:02d}" if len(et["bloques"]) == 1 else f"{et['bloques'][0]:02d}–{et['bloques'][-1]:02d}"
        L.append(f"| {EMOJI_ETAPA[et['id']]} **{et['nombre']}** | {rango} | {nm} | {nc} | {temas} |")
    etapas = "\n".join(L)
    ej = next(((b, c) for b, v in sorted(datos.items()) for c in v[1] if "Clausius" in c["titulo"]), None)
    if ej is None:
        b, c = min(datos), datos[min(datos)][1][0]
    else:
        b, c = ej
    ejemplo = f"Mira una clase completa como ejemplo: [{mid(b, c['n'])} · {c['titulo']}](curriculo/bloque-{b:02d}/clase-{c['n']:03d}.md)."
    return {"cifras": cifras, "etapas": etapas, "ejemplo": ejemplo}


def aplicar_marcadores(texto, bloques):
    for k, v in bloques.items():
        texto = re.sub(rf"<!-- {k}:inicio -->.*?<!-- {k}:fin -->", lambda m: f"<!-- {k}:inicio -->\n{v}\n<!-- {k}:fin -->", texto, flags=re.S)
    return texto


def salidas(programa, bib, datos):
    out = {}
    legado_tit = {lg["id"]: lg["titulo"] for bl in programa["bloques"] for lg in bl["legado"]}
    for b, (modulos, clases) in datos.items():
        bl = programa["bloques"][b - 1]
        et = etapa_de(programa, b)
        mods = {m["n"]: m for m in modulos}
        out[f"curriculo/bloque-{b:02d}/README.md"] = render_bloque(programa, bl, modulos, clases)
        for c in clases:
            ruta = f"curriculo/bloque-{b:02d}/clase-{c['n']:03d}.md"
            if c["estado"] == "desarrollada":
                out[ruta] = render_clase(bl, et, mods[c["modulo"]], c, len(clases), bib, legado_tit)
            else:
                out[ruta] = render_ficha_plan(bl, et, mods[c["modulo"]], c, len(clases), legado_tit)
    out["curriculo/INDICE.md"] = render_indice(programa, datos)
    filas = catalogo(programa, datos)
    out["curriculo/catalogo.json"] = json.dumps(filas, ensure_ascii=False, indent=1) + "\n"
    out["curriculo/catalogo.csv"] = catalogo_csv(filas)
    out["docs/GLOSARIO.md"], _ = render_glosario(datos)
    out["auditoria/MAPEO_950.md"] = render_mapeo(programa, datos)
    out["docs/PROGRAMA.md"] = render_programa(programa, datos)
    out["fuentes/BIBLIOGRAFIA.md"] = render_bibliografia(bib, datos)
    out["README.md"] = aplicar_marcadores((BASE / "README.md").read_text(encoding="utf-8"), bloques_readme(programa, datos))
    return out


def main(argv):
    programa = cargar(DATOS / "programa.json")
    bib = {x["id"]: x for x in cargar(DATOS / "bibliografia.json")}
    solo = int(argv[argv.index("--bloque") + 1]) if "--bloque" in argv else None
    parcial = "--parcial" in argv
    e, datos = validar(programa, bib, solo, parcial)
    if e:
        print(f"{len(e)} errores:")
        for x in e[:200]:
            print("  -", x)
        return 1
    if solo:
        m, c = datos.get(solo, ([], []))
        pal = sum(palabras(json.dumps(x, ensure_ascii=False)) for x in c)
        meta = programa["bloques"][solo - 1]["meta_clases"]
        print(f"OK bloque {solo}: {len(m)} módulos, {len(c)} clases (meta {meta}, mínimo {round(meta * 0.9)}), "
              f"~{pal // max(len(c), 1)} palabras por clase.")
        return 0
    out = salidas(programa, bib, datos)
    if "--check" in argv:
        viejos = [p for p, t in out.items() if not (BASE / p).exists() or (BASE / p).read_text(encoding="utf-8") != t]
        existentes = {str(p.relative_to(BASE)) for p in CURR.glob("bloque-*/*.md")}
        sobrantes = sorted(existentes - set(out))
        if viejos or sobrantes:
            print(f"Salidas desactualizadas: {len(viejos)}; sobrantes: {len(sobrantes)}. Ejecuta herramientas/construir.py")
            for p in (viejos + sobrantes)[:20]:
                print("  -", p)
            return 1
        print(f"OK: {len(out)} archivos generados al día.")
        return 0
    for p in CURR.glob("bloque-*/*.md"):
        if str(p.relative_to(BASE)) not in out:
            p.unlink()
    for p, t in out.items():
        (BASE / p).parent.mkdir(parents=True, exist_ok=True)
        (BASE / p).write_text(t, encoding="utf-8")
    total = sum(len(v[1]) for v in datos.values())
    print(f"Construido: {len(datos)} bloques, {sum(len(v[0]) for v in datos.values())} módulos, {total} clases, {len(out)} archivos.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
