#imports funções
from codigo.estruturas.ordenacao import insertion_sort


class RelatorioService:

    #inicializa a classe
    def __init__(self, storage, cliente_service, atendimento_service):
        self.storage = storage
        self.cliente_service = cliente_service
        self.atendimento_service = atendimento_service

    #busca atendimentos na base, com status "finalizado"
    def atendimentos_finalizados(self):
        finalizados = []
        for atendimento in self.atendimento_service.atendimentos:
            if atendimento["status"] == "finalizado":
                finalizados.append(atendimento)
        return finalizados

    #define o tempo médio de duração para a finalização de um atendimento
    def relatorio_tempo_medio(self):
        finalizados = self.atendimentos_finalizados()
        if not finalizados:
            return {"total": 0, "media": 0, "maior": 0, "menor": 0}

        total = len(finalizados)
        soma = 0
        maior = finalizados[0]["duracao"]
        menor = finalizados[0]["duracao"]

        for atendimento in finalizados:
            duracao = atendimento["duracao"]
            soma += duracao
            if duracao > maior:
                maior = duracao
            if duracao < menor:
                menor = duracao

        media = soma / total
        return {
            "total": total,
            "media": round(media, 2),
            "maior": maior,
            "menor": menor,
        }

    #faz um relatório dos 5 clientes com mais atendimentos finalizados
    def top_5_clientes(self):
        contagem = {}

        for atendimento in self.atendimentos_finalizados():
            id_cliente = atendimento["cliente_id"]
            if id_cliente not in contagem:
                contagem[id_cliente] = 0
            contagem[id_cliente] += 1

        itens = []
        for id_cliente in contagem:
            cliente = self.cliente_service.buscar_por_id_simples(id_cliente)
            nome = "Cliente removido"
            if cliente:
                nome = cliente["nome"]
            itens.append(
                {
                    "cliente_id": id_cliente,
                    "nome": nome,
                    "total": contagem[id_cliente],
                }
            )

        ordenados = insertion_sort(itens, "total", reverso=True)
        return ordenados[:5]

    #exporta os dados para um arquivo csv
    def exportar_csv(self):
        linhas = []
        for atendimento in self.atendimento_service.atendimentos:
            cliente = self.cliente_service.buscar_por_id_simples(
                atendimento["cliente_id"]
            )
            nome = "Cliente removido"
            if cliente:
                nome = cliente["nome"]

            linhas.append(
                {
                    "id": atendimento["id"],
                    "cliente_id": atendimento["cliente_id"],
                    "cliente_nome": nome,
                    "atendente_id": atendimento["atendente_id"],
                    "status": atendimento["status"],
                    "data_finalizacao": atendimento["data_finalizacao"],
                    "duracao": atendimento["duracao"],
                }
            )

        return self.storage.exportar_csv(linhas)
