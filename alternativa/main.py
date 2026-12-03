import time
import sys
from grafo import Grafo


def main():
    file = sys.argv[1]
    with open(file, "r", encoding="utf-8") as arquivo:
        linhas = arquivo.readlines()
        inicio = time.perf_counter()
        mapa = Grafo()

        for linha in linhas:
            partes = linha.strip().split()
            if not partes or partes[0].startswith("#"):
                continue

            comando = partes[0]

            if comando == "PONTO":
                codigo = partes[1]
                eh_ubs = (len(partes) == 3 and partes[2] == "UBS")
                print(mapa.adicionar_ponto(codigo, eh_ubs))

            elif comando == "TRECHO":
                cod_a = partes[1]
                cod_b = partes[2]
                minutos = int(partes[3])
                print(mapa.adicionar_trecho(cod_a, cod_b, minutos))

            elif comando == "ALAGA" or comando == "LIBERA":
                cod_a = partes[1]
                cod_b = partes[2]
                print(mapa.alterar_alagamento(comando, cod_a, cod_b))

            elif comando == "PASSOS":
                cod_a = partes[1]
                cod_b = partes[2]
                print(mapa.passos(cod_a, cod_b))

            elif comando == "ISOLADOS":
                print(mapa.isolados())

            elif comando == "TEMPO":
                cod_a = partes[1]
                cod_b = partes[2]
                print(mapa.tempo(cod_a, cod_b))

            elif comando == "ROTA":
                cod_a = partes[1]
                cod_b = partes[2]
                print(mapa.rota(cod_a, cod_b))

            elif comando == "UBSPROX":
                cod_a = partes[1]
                print(mapa.ubsprox(cod_a))
        fim = time.perf_counter()
        tempo_ms = (fim - inicio) * 1000
        print(f"TEMPO_MS {tempo_ms:.3f}", file=sys.stderr)

if __name__ == "__main__":
    main()
