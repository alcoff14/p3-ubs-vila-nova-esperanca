class Aresta:
    def __init__(self, destino, minutos):
        self.destino = destino
        self.minutos = minutos
        self.alagado = False


class Grafo:
    def __init__(self):
        self.codigo = []
        self.eh_ubs = []
        self.adj = []

    # =============== Funções Auxiliares do Grafo ================
    def _buscar_indice(self, codigo):  # recebe a string do ponto e devolve um inteiro (0 a V-1 ou -1)

        for i in range(len(self.codigo)):
            if self.codigo[i] == codigo:
                return i
        return -1

    def _buscar_aresta(self, id_a, id_b):  # Recebe dois índices inteiros e devolve o objeto (Aresta ou None)

        for aresta in self.adj[id_a]:
            if aresta.destino == id_b:
                return aresta
        return None

    def _bfs(self, origens):

        n = len(self.codigo)
        visitado = [False] * n
        distancia = [-1] * n

        fila = []
        for id_origem in origens:
            visitado[id_origem] = True
            distancia[id_origem] = 0
            fila.append(id_origem)

        inicio = 0

        while inicio < len(fila):
            atual = fila[inicio]
            inicio += 1
            for aresta in self.adj[atual]:
                if not aresta.alagado and not visitado[aresta.destino]:
                    visitado[aresta.destino] = True
                    distancia[aresta.destino] = distancia[atual] + 1
                    fila.append(aresta.destino)

        return distancia

    @staticmethod
    def _ordenar_codigos(lista): # InsertionSort
        for i in range(1, len(lista)):
            chave = lista[i]
            j = i - 1
            while j >= 0 and lista[j] > chave:
                lista[j + 1] = lista[j]
                j -= 1
            lista[j + 1] = chave

    # ============= Ponto codigo / Ponto codigo UBS ==============
    def adicionar_ponto(self, codigo, flag_ubs):  # Retorna OK ou Duplicado

        if self._buscar_indice(codigo) != -1:
            return "DUPLICADO"

        self.codigo.append(codigo)
        self.eh_ubs.append(flag_ubs)
        self.adj.append([])

        return "OK"

    # ==================== Trecho a b minutos ====================
    def adicionar_trecho(self, cod_a, cod_b, minutos):  # Retorna OK , NAOEXISTE, INVALIDO ou DUPLICADO

        id_a = self._buscar_indice(cod_a)
        id_b = self._buscar_indice(cod_b)

        if id_a == -1 or id_b == -1:  return "NAOEXISTE"

        if id_a == id_b or minutos <= 0: return "INVALIDO"

        if self._buscar_aresta(id_a, id_b) is not None: return "DUPLICADO"

        self.adj[id_a].append(Aresta(id_b, minutos))
        self.adj[id_b].append(Aresta(id_a, minutos))

        return "OK"

    # ================== ALAGA a b e LIBERA a b ==================
    def alterar_alagamento(self, estado, cod_a, cod_b):  # Recebe ALAGA (True) ou LIBERA (False) e retorna OK, NAOEXISTE ou JA

        id_a = self._buscar_indice(cod_a)
        id_b = self._buscar_indice(cod_b)

        if id_a == -1 or id_b == -1 or id_a == id_b: return "NAOEXISTE"

        aresta_ab = self._buscar_aresta(id_a, id_b)
        if aresta_ab is None: return "NAOEXISTE"

        aresta_ba = self._buscar_aresta(id_b, id_a)

        if estado == "ALAGA":
            novo_estado = True
        else:
            novo_estado = False

        if aresta_ab.alagado == novo_estado:
            return "JA"
        else:
            aresta_ab.alagado = novo_estado
            aresta_ba.alagado = novo_estado
            return "OK"

    # ======================== PASSOS a b ========================
    def passos(self, cod_a, cod_b):

        id_a = self._buscar_indice(cod_a)
        id_b = self._buscar_indice(cod_b)

        if id_a == -1 or id_b == -1: return "SEMCAMINHO"

        distancia = self._bfs([id_a])
        if distancia[id_b] == -1: return "SEMCAMINHO"

        return distancia[id_b]

    # ========================= ISOLADOS =========================
    def isolados(self):

        ubs = []
        for i in range(len(self.codigo)):
            if self.eh_ubs[i]:
                ubs.append(i)

        distancia = self._bfs(ubs)
        sem_acesso = []
        for i in range (len(self.codigo)):
            if distancia[i] == -1:
                sem_acesso.append(self.codigo[i])

        if len(sem_acesso) == 0:
            return "0"

        self._ordenar_codigos(sem_acesso)
        return f"{len(sem_acesso)}\n" + "\n".join(sem_acesso)




