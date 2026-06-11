#imports de funções
from codigo.estruturas.busca_binaria import busca_binaria_recursiva
from codigo.estruturas.lista_encadeada import ListaEncadeada
from codigo.estruturas.ordenacao import insertion_sort
from codigo.modelos import criar_cliente


class ClienteService:
    #inicializa a classe
    def __init__(self, storage):
        self.storage = storage
        self.clientes = self.storage.carregar_clientes()
        self.lista_ativos = ListaEncadeada()
        self.recriar_lista_ativos()
    
    #utilizando uma lista encadeada, ele inicializa uma nova lista de clientes ativos
    def recriar_lista_ativos(self):
        self.lista_ativos = ListaEncadeada()
        for cliente in self.clientes:
            if cliente.get("ativo", True):
                self.lista_ativos.inserir_final(cliente)

    #salva os fluxos realizados
    def salvar(self):
        self.storage.salvar_clientes(self.clientes)

    #faz novo cadastro de clientes, valida o cadastro por id, confere nome válido e insere na lista de ativos
    def cadastrar_cliente(self, id_cliente, nome, telefone, prioridade, ativo=True):
        if self.buscar_por_id_simples(id_cliente) is not None:
            return False, "Ja existe cliente com esse ID."

        if nome == "":
            return False, "Nome nao pode ficar vazio."

        cliente = criar_cliente(id_cliente, nome, telefone, prioridade, ativo)
        self.clientes.append(cliente)
        if ativo:
            self.lista_ativos.inserir_final(cliente)

        self.salvar()
        self.storage.registrar_log("Cliente cadastrado: " + str(id_cliente))
        return True, "Cliente cadastrado com sucesso."

    #faz busca simples de clientes por id, (vetor)
    def buscar_por_id_simples(self, id_cliente):
        for cliente in self.clientes:
            if cliente["id"] == id_cliente:
                return cliente
        return None

    #ordena clientes por id
    def clientes_ordenados(self):
        return insertion_sort(self.clientes, "id")

    #busca clientes por id, com busca binária
    def buscar_por_id(self, id_cliente):
        ordenados = self.clientes_ordenados()
        return busca_binaria_recursiva(ordenados, id_cliente)

    #identifica clientes inativos, clientes com atendimento aberto é bloqueado para interação, demais é removido
    def remover_clientes_inativos(self, atendimentos):
        removidos = []
        bloqueados = []
        restantes = []

        for cliente in self.clientes:
            tem_aberto = self.cliente_tem_atendimento_aberto(cliente["id"], atendimentos)
            if not cliente.get("ativo", True):
                if tem_aberto:
                    bloqueados.append(cliente)
                    restantes.append(cliente)
                else:
                    removidos.append(cliente)
            else:
                restantes.append(cliente)

        self.clientes = restantes
        self.recriar_lista_ativos()
        self.salvar()

        for cliente in removidos:
            self.storage.registrar_log("Cliente inativo removido: " + str(cliente["id"]))

        return removidos, bloqueados

    #verifica cliente com atendimento em aberto.
    def cliente_tem_atendimento_aberto(self, id_cliente, atendimentos):
        for atendimento in atendimentos:
            if atendimento["cliente_id"] == id_cliente:
                if atendimento["status"] in ["aguardando", "em andamento"]:
                    return True
        return False
