from codigo.armazenamento import Storage
from codigo.servico_atendente import AtendenteService
from codigo.servico_atendimento import AtendimentoService
from codigo.servico_cliente import ClienteService
from codigo.servico_relatorio import RelatorioService
from codigo.utilidades import ler_float, ler_inteiro, ler_sim_nao


def mostrar_menu():
    linha = "=" * 46
    print("\n" + linha)
    print("        SISTEMA DE ATENDIMENTO E ANALISE")
    print(linha)
    print("Cadastros")
    print(" 1 - Cadastrar cliente")
    print(" 2 - Cadastrar atendente")
    print("\nAtendimentos")
    print(" 3 - Abrir atendimento")
    print(" 4 - Chamar proximo atendimento")
    print(" 5 - Finalizar atendimento")
    print(" 6 - Ver historico por cliente")
    print(" 7 - Desfazer ultima finalizacao")
    print(" 8 - Remover clientes inativos")
    print(" 9 - Buscar cliente por ID")
    print("14 - Listar filas")
    print("\nRelatorios")
    print("10 - Relatorio de tempo medio")
    print("11 - Top 5 clientes mais atendidos")
    print("12 - Filtrar atendimentos por data")
    print("13 - Exportar relatorio CSV")
    print("\n15 - Sair")
    print(linha)


def cadastrar_cliente(cliente_service):
    id_cliente = ler_inteiro("ID do cliente: ")
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    prioridade = ler_sim_nao("Tem prioridade? (s/n): ")
    ativo = ler_sim_nao("Cliente ativo? (s/n): ")
    ok, mensagem = cliente_service.cadastrar_cliente(
        id_cliente, nome, telefone, prioridade, ativo
    )
    print(mensagem)


def cadastrar_atendente(atendente_service):
    id_atendente = ler_inteiro("ID do atendente: ")
    nome = input("Nome: ").strip()
    ok, mensagem = atendente_service.cadastrar_atendente(id_atendente, nome)
    print(mensagem)


def abrir_atendimento(atendimento_service):
    id_cliente = ler_inteiro("ID do cliente: ")
    ok, mensagem = atendimento_service.abrir_atendimento(id_cliente)
    print(mensagem)


def chamar_proximo(atendimento_service):
    ok, mensagem, atendimento = atendimento_service.chamar_proximo()
    print(mensagem)
    if atendimento:
        print("Atendimento:", atendimento["id"])
        print("Cliente:", atendimento["cliente_id"])
        print("Atendente:", atendimento["atendente_id"])


def finalizar_atendimento(atendimento_service):
    em_andamento = atendimento_service.listar_em_andamento()
    if not em_andamento:
        print("Nao existe atendimento em andamento.")
        return

    print("\nAtendimentos em andamento:")
    for atendimento in em_andamento:
        print(
            "ID:",
            atendimento["id"],
            "- Cliente:",
            atendimento["cliente_id"],
            "- Atendente:",
            atendimento["atendente_id"],
        )

    id_atendimento = ler_inteiro("ID do atendimento para finalizar: ")
    duracao = ler_float("Duracao em minutos: ")
    ok, mensagem = atendimento_service.finalizar_atendimento(
        id_atendimento, duracao
    )
    print(mensagem)


def ver_historico(atendimento_service):
    id_cliente = ler_inteiro("ID do cliente: ")
    historico = atendimento_service.historico_por_cliente(id_cliente)
    if not historico:
        print("Nenhum atendimento finalizado para esse cliente.")
        return

    for atendimento in historico:
        print(
            "Atendimento:",
            atendimento["id"],
            "- Data:",
            atendimento["data_finalizacao"],
            "- Duracao:",
            atendimento["duracao"],
            "min",
        )


def desfazer_finalizacao(atendimento_service):
    ok, mensagem = atendimento_service.desfazer_ultima_finalizacao()
    print(mensagem)


def remover_inativos(cliente_service, atendimento_service):
    removidos, bloqueados = cliente_service.remover_clientes_inativos(
        atendimento_service.atendimentos
    )
    print("Clientes removidos:", len(removidos))
    for cliente in removidos:
        print(cliente["id"], "-", cliente["nome"])

    if bloqueados:
        print("Clientes inativos nao removidos por atendimento aberto:")
        for cliente in bloqueados:
            print(cliente["id"], "-", cliente["nome"])


def buscar_cliente(cliente_service):
    id_cliente = ler_inteiro("ID do cliente: ")
    cliente = cliente_service.buscar_por_id(id_cliente)
    if not cliente:
        print("Cliente nao encontrado.")
        return

    print("ID:", cliente["id"])
    print("Nome:", cliente["nome"])
    print("Telefone:", cliente["telefone"])
    print("Prioridade:", "sim" if cliente["prioridade"] else "nao")
    print("Ativo:", "sim" if cliente["ativo"] else "nao")


def mostrar_relatorio_tempo(relatorio_service):
    relatorio = relatorio_service.relatorio_tempo_medio()
    print("Total de atendimentos:", relatorio["total"])
    print("Tempo medio:", relatorio["media"], "min")
    print("Maior duracao:", relatorio["maior"], "min")
    print("Menor duracao:", relatorio["menor"], "min")


def mostrar_top_clientes(relatorio_service):
    top = relatorio_service.top_5_clientes()
    if not top:
        print("Nenhum atendimento finalizado.")
        return

    for item in top:
        print(item["cliente_id"], "-", item["nome"], "-", item["total"])


def filtrar_por_data(atendimento_service):
    data = input("Data no formato AAAA-MM-DD: ").strip()
    atendimentos = atendimento_service.filtrar_por_data(data)
    if not atendimentos:
        print("Nenhum atendimento nessa data.")
        return

    for atendimento in atendimentos:
        print(
            "Atendimento:",
            atendimento["id"],
            "- Cliente:",
            atendimento["cliente_id"],
            "- Duracao:",
            atendimento["duracao"],
            "min",
        )


def exportar_csv(relatorio_service):
    caminho = relatorio_service.exportar_csv()
    print("Relatorio exportado em:", caminho)


def listar_filas(atendimento_service):
    filas = atendimento_service.listar_filas()
    print("\nFila de prioridade:")
    if not filas["prioridade"]:
        print("vazia")
    for atendimento in filas["prioridade"]:
        print("Atendimento:", atendimento["id"], "- Cliente:", atendimento["cliente_id"])

    print("\nFila comum:")
    if not filas["comum"]:
        print("vazia")
    for atendimento in filas["comum"]:
        print("Atendimento:", atendimento["id"], "- Cliente:", atendimento["cliente_id"])

    alertas = atendimento_service.alertas_espera_alta()
    if alertas:
        print("\nAlertas de espera alta:")
        for alerta in alertas:
            print(
                "Cliente",
                alerta["cliente_id"],
                "esperando ha",
                alerta["minutos"],
                "minutos",
            )


def main():
    storage = Storage()
    cliente_service = ClienteService(storage)
    atendente_service = AtendenteService(storage)
    atendimento_service = AtendimentoService(
        storage, cliente_service, atendente_service
    )
    relatorio_service = RelatorioService(
        storage, cliente_service, atendimento_service
    )

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao (1 a 15): ").strip()

        if opcao == "1":
            cadastrar_cliente(cliente_service)
        elif opcao == "2":
            cadastrar_atendente(atendente_service)
        elif opcao == "3":
            abrir_atendimento(atendimento_service)
        elif opcao == "4":
            chamar_proximo(atendimento_service)
        elif opcao == "5":
            finalizar_atendimento(atendimento_service)
        elif opcao == "6":
            ver_historico(atendimento_service)
        elif opcao == "7":
            desfazer_finalizacao(atendimento_service)
        elif opcao == "8":
            remover_inativos(cliente_service, atendimento_service)
        elif opcao == "9":
            buscar_cliente(cliente_service)
        elif opcao == "10":
            mostrar_relatorio_tempo(relatorio_service)
        elif opcao == "11":
            mostrar_top_clientes(relatorio_service)
        elif opcao == "12":
            filtrar_por_data(atendimento_service)
        elif opcao == "13":
            exportar_csv(relatorio_service)
        elif opcao == "14":
            listar_filas(atendimento_service)
        elif opcao == "15":
            print("Saindo...")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()
