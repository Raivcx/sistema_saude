#estrutura de lista encadeada, aplicando ponteiros e movendo por posição.
class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class ListaEncadeada:
    def __init__(self):
        self.inicio = None

    def inserir_final(self, valor):
        novo = No(valor)
        if self.inicio is None:
            self.inicio = novo
            return

        atual = self.inicio
        while atual.proximo is not None:
            atual = atual.proximo
        atual.proximo = novo

    def remover_por_id(self, id_cliente):
        atual = self.inicio
        anterior = None

        while atual is not None:
            if atual.valor["id"] == id_cliente:
                if anterior is None:
                    self.inicio = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                return True
            anterior = atual
            atual = atual.proximo

        return False

    def buscar_por_id(self, id_cliente):
        atual = self.inicio
        while atual is not None:
            if atual.valor["id"] == id_cliente:
                return atual.valor
            atual = atual.proximo
        return None

    def listar(self):
        itens = []
        atual = self.inicio
        while atual is not None:
            itens.append(atual.valor)
            atual = atual.proximo
        return itens
