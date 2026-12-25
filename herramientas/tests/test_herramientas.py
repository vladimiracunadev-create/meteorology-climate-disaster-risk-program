import csv
import unittest
from pathlib import Path
import sys
BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE/'herramientas'))
from lluvia_acumulada import resumir
from calidad_datos import revisar

class TestDidacticos(unittest.TestCase):
    def test_mismo_acumulado_y_distinto_maximo(self):
        d = resumir(BASE/'datos'/'lluvias_sinteticas.csv')
        self.assertEqual(d['A']['total_mm'], d['B']['total_mm'])
        self.assertLess(d['A']['max_intervalo_mm'], d['B']['max_intervalo_mm'])
    def test_hallazgos(self):
        h = revisar(BASE/'datos'/'calidad_sintetica.csv')
        self.assertEqual(len(h),2)

if __name__=='__main__': unittest.main()
