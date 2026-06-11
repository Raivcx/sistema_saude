from datetime import datetime

#imports de funções locais
from codigo.estruturas.fila import Fila
from codigo.estruturas.ordenacao import insertion_sort
from codigo.estruturas.pilha import Pilha
from codigo.modelos import agora, criar_atendimento

#fluxo de criação de filas
class AtendimentoService:
    def __init__(self, storage, cliente_service, atendente_service):
        self.storage = storage
        self.cliente_service = cliente_service
        self.atendente_service = atendente_service
        self.atendimentos = self.storage.carregar_atendimentos()
        self.fila_prioridade = Fila()
        self.fila_comum = Fila()
        self.pilha_desfazer = Pilha()
        self.recriar_filas()

#salva o fluxo
    def salvar(self):
        self.storage.salvar_atendimentos(self.atendimentos)

#chama o proximo da fila
    def proximo_id(self):
        maior = 0
        for atendimento in self.atendimentos:
            if atendimento["id"] > maior:
                maior = atendimento["id"]
        return maior + 1

#reinicia a fila
    def recriar_filas(self):
        self.fila_prioridade = Fila()
        self.fila_comum = Fila()
        aguardando = []

        for atendimento in self.atendimentos:
            if atendimento["status"] == "aguardando":
                aguardando.append(atendimento)

        aguardando = insertion_sort(aguardando, "data_abertura")

        for atendimento in aguardando:
            if atendimento["prioridade"]:
                self.fila_prioridade.enfileirar(atendimento["id"])
            else:
                self.fila_comum.enfileirar(atendimento["id"])

#busca de atendimento por id
    def buscar_atendimento(self, id_atendimento):
        for atendimento in self.atendimentos:
            if atendimento["id"] == id_atendimento:
                return atendimento
        return None

#valida se ja existe atendimento em aberto
    def existe_aberto_para_cliente(self, id_cliente):
        for atendimento in self.atendimentos:
            if atendimento["cliente_id"] == id_cliente:
                if atendimento["status"] in ["aguardando", "em andamento"]:
                    return True
        return False

#inicializa um atendimento
    def abrir_atendimento(self, id_cliente):
        cliente = self.cliente_service.buscar_por_id_simples(id_cliente)
        if cliente is None:
            return False, "Cliente inexistente."

        if not cliente.get("ativo", True):
            return False, "Cliente inativo nao pode abrir atendimento."

        if self.existe_aberto_para_cliente(id_cliente):
            return False, "Cliente ja possui atendimento aberto."

        atendimento = criar_atendimento(
            self.proximo_id(), cliente["id"], cliente["prioridade"]
        )
        self.atendimentos.append(atendimento)

        if cliente["prioridade"]:
            self.fila_prioridade.enfileirar(atendimento["id"])
        else:
            self.fila_comum.enfileirar(atendimento["id"])

        self.salvar()
        self.storage.registrar_log("Atendimento aberto: " + str(atendimento["id"]))
        return True, "Atendimento aberto com sucesso."

#busca o proximo da fila, com status aguardando
    def pegar_proximo_da_fila(self, fila):
        while not fila.vazia():
            id_atendimento = fila.desenfileirar()
            atendimento = self.buscar_atendimento(id_atendimento)
            if atendimento and atendimento["status"] == "aguardando":
                return atendimento
        return None

#com base no ultima solicitação o proximo cliente é chamada
    def chamar_proximo(self):
        atendimento = self.pegar_proximo_da_fila(self.fila_prioridade)
        if atendimento is None:
            atendimento = self.pegar_proximo_da_fila(self.fila_comum)

        if atendimento is None:
            return False, "Nao ha clientes na fila.", None

        atendente = self.atendente_service.obter_disponivel()
        if atendente is None:
            self.recriar_filas()
            return False, "Nao ha atendente disponivel.", None

        atendimento["status"] = "em andamento"
        atendimento["atendente_id"] = atendente["id"]
        atendimento["data_inicio"] = agora()
        self.atendente_service.ocupar(atendente["id"])
        self.salvar()
        self.storage.registrar_log("Atendimento chamado: " + str(atendimento["id"]))
        return True, "Atendimento iniciado.", atendimento

#lista todos os atendimentos com status aguardando
    def listar_em_andamento(self):
        em_andamento = []
        for atendimento in self.atendimentos:
            if atendimento["status"] == "em andamento":
                em_andamento.append(atendimento)
        return em_andamento

#finaliza o atendimento com status, em andamento e define o status como finalizado
    def finalizar_atendimento(self, id_atendimento, duracao):
        atendimento = self.buscar_atendimento(id_atendimento)
        if atendimento is None:
            return False, "Atendimento nao encontrado."

        if atendimento["status"] != "em andamento":
            return False, "Atendimento nao esta em andamento."

        atendimento["status"] = "finalizado"
        atendimento["data_finalizacao"] = agora()
        atendimento["duracao"] = duracao
        self.atendente_service.liberar(atendimento["atendente_id"])
        self.pilha_desfazer.empilhar(atendimento.copy())
        self.salvar()
        self.storage.registrar_log("Atendimento finalizado: " + str(id_atendimento))
        return True, "Atendimento finalizado com sucesso."

#busca o histórico de atendimento, por id do cliente
    def historico_por_cliente(self, id_cliente):
        historico = []
        for atendimento in self.atendimentos:
            if atendimento["cliente_id"] == id_cliente:
                if atendimento["status"] == "finalizado":
                    historico.append(atendimento)
        return historico

#com base em pilhas desfaz a definição de status do ultimo atendimento
    def desfazer_ultima_finalizacao(self):
        ultimo = self.pilha_desfazer.desempilhar()
        if ultimo is None:
            return False, "Nao ha finalizacao para desfazer."

        atendimento = self.buscar_atendimento(ultimo["id"])
        if atendimento is None:
            return False, "Atendimento nao encontrado para desfazer."

        atendimento["status"] = "em andamento"
        atendimento["data_finalizacao"] = None
        atendimento["duracao"] = None
        self.atendente_service.ocupar(atendimento["atendente_id"])
        self.salvar()
        self.storage.registrar_log("Finalizacao desfeita: " + str(atendimento["id"]))
        return True, "Ultima finalizacao desfeita."

#lista as filas disponiveis, prioridade e comum
    def listar_filas(self):
        prioridade = []
        comum = []

        for id_atendimento in self.fila_prioridade.listar():
            atendimento = self.buscar_atendimento(id_atendimento)
            if atendimento and atendimento["status"] == "aguardando":
                prioridade.append(atendimento)

        for id_atendimento in self.fila_comum.listar():
            atendimento = self.buscar_atendimento(id_atendimento)
            if atendimento and atendimento["status"] == "aguardando":
                comum.append(atendimento)

        return {"prioridade": prioridade, "comum": comum}

#filtra os atendimentos por data, de finalização e agendada.
    def filtrar_por_data(self, data):
        resultado = []
        for atendimento in self.atendimentos:
            if atendimento["status"] == "finalizado":
                data_finalizacao = atendimento.get("data_finalizacao") or ""
                if data_finalizacao.startswith(data):
                    resultado.append(atendimento)
        return insertion_sort(resultado, "data_finalizacao")

#define um alerta caso a espera de atendimento ultrapasse 30 minutos.
    def alertas_espera_alta(self, limite_minutos=30):
        alertas = []
        agora_data = datetime.now()
        for atendimento in self.atendimentos:
            if atendimento["status"] == "aguardando":
                try:
                    abertura = datetime.strptime(
                        atendimento["data_abertura"], "%Y-%m-%d %H:%M:%S"
                    )
                    minutos = int((agora_data - abertura).total_seconds() / 60)
                    if minutos >= limite_minutos:
                        alertas.append(
                            {
                                "atendimento_id": atendimento["id"],
                                "cliente_id": atendimento["cliente_id"],
                                "minutos": minutos,
                            }
                        )
                except ValueError:
                    pass
        return alertas
