# -*- coding: utf-8 -*-
"""
DEMONSTRACAO AUTOMATICA PARA O VIDEO

Roda sozinha: digita os comandos letra por letra, chama os modulos de verdade
e pausa nos pontos certos. Voce so grava a tela e fala por cima.

Nada aqui e simulado: os numeros que aparecem saem da execucao real dos
algoritmos, igual ao `python main.py`.

Executar (da pasta mini_projeto_n2):
    python documentos/demo.py --manual     <- PARA GRAVAR NARRANDO
                                           avanca so quando voce aperta ENTER
    python documentos/demo.py              ritmo normal (59 s, medido)
    python documentos/demo.py --lento      ritmo calmo  (87 s)
    python documentos/demo.py --rapido     ritmo rapido (36 s)
    python documentos/demo.py --sem-cor    sem cores ANSI

Tempos medidos de ponta a ponta. Cerca de 5 s deles sao reais: o Quick Sort
com pivo fixo levando 4,7 s para ordenar 10.000 itens ja ordenados.

Tecle Ctrl+C a qualquer momento para sair.
"""

import os
import random
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
sys.path.insert(0, os.path.join(RAIZ, "modulos"))
sys.path.insert(0, os.path.join(RAIZ, "experimentos"))

import classificacao_id3 as id3          # noqa: E402
import entropia as ent                   # noqa: E402
import manipulacao_dados as dados        # noqa: E402
from busca_bfs import bfs                # noqa: E402
from busca_dfs import dfs                # noqa: E402
from dijkstra import dijkstra            # noqa: E402
from grafo import rede_setores           # noqa: E402
from quick_sort import quick_sort, quick_sort_mediana3   # noqa: E402

# --------------------------------------------------------------- aparencia
ARGS = sys.argv[1:]
RAPIDO = "--rapido" in ARGS
LENTO = "--lento" in ARGS
MANUAL = "--manual" in ARGS
COR = "--sem-cor" not in ARGS

VEL = 0.012 if not RAPIDO else 0.005      # segundos por caractere digitado
if LENTO:
    VEL = 0.020
FATOR = 0.6 if RAPIDO else (1.5 if LENTO else 1.0)

if os.name == "nt":
    os.system("")                          # liga as cores ANSI no cmd do Windows


def c(texto, cod):
    return f"\033[{cod}m{texto}\033[0m" if COR else texto


def azul(t): return c(t, "96")
def verde(t): return c(t, "92")
def laranja(t): return c(t, "93")
def vermelho(t): return c(t, "91")
def forte(t): return c(t, "1")
def fraco(t): return c(t, "90")


# --------------------------------------------------------------- utilitarios
def pausa(segundos=1.0):
    if MANUAL:
        try:
            input(fraco("   [ENTER]"))
            print("\033[A\033[2K", end="")
        except (EOFError, KeyboardInterrupt):
            raise SystemExit
    else:
        time.sleep(segundos * FATOR)


def digitar(comando, prompt="PS C:\\mini_projeto_n2> "):
    """Escreve o comando letra por letra, como se alguem estivesse digitando."""
    sys.stdout.write(verde(prompt))
    sys.stdout.flush()
    for ch in comando:
        sys.stdout.write(forte(ch))
        sys.stdout.flush()
        time.sleep(VEL + random.uniform(0, VEL))
    sys.stdout.write("\n")
    sys.stdout.flush()
    pausa(0.5)


def bloco(numero, titulo, legenda):
    print()
    print(azul("  " + "─" * 72))
    print("  " + azul(forte(f"MODULO {numero}")) + "   " + forte(titulo))
    print("  " + fraco(legenda))
    print(azul("  " + "─" * 72))
    print()
    pausa(1.0)


def linha(texto="", atraso=0.05):
    print(texto)
    time.sleep(atraso * FATOR)


def rodando(mensagem):
    """Spinner enquanto o algoritmo roda de verdade."""
    sys.stdout.write("  " + laranja(mensagem) + " ")
    sys.stdout.flush()


def feito():
    sys.stdout.write(verde("concluido\n"))
    sys.stdout.flush()


def num(x):
    return f"{int(x):,}".replace(",", ".")


# =========================================================== ABERTURA
def abertura():
    os.system("cls" if os.name == "nt" else "clear")
    print()
    larg = 70

    def moldura(texto, destacar=False):
        conteudo = "   " + texto
        conteudo += " " * (larg - len(conteudo))
        print(azul("  ║") + (forte(conteudo) if destacar else conteudo) + azul("║"))

    print(azul("  ╔" + "═" * larg + "╗"))
    moldura("SISTEMA INTELIGENTE DE GESTAO E ANALISE DE EQUIPAMENTOS DE TI", True)
    moldura("Mini Projeto N2 · Complexidade de Algoritmos")
    print(azul("  ╚" + "═" * larg + "╝"))
    print()
    print("   " + fraco("Arthur Silva · Luighy Reis · Vitor Stival · Pablo Pinto"))
    print()
    pausa(2.0)


# =========================================================== MODULO 1
def modulo_1(base):
    bloco(1, "BASE DE DADOS", "cadastro proprio, 60 equipamentos, operacoes em CSV")

    digitar("python main.py   # carregando a base do CSV")
    linha("  " + verde(f"✓ {len(base)} equipamentos carregados de dados/base_dados.csv"))
    pausa(1.2)

    linha()
    linha("  " + forte("Consulta: todos os equipamentos do setor CPD"))
    linha()
    achados = dados.consultar(base, "Setor", "CPD")
    for ln in dados.tabela(achados).splitlines():
        linha("  " + ln, 0.08)
    linha()
    linha("  " + fraco(f"{len(achados)} registros. A ultima coluna e a DECISAO — "
                       "e o que o Modulo 2 vai aprender a prever."))
    pausa(2.2)

    classes, setores = dados.resumo(base)
    linha()
    linha("  " + forte("Resumo da base"))
    linha("    total    : " + laranja(f"{len(base)} equipamentos"))
    linha("    decisoes : " + ", ".join(f"{k}={v}" for k, v in sorted(classes.items())))
    linha("    setores  : " + laranja(f"{len(setores)}")
          + fraco("  (viram os vertices do grafo no Modulo 3)"))
    pausa(2.0)


# =========================================================== MODULO 2
def modulo_2(base):
    bloco(2, "CLASSIFICACAO POR ENTROPIA E ID3",
          "quanta incerteza existe, qual atributo pergunta primeiro, a arvore")

    digitar("> 2  > 1    # calcular entropia e ganho de informacao")
    for ln in ent.detalhar_calculos(base, dados.ATRIBUTOS_ID3, dados.ALVO).splitlines():
        if "Estado " in ln:
            linha("  " + laranja(forte(ln)), 0.12)
        elif "H(S) =" in ln:
            linha("  " + forte(ln), 0.12)
        else:
            linha("  " + ln, 0.08)
    pausa(2.5)

    digitar("> 2  > 2    # treinar a arvore")
    rodando("construindo a arvore com os 60 registros...")
    arvore = id3.construir_arvore(base, dados.ATRIBUTOS_ID3, dados.ALVO)
    feito()
    n, f, p = id3.estatisticas(arvore)
    linha("  " + verde(f"✓ {n} nos, {f} folhas, profundidade {p}"))
    pausa(1.0)

    linha()
    for ln in id3.imprimir_arvore(arvore).splitlines():
        cor = laranja if "SUBSTITUIR" in ln else (verde if "MANTER" in ln else str)
        linha("  " + (cor(ln) if cor is not str else ln), 0.07)
    pausa(2.5)

    digitar("> 2  > 6    # validar com registros nunca vistos (70/30)")
    import testes_classificacao as tc
    treino, teste = tc.dividir(base)
    arv = id3.construir_arvore(treino, dados.ATRIBUTOS_ID3, dados.ALVO)
    acertos, total, perc = id3.avaliar(arv, teste, dados.ALVO)
    linha(f"  treino: {len(treino)} registros   |   teste: {len(teste)} registros")
    linha("  " + verde(forte(f"acuracia no teste: {acertos}/{total} = {perc:.0%}")))
    pausa(2.2)


# =========================================================== MODULO 3
def modulo_3():
    bloco(3, "BUSCA EM GRAFOS", "BFS, DFS e Dijkstra no mesmo percurso")

    g = rede_setores()
    digitar("> 3  > 5    # comparar os tres: CPD -> SalaReunioes")
    linha(f"  grafo: {len(g.vertices)} vertices, {len(list(g.arestas))} arestas "
          + fraco("(lista de adjacencia)"))
    linha()

    def custo(cam):
        return sum(min(pp for v, pp in g.vizinhos(a) if v == b)
                   for a, b in zip(cam, cam[1:])) if len(cam) > 1 else 0

    resultados = [("BFS", "fila (FIFO)", bfs(g, "CPD", "SalaReunioes")),
                  ("DFS", "pilha (LIFO)", dfs(g, "CPD", "SalaReunioes")),
                  ("Dijkstra", "fila de prioridade", dijkstra(g, "CPD", "SalaReunioes"))]

    melhor = min(custo(r[2]["caminho"]) for r in resultados)
    for nome, estrutura, r in resultados:
        cam = r["caminho"]
        cst = custo(cam)
        destaque = laranja if cst == melhor else str
        linha("  " + forte(f"{nome:<9}") + fraco(estrutura))
        linha("    caminho : " + " -> ".join(cam), 0.1)
        linha("    arestas : " + f"{len(cam) - 1}" + "    custo: "
              + (destaque(forte(str(cst))) if destaque is not str else str(cst))
              + f"    operacoes: {r['operacoes']}")
        linha()
        pausa(1.2)

    linha("  " + laranja(forte("O BFS acha menos saltos; o Dijkstra acha o menor CUSTO.")))
    linha("  " + fraco("Nao sao tres versoes da mesma coisa."))
    pausa(2.2)


# =========================================================== MODULO 4
def modulo_4():
    bloco(4, "ORDENACAO", "o pior caso do Quick Sort, medido ao vivo")

    n = 10000
    vetor = list(range(n))
    digitar(f"> 4  > 4    # {num(n)} itens que JA chegam ordenados")
    linha()

    rodando("Quick Sort com pivo FIXO ..............")
    _, m1 = quick_sort(vetor)
    feito()
    linha("    tempo: " + vermelho(forte(f"{m1.tempo:.3f} s"))
          + f"    comparacoes: {num(m1.comparacoes)}")
    pausa(1.8)

    rodando("Quick Sort com MEDIANA DE TRES ........")
    _, m2 = quick_sort_mediana3(vetor)
    feito()
    linha("    tempo: " + verde(forte(f"{m2.tempo:.3f} s"))
          + f"    comparacoes: {num(m2.comparacoes)}")
    pausa(1.8)

    fator = round(m1.comparacoes / m2.comparacoes)
    linha()
    linha("  " + laranja(forte(f"Mesmo algoritmo. So mudou a escolha do pivo: "
                               f"{fator}x menos trabalho.")))
    linha("  " + fraco(f"Com pivo fixo em lista ordenada, toda particao deixa um lado "
                       f"vazio -> O(n^2)."))
    linha("  " + fraco(f"{num(m1.comparacoes)} comparacoes = exatamente n(n-1)/2."))
    pausa(2.5)


# =========================================================== MODULO 5
def modulo_5():
    bloco(5, "ANALISE DE COMPLEXIDADE", "o que a teoria previa para cada algoritmo")

    digitar("> 5  > 5    # tabela de complexidades")
    linha()
    cab = f"  {'Algoritmo':<24}{'Medio':<14}{'Pior':<14}{'Espaco':<10}"
    linha(forte(cab))
    linha("  " + fraco("-" * 60))
    tabela = [("Heap Sort", "O(n log n)", "O(n log n)", "O(1)", False),
              ("Quick Sort (pivo fixo)", "O(n log n)", "O(n^2)", "O(log n)", True),
              ("Merge Sort", "O(n log n)", "O(n log n)", "O(n)", False),
              ("Bubble Sort (N1)", "O(n^2)", "O(n^2)", "O(1)", False),
              ("BFS / DFS", "O(V + E)", "O(V + E)", "O(V)", False),
              ("Dijkstra", "O((V+E)logV)", "O((V+E)logV)", "O(V)", False),
              ("ID3 (treino)", "O(a*n*v)", "O(a*n*v)", "O(nos)", False)]
    for nome, med, pior, esp, marcar in tabela:
        ln = f"  {nome:<24}{med:<14}{pior:<14}{esp:<10}"
        linha(laranja(forte(ln)) if marcar else ln, 0.12)
    pausa(2.5)

    linha()
    linha("  " + forte("A teoria acertou todas as previsoes."))
    linha("  " + fraco("O que ela nao diz e em que estado os seus dados chegam."))
    pausa(2.0)


# =========================================================== FECHAMENTO
def fechamento():
    print()
    print(azul("  " + "─" * 72))
    print("  " + forte("45 testes automatizados  ·  python testes.py"))
    print("  " + fraco("Todos os algoritmos implementados do zero, com contagem de "
                       "comparacoes e movimentacoes."))
    print(azul("  " + "─" * 72))
    print()
    pausa(2.0)


def main():
    base = dados.carregar()
    abertura()
    modulo_1(base)
    modulo_2(base)
    modulo_3()
    modulo_4()
    modulo_5()
    fechamento()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n  Encerrado.\n")
