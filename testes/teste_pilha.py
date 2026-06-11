import os
import sys
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from codigo.estruturas.pilha import Pilha


class TestPilha(unittest.TestCase):
    def test_pilha_remove_ultimo(self):
        pilha = Pilha()
        pilha.empilhar("primeiro")
        pilha.empilhar("segundo")

        self.assertEqual(pilha.desempilhar(), "segundo")
        self.assertEqual(pilha.desempilhar(), "primeiro")
        self.assertTrue(pilha.vazia())


if __name__ == "__main__":
    unittest.main()
