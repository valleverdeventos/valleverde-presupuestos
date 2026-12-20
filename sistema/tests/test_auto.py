"""Tests for how auto.py turns an order into a budget page.

Run from the repo folder:
    python -m unittest discover -s sistema/tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from auto import armar_datos, totales  # noqa: E402

QUINCE = {"tipo": "cumple_15", "cliente": "Mauro", "fecha": "2027-08-07",
          "invitados": 50, "adultos": 25, "adolescentes": 25}


def nombres(datos):
    return [s["nombre"] for s in datos["servicios"]]


class MauroSoloLoQueEligio(unittest.TestCase):
    """Mauro, 20/12/2026: Gian asked for the hall for 50, the adult bar for 25 and
    finger food for 50. The bot had no field for "no teen bar" or "finger food only",
    so it rebuilt the budget with everything (both bars, pizza, desserts, table drinks)."""

    def setUp(self):
        p = dict(QUINCE, catering="si", catering_elegido=["finger"], sin_barra_teen=True,
                 bebida_mesa=False, slug="mauro-prueba")
        _, self.datos, self.avisos = armar_datos(p)

    def test_only_the_three_services(self):
        self.assertEqual(nombres(self.datos), [
            "Salón (incluye personal completo, DJ y música de ambiente)",
            "Barra de tragos adultos (con alcohol)",
            "Finger Food",
        ])

    def test_quantities(self):
        cant = [s["cantidad"] for s in self.datos["servicios"]]
        self.assertEqual(cant, [50, 25, 50])

    def test_single_proposal_without_options(self):
        self.assertNotIn("opciones", self.datos)
        self.assertEqual(len(totales(self.datos)), 1)

    def test_gian_is_told(self):
        texto = " ".join(self.avisos)
        self.assertIn("sin barra", texto)
        self.assertIn("finger", texto)


class SinCambiosSiNoSePide(unittest.TestCase):
    def test_cumple_15_still_has_both_bars_and_options(self):
        _, datos, _ = armar_datos(dict(QUINCE, catering="si"))
        self.assertIn("Barra de tragos adolescentes (sin alcohol)", nombres(datos))
        self.assertEqual(len(datos["opciones"]), 3)

    def test_pizza_and_desserts_without_finger(self):
        _, datos, _ = armar_datos(dict(QUINCE, catering="si", catering_elegido=["pizza", "postres"]))
        self.assertIn("Degustación de Pizzas", nombres(datos))
        self.assertIn("Mesa de Postres", nombres(datos))
        self.assertNotIn("Finger Food", nombres(datos))

    def test_catering_no_ignores_the_choice(self):
        _, datos, _ = armar_datos(dict(QUINCE, catering="no", catering_elegido=["finger"]))
        self.assertNotIn("Finger Food", nombres(datos))


if __name__ == "__main__":
    unittest.main()
