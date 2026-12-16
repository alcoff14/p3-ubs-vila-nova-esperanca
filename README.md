# Problema 3 - Quando chove, por onde se chega a UBS?

**Grupo 06** – Projeto Aplicado III, Ciência da Computação, UnDF
Anne Karoline de Santana Sá, Arthur Mendes Alcoforado, Caio de Castro Lessa Ferraz

Sistema que responde, com o estado atual das ruas, às perguntas da associação de moradores da Vila
Nova Esperança: menor número de trechos (PASSOS), menor tempo (TEMPO), rota (ROTA), UBS mais
próxima (UBSPROX), pontos sem acesso a UBS (ISOLADOS) e, na versão final, trechos críticos
(CRITICOS).

## Linguagem e versão

- Linguagem: Python
- Versão: Python 3.12.3
- Sistema usado nas medições: Linux Ubuntu, 8 GB de RAM
- Nenhuma biblioteca externa: só a biblioteca padrão do Python (`sys` e `time`, usados no `main.py`).

## Organização do repositório

```
executar.txt        comandos de execução (linha 2: alternativa; linha 3: final)
README.md
alternativa/        versão descartada
  main.py
  grafo.py          busca linear de índice, Dijkstra por varredura, InsertionSort
final/              versão final
  main.py
  grafo.py          TabelaHash, Dijkstra com MinHeap, MergeSort, CRITICOS (Tarjan)
  tabela_hash.py    tabela hash própria (tamanho 100003, encadeamento)
  heap.py           min-heap própria baseada em vetor
testes/             arquivos de teste da professora: croqui, casos pequenos e cargas
medicoes/
  medicoes.csv      arquivo;versao;execucao;tempo_ms;memoria_mb
```

## Como executar

O programa lê o arquivo de operações inteiro antes de executar, escreve as respostas na saída
padrão e o tempo das operações na saída de erro (`TEMPO_MS valor`).

```
# alternativa
py alternativa/main.py <arquivo>

# final
py final/main.py <arquivo>
```

Os mesmos comandos estão no `executar.txt`. `py` é o comando do Python no Windows; no Linux, onde
as medições foram feitas, o comando equivalente é `python3`.

## Medições

Cada carga de `testes/cargas/` foi executada três vezes em cada versão, com limite de 5 minutos por
execução. As 24 execuções estão em `medicoes/medicoes.csv`; a tabela do relatório usa a mediana
das três. Execuções que passaram do limite foram interrompidas e registradas como `NAO_TERMINOU`
em `tempo_ms` e `memoria_mb`.

- `tempo_ms`: o valor de `TEMPO_MS` que o próprio programa escreve na saída de erro.
- `memoria_mb`: o pico de memória do processo, medido fora do programa.

## Regras do núcleo

O núcleo (tudo o que guarda o mapa e responde às operações) usa apenas vetores simples e tuplas
para guardar dados. Tabela hash, heap e ordenação foram implementadas pelo grupo. Medição de tempo
e leitura de arquivos ficam fora do núcleo, em `main.py`.