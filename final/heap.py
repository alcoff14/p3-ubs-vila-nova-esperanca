class MinHeap:
    def __init__(self):
        self.itens = []  # pares (tempo, indice do ponto); o menor tempo fica sempre na posicao 0

    def vazia(self):
        return len(self.itens) == 0

    # ========================= Inserir =========================
    def inserir(self, tempo, ponto):  # poe no fim e sobe enquanto for menor que o pai

        self.itens.append((tempo, ponto))
        i = len(self.itens) - 1
        while i > 0:
            pai = (i - 1) // 2
            if self.itens[i][0] < self.itens[pai][0]:
                self.itens[i], self.itens[pai] = self.itens[pai], self.itens[i]
                i = pai
            else:
                break

    # ====================== Remover o menor ======================
    def remover_menor(self):  # tira o topo, poe o ultimo no lugar e desce ate achar a posicao

        menor = self.itens[0]
        ultimo = self.itens.pop()
        if len(self.itens) > 0:
            self.itens[0] = ultimo
            i = 0
            n = len(self.itens)
            while True:
                esq = 2 * i + 1
                dir = 2 * i + 2
                menor_filho = i
                if esq < n and self.itens[esq][0] < self.itens[menor_filho][0]:
                    menor_filho = esq
                if dir < n and self.itens[dir][0] < self.itens[menor_filho][0]:
                    menor_filho = dir
                if menor_filho == i:
                    break
                self.itens[i], self.itens[menor_filho] = self.itens[menor_filho], self.itens[i]
                i = menor_filho
        return menor
