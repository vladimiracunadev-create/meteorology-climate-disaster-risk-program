#!/usr/bin/env python3
"""Chequeos iniciales en datos SINTÉTICOS; anomalías se reportan, nunca inventan."""
from pathlib import Path
import csv
BASE = Path(__file__).resolve().parents[1]

def revisar(path):
    hallazgos=[]
    with Path(path).open(newline='', encoding='utf-8') as f:
        for num, r in enumerate(csv.DictReader(f), start=2):
            if not r['temp_c'].strip(): hallazgos.append((num,'Temperatura faltante'))
            try:
                h=float(r['humedad_relativa_pct'])
                if not 0<=h<=100: hallazgos.append((num,'Humedad fuera de 0–100 %'))
            except (ValueError,TypeError): hallazgos.append((num,'Humedad no numérica'))
    return hallazgos

if __name__=='__main__':
    print('SIMULACIÓN EDUCATIVA, NO PRONÓSTICO NI ALERTA')
    for line, issue in revisar(BASE/'datos'/'calidad_sintetica.csv'):
        print(f'Línea {line}: {issue}')
