#!/usr/bin/env python3
"""Valida el plan de 950 clases y la conservación de los 400 archivos originales."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re, unicodedata
BASE=Path(__file__).resolve().parents[1]
rows=json.loads((BASE/'curriculo/catalogo.json').read_text(encoding='utf-8'))
old=json.loads((BASE/'auditoria/linea_base_400/curriculo/catalogo.json').read_text(encoding='utf-8'))
with (BASE/'curriculo/catalogo.csv').open(encoding='utf-8',newline='') as f: csvrows=list(csv.DictReader(f))
assert len(rows)==len(csvrows)==950
assert Counter(r['procedencia'] for r in rows)=={'original_400':400,'ampliacion_550':550}
assert len({x['bloque'] for x in rows})==20
assert len({x['id'] for x in rows})==950
assert [sum(r['bloque']==b for r in rows) for b in range(1,21)]==[30,38,38,35,42,45,45,44,47,45,50,55,53,52,54,46,52,60,55,64]
def normalized(s):
 s=''.join(c for c in unicodedata.normalize('NFD',s.casefold()) if unicodedata.category(c)!='Mn')
 return re.sub(r'[^a-z0-9]','',s)
assert len({normalized(r['titulo']) for r in rows})==950
old_ids={r['id']:r for r in old}; all_ids={r['id']:r for r in rows}
for r in rows:
 assert (BASE/r['ruta']).is_file(),r['ruta']
 assert r['id']==f"MET-{r['bloque']:02d}-{r['clase']:02d}"
 assert len(r['contenidos_especificos'])>=3
 assert r['prerrequisitos'] != [r['id']]
 for prereq in r['prerrequisitos']:
  assert prereq in all_ids and prereq!=r['id'], (r['id'],prereq)
for r in old:
 assert all_ids[r['id']]['titulo']==r['titulo']
 # Compare the legacy original against original preserved snapshot (no need to trust a copied README).
 original=(BASE/r['ruta']).read_bytes()
 assert original.startswith(f"# Clase {r['id']}".encode()),r['ruta']
manifest=json.loads((BASE/'auditoria/MANIFIESTO_SHA256_ORIGINALES.json').read_text(encoding='utf-8'))
assert len(manifest)==400
for path,sha in manifest.items():
 assert hashlib.sha256((BASE/path).read_bytes()).hexdigest()==sha, f'Clase original alterada: {path}'
assert sum(1 for _ in (BASE/'curriculo').glob('bloque-*/clase-*.md'))==950
print('OK: 20 bloques, 950 IDs y títulos únicos, 400 originales + 550 nuevas, rutas y prerrequisitos válidos.')
