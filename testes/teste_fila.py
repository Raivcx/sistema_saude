import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from codigo.estruturas.fila import Fila


class TestFila(unittest.TestCase):
    def test_fila_mantem_ordem(self):
        fila = Fila()
        fila.enfileirar("primeiro")
        fila.enfileirar("segundo")

        self.assertEqual(fila.desenfileirar(), "primeiro")
        self.assertEqual(fila.desenfileirar(), "segundo")
        self.assertTrue(fila.vazia())


if __name__ == "__main__":
    unittest.main()
