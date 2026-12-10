"""Price tests for the VALLEVERDE pricing engine (sistema/calcular_precio.py).

Every expected value here was worked out by hand from the prices Gian set
(valid since 24/11/2026), not copied from the engine's output. If a test fails,
either a price changed on purpose (then Gian approved it and the test is updated
in the same commit) or something broke the engine by accident.

Both /presu and the automatic budget (auto.py) use this single engine.

Run from the repo folder:
    python -m unittest discover -s sistema/tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from calcular_precio import calcular  # noqa: E402


def item(res, servicio):
    for i in res["items"]:
        if i["servicio"] == servicio:
            return i
    raise AssertionError(f"No item '{servicio}' in {[i['servicio'] for i in res['items']]}")


class PreciosVigentes(unittest.TestCase):
    """Fixed per-person prices since 24/11/2026."""

    def test_barra_adultos_27169(self):
        self.assertEqual(item(calcular(50), "Barra adultos")["precio_unitario"], 27169)

    def test_barra_no_depende_de_invitados(self):
        for n in (25, 50, 90):
            self.assertEqual(item(calcular(n), "Barra adultos")["precio_unitario"], 27169)

    def test_bebida_de_mesa_14175(self):
        for n in (25, 50, 90):
            self.assertEqual(item(calcular(n, bebida_mesa=True), "Bebida de Mesa")["precio_unitario"], 14175)

    def test_mesa_de_postres_16491(self):
        self.assertEqual(item(calcular(50, mesa_postres=True), "Mesa de Postres")["precio_unitario"], 16491)


class TablaDelSalon(unittest.TestCase):
    TABLA = {25: 65520, 30: 55440, 35: 47880, 40: 42840, 45: 40320,
             50: 37800, 60: 36540, 70: 35280, 80: 34020, 90: 32760}

    def test_cada_fila(self):
        for n, precio in self.TABLA.items():
            with self.subTest(invitados=n):
                self.assertEqual(item(calcular(n), "Salón")["precio_unitario"], precio)

    def test_entre_filas_toma_la_de_abajo(self):
        self.assertEqual(item(calcular(55), "Salón")["precio_unitario"], 37800)
        self.assertEqual(item(calcular(69), "Salón")["precio_unitario"], 36540)

    def test_menos_de_25_va_con_25(self):
        self.assertEqual(item(calcular(18), "Salón")["precio_unitario"], 65520)

    def test_mas_de_90_va_con_90(self):
        self.assertEqual(item(calcular(130), "Salón")["precio_unitario"], 32760)


class Catering(unittest.TestCase):
    def test_finger_desde_68_es_fijo_26250(self):
        for n in (68, 75, 90, 120):
            with self.subTest(invitados=n):
                self.assertEqual(item(calcular(n, finger_food=True), "Finger Food")["precio_unitario"], 26250)

    def test_finger_hasta_67_sigue_la_tabla(self):
        self.assertEqual(item(calcular(67, finger_food=True), "Finger Food")["precio_unitario"], 27197)
        self.assertEqual(item(calcular(50, finger_food=True), "Finger Food")["precio_unitario"], 28433)

    def test_pizza_nunca_baja_del_piso_19425(self):
        self.assertEqual(item(calcular(90, pizza=True), "Degustación de Pizzas")["precio_unitario"], 19425)

    def test_pizza_en_escala_chica_usa_la_tabla_si_da_mas(self):
        self.assertEqual(item(calcular(20, pizza=True), "Degustación de Pizzas")["precio_unitario"], 20938)


class EventosCompletos(unittest.TestCase):
    def test_50_con_finger_y_postres(self):
        # Salón 37.800 + barra 27.169 + finger 28.433 + postres 16.491, por 50.
        res = calcular(50, finger_food=True, mesa_postres=True)
        self.assertEqual(res["total_final"], 5_494_650)

    def test_cumple_15_con_60_invitados(self):
        # 20 adultos y 40 adolescentes: salón 36.540 para los 60, barra adultos 27.169 x 20,
        # barra adolescentes al 70% (19.018) x 40.
        res = calcular(60, adultos=20, adolescentes=40, teen_con_barra=True)
        salon = item(res, "Salón")["total"] + item(res, "Salón (Adolescentes)")["total"]
        self.assertEqual(salon, 2_192_400)
        self.assertEqual(item(res, "Barra adolescentes")["precio_unitario"], 19018)
        self.assertEqual(res["total_final"], 2_192_400 + 543_380 + 760_720)

    def test_solo_salon_no_lleva_barra(self):
        res = calcular(40, solo_salon=True)
        self.assertEqual([i["servicio"] for i in res["items"]], ["Salón"])
        self.assertEqual(res["total_final"], 42840 * 40)


class Reglas(unittest.TestCase):
    def test_hora_extra_suma_un_sexto_a_salon_y_barra(self):
        res = calcular(50, horas_extra=1)
        self.assertEqual(item(res, "Salón")["precio_unitario"], 44100)        # 37.800 x 7/6
        self.assertEqual(item(res, "Barra adultos")["precio_unitario"], 31697)  # 27.169 x 7/6

    def test_hora_extra_no_toca_el_catering(self):
        res = calcular(50, horas_extra=2, finger_food=True)
        self.assertEqual(item(res, "Finger Food")["precio_unitario"], 28433)

    def test_ninos_pagan_mitad_de_salon_y_medio_catering(self):
        res = calcular(40, adultos=36, ninos=4, finger_food=True)
        self.assertEqual(item(res, "Niños (<12) - Tarifa 50% Salón")["precio_unitario"], 21420)
        self.assertEqual(item(res, "Finger Food")["cantidad"], 38)   # 36 + 4 x 0,5

    def test_ninos_no_pagan_barra(self):
        res = calcular(40, adultos=36, ninos=4)
        self.assertEqual(item(res, "Barra adultos")["cantidad"], 36)

    def test_ajuste_general(self):
        self.assertEqual(item(calcular(50, ajuste_general_pct=0.10), "Salón")["precio_unitario"], 41580)


if __name__ == "__main__":
    unittest.main()
