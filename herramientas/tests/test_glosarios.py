import sys
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "herramientas"))
import glosarios as g  # noqa: E402


class TestGlosarios(unittest.TestCase):
    def test_clave_ignora_tildes_y_signos(self):
        self.assertEqual(g.clave("Índice de Calor (IC)"), "indice de calor  ic")
        self.assertEqual(g.letra("Ábaco"), "A")
        self.assertEqual(g.letra("ñandú"), "N")

    def test_ancla_como_github(self):
        self.assertEqual(g.ancla("presión de vapor de saturación"), "presión-de-vapor-de-saturación")
        self.assertEqual(g.ancla("número de Richardson (Ri)"), "número-de-richardson-ri")

    def test_enlace_con_clases_por_palabra_completa(self):
        catalogo = [
            {"id": "MET-03-001", "bloque": 3, "titulo": "La presión atmosférica", "contenidos": ["barómetro"], "ruta": "x"},
            {"id": "MET-03-002", "bloque": 3, "titulo": "Presiones parciales", "contenidos": ["ley de Dalton"], "ruta": "y"},
            {"id": "MET-07-001", "bloque": 7, "titulo": "Presión en nubes", "contenidos": [], "ruta": "z"},
        ]
        rel = g.clases_por_termino([{"termino": "presión", "bloques": [3]}], catalogo)
        self.assertEqual([r["id"] for r in rel["presión"]], ["MET-03-001"])

    def test_datos_reales_validos(self):
        self.assertEqual(g.validar(), [])


if __name__ == "__main__":
    unittest.main()
