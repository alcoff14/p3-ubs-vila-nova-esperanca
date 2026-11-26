from grafo import Grafo

def main():
    mapa = Grafo()

    with open("pequeno.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            partes = linha.strip().split()
            if not partes:
                continue  # ignora linhas em branco

            comando = partes[0]

            if comando == "PONTO":
                codigo = partes[1]
                eh_ubs = (len(partes) == 3 and partes[2] == "UBS")
                print(comando, codigo, eh_ubs, ":")
                print(mapa.adicionar_ponto(codigo, eh_ubs))

            elif comando == "TRECHO":
                cod_a = partes[1]
                cod_b = partes[2]
                minutos = int(partes[3])
                print(comando, cod_a, cod_b, minutos, ":")
                print(mapa.adicionar_trecho(cod_a, cod_b, minutos))

            elif comando == "ALAGA" or comando == "LIBERA":
                cod_a = partes[1]
                cod_b = partes[2]
                print(comando, cod_a, cod_b, ":")
                print(mapa.alterar_alagamento(comando, cod_a, cod_b))

            elif comando == "PASSOS":
                cod_a = partes[1]
                cod_b = partes[2]
                print(comando, cod_a, cod_b, ":")
                print(mapa.passos(cod_a, cod_b))

            elif comando == "ISOLADOS":
                print(comando, ":")
                print(mapa.isolados())


if __name__ == "__main__":
    main()
