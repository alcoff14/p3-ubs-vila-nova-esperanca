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
- `memoria_mb`: pico de memória residente do processo ("Maximum resident set size", em KB), medido
  com `/usr/bin/time -v` ao fim de cada execução e convertido para MB dividindo por 1024. O mesmo
  método vale para as duas versões. As execuções foram limitadas a 5 minutos com `timeout 300`.

## Comandos que geram cada tabela do relatório

| Seção do relatório | Como é gerada |
|---|---|
| 3. Decisões | `git log --oneline` (coluna commit) |
| 4. Complexidade | análise do código de `alternativa/` e `final/` (não é gerada por comando) |
| 5. Medições | cada carga, três vezes em cada versão, no Linux: `/usr/bin/time -v timeout 300 python3 VERSAO/main.py testes/cargas/carga_NNNNN.txt` (VERSAO = alternativa ou final; NNNNN = 01000, 05000, 20000, 50000); o `TEMPO_MS` e o pico de memória de cada execução vão para `medicoes/medicoes.csv`, e a tabela usa a mediana das três |

## Código reaproveitado

| O que | De onde | Onde está agora |
|---|---|---|
| Heap mínimo baseado em vetor | Problema 1, trabalho individual de Arthur Alcoforado, reescrito de C para Python | `final/heap.py` |

A tabela hash do P3 foi escrita para este problema; do Problema 1 veio só a escolha de um tamanho
primo. O código reaproveitado que entrou no núcleo segue a regra de bibliotecas do Problema 3: nenhuma
estrutura ou algoritmo pronto da linguagem.

## Regras do núcleo

O núcleo (tudo o que guarda o mapa e responde às operações) usa apenas vetores simples e tuplas
para guardar dados. Tabela hash, heap e ordenação foram implementadas pelo grupo. Medição de tempo
e leitura de arquivos ficam fora do núcleo, em `main.py`.
