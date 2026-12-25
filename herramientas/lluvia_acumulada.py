#!/usr/bin/env python3
"""Enseñanza: la misma suma puede ocultar distinta intensidad. DATOS SINTÉTICOS."""
import csv
from pathlib import Path
from collections import defaultdict
BASE = Path(__file__).resolve().parents[1]

def resumir(path):
    vals=defaultdict(list)
    with Path(path).open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            mm = float(row['precipitacion_mm'])
            if mm < 0: raise ValueError('Precipitación negativa')
            vals[row['escenario']].append(mm)
    return {s:{'total_mm':round(sum(v),3),'max_intervalo_mm':max(v),'n_intervalos':len(v)} for s,v in vals.items()}

if __name__=='__main__':
    print('SIMULACIÓN EDUCATIVA, NO PRONÓSTICO NI ALERTA')
    for s,v in resumir(BASE/'datos'/'lluvias_sinteticas.csv').items():
        print(s, v)
