#!/usr/bin/env python3
"""Valida el currículo publicado y la integridad del archivo histórico.

Comprueba:
- catálogo (JSON y CSV) coherente, IDs y títulos únicos, archivos existentes;
- cada clase con su encabezado; las desarrolladas con secciones obligatorias y extensión mínima, las planificadas con 3 a 6 contenidos;
- las 950 clases de la edición anterior tienen exactamente un destino (campo `legado`);
- las 400 fichas originales archivadas conservan su huella SHA-256.

Uso: python herramientas/validar_curriculo.py     (solo biblioteca estándar)
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ARCHIVO = BASE / "auditoria" / "edicion_950_curriculo"
SECCIONES = ["## 🎯 Objetivos", "## 🔑 Conceptos clave", "## 📖 Desarrollo", "## 🗺️ Esquema",
             "## ✍️ Ejemplo resuelto", "## 🇨🇱 En Chile", "## 🧪 Práctica", "## 📝 Ejercicios",
             "## 📚 Fuentes", "## 🔚 Cierre"]
MIN_PALABRAS = 900


def norm(s: str) -> str:
    s = "".join(c for c in unicodedata.normalize("NFD", s.casefold()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)


def main() -> int:
    err: list[str] = []
    programa = json.loads((BASE / "datos/programa.json").read_text(encoding="utf-8"))
    filas = json.loads((BASE / "curriculo/catalogo.json").read_text(encoding="utf-8"))
    with (BASE / "curriculo/catalogo.csv").open(encoding="utf-8", newline="") as f:
        csv_filas = list(csv.DictReader(f))

    if len(filas) != len(csv_filas):
        err.append(f"catálogo JSON ({len(filas)}) y CSV ({len(csv_filas)}) no coinciden")
    ids = [r["id"] for r in filas]
    if len(set(ids)) != len(ids):
        err.append("IDs repetidos en el catálogo")
    dup = [t for t, n in Counter(norm(r["titulo"]) for r in filas).items() if n > 1]
    if dup:
        err.append(f"{len(dup)} títulos repetidos (normalizados)")
    bloques = {r["bloque"] for r in filas}
    if bloques != {b["n"] for b in programa["bloques"]}:
        err.append(f"bloques del catálogo {sorted(bloques)} no coinciden con datos/programa.json")

    cortas = 0
    for r in filas:
        if r["id"] != f"MET-{r['bloque']:02d}-{r['clase']:03d}":
            err.append(f"{r['id']}: ID no coincide con bloque/clase")
        p = BASE / r["ruta"]
        if not p.is_file():
            err.append(f"{r['id']}: falta {r['ruta']}")
            continue
        t = p.read_text(encoding="utf-8")
        if not t.startswith(f"# {r['id']} · "):
            err.append(f"{r['id']}: encabezado incorrecto")
        if r["estado"] == "desarrollada":
            faltan = [s for s in SECCIONES if s not in t]
            if faltan:
                err.append(f"{r['id']}: faltan secciones {faltan}")
            if len(re.findall(r"\w+", t)) < MIN_PALABRAS:
                cortas += 1
        elif r["estado"] == "planificada":
            if "## 📌 Contenidos" not in t or not 3 <= len(r["contenidos"]) <= 6:
                err.append(f"{r['id']}: ficha de plan sin contenidos válidos")
        else:
            err.append(f"{r['id']}: estado desconocido {r['estado']!r}")
        for pre in r["prerrequisitos"]:
            if pre not in ids or pre >= r["id"]:
                err.append(f"{r['id']}: prerrequisito inválido {pre}")
    if cortas:
        err.append(f"{cortas} clases con menos de {MIN_PALABRAS} palabras")

    # Edición anterior: cada clase heredada tiene exactamente un destino.
    antiguas = json.loads((ARCHIVO / "catalogo.json").read_text(encoding="utf-8"))
    destinos = Counter(lg for r in filas for lg in r["legado"])
    sin = [a["id"] for a in antiguas if destinos[a["id"]] == 0]
    dobles = [k for k, v in destinos.items() if v > 1]
    ajenos = set(destinos) - {a["id"] for a in antiguas}
    if sin:
        err.append(f"{len(sin)} clases de la edición 950 sin destino (p. ej. {sin[:5]})")
    if dobles:
        err.append(f"{len(dobles)} clases de la edición 950 con más de un destino (p. ej. {dobles[:5]})")
    if ajenos:
        err.append(f"legado con IDs inexistentes: {sorted(ajenos)[:5]}")

    # Archivo histórico intacto.
    if sum(1 for _ in ARCHIVO.glob("bloque-*/clase-*.md")) != 950:
        err.append("el archivo de la edición 950 no tiene 950 fichas")
    manifiesto = json.loads((BASE / "auditoria/MANIFIESTO_SHA256_ORIGINALES.json").read_text(encoding="utf-8"))
    if len(manifiesto) != 400:
        err.append("el manifiesto debe listar 400 fichas originales")
    for ruta, sha in manifiesto.items():
        if hashlib.sha256((BASE / ruta).read_bytes()).hexdigest() != sha:
            err.append(f"ficha original alterada: {ruta}")

    if err:
        print(f"{len(err)} errores:")
        for e in err[:100]:
            print("  -", e)
        return 1
    modulos = len({(r["bloque"], r["modulo"]) for r in filas})
    print(f"OK: {len(filas)} clases en {len(bloques)} bloques y {modulos} módulos, IDs y títulos únicos, "
          f"desarrolladas completas (≥{MIN_PALABRAS} palabras), planificadas con contenidos, 950 clases heredadas con destino único, "
          f"400 originales intactas (SHA-256).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
