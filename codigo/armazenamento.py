import csv
import json
import os

from codigo.modelos import agora, criar_atendente, criar_cliente


class Storage:
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        self.base_path = base_path
        self.data_path = os.path.join(self.base_path, "dados")
        self.clientes_path = os.path.join(self.data_path, "clientes.json")
        self.atendentes_path = os.path.join(self.data_path, "atendentes.json")
        self.atendimentos_path = os.path.join(self.data_path, "atendimentos.json")
        self.relatorios_path = os.path.join(self.data_path, "relatorios.csv")
        self.logs_path = os.path.join(self.data_path, "logs.txt")
        self.criar_arquivos()

    def criar_arquivos(self):
        os.makedirs(self.data_path, exist_ok=True)

        if not os.path.exists(self.clientes_path):
            clientes = [
                criar_cliente(1, "Ana Silva", "11999990001", True, True),
                criar_cliente(2, "Bruno Souza", "11999990002", False, True),
                criar_cliente(3, "Carla Lima", "11999990003", False, False),
            ]
            self.salvar_json(self.clientes_path, clientes)

        if not os.path.exists(self.atendentes_path):
            atendentes = [
                criar_atendente(1, "Marcos Oliveira"),
                criar_atendente(2, "Julia Santos"),
            ]
            self.salvar_json(self.atendentes_path, atendentes)

        if not os.path.exists(self.atendimentos_path):
            self.salvar_json(self.atendimentos_path, [])

        if not os.path.exists(self.relatorios_path):
            with open(self.relatorios_path, "w", newline="", encoding="utf-8") as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerow(
                    [
                        "id",
                        "cliente_id",
                        "cliente_nome",
                        "atendente_id",
                        "status",
                        "data_finalizacao",
                        "duracao",
                    ]
                )

    def carregar_json(self, caminho, padrao):
        try:
            with open(caminho, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except (FileNotFoundError, json.JSONDecodeError):
            self.salvar_json(caminho, padrao)
            return padrao

    def salvar_json(self, caminho, dados):
        with open(caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    def carregar_clientes(self):
        return self.carregar_json(self.clientes_path, [])

    def salvar_clientes(self, clientes):
        self.salvar_json(self.clientes_path, clientes)

    def carregar_atendentes(self):
        return self.carregar_json(self.atendentes_path, [])

    def salvar_atendentes(self, atendentes):
        self.salvar_json(self.atendentes_path, atendentes)

    def carregar_atendimentos(self):
        return self.carregar_json(self.atendimentos_path, [])

    def salvar_atendimentos(self, atendimentos):
        self.salvar_json(self.atendimentos_path, atendimentos)

    def registrar_log(self, mensagem):
        linha = agora() + " - " + mensagem + "\n"
        with open(self.logs_path, "a", encoding="utf-8") as arquivo:
            arquivo.write(linha)

    def exportar_csv(self, linhas):
        with open(self.relatorios_path, "w", newline="", encoding="utf-8") as arquivo:
            campos = [
                "id",
                "cliente_id",
                "cliente_nome",
                "atendente_id",
                "status",
                "data_finalizacao",
                "duracao",
            ]
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            escritor.writeheader()
            escritor.writerows(linhas)
        return self.relatorios_path
