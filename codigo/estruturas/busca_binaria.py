#faz busca binaria recursiva, normalmente por id.
def busca_binaria_recursiva(lista, id_busca, inicio=0, fim=None):
    if fim is None:
        fim = len(lista) - 1

    if inicio > fim:
        return None

    meio = (inicio + fim) // 2
    cliente = lista[meio]

    if cliente["id"] == id_busca:
        return cliente

    if id_busca < cliente["id"]:
        return busca_binaria_recursiva(lista, id_busca, inicio, meio - 1)

    return busca_binaria_recursiva(lista, id_busca, meio + 1, fim)
