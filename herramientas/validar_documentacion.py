#!/usr/bin/env python3
"""Comprueba la documentación: enlaces relativos de Markdown y SVG bien formados.

Uso: python herramientas/validar_documentacion.py
Solo biblioteca estándar.
"""
from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

BASE = Path(__file__).resolve().parents[1]
ENLACE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IGNORAR = ("http://", "https://", "mailto:", "#")
EXCLUIR = {".git", ".venv", "node_modules"}
# Instantánea histórica conservada sin cambios: sus enlaces apuntan a la estructura antigua.
HISTORICOS = [BASE / "auditoria" / "linea_base_400", BASE / "auditoria" / "edicion_950_curriculo"]
HISTORICO_ARCHIVOS = {BASE / "auditoria" / "edicion_950_CURRICULO.md"}


def archivos(patron):
    for p in sorted(BASE.rglob(patron)):
        if not EXCLUIR.intersection(p.relative_to(BASE).parts):
            yield p


def main() -> int:
    errores = []
    n_md = n_links = 0
    for md in archivos("*.md"):
        if md in HISTORICO_ARCHIVOS or any(h in md.parents for h in HISTORICOS):
            continue
        n_md += 1
        texto = md.read_text(encoding="utf-8")
        texto = re.sub(r"```.*?```", "", texto, flags=re.S)  # ignora bloques de código
        for destino in ENLACE.findall(texto):
            if destino.startswith(IGNORAR):
                continue
            n_links += 1
            ruta = unquote(destino.split("#", 1)[0])
            if not ruta:
                continue
            objetivo = (md.parent / ruta).resolve()
            if not objetivo.exists():
                errores.append(f"{md.relative_to(BASE)} → {destino}")
    n_svg = 0
    for svg in archivos("*.svg"):
        n_svg += 1
        try:
            raiz = ET.parse(svg).getroot()
        except ET.ParseError as e:
            errores.append(f"{svg.relative_to(BASE)}: SVG mal formado ({e})")
            continue
        if not raiz.tag.endswith("svg"):
            errores.append(f"{svg.relative_to(BASE)}: la raíz no es <svg>")
        if raiz.find("{http://www.w3.org/2000/svg}title") is None:
            errores.append(f"{svg.relative_to(BASE)}: falta <title> accesible")
    if errores:
        print("Errores de documentación:")
        for e in errores:
            print("  -", e)
        return 1
    print(f"OK: {n_md} documentos Markdown, {n_links} enlaces relativos válidos, {n_svg} SVG accesibles y bien formados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
