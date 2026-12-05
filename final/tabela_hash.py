class TabelaHash:
    def __init__(self, tamanho=100003):  # 100003 e primo e passa do dobro dos 50 mil pontos da maior carga
        self.tamanho = tamanho
        self.baldes = [None] * tamanho

    # ================= Funcao de espalhamento ==================
    def _posicao(self, codigo):  # recebe a string do ponto e devolve o balde (0 a tamanho-1)

        h = 0
        for caractere in codigo:
            h = (h * 31 + ord(caractere)) % self.tamanho
        return h

    # ========================= Inserir =========================
    def inserir(self, codigo, indice):  # guarda o par (codigo, indice do ponto no vetor do grafo)

        pos = self._posicao(codigo)
        if self.baldes[pos] is None:
            self.baldes[pos] = []
        self.baldes[pos].append((codigo, indice))

    # ========================= Buscar ==========================
    def buscar(self, codigo):  # devolve o indice do ponto (0 a V-1) ou -1 se nao existe

        balde = self.baldes[self._posicao(codigo)]
        if balde is None:
            return -1

        for par in balde:
            if par[0] == codigo:
                return par[1]
        return -1
