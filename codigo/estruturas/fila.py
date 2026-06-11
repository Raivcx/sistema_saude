#estrutura as filas simples utilizadas no sistema
class Fila:
    def __init__(self):
        self.itens = []
        self.inicio = 0

    def enfileirar(self, item):
        self.itens.append(item)

    def desenfileirar(self):
        if self.vazia():
            return None

        item = self.itens[self.inicio]
        self.inicio += 1

        if self.inicio > 20 and self.inicio > len(self.itens) // 2:
            self.itens = self.itens[self.inicio:]
            self.inicio = 0

        return item

    def vazia(self):
        return self.inicio >= len(self.itens)

    def tamanho(self):
        return len(self.itens) - self.inicio

    def listar(self):
        return self.itens[self.inicio:]
