# -*- coding: utf-8 -*-
"""
Gera documentos/demo_standalone.py: UM UNICO ARQUIVO que roda a demonstracao
em qualquer computador com Python, sem precisar da pasta do projeto.

Ele empacota, sem reescrever nada:
  - o codigo-fonte dos modulos usados (modulos/*.py), exatamente como esta
  - a base de dados (dados/base_dados.csv)
  - o corpo de documentos/demo.py

No destino, os modulos sao registrados em sys.modules e executados a partir
do proprio arquivo, entao os algoritmos que rodam sao os mesmos do projeto.

Executar:  python documentos/gerar_demo_standalone.py
"""

import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(BASE)
SAIDA = os.path.join(BASE, "demo_standalone.py")

# ordem importa: classificacao_id3 depende de entropia, e assim por diante
MODULOS = ["contador", "entropia", "classificacao_id3", "grafo",
           "busca_bfs", "busca_dfs", "dijkstra", "quick_sort",
           "manipulacao_dados"]

MARCADOR = "# --------------------------------------------------------------- aparencia"

CABECALHO = '''# -*- coding: utf-8 -*-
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

'''


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


def como_literal(texto, rotulo):
    """Embute o texto como string crua, preservando o original byte a byte."""
    if "'''" in texto or texto.rstrip("\n").endswith("\\"):
        return repr(texto)                      # caminho seguro, menos legivel
    print(f"    embutido: {rotulo} ({len(texto)} bytes)")
    return "r'''" + texto + "'''"


def main():
    corpo = ler(os.path.join(BASE, "demo.py"))
    if MARCADOR not in corpo:
        raise SystemExit("marcador de inicio nao encontrado em demo.py")
    corpo = corpo.split(MARCADOR, 1)[1]

    # a demo usa testes_classificacao.dividir apenas para o 70/30
    tc = ler(os.path.join(RAIZ, "experimentos", "testes_classificacao.py"))
    m = re.search(r"^def dividir\(.*?(?=\n\n)", tc, re.S | re.M)
    if not m:
        raise SystemExit("funcao dividir() nao encontrada")
    corpo = corpo.replace(
        "    import testes_classificacao as tc\n"
        "    treino, teste = tc.dividir(base)",
        "    treino, teste = dividir(base)")

    partes = [CABECALHO,
              "# a mesma divisao 70/30 de experimentos/testes_classificacao.py\n",
              m.group(0), "\n\n", MARCADOR, corpo]

    fontes = []
    print("  empacotando:")
    for nome in MODULOS:
        src = ler(os.path.join(RAIZ, "modulos", nome + ".py"))
        fontes.append(f"    ({nome!r}, {como_literal(src, nome + '.py')}),")

    csv_txt = ler(os.path.join(RAIZ, "dados", "base_dados.csv"))

    partes.append("\n\n# " + "=" * 70 + "\n")
    partes.append("# CODIGO-FONTE EMBUTIDO (identico a modulos/*.py do projeto)\n")
    partes.append("# " + "=" * 70 + "\n\n")
    partes.append("_FONTES = [\n" + "\n".join(fontes) + "\n]\n\n")
    partes.append("_BASE_CSV = " + como_literal(csv_txt, "base_dados.csv") + "\n")

    # _FONTES e _BASE_CSV sao usados no topo; por isso o arquivo final
    # precisa defini-los ANTES de rodar. Reordenamos: dados primeiro.
    dados_blocos = "".join(partes[6:])
    codigo = partes[0].split("_instalar_modulos()\n_instalar_base()")[0] \
        + dados_blocos + "\n\n_instalar_modulos()\n_instalar_base()" \
        + partes[0].split("_instalar_modulos()\n_instalar_base()")[1] \
        + "".join(partes[1:6])

    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write(codigo)
    print(f"\n  Gerado: {os.path.abspath(SAIDA)} "
          f"({os.path.getsize(SAIDA) // 1024} KB)")


if __name__ == "__main__":
    main()
