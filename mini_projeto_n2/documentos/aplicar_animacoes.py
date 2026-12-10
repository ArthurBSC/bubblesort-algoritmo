# -*- coding: utf-8 -*-
"""
Aplica animacoes de entrada (fade ao clique) e transicoes de slide no deck
de 12 slides (3 por integrante).

O python-pptx nao tem API de animacao, entao este script escreve direto o XML
<p:timing> de cada slide — o mesmo que o PowerPoint grava quando voce usa o
painel de animacoes.

Cada PASSO abaixo e um clique: os elementos do passo aparecem juntos, em fade
de meio segundo. Titulo, subtitulo e o nome do apresentador nunca sao animados
(ficam visiveis desde o inicio do slide).

Uso:
    python documentos/aplicar_animacoes.py entrada.pptx saida.pptx

Sem argumentos, usa:
    documentos/Apresentacao_MiniProjeto_N2_3_slides_por_integrante.pptx
    -> documentos/Apresentacao_MiniProjeto_N2_ANIMADA.pptx
"""

import os
import sys

from pptx import Presentation
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

BASE = os.path.dirname(os.path.abspath(__file__))
ENTRADA_PADRAO = os.path.join(
    BASE, "Apresentacao_MiniProjeto_N2_3_slides_por_integrante.pptx")
SAIDA_PADRAO = os.path.join(BASE, "Apresentacao_MiniProjeto_N2_ANIMADA.pptx")

DURACAO_MS = 500          # duracao do fade de cada elemento
PRESET_FADE = 10          # presetID do efeito "Aparecer esmaecido" (Fade)

# ---------------------------------------------------------------------------
# Passos de animacao por slide. Cada lista interna = um clique.
# Os numeros sao os shape_id de cada forma (ver documentos/listar_formas.py).
# Formas que nao aparecem em nenhum passo ficam visiveis desde o inicio.
# ---------------------------------------------------------------------------
PASSOS = {
    # 1 - capa / o problema .................................... Arthur
    1: [[6], [7, 8], [9, 10], [11, 12]],
    # 2 - nossa resposta ao problema ........................... Arthur
    2: [[4, 5], [6, 7], [8, 9], [10, 11]],
    # 3 - a base que alimenta tudo ............................. Arthur
    3: [[5, 6, 7, 8, 9, 10], [20], [11, 12, 13, 14, 15, 16, 17, 18, 19], [21]],
    # 4 - entropia ............................................. Luighy
    4: [[4, 5], [6], [7, 8], [9, 10, 11, 12]],
    # 5 - ganho de informacao .................................. Luighy
    5: [[5], [6, 7]],
    # 6 - a arvore ID3 (constroi de cima para baixo) ........... Luighy
    6: [[4, 5],
        [6, 7, 8, 9, 10, 11],
        [12, 13, 14, 17, 18, 19, 22, 23, 24],
        [15, 16, 20, 21, 25, 26],
        [27, 28],
        [29, 30]],
    # 7 - a rede .............................................. Vitor
    7: [[5, 6, 7], [8, 9, 10], [11, 12, 13], [14, 15, 16, 17, 18, 19], [20]],
    # 8 - tres estrategias (uma linha por clique) ............. Vitor
    8: [[5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16], [17, 18, 19, 20, 21, 22]],
    # 9 - quem ignora o peso escolhe errado ................... Vitor
    9: [[4], [5, 6], [7, 8]],
    # 10 - tres formas de ordenar ............................. Pablo
    10: [[5, 6], [7, 8], [9, 10], [11, 12]],
    # 11 - o mesmo algoritmo, dois resultados ................. Pablo
    11: [[5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16], [17, 18, 19, 20],
         [21, 22]],
    # 12 - o que levamos do projeto ........................... Pablo
    12: [[4, 5], [6], [7, 8], [9, 10], [11, 12], [13]],
}

# Transicao de cada slide: (efeito, direcao, velocidade).
# Slides de abertura de bloco recebem push, o resto fade.
ABERTURA_DE_BLOCO = {1, 4, 7, 10}


class Contador:
    """Gera ids unicos para os nos da arvore de tempo do slide."""

    def __init__(self, inicio=3):
        self.n = inicio

    def proximo(self):
        v = self.n
        self.n += 1
        return v


def xml_efeito(shape_id, c, primeiro):
    """Um elemento animado: torna visivel e aplica o fade de entrada."""
    tipo = "clickEffect" if primeiro else "withEffect"
    return (
        f'<p:par><p:cTn id="{c.proximo()}" presetID="{PRESET_FADE}" '
        f'presetClass="entr" presetSubtype="0" fill="hold" grpId="0" '
        f'nodeType="{tipo}">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst>'
        f'<p:set>'
        f'<p:cBhvr>'
        f'<p:cTn id="{c.proximo()}" dur="1" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'</p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{shape_id}"/></p:tgtEl>'
        f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
        f'</p:cBhvr>'
        f'<p:to><p:strVal val="visible"/></p:to>'
        f'</p:set>'
        f'<p:animEffect transition="in" filter="fade">'
        f'<p:cBhvr>'
        f'<p:cTn id="{c.proximo()}" dur="{DURACAO_MS}"/>'
        f'<p:tgtEl><p:spTgt spid="{shape_id}"/></p:tgtEl>'
        f'</p:cBhvr>'
        f'</p:animEffect>'
        f'</p:childTnLst>'
        f'</p:cTn></p:par>'
    )


def xml_clique(ids, c):
    """Um clique: todos os elementos da lista entram juntos."""
    efeitos = "".join(xml_efeito(i, c, j == 0) for j, i in enumerate(ids))
    return (
        f'<p:par><p:cTn id="{c.proximo()}" fill="hold">'
        f'<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>'
        f'<p:childTnLst>'
        f'<p:par><p:cTn id="{c.proximo()}" fill="hold">'
        f'<p:stCondLst><p:cond delay="0"/></p:stCondLst>'
        f'<p:childTnLst>{efeitos}</p:childTnLst>'
        f'</p:cTn></p:par>'
        f'</p:childTnLst>'
        f'</p:cTn></p:par>'
    )


def xml_timing(passos):
    c = Contador()
    cliques = "".join(xml_clique(ids, c) for ids in passos)
    return parse_xml(
        f'<p:timing {nsdecls("p")}>'
        f'<p:tnLst>'
        f'<p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
        f'<p:childTnLst>'
        f'<p:seq concurrent="1" nextAc="seek">'
        f'<p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst>{cliques}</p:childTnLst>'
        f'</p:cTn>'
        f'<p:prevCondLst><p:cond evt="onPrev" delay="0">'
        f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        f'<p:nextCondLst><p:cond evt="onNext" delay="0">'
        f'<p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        f'</p:seq>'
        f'</p:childTnLst>'
        f'</p:cTn></p:par>'
        f'</p:tnLst>'
        f'</p:timing>'
    )


def xml_transicao(efeito, direcao=None, velocidade="med"):
    attr = f' dir="{direcao}"' if direcao else ""
    return parse_xml(f'<p:transition {nsdecls("p")} spd="{velocidade}">'
                     f'<p:{efeito}{attr}/></p:transition>')


def aplicar(entrada, saida):
    prs = Presentation(entrada)
    total_cliques = 0

    for numero, slide in enumerate(prs.slides, 1):
        el = slide._element
        ids_existentes = {sh.shape_id for sh in slide.shapes}

        # limpa o que ja houver, para o script poder rodar duas vezes
        for tag in ("p:transition", "p:timing"):
            for antigo in el.findall(qn(tag)):
                el.remove(antigo)

        # transicao do slide
        if numero in ABERTURA_DE_BLOCO:
            el.append(xml_transicao("push", "u", "slow"))
        else:
            el.append(xml_transicao("fade"))

        # animacoes dos elementos
        passos = [[i for i in grupo if i in ids_existentes]
                  for grupo in PASSOS.get(numero, [])]
        passos = [g for g in passos if g]
        if passos:
            el.append(xml_timing(passos))
            total_cliques += len(passos)
            print(f"  slide {numero:>2}: {len(passos)} cliques, "
                  f"{sum(len(g) for g in passos)} elementos animados")
        else:
            print(f"  slide {numero:>2}: sem animacao")

    prs.save(saida)
    print(f"\nTotal: {total_cliques} cliques em {len(prs.slides._sldIdLst)} slides")
    print(f"Gerado: {os.path.abspath(saida)}")


if __name__ == "__main__":
    ent = sys.argv[1] if len(sys.argv) > 1 else ENTRADA_PADRAO
    sai = sys.argv[2] if len(sys.argv) > 2 else SAIDA_PADRAO
    if not os.path.exists(ent):
        sys.exit(f"Arquivo de entrada nao encontrado: {ent}")
    aplicar(ent, sai)
