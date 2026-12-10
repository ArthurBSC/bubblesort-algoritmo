# -*- coding: utf-8 -*-
"""
DEMONSTRACAO AUTOMATICA - ARQUIVO UNICO

Gerado por documentos/gerar_demo_standalone.py. NAO EDITE AQUI: edite
documentos/demo.py e gere de novo.

Roda em qualquer computador com Python 3.8+, sem instalar nada e sem
precisar da pasta do projeto. Os modulos do sistema e a base de dados
estao embutidos no fim deste arquivo, com o codigo-fonte original.

Executar:
    python demo_standalone.py --manual     <- PARA GRAVAR NARRANDO
                                              avanca so quando voce aperta ENTER
    python demo_standalone.py              ritmo normal (59 s)
    python demo_standalone.py --lento      ritmo calmo  (87 s)
    python demo_standalone.py --rapido     ritmo rapido (36 s)
    python demo_standalone.py --sem-cor    sem cores ANSI
"""

import os
import random
import sys
import tempfile
import time
import types


def _instalar_modulos():
    """Registra os modulos embutidos em sys.modules, na ordem de dependencia."""
    for nome, fonte in _FONTES:
        modulo = types.ModuleType(nome)
        modulo.__file__ = nome + ".py"
        sys.modules[nome] = modulo
        exec(compile(fonte, nome + ".py", "exec"), modulo.__dict__)


def _instalar_base():
    """Grava a base embutida num arquivo temporario e aponta o modulo para ela."""
    caminho = os.path.join(tempfile.gettempdir(), "base_dados_demo_n2.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        f.write(_BASE_CSV)
    import manipulacao_dados as md
    md.CAMINHO_PADRAO = caminho
    original = md.carregar
    md.carregar = lambda c=caminho: original(c)




# ======================================================================
# CODIGO-FONTE EMBUTIDO (identico a modulos/*.py do projeto)
# ======================================================================

_FONTES = [
    ('contador', r'''"""
Contador de operacoes compartilhado pelos algoritmos de ordenacao.

Mantem o mesmo criterio adotado no projeto N1: alem do tempo de execucao,
contamos COMPARACOES e MOVIMENTACOES (trocas ou copias de elementos),
porque o tempo depende da maquina e a contagem de operacoes nao.
"""

import time


class Metrica:
    def __init__(self, nome):
        self.nome = nome
        self.comparacoes = 0
        self.movimentacoes = 0
        self.tempo = 0.0
        self._inicio = None

    def iniciar(self):
        self._inicio = time.perf_counter()
        return self

    def parar(self):
        self.tempo = time.perf_counter() - self._inicio
        return self

    def como_dict(self):
        return {"algoritmo": self.nome, "comparacoes": self.comparacoes,
                "movimentacoes": self.movimentacoes, "tempo": self.tempo}

    def __str__(self):
        return (f"{self.nome:<12} tempo={self.tempo:>9.5f}s  "
                f"comparacoes={self.comparacoes:>12,}  "
                f"movimentacoes={self.movimentacoes:>12,}")
'''),
    ('entropia', r'''"""
MODULO 2 (parte 1) - Entropia e Ganho de Informacao.

Entropia (Shannon):      H(S) = - SOMA p_i * log2(p_i)
Entropia condicional:    H(S|A) = SOMA (|Sv|/|S|) * H(Sv)
Ganho de informacao:     Ganho(S,A) = H(S) - H(S|A)

Implementado do zero (sem biblioteca de machine learning), como exige o
item 6 do enunciado.
"""

from math import log2


def contar_classes(registros, alvo):
    contagem = {}
    for r in registros:
        contagem[r[alvo]] = contagem.get(r[alvo], 0) + 1
    return contagem


def entropia(registros, alvo):
    """H(S) do conjunto em relacao ao atributo alvo."""
    total = len(registros)
    if total == 0:
        return 0.0
    h = 0.0
    for qtd in contar_classes(registros, alvo).values():
        p = qtd / total
        if p > 0:
            h -= p * log2(p)
    return h


def particionar(registros, atributo):
    """Divide o conjunto em subconjuntos S_v, um para cada valor do atributo."""
    particoes = {}
    for r in registros:
        particoes.setdefault(r[atributo], []).append(r)
    return particoes


def entropia_condicional(registros, atributo, alvo):
    """H(S|A) - media ponderada da entropia das particoes."""
    total = len(registros)
    if total == 0:
        return 0.0
    soma = 0.0
    for sub in particionar(registros, atributo).values():
        soma += (len(sub) / total) * entropia(sub, alvo)
    return soma


def ganho_informacao(registros, atributo, alvo):
    """Ganho(S, A) = H(S) - H(S|A)."""
    return entropia(registros, alvo) - entropia_condicional(registros, atributo, alvo)


def melhor_atributo(registros, atributos, alvo):
    """Atributo com maior ganho - criterio de escolha do no' no ID3."""
    return max(atributos, key=lambda a: ganho_informacao(registros, a, alvo))


def detalhar_calculos(registros, atributos, alvo):
    """Texto passo a passo dos calculos (usado no relatorio e na apresentacao)."""
    linhas = []
    total = len(registros)
    contagem = contar_classes(registros, alvo)
    h = entropia(registros, alvo)

    partes = " + ".join(f"({q}/{total})*log2({q}/{total})" for q in contagem.values())
    linhas.append(f"Conjunto S: {total} registros -> " +
                  ", ".join(f"{c}={q}" for c, q in sorted(contagem.items())))
    linhas.append(f"H(S) = -[{partes}] = {h:.4f} bits")
    linhas.append("")
    linhas.append(f"{'Atributo':<14}{'H(S|A)':>10}{'Ganho(S,A)':>14}")
    linhas.append("-" * 38)
    for a in sorted(atributos, key=lambda x: -ganho_informacao(registros, x, alvo)):
        hc = entropia_condicional(registros, a, alvo)
        linhas.append(f"{a:<14}{hc:>10.4f}{h - hc:>14.4f}")
    linhas.append("")
    linhas.append(f"Atributo escolhido para a raiz: "
                  f"{melhor_atributo(registros, atributos, alvo)}")
    return "\n".join(linhas)
'''),
    ('classificacao_id3', r'''"""
MODULO 2 (parte 2) - Arvore de Decisao pelo algoritmo ID3.

ID3 (Quinlan): a cada passo escolhe o atributo de MAIOR GANHO DE INFORMACAO,
cria um no' com esse atributo e repete recursivamente em cada particao.

Criterios de parada:
  1. todos os registros da particao tem a mesma classe  -> folha com a classe;
  2. acabaram os atributos                              -> folha com a classe majoritaria;
  3. particao vazia                                     -> folha com a classe majoritaria do pai.
"""

from entropia import (contar_classes, entropia, ganho_informacao,
                      melhor_atributo, particionar)


class No:
    """No' interno (pergunta sobre um atributo) ou folha (classe prevista)."""

    def __init__(self, atributo=None, classe=None, amostras=0, entropia_no=0.0):
        self.atributo = atributo        # None nas folhas
        self.classe = classe            # preenchido so' nas folhas
        self.filhos = {}                # valor do atributo -> No
        self.amostras = amostras
        self.entropia = entropia_no

    @property
    def folha(self):
        return self.atributo is None


def classe_majoritaria(registros, alvo):
    contagem = contar_classes(registros, alvo)
    return max(contagem, key=contagem.get)


def construir_arvore(registros, atributos, alvo, classe_pai=None):
    """Constroi a arvore ID3 recursivamente."""
    if not registros:                                   # parada 3
        return No(classe=classe_pai, amostras=0)

    contagem = contar_classes(registros, alvo)
    h = entropia(registros, alvo)

    if len(contagem) == 1:                              # parada 1 - no' puro
        return No(classe=next(iter(contagem)), amostras=len(registros), entropia_no=0.0)

    if not atributos:                                   # parada 2
        return No(classe=classe_majoritaria(registros, alvo),
                  amostras=len(registros), entropia_no=h)

    escolhido = melhor_atributo(registros, atributos, alvo)
    no = No(atributo=escolhido, amostras=len(registros), entropia_no=h)
    restantes = [a for a in atributos if a != escolhido]
    maioria = classe_majoritaria(registros, alvo)

    for valor, sub in sorted(particionar(registros, escolhido).items()):
        no.filhos[valor] = construir_arvore(sub, restantes, alvo, maioria)
    return no


def classificar(no, registro):
    """Percorre a arvore de cima para baixo ate' chegar a uma folha."""
    caminho = []
    while not no.folha:
        valor = registro.get(no.atributo)
        caminho.append(f"{no.atributo}={valor}")
        if valor not in no.filhos:                      # valor nunca visto no treino
            return no.filhos and classe_majoritaria_de(no) or None, caminho
        no = no.filhos[valor]
    return no.classe, caminho


def classe_majoritaria_de(no):
    """Classe mais frequente entre as folhas de uma subarvore."""
    contagem = {}
    pilha = [no]
    while pilha:
        atual = pilha.pop()
        if atual.folha:
            contagem[atual.classe] = contagem.get(atual.classe, 0) + max(atual.amostras, 1)
        else:
            pilha.extend(atual.filhos.values())
    return max(contagem, key=contagem.get) if contagem else None


def imprimir_arvore(no, prefixo="", rotulo="RAIZ"):
    """Impressao legivel da arvore (texto indentado)."""
    linhas = []
    if no.folha:
        linhas.append(f"{prefixo}[{rotulo}] --> CLASSE: {no.classe}  (n={no.amostras})")
    else:
        linhas.append(f"{prefixo}[{rotulo}] {no.atributo}?  "
                      f"(n={no.amostras}, H={no.entropia:.4f})")
        for valor, filho in no.filhos.items():
            linhas.append(imprimir_arvore(filho, prefixo + "    ", valor))
    return "\n".join(linhas)


def extrair_regras(no, condicoes=None):
    """Converte a arvore em regras SE ... ENTAO ..."""
    condicoes = condicoes or []
    if no.folha:
        se = " E ".join(condicoes) if condicoes else "sempre"
        return [f"SE {se} ENTAO {no.classe}  (n={no.amostras})"]
    regras = []
    for valor, filho in no.filhos.items():
        regras += extrair_regras(filho, condicoes + [f"{no.atributo} = {valor}"])
    return regras


def avaliar(no, registros, alvo):
    """Acuracia da arvore sobre um conjunto de registros."""
    acertos = 0
    for r in registros:
        previsto, _ = classificar(no, r)
        acertos += (previsto == r[alvo])
    return acertos, len(registros), (acertos / len(registros) if registros else 0.0)


def estatisticas(no):
    """(numero de nos, numero de folhas, profundidade maxima)."""
    if no.folha:
        return 1, 1, 1
    nos = folhas = 0
    prof = 0
    for filho in no.filhos.values():
        n, f, p = estatisticas(filho)
        nos += n
        folhas += f
        prof = max(prof, p)
    return nos + 1, folhas, prof + 1
'''),
    ('grafo', r'''"""
MODULO 3 (base) - Representacao da rede de setores como GRAFO.

Vertices: setores da instituicao onde existem equipamentos de TI.
Arestas : enlaces de rede entre os setores.
Peso    : custo do enlace (latencia media em ms somada ao custo de manutencao
          normalizado do trecho) - usado pelo Dijkstra.

Estrutura: LISTA DE ADJACENCIA (dicionario de listas de pares).
"""


class Grafo:
    def __init__(self, direcionado=False):
        self.adj = {}
        self.direcionado = direcionado

    def adicionar_vertice(self, v):
        self.adj.setdefault(v, [])

    def adicionar_aresta(self, u, v, peso=1):
        self.adicionar_vertice(u)
        self.adicionar_vertice(v)
        self.adj[u].append((v, peso))
        if not self.direcionado:
            self.adj[v].append((u, peso))

    def vizinhos(self, v):
        return self.adj.get(v, [])

    @property
    def vertices(self):
        return list(self.adj)

    @property
    def arestas(self):
        vistas = set()
        for u in self.adj:
            for v, p in self.adj[u]:
                chave = tuple(sorted((u, v))) if not self.direcionado else (u, v)
                if chave not in vistas:
                    vistas.add(chave)
                    yield u, v, p

    def __str__(self):
        linhas = []
        for u in sorted(self.adj):
            viz = ", ".join(f"{v}({p})" for v, p in sorted(self.adj[u]))
            linhas.append(f"  {u:<15} -> {viz}")
        return "\n".join(linhas)


# Rede usada no projeto: 12 setores, 17 enlaces com peso.
ENLACES = [
    ("CPD", "Suporte", 2), ("CPD", "Administrativo", 5), ("CPD", "Laboratorio1", 4),
    ("CPD", "Diretoria", 14), ("Suporte", "Almoxarifado", 3), ("Suporte", "Recepcao", 6),
    ("Administrativo", "Financeiro", 2), ("Administrativo", "Recepcao", 3),
    ("Financeiro", "Diretoria", 3), ("Laboratorio1", "Laboratorio2", 2),
    ("Laboratorio2", "Biblioteca", 4), ("Biblioteca", "SalaReunioes", 3),
    ("SalaReunioes", "Diretoria", 2), ("Almoxarifado", "Deposito", 2),
    ("Deposito", "Laboratorio2", 7), ("Recepcao", "Biblioteca", 8),
    ("Financeiro", "SalaReunioes", 6),
]


def rede_setores():
    """Devolve o grafo da rede de setores do estudo de caso."""
    g = Grafo()
    for u, v, p in ENLACES:
        g.adicionar_aresta(u, v, p)
    return g


def grafo_aleatorio(n_vertices, grau_medio=4, peso_max=20, semente=7):
    """Grafo sintetico conexo para os experimentos de desempenho."""
    import random
    rnd = random.Random(semente)
    g = Grafo()
    nomes = [f"S{i}" for i in range(n_vertices)]
    for i in range(1, n_vertices):                       # garante conectividade
        g.adicionar_aresta(nomes[i], nomes[rnd.randrange(i)], rnd.randint(1, peso_max))
    extras = max(0, (n_vertices * grau_medio) // 2 - (n_vertices - 1))
    for _ in range(extras):
        u, v = rnd.sample(nomes, 2)
        g.adicionar_aresta(u, v, rnd.randint(1, peso_max))
    return g
'''),
    ('busca_bfs', r'''"""
MODULO 3 - BFS (Busca em Largura).

Explora o grafo por NIVEIS usando uma FILA (FIFO).
Em grafo NAO PONDERADO devolve o caminho com o MENOR NUMERO DE ARESTAS.
Complexidade: O(V + E) de tempo e O(V) de espaco.
"""

from collections import deque


def bfs(grafo, origem, destino=None):
    """Percorre o grafo a partir da origem.

    Devolve um dicionario com: ordem de visita, nivel de cada vertice,
    antecessores, caminho ate' o destino (se informado) e operacoes contadas.
    """
    visitado = {origem}
    nivel = {origem: 0}
    pai = {origem: None}
    ordem = []
    operacoes = 0

    fila = deque([origem])
    while fila:
        u = fila.popleft()
        ordem.append(u)
        if destino is not None and u == destino:
            break
        for v, _peso in grafo.vizinhos(u):
            operacoes += 1                     # 1 verificacao por aresta
            if v not in visitado:
                visitado.add(v)
                nivel[v] = nivel[u] + 1
                pai[v] = u
                fila.append(v)

    return {
        "ordem": ordem,
        "nivel": nivel,
        "pai": pai,
        "caminho": reconstruir(pai, destino) if destino else None,
        "arestas_no_caminho": (len(reconstruir(pai, destino)) - 1) if destino and destino in pai else None,
        "visitados": len(visitado),
        "operacoes": operacoes,
    }


def reconstruir(pai, destino):
    if destino not in pai:
        return []
    caminho, atual = [], destino
    while atual is not None:
        caminho.append(atual)
        atual = pai[atual]
    return caminho[::-1]
'''),
    ('busca_dfs', r'''"""
MODULO 3 - DFS (Busca em Profundidade).

Explora um caminho ate' o limite antes de voltar (backtracking), usando PILHA.
Nao garante o menor caminho: serve para alcancabilidade, deteccao de ciclos
e componentes conexos.
Complexidade: O(V + E) de tempo e O(V) de espaco.
"""


def dfs(grafo, origem, destino=None):
    """Versao ITERATIVA com pilha explicita (evita estouro de recursao)."""
    visitado = set()
    pai = {origem: None}
    ordem = []
    operacoes = 0

    pilha = [origem]
    while pilha:
        u = pilha.pop()
        if u in visitado:
            continue
        visitado.add(u)
        ordem.append(u)
        if destino is not None and u == destino:
            break
        for v, _peso in sorted(grafo.vizinhos(u), reverse=True):
            operacoes += 1
            if v not in visitado:
                pai.setdefault(v, u)
                pilha.append(v)

    return {
        "ordem": ordem,
        "pai": pai,
        "caminho": reconstruir(pai, destino) if destino else None,
        "arestas_no_caminho": (len(reconstruir(pai, destino)) - 1) if destino and destino in pai else None,
        "visitados": len(visitado),
        "operacoes": operacoes,
    }


def dfs_recursivo(grafo, origem, visitado=None, ordem=None):
    """Versao recursiva, mostrada na apresentacao para comparar com a iterativa."""
    visitado = visitado if visitado is not None else set()
    ordem = ordem if ordem is not None else []
    visitado.add(origem)
    ordem.append(origem)
    for v, _peso in sorted(grafo.vizinhos(origem)):
        if v not in visitado:
            dfs_recursivo(grafo, v, visitado, ordem)
    return ordem


def reconstruir(pai, destino):
    if destino not in pai:
        return []
    caminho, atual = [], destino
    while atual is not None:
        caminho.append(atual)
        atual = pai[atual]
    return caminho[::-1]
'''),
    ('dijkstra', r'''"""
MODULO 3 - Dijkstra (caminho de MENOR CUSTO).

Diferente de BFS/DFS, considera o PESO das arestas: encontra o caminho de
custo minimo em grafos com pesos NAO NEGATIVOS.
Implementado com fila de prioridade (heap binario - heapq).
Complexidade: O((V + E) log V).
"""

import heapq

INFINITO = float("inf")


def dijkstra(grafo, origem, destino=None):
    dist = {v: INFINITO for v in grafo.vertices}
    pai = {v: None for v in grafo.vertices}
    fechados = set()
    operacoes = 0

    dist[origem] = 0
    heap = [(0, origem)]

    while heap:
        d, u = heapq.heappop(heap)
        if u in fechados:
            continue
        fechados.add(u)
        if destino is not None and u == destino:
            break
        for v, peso in grafo.vizinhos(u):
            operacoes += 1                     # 1 relaxamento testado por aresta
            if d + peso < dist[v]:             # relaxamento
                dist[v] = d + peso
                pai[v] = u
                heapq.heappush(heap, (dist[v], v))

    return {
        "dist": dist,
        "pai": pai,
        "caminho": reconstruir(pai, destino) if destino else None,
        "custo": dist.get(destino) if destino else None,
        "visitados": len(fechados),
        "operacoes": operacoes,
    }


def reconstruir(pai, destino):
    if destino not in pai:
        return []
    caminho, atual = [], destino
    while atual is not None:
        caminho.append(atual)
        atual = pai[atual]
    return caminho[::-1]
'''),
    ('quick_sort', r'''"""
MODULO 4 - Quick Sort.

Divisao e conquista: escolhe um PIVO, particiona o vetor (menores a esquerda,
maiores a direita) e repete nas duas metades.
Complexidade: O(n log n) no caso medio e O(n^2) no pior caso (pivo que gera
particoes muito desiguais - por exemplo, dados ja ordenados com pivo fixo).
Espaco O(log n) pela pilha de recursao.

Duas versoes para o experimento:
  quick_sort            -> pivo FIXO (ultimo elemento), mostra o pior caso;
  quick_sort_mediana3   -> pivo pela MEDIANA DE TRES, corrige o pior caso.
"""

from contador import Metrica


def quick_sort(v, chave=lambda x: x):
    """Pivo fixo = ultimo elemento (particionamento de Lomuto)."""
    v = list(v)
    m = Metrica("Quick Sort").iniciar()
    _quick(v, 0, len(v) - 1, chave, m, mediana3=False)
    return v, m.parar()


def quick_sort_mediana3(v, chave=lambda x: x):
    """Pivo escolhido pela mediana entre primeiro, meio e ultimo."""
    v = list(v)
    m = Metrica("Quick Sort (med3)").iniciar()
    _quick(v, 0, len(v) - 1, chave, m, mediana3=True)
    return v, m.parar()


def _quick(v, ini, fim, chave, m, mediana3):
    """Recursao apenas na MENOR particao + laco na maior.

    Isso limita a profundidade da pilha a O(log n) sem alterar o numero de
    comparacoes, permitindo medir o pior caso O(n^2) sem estourar a recursao.
    """
    while ini < fim:
        if mediana3:
            _mediana_de_tres(v, ini, fim, chave, m)
        p = _particionar(v, ini, fim, chave, m)
        if p - ini < fim - p:
            _quick(v, ini, p - 1, chave, m, mediana3)
            ini = p + 1
        else:
            _quick(v, p + 1, fim, chave, m, mediana3)
            fim = p - 1


def _particionar(v, ini, fim, chave, m):
    pivo = chave(v[fim])
    i = ini - 1
    for j in range(ini, fim):
        m.comparacoes += 1
        if chave(v[j]) <= pivo:
            i += 1
            v[i], v[j] = v[j], v[i]
            m.movimentacoes += 1
    v[i + 1], v[fim] = v[fim], v[i + 1]
    m.movimentacoes += 1
    return i + 1


def _mediana_de_tres(v, ini, fim, chave, m):
    meio = (ini + fim) // 2
    trio = sorted([ini, meio, fim], key=lambda k: chave(v[k]))
    m.comparacoes += 3
    v[trio[1]], v[fim] = v[fim], v[trio[1]]      # mediana vai para o fim
    m.movimentacoes += 1
'''),
    ('manipulacao_dados', r'''"""
MODULO 1 - Pesquisa, construcao e manipulacao da base de dados.

Responsavel por carregar, salvar, inserir, consultar e remover registros
de equipamentos de TI. A base fica em memoria como uma LISTA DE DICIONARIOS
(estrutura exigida no item 6 do enunciado) e e' persistida em CSV.
"""

import csv
import os

CAMPOS = ["ID", "Nome", "Tipo", "Setor", "Valor", "IdadeAnos",
          "Idade", "Uso", "Desempenho", "Estado", "Decisao"]

ATRIBUTOS_ID3 = ["Idade", "Uso", "Desempenho", "Estado"]
ALVO = "Decisao"

VALORES_VALIDOS = {
    "Idade": ["Novo", "Intermediario", "Antigo"],
    "Uso": ["Leve", "Moderado", "Intenso"],
    "Desempenho": ["Alto", "Medio", "Baixo"],
    "Estado": ["Bom", "Regular", "Ruim"],
    "Decisao": ["Manter", "Manutencao", "Substituir"],
}

CAMINHO_PADRAO = os.path.join(os.path.dirname(__file__), "..", "dados", "base_dados.csv")


# ---------------------------------------------------------------- persistencia
def carregar(caminho=CAMINHO_PADRAO):
    """Le o CSV e devolve uma lista de dicionarios (um por equipamento)."""
    registros = []
    with open(caminho, newline="", encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            linha["Valor"] = float(linha["Valor"])
            linha["IdadeAnos"] = int(linha["IdadeAnos"])
            registros.append(linha)
    return registros


def salvar(registros, caminho=CAMINHO_PADRAO):
    """Grava a lista de dicionarios de volta no CSV."""
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        for r in registros:
            w.writerow({c: r.get(c, "") for c in CAMPOS})
    return len(registros)


# ----------------------------------------------------------------------- CRUD
def proximo_id(registros):
    numeros = [int(r["ID"][2:]) for r in registros if r["ID"].startswith("EQ")]
    return f"EQ{(max(numeros) + 1 if numeros else 1):03d}"


def inserir(registros, novo):
    """Insere um registro novo; devolve o registro inserido."""
    if any(r["ID"] == novo["ID"] for r in registros):
        raise ValueError(f"Ja existe equipamento com ID {novo['ID']}.")
    for campo, validos in VALORES_VALIDOS.items():
        if campo in novo and novo[campo] not in validos and novo[campo] != "":
            raise ValueError(f"{campo} deve ser um de {validos}.")
    registros.append(novo)
    return novo


def consultar(registros, campo, valor):
    """Busca sequencial simples por qualquer campo (O(n))."""
    valor = str(valor).lower()
    return [r for r in registros if str(r.get(campo, "")).lower() == valor]


def remover(registros, id_equip):
    for i, r in enumerate(registros):
        if r["ID"] == id_equip:
            return registros.pop(i)
    return None


def atualizar(registros, id_equip, campo, valor):
    for r in registros:
        if r["ID"] == id_equip:
            r[campo] = valor
            return r
    return None


# ------------------------------------------------------------------ relatorios
def resumo(registros):
    """Contagens por classe e por setor - usado no menu e no relatorio."""
    por_classe, por_setor = {}, {}
    for r in registros:
        por_classe[r[ALVO]] = por_classe.get(r[ALVO], 0) + 1
        por_setor[r["Setor"]] = por_setor.get(r["Setor"], 0) + 1
    return por_classe, por_setor


def tabela(registros, limite=None):
    """Devolve a base formatada em texto."""
    linhas = [f"{'ID':<7}{'Nome':<16}{'Setor':<16}{'Valor':>11}  "
              f"{'Idade':<14}{'Uso':<10}{'Desemp.':<8}{'Estado':<9}{'Decisao'}"]
    linhas.append("-" * 110)
    for r in (registros[:limite] if limite else registros):
        linhas.append(
            f"{r['ID']:<7}{r['Nome']:<16}{r['Setor']:<16}"
            f"{r['Valor']:>11,.2f}  {r['Idade']:<14}{r['Uso']:<10}"
            f"{r['Desempenho']:<8}{r['Estado']:<9}{r['Decisao']}"
        )
    if limite and len(registros) > limite:
        linhas.append(f"... (+{len(registros) - limite} registros)")
    return "\n".join(linhas)
'''),
]

_BASE_CSV = r'''ID,Nome,Tipo,Setor,Valor,IdadeAnos,Idade,Uso,Desempenho,Estado,Decisao
EQ001,Nobreak 001,Nobreak,CPD,2380.85,2,Novo,Intenso,Medio,Bom,Manutencao
EQ002,Switch 002,Switch,Recepcao,1277.81,8,Antigo,Moderado,Medio,Ruim,Substituir
EQ003,Scanner 003,Scanner,Administrativo,1939.66,3,Intermediario,Moderado,Medio,Regular,Manutencao
EQ004,Impressora 004,Impressora,Financeiro,1009.72,11,Antigo,Intenso,Baixo,Regular,Substituir
EQ005,Monitor 005,Monitor,Suporte,540.76,8,Antigo,Leve,Medio,Regular,Manutencao
EQ006,Servidor 006,Servidor,Laboratorio1,9168.29,7,Antigo,Intenso,Medio,Ruim,Substituir
EQ007,Roteador 007,Roteador,Laboratorio2,2746.94,3,Intermediario,Moderado,Medio,Regular,Manutencao
EQ008,Servidor 008,Servidor,Biblioteca,24754.08,3,Intermediario,Intenso,Alto,Regular,Manutencao
EQ009,Switch 009,Switch,Almoxarifado,1289.89,8,Antigo,Intenso,Medio,Ruim,Substituir
EQ010,Notebook 010,Notebook,Diretoria,5053.07,5,Intermediario,Leve,Baixo,Regular,Substituir
EQ011,Roteador 011,Roteador,SalaReunioes,757.45,2,Novo,Intenso,Alto,Bom,Manter
EQ012,Servidor 012,Servidor,Deposito,7286.82,9,Antigo,Intenso,Medio,Ruim,Substituir
EQ013,Monitor 013,Monitor,CPD,291.73,10,Antigo,Moderado,Baixo,Ruim,Substituir
EQ014,Notebook 014,Notebook,Recepcao,4484.58,1,Novo,Intenso,Baixo,Bom,Manutencao
EQ015,Impressora 015,Impressora,Administrativo,2211.40,5,Intermediario,Leve,Alto,Bom,Manter
EQ016,Scanner 016,Scanner,Financeiro,1220.96,4,Intermediario,Moderado,Medio,Ruim,Substituir
EQ017,Notebook 017,Notebook,Suporte,2754.10,4,Intermediario,Moderado,Medio,Bom,Manter
EQ018,Notebook 018,Notebook,Laboratorio1,2667.77,7,Antigo,Moderado,Medio,Bom,Manter
EQ019,Impressora 019,Impressora,Laboratorio2,1939.53,5,Intermediario,Intenso,Medio,Regular,Manutencao
EQ020,Projetor 020,Projetor,Biblioteca,1193.17,6,Antigo,Moderado,Baixo,Ruim,Substituir
EQ021,Desktop 021,Desktop,Almoxarifado,1711.96,8,Antigo,Intenso,Medio,Ruim,Substituir
EQ022,Notebook 022,Notebook,Diretoria,1484.94,8,Antigo,Intenso,Medio,Regular,Manutencao
EQ023,Notebook 023,Notebook,SalaReunioes,5853.29,2,Novo,Moderado,Medio,Regular,Manutencao
EQ024,Scanner 024,Scanner,Deposito,712.79,10,Antigo,Leve,Alto,Bom,Manter
EQ025,Desktop 025,Desktop,CPD,4384.94,1,Novo,Leve,Alto,Bom,Manter
EQ026,Scanner 026,Scanner,Recepcao,286.69,11,Antigo,Leve,Medio,Regular,Manutencao
EQ027,Roteador 027,Roteador,Administrativo,2260.65,4,Intermediario,Intenso,Medio,Regular,Manutencao
EQ028,Impressora 028,Impressora,Financeiro,1989.93,6,Antigo,Moderado,Baixo,Regular,Substituir
EQ029,Impressora 029,Impressora,Suporte,2183.70,2,Novo,Leve,Alto,Bom,Manter
EQ030,Desktop 030,Desktop,Laboratorio1,3276.77,1,Novo,Leve,Alto,Bom,Manter
EQ031,Desktop 031,Desktop,Laboratorio2,1556.17,3,Intermediario,Moderado,Medio,Regular,Manutencao
EQ032,Roteador 032,Roteador,Biblioteca,3386.58,0,Novo,Intenso,Alto,Bom,Manter
EQ033,Monitor 033,Monitor,Almoxarifado,1086.87,3,Intermediario,Intenso,Medio,Bom,Manutencao
EQ034,Monitor 034,Monitor,Diretoria,906.75,2,Novo,Intenso,Alto,Bom,Manter
EQ035,Monitor 035,Monitor,SalaReunioes,1107.56,5,Intermediario,Intenso,Baixo,Ruim,Substituir
EQ036,Monitor 036,Monitor,Deposito,2319.48,0,Novo,Moderado,Medio,Bom,Manter
EQ037,Projetor 037,Projetor,CPD,1327.05,11,Antigo,Intenso,Alto,Ruim,Substituir
EQ038,Switch 038,Switch,Recepcao,1442.14,3,Intermediario,Moderado,Alto,Regular,Manutencao
EQ039,Scanner 039,Scanner,Administrativo,1244.59,1,Novo,Intenso,Alto,Ruim,Substituir
EQ040,Projetor 040,Projetor,Financeiro,2093.62,2,Novo,Moderado,Medio,Ruim,Substituir
EQ041,Projetor 041,Projetor,Suporte,1676.14,9,Antigo,Leve,Baixo,Regular,Substituir
EQ042,Impressora 042,Impressora,Laboratorio1,1332.85,8,Antigo,Intenso,Baixo,Regular,Substituir
EQ043,Nobreak 043,Nobreak,Laboratorio2,961.96,10,Antigo,Leve,Medio,Regular,Manutencao
EQ044,Impressora 044,Impressora,Biblioteca,2954.40,3,Intermediario,Leve,Baixo,Ruim,Substituir
EQ045,Scanner 045,Scanner,Almoxarifado,1313.31,4,Intermediario,Intenso,Alto,Regular,Manutencao
EQ046,Projetor 046,Projetor,Diretoria,3443.72,0,Novo,Leve,Alto,Regular,Manutencao
EQ047,Monitor 047,Monitor,SalaReunioes,252.48,10,Antigo,Intenso,Medio,Ruim,Substituir
EQ048,Notebook 048,Notebook,Deposito,2610.87,8,Antigo,Leve,Medio,Ruim,Substituir
EQ049,Servidor 049,Servidor,CPD,7812.66,11,Antigo,Intenso,Medio,Bom,Manutencao
EQ050,Roteador 050,Roteador,Recepcao,2857.23,0,Novo,Leve,Alto,Bom,Manter
EQ051,Monitor 051,Monitor,Administrativo,2157.88,1,Novo,Intenso,Alto,Bom,Manter
EQ052,Notebook 052,Notebook,Financeiro,2240.60,9,Antigo,Intenso,Medio,Ruim,Substituir
EQ053,Projetor 053,Projetor,Suporte,3835.83,3,Intermediario,Leve,Baixo,Ruim,Substituir
EQ054,Switch 054,Switch,Laboratorio1,4346.21,1,Novo,Leve,Alto,Bom,Manter
EQ055,Scanner 055,Scanner,Laboratorio2,422.73,10,Antigo,Leve,Alto,Ruim,Substituir
EQ056,Monitor 056,Monitor,Biblioteca,208.87,11,Antigo,Leve,Baixo,Regular,Substituir
EQ057,Servidor 057,Servidor,Almoxarifado,9375.77,5,Intermediario,Intenso,Medio,Bom,Manutencao
EQ058,Scanner 058,Scanner,Diretoria,1884.56,4,Intermediario,Leve,Medio,Regular,Manutencao
EQ059,Switch 059,Switch,SalaReunioes,3654.29,3,Intermediario,Intenso,Baixo,Regular,Substituir
EQ060,Impressora 060,Impressora,Deposito,851.19,2,Novo,Leve,Medio,Bom,Manter
'''


_instalar_modulos()
_instalar_base()

import classificacao_id3 as id3                              # noqa: E402
import entropia as ent                                       # noqa: E402
import manipulacao_dados as dados                            # noqa: E402
from busca_bfs import bfs                                    # noqa: E402
from busca_dfs import dfs                                    # noqa: E402
from dijkstra import dijkstra                                # noqa: E402
from grafo import rede_setores                               # noqa: E402
from quick_sort import quick_sort, quick_sort_mediana3       # noqa: E402

# a mesma divisao 70/30 de experimentos/testes_classificacao.py
def dividir(registros, proporcao=0.7, semente=13):
    r = list(registros)
    random.Random(semente).shuffle(r)
    corte = int(len(r) * proporcao)
    return r[:corte], r[corte:]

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
    treino, teste = dividir(base)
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
