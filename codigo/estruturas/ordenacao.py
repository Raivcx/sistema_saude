#estrutura de ordenação, crescente, decrescente
def insertion_sort(lista, chave, reverso=False):
    resultado = lista[:]

    for i in range(1, len(resultado)):
        atual = resultado[i]
        j = i - 1

        while j >= 0 and deve_trocar(resultado[j], atual, chave, reverso):
            resultado[j + 1] = resultado[j]
            j -= 1

        resultado[j + 1] = atual

    return resultado


def deve_trocar(item, atual, chave, reverso):
    if reverso:
        return item[chave] < atual[chave]
    return item[chave] > atual[chave]
