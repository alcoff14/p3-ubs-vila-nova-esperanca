from tabela_hash import TabelaHash
from heap import MinHeap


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
        self.tabela = TabelaHash()  # codigo do ponto -> indice no vetor

    # =============== Funções Auxiliares do Grafo ================
    def _buscar_indice(self, codigo):  # recebe a string do ponto e devolve um inteiro (0 a V-1 ou -1)

        return self.tabela.buscar(codigo)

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

    def _dijkstra(self, origens):

        n = len(self.codigo)
        infinito = float("inf")
        visitado = [False] * n
        tempo = [infinito] * n
        pai = [-1] * n

        heap = MinHeap()
        for id_origem in origens:
            tempo[id_origem] = 0
            heap.inserir(0, id_origem)

        while not heap.vazia():
            t, u = heap.remover_menor()  # o ponto ainda nao visitado de menor tempo
            if visitado[u]:
                continue  # sobra de um tempo antigo que ja foi melhorado

            visitado[u] = True

            for aresta in self.adj[u]:
                if not aresta.alagado and not visitado[aresta.destino]:
                    novo_tempo = t + aresta.minutos
                    if novo_tempo < tempo[aresta.destino]:
                        tempo[aresta.destino] = novo_tempo
                        pai[aresta.destino] = u
                        heap.inserir(novo_tempo, aresta.destino)
        return tempo, pai


    @staticmethod
    def _ordenar_codigos(lista): # MergeSort
        if len(lista) <= 1:
            return
        meio = len(lista) // 2
        esquerda = lista[:meio]
        direita = lista[meio:]

        Grafo._ordenar_codigos(esquerda)
        Grafo._ordenar_codigos(direita)

        i = j = k = 0
        while i < len(esquerda) and j < len(direita):
            if esquerda[i] <= direita[j]:
                lista[k] = esquerda[i]
                i += 1
            else:
                lista[k] = direita[j]
                j += 1
            k += 1

        while i < len(esquerda):
            lista[k] = esquerda[i]
            i += 1
            k += 1

        while j < len(direita):
            lista[k] = direita[j]
            j += 1
            k += 1

    # ============= Ponto codigo / Ponto codigo UBS ==============
    def adicionar_ponto(self, codigo, flag_ubs):  # Retorna OK ou Duplicado

        if self._buscar_indice(codigo) != -1:
            return "DUPLICADO"

        self.codigo.append(codigo)
        self.eh_ubs.append(flag_ubs)
        self.adj.append([])
        self.tabela.inserir(codigo, len(self.codigo) - 1)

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

        if id_a == -1 or id_b == -1: return "NAOEXISTE"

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

    # ========================== TEMPO a b ===========================
    def tempo(self, cod_a, cod_b):
        id_a = self._buscar_indice(cod_a)
        id_b = self._buscar_indice(cod_b)

        if id_a == -1 or id_b == -1: return "NAOEXISTE"

        if id_a == id_b: return "0"

        tempo, _ = self._dijkstra([id_a])
        if tempo[id_b] == float("inf"): return "SEMCAMINHO"
        else:
            return tempo[id_b]

    # =========================== ROTA a b ===========================
    def rota(self, cod_a, cod_b):
        id_a = self._buscar_indice(cod_a)
        id_b = self._buscar_indice(cod_b)

        if id_a == -1 or id_b == -1: return "NAOEXISTE"
        if id_a == id_b: return f"0 {cod_a}"

        tempo, pai = self._dijkstra([id_a])
        if tempo[id_b] == float("inf"): return "SEMCAMINHO"

        caminho = []
        caminho_invertido =[]
        atual = id_b
        while atual != -1:
            caminho_invertido.append(self.codigo[atual])
            atual = pai[atual]

        for i in range(len(caminho_invertido) -1, -1, -1):
            caminho.append(caminho_invertido[i])

        return f"{tempo[id_b]} " + " ".join(caminho)

    # =========================== UBSPROX a =========================
    def ubsprox(self, cod_a):
        id_a = self._buscar_indice(cod_a)
        if id_a == -1: return "NAOEXISTE"

        tempo, _ = self._dijkstra([id_a])
        melhor_tempo = float("inf")
        melhor_codigo = ""

        for i in range(len(self.codigo)):
            if self.eh_ubs[i] and tempo[i] < float("inf"):
                if tempo[i] < melhor_tempo:
                    melhor_tempo = tempo[i]
                    melhor_codigo = self.codigo[i]
                elif tempo[i] == melhor_tempo and self.codigo[i] < melhor_codigo:
                    melhor_codigo = self.codigo[i]

        if melhor_tempo == float("inf"):
            return "NENHUMA"

        return f"{melhor_codigo} {melhor_tempo}"

    # =========================== CRITICOS ===========================
    def criticos(self):
        n = len(self.codigo)
        if n == 0:
            return "0"

        disc = [-1] * n
        low = [0] * n
        pai = [-1] * n
        idx_aresta = [0] * n
        tempo = 0

        pilha = [0] * n
        pontes = []

        for inicio in range(n):
            if disc[inicio] == -1:
                disc[inicio] = tempo
                low[inicio] = tempo
                tempo += 1

                topo = 0
                pilha[topo] = inicio

                while topo >= 0:
                    u = pilha[topo]

                    if idx_aresta[u] < len(self.adj[u]):
                        aresta = self.adj[u][idx_aresta[u]]
                        idx_aresta[u] += 1

                        if aresta.alagado:
                            continue

                        v = aresta.destino

                        if disc[v] == -1:
                            pai[v] = u
                            disc[v] = tempo
                            low[v] = tempo
                            tempo += 1
                            topo += 1
                            pilha[topo] = v
                        elif v != pai[u]:
                            if disc[v] < low[u]:
                                low[u] = disc[v]
                    else:
                        topo -= 1
                        p = pai[u]
                        if p != -1:
                            if low[u] < low[p]:
                                low[p] = low[u]
                            if low[u] > disc[p]:
                                cod_p = self.codigo[p]
                                cod_u = self.codigo[u]
                                if cod_p < cod_u:
                                    pontes.append((cod_p, cod_u))
                                else:
                                    pontes.append((cod_u, cod_p))

        if len(pontes) == 0:
            return "0"

        self._ordenar_codigos(pontes)

        linhas_saida = [f"{len(pontes)}"]
        for a, b in pontes:
            linhas_saida.append(f"{a} {b}")

        return "\n".join(linhas_saida)

