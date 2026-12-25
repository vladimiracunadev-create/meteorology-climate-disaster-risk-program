#!/usr/bin/env python3
"""Confirma 20 bloques, 400 clases, identificadores únicos y archivos esperados."""
from pathlib import Path
import csv
BASE = Path(__file__).resolve().parents[1]
with (BASE/'curriculo'/'catalogo.csv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==400, f'Esperadas 400 clases, existen {len(rows)}'
assert len(set(r['id'] for r in rows))==400
assert len(set(r['bloque'] for r in rows))==20
for r in rows:
    assert (BASE/r['ruta']).exists(), r['ruta']
print('VALIDADO: 20 bloques, 400 fichas, 400 rutas y IDs únicos.')
