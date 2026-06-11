import os
import sys
import tempfile
import unittest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from codigo.armazenamento import Storage
from codigo.servico_atendente import AtendenteService
from codigo.servico_atendimento import AtendimentoService
from codigo.servico_cliente import ClienteService


class TestAtendimento(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.storage = Storage(self.temp.name)
        self.storage.salvar_clientes([])
        self.storage.salvar_atendentes([])
        self.storage.salvar_atendimentos([])

        self.cliente_service = ClienteService(self.storage)
        self.atendente_service = AtendenteService(self.storage)
        self.atendimento_service = AtendimentoService(
            self.storage, self.cliente_service, self.atendente_service
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_cadastro_cliente(self):
        ok, mensagem = self.cliente_service.cadastrar_cliente(
            1, "Ana", "1111", True, True
        )

        self.assertTrue(ok)
        self.assertEqual(self.cliente_service.buscar_por_id(1)["nome"], "Ana")

    def test_abertura_e_finalizacao(self):
        self.cliente_service.cadastrar_cliente(1, "Ana", "1111", True, True)
        self.atendente_service.cadastrar_atendente(1, "Marcos")

        ok, mensagem = self.atendimento_service.abrir_atendimento(1)
        self.assertTrue(ok)

        ok, mensagem, atendimento = self.atendimento_service.chamar_proximo()
        self.assertTrue(ok)
        self.assertEqual(atendimento["status"], "em andamento")

        ok, mensagem = self.atendimento_service.finalizar_atendimento(
            atendimento["id"], 15
        )
        self.assertTrue(ok)
        self.assertEqual(atendimento["status"], "finalizado")

    def test_prioridade_chamada_primeiro(self):
        self.cliente_service.cadastrar_cliente(1, "Comum", "1111", False, True)
        self.cliente_service.cadastrar_cliente(2, "Prioritario", "2222", True, True)
        self.atendente_service.cadastrar_atendente(1, "Marcos")

        self.atendimento_service.abrir_atendimento(1)
        self.atendimento_service.abrir_atendimento(2)

        ok, mensagem, atendimento = self.atendimento_service.chamar_proximo()

        self.assertTrue(ok)
        self.assertEqual(atendimento["cliente_id"], 2)


if __name__ == "__main__":
    unittest.main()
