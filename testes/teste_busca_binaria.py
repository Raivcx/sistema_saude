import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from codigo.estruturas.busca_binaria import busca_binaria_recursiva


class TestBuscaBinaria(unittest.TestCase):
    def test_encontra_cliente(self):
        clientes = [
            {"id": 1, "nome": "Ana"},
            {"id": 2, "nome": "Bruno"},
            {"id": 3, "nome": "Carla"},
        ]

        cliente = busca_binaria_recursiva(clientes, 2)

        self.assertEqual(cliente["nome"], "Bruno")

    def test_retorna_none_quando_nao_encontra(self):
        clientes = [
            {"id": 1, "nome": "Ana"},
            {"id": 2, "nome": "Bruno"},
        ]

        cliente = busca_binaria_recursiva(clientes, 9)

        self.assertIsNone(cliente)


if __name__ == "__main__":
    unittest.main()
