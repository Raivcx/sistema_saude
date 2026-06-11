from codigo.modelos import criar_atendente


class AtendenteService:
    def __init__(self, storage):
        self.storage = storage
        self.atendentes = self.storage.carregar_atendentes()

    #salvar fluxo
    def salvar(self):
        self.storage.salvar_atendentes(self.atendentes)

    #fluxo de criação de atendentes
    def cadastrar_atendente(self, id_atendente, nome):
        if self.buscar_por_id(id_atendente) is not None:
            return False, "Ja existe atendente com esse ID."

        if nome == "":
            return False, "Nome nao pode ficar vazio."

        atendente = criar_atendente(id_atendente, nome)
        self.atendentes.append(atendente)
        self.salvar()
        self.storage.registrar_log("Atendente cadastrado: " + str(id_atendente))
        return True, "Atendente cadastrado com sucesso."

    #busca o atendente por id
    def buscar_por_id(self, id_atendente):
        for atendente in self.atendentes:
            if atendente["id"] == id_atendente:
                return atendente
        return None

    #busca atendente por disponibilidade
    def obter_disponivel(self):
        for atendente in self.atendentes:
            if atendente.get("disponivel", True):
                return atendente
        return None

    #define atendente como ocupado
    def ocupar(self, id_atendente):
        atendente = self.buscar_por_id(id_atendente)
        if atendente is None:
            return False
        atendente["disponivel"] = False
        self.salvar()
        return True

    #define atendente como disponivel
    def liberar(self, id_atendente):
        atendente = self.buscar_por_id(id_atendente)
        if atendente is None:
            return False
        atendente["disponivel"] = True
        self.salvar()
        return True
