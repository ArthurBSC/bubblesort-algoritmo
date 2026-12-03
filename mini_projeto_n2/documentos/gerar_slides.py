# -*- coding: utf-8 -*-
"""
Gera a apresentacao MINIMALISTA do mini projeto:
    documentos/Apresentacao_MiniProjeto_N2.pptx

Principios desta versao:
    - 17 slides (13 de conteudo + 4 divisores de 5 segundos)
    - pouco texto: o numero fica no slide, a explicacao fica na fala
    - elementos graficos desenhados (pictogramas, barras, arvore, grafo, KPIs)
      e figuras geradas por documentos/gerar_graficos_slides.py
    - transicoes de slide configuradas (fade no conteudo, push nos divisores)
    - linguagem didatica, com termo tecnico so onde ele e necessario

Tempo alvo: 15 minutos, 4 apresentadores.
Roteiro falado: documentos/ROTEIRO_APRESENTACAO.md

Executar na ordem:
    python documentos/gerar_graficos_slides.py
    python documentos/gerar_slides.py
"""

import csv
import os

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Cm, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join(BASE, "..", "relatorio")
SAIDA = os.path.join(BASE, "Apresentacao_MiniProjeto_N2.pptx")

# ------------------------------------------------------- grupo
P1 = "Arthur Silva"
P2 = "Luighy Reis"
P3 = "Vitor Stival"
P4 = "Pablo Pinto"
EQUIPE = f"{P1}   ·   {P2}   ·   {P3}   ·   {P4}"
DISCIPLINA = "Complexidade de Algoritmos"
PROFESSOR = "[Nome do(a) professor(a)]"

# ------------------------------------------------------- paleta
AZUL = RGBColor(0x10, 0x2A, 0x43)
AZUL_MED = RGBColor(0x2E, 0x75, 0xB6)
AZUL_FRACO = RGBColor(0xD6, 0xE4, 0xF2)
LARANJA = RGBColor(0xE2, 0x62, 0x1B)
LARANJA_FRACO = RGBColor(0xFD, 0xEE, 0xE6)
VERDE = RGBColor(0x2C, 0x7A, 0x3F)
CINZA = RGBColor(0x55, 0x5D, 0x66)
CINZA_FRACO = RGBColor(0xE9, 0xEC, 0xEF)
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)
AZUL_CLARO_TXT = RGBColor(0x9E, 0xC5, 0xE8)

L, A = Cm(33.87), Cm(19.05)              # 16:9


# ------------------------------------------------------- dados
def ler_csv(nome):
    with open(os.path.join(REL, nome), encoding="utf-8") as f:
        return list(csv.DictReader(f))


ORD = ler_csv("resultados_ordenacao.csv")
BUS = ler_csv("resultados_busca.csv")


def ord_(alg, cen, n=10000, campo="tempo_s"):
    for r in ORD:
        if r["algoritmo"] == alg and r["cenario"] == cen and int(r["n"]) == n:
            return r[campo]
    raise KeyError(alg)


def rede_(alg):
    for r in BUS:
        if r["experimento"] == "rede_setores" and r["algoritmo"] == alg:
            return r
    raise KeyError(alg)


def seg(v, casas=3):
    return f"{float(v):.{casas}f}".replace(".", ",")


prs = Presentation()
prs.slide_width, prs.slide_height = L, A
BRANCA = prs.slide_layouts[6]


# =========================================================== utilitarios
def transicao(slide, efeito="fade", direcao=None, velocidade="med"):
    """Transicao de slide (PowerPoint le isso no modo apresentacao)."""
    attr = f' dir="{direcao}"' if direcao else ""
    xml = (f'<p:transition {nsdecls("p")} spd="{velocidade}">'
           f'<p:{efeito}{attr}/></p:transition>')
    slide._element.append(parse_xml(xml))
    return slide


def texto(slide, x, y, w, h, conteudo, tam=18, cor=CINZA, negrito=False,
          alinhamento=PP_ALIGN.LEFT, espaco=1.2, fonte="Arial"):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Cm(0)
    tf.margin_top = tf.margin_bottom = Cm(0)
    for i, linha in enumerate(conteudo.split("\n")):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment = alinhamento
        par.line_spacing = espaco
        run = par.add_run()
        run.text = linha
        run.font.size = Pt(tam)
        run.font.bold = negrito
        run.font.color.rgb = cor
        run.font.name = fonte
    return tb


def forma(slide, tipo, x, y, w, h, cor_fundo=None, cor_linha=None, linha_pt=1.0):
    sh = slide.shapes.add_shape(tipo, x, y, w, h)
    if cor_fundo is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = cor_fundo
    if cor_linha is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = cor_linha
        sh.line.width = Pt(linha_pt)
    sh.shadow.inherit = False
    sh.text_frame.word_wrap = True
    return sh


def rotulo_na_forma(sh, conteudo, tam=14, cor=BRANCO, negrito=True,
                    alinhamento=PP_ALIGN.CENTER):
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Cm(0.15)
    tf.margin_top = tf.margin_bottom = Cm(0.05)
    for i, linha in enumerate(conteudo.split("\n")):
        par = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        par.alignment = alinhamento
        par.line_spacing = 1.05
        r = par.add_run()
        r.text = linha
        r.font.size = Pt(tam)
        r.font.bold = negrito
        r.font.color.rgb = cor
        r.font.name = "Arial"
    return sh


def linha_reta(slide, x1, y1, x2, y2, cor=AZUL_MED, pt=1.5):
    cn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    cn.line.color.rgb = cor
    cn.line.width = Pt(pt)
    return cn


# ------------------------------------------------- pictogramas desenhados
def icone(slide, tipo, cx, cy, d=Cm(2.0), cor=AZUL_MED, fundo=True):
    """Pictograma simples dentro de um circulo. (cx, cy) = canto superior esq."""
    if fundo:
        forma(slide, MSO_SHAPE.OVAL, cx, cy, d, d, cor)
    c = BRANCO if fundo else cor
    u = d / 10.0                              # unidade interna

    if tipo == "planilha":                    # grade de celulas
        forma(slide, MSO_SHAPE.RECTANGLE, cx + 2.4 * u, cy + 2.6 * u,
              5.2 * u, 4.8 * u, None, c, 1.25)
        for k in (1, 2):
            forma(slide, MSO_SHAPE.RECTANGLE, cx + 2.4 * u,
                  cy + 2.6 * u + k * 1.6 * u, 5.2 * u, u / 6, c)
        forma(slide, MSO_SHAPE.RECTANGLE, cx + 4.1 * u, cy + 2.6 * u,
              u / 6, 4.8 * u, c)

    elif tipo == "duvida":                    # ponto de interrogacao
        texto(slide, cx, cy + 1.3 * u, d, d, "?", int(d / Cm(1.0) * 13), c,
              True, PP_ALIGN.CENTER)

    elif tipo == "crescimento":               # barras subindo
        for k, h in enumerate((2.0, 3.4, 4.8)):
            forma(slide, MSO_SHAPE.RECTANGLE, cx + (2.4 + k * 1.9) * u,
                  cy + (7.4 - h) * u, 1.3 * u, h * u, c)

    elif tipo == "arvore":                    # no raiz + dois filhos
        forma(slide, MSO_SHAPE.OVAL, cx + 4.2 * u, cy + 2.2 * u, 1.6 * u,
              1.6 * u, c)
        for k in (2.2, 6.2):
            forma(slide, MSO_SHAPE.OVAL, cx + k * u, cy + 6.2 * u, 1.6 * u,
                  1.6 * u, c)
            linha_reta(slide, cx + 5.0 * u, cy + 3.8 * u, cx + (k + 0.8) * u,
                       cy + 6.2 * u, c, 1.5)

    elif tipo == "rede":                      # tres nos ligados
        pontos = [(2.2, 2.4), (6.6, 3.4), (4.0, 6.6)]
        for i, (px, py) in enumerate(pontos):
            for qx, qy in pontos[i + 1:]:
                linha_reta(slide, cx + (px + 0.7) * u, cy + (py + 0.7) * u,
                           cx + (qx + 0.7) * u, cy + (qy + 0.7) * u, c, 1.25)
        for px, py in pontos:
            forma(slide, MSO_SHAPE.OVAL, cx + px * u, cy + py * u, 1.5 * u,
                  1.5 * u, c)

    elif tipo == "lista":                     # linhas de relatorio
        for k in range(3):
            y = cy + (2.8 + k * 1.6) * u
            forma(slide, MSO_SHAPE.RECTANGLE, cx + 2.3 * u, y, u, u, c)
            forma(slide, MSO_SHAPE.RECTANGLE, cx + 4.0 * u, y + 0.3 * u,
                  3.6 * u, 0.45 * u, c)
    return slide


def slide_limpo(titulo, subtitulo=None, quem=None, efeito="fade"):
    s = prs.slides.add_slide(BRANCA)
    texto(s, Cm(2.0), Cm(1.3), L - Cm(10.0), Cm(1.6), titulo, 32, AZUL, True)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), Cm(3.0), Cm(2.4), Cm(0.1), LARANJA)
    if subtitulo:
        texto(s, Cm(2.0), Cm(3.4), L - Cm(4.0), Cm(0.9), subtitulo, 14, CINZA)
    if quem:
        texto(s, L - Cm(9.5), Cm(1.7), Cm(7.5), Cm(0.8), quem, 12, AZUL_MED,
              True, PP_ALIGN.RIGHT)
    transicao(s, efeito)
    return s


def divisor(numero, titulo, quem, tempo, itens, tipo_icone):
    s = prs.slides.add_slide(BRANCA)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), L, A, AZUL)
    icone(s, tipo_icone, Cm(24.6), Cm(5.6), Cm(6.4), AZUL_MED)
    texto(s, Cm(2.6), Cm(5.2), Cm(6.0), Cm(2.0), numero, 72, AZUL_MED, True)
    texto(s, Cm(2.6), Cm(8.0), Cm(20.0), Cm(2.2), titulo, 42, BRANCO, True)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.7), Cm(10.9), Cm(2.4), Cm(0.1), LARANJA)
    texto(s, Cm(2.6), Cm(11.5), Cm(20.0), Cm(1.0), f"{quem}   ·   {tempo}", 17,
          AZUL_CLARO_TXT, True)
    texto(s, Cm(2.6), Cm(13.2), Cm(22.0), Cm(1.2), "   /   ".join(itens), 14,
          RGBColor(0x7F, 0x9C, 0xB8))
    transicao(s, "push", "u", "slow")
    return s


def kpi(slide, x, y, w, valor, rotulo, cor=AZUL_MED, tam_valor=44,
        altura=Cm(3.4)):
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, Cm(0.14), altura, cor)
    texto(slide, x + Cm(0.6), y, w, Cm(2.0), valor, tam_valor, AZUL, True)
    texto(slide, x + Cm(0.6), y + Cm(2.0), w, Cm(1.4), rotulo, 13, CINZA)


def barra(slide, x, y, larg_rotulo, w_total, h, fracao, rotulo, valor,
          cor=AZUL_MED, tam_rotulo=15):
    texto(slide, x, y - Cm(0.05), larg_rotulo, Cm(0.8), rotulo, tam_rotulo, CINZA)
    x_bar = x + larg_rotulo + Cm(0.2)
    forma(slide, MSO_SHAPE.RECTANGLE, x_bar, y, w_total, h, CINZA_FRACO)
    forma(slide, MSO_SHAPE.RECTANGLE, x_bar, y, max(int(w_total * fracao),
                                                    Cm(0.08)), h, cor)
    texto(slide, x_bar + w_total + Cm(0.35), y - Cm(0.05), Cm(5.0), Cm(0.8),
          valor, tam_rotulo, cor, True)


def card(slide, x, y, w, h, titulo, corpo, cor=AZUL_MED, tam_titulo=19,
         tam_corpo=14):
    forma(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, BRANCO, CINZA_FRACO, 1.25)
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, w, Cm(0.18), cor)
    texto(slide, x + Cm(0.7), y + Cm(0.8), w - Cm(1.4), Cm(1.2), titulo,
          tam_titulo, AZUL, True)
    texto(slide, x + Cm(0.7), y + Cm(2.2), w - Cm(1.4), h - Cm(2.8), corpo,
          tam_corpo, CINZA, espaco=1.3)


def imagem(slide, arquivo, x, y, largura):
    slide.shapes.add_picture(os.path.join(REL, arquivo), x, y, width=largura)


def destaque(slide, y, conteudo, cor_texto=AZUL, cor_fundo=AZUL_FRACO, tam=17,
             altura=Cm(2.2), x=Cm(2.0), w=None):
    w = w or (L - Cm(4.0))
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, w, altura, cor_fundo)
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, Cm(0.14), altura, LARANJA)
    texto(slide, x + Cm(0.6), y + Cm(0.45), w - Cm(1.4), altura - Cm(0.6),
          conteudo, tam, cor_texto, True)


def tabela(slide, cabecalho, linhas, x, y, w, h, tam=14, larguras=None,
           destacar=None):
    tb = slide.shapes.add_table(len(linhas) + 1, len(cabecalho), x, y, w, h).table
    if larguras:
        for i, cm in enumerate(larguras):
            tb.columns[i].width = Cm(cm)
    for i, t in enumerate(cabecalho):
        cel = tb.cell(0, i)
        cel.text = t or " "
        cel.fill.solid()
        cel.fill.fore_color.rgb = AZUL
        par = cel.text_frame.paragraphs[0]
        par.alignment = PP_ALIGN.CENTER if i else PP_ALIGN.LEFT
        par.runs[0].font.size = Pt(tam)
        par.runs[0].font.bold = True
        par.runs[0].font.color.rgb = BRANCO
        par.runs[0].font.name = "Arial"
    for j, linha in enumerate(linhas, 1):
        for i, v in enumerate(linha):
            cel = tb.cell(j, i)
            cel.text = str(v)
            cel.fill.solid()
            cel.fill.fore_color.rgb = CINZA_FRACO if j % 2 else BRANCO
            par = cel.text_frame.paragraphs[0]
            par.alignment = PP_ALIGN.CENTER if i else PP_ALIGN.LEFT
            r = par.runs[0]
            r.font.size = Pt(tam)
            r.font.name = "Arial"
            marcado = bool(destacar and j - 1 in destacar)
            r.font.color.rgb = LARANJA if marcado else CINZA
            r.font.bold = marcado
    return tb


# =========================================================== 1 · CAPA
s = prs.slides.add_slide(BRANCA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(0.8), A, AZUL)
texto(s, Cm(2.6), Cm(2.8), L - Cm(5.2), Cm(1.0),
      "MINI PROJETO N2  ·  DESAFIO INTEGRADOR", 14, AZUL_MED, True)
texto(s, Cm(2.6), Cm(4.2), Cm(19.0), Cm(4.6),
      "Sistema de gestão\ninteligente de\nequipamentos de TI", 42, AZUL, True,
      espaco=1.1)
forma(s, MSO_SHAPE.RECTANGLE, Cm(2.6), Cm(10.4), Cm(5.0), Cm(0.12), LARANJA)
texto(s, Cm(2.6), Cm(11.2), Cm(19.0), Cm(1.0),
      "classificar   ·   buscar   ·   ordenar", 20, CINZA)
texto(s, Cm(2.6), Cm(14.4), Cm(22.0), Cm(2.2),
      f"{EQUIPE}\n{DISCIPLINA}  ·  Prof.(a) {PROFESSOR}", 13, CINZA)
for i, (t, cor) in enumerate([("arvore", AZUL_MED), ("rede", LARANJA),
                              ("lista", VERDE)]):
    icone(s, t, Cm(24.4), Cm(4.4) + i * Cm(3.6), Cm(2.8), cor)
transicao(s, "fade", velocidade="slow")

# =========================================================== 2 · EQUIPE / ROTEIRO
s = slide_limpo("Como vamos conduzir", "4 blocos · 15 minutos")
blocos = [
    ("01", "O problema\ne os dados", P1, "3 min", "planilha", AZUL_MED),
    ("02", "Classificação\ncom ID3", P2, "4 min", "arvore", AZUL_MED),
    ("03", "Busca\nem grafos", P3, "3 min", "rede", LARANJA),
    ("04", "Ordenação\ne conclusão", P4, "5 min", "lista", VERDE),
]
for i, (n, t, quem, tempo, ic, cor) in enumerate(blocos):
    x = Cm(2.0) + i * Cm(7.6)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(4.8), Cm(6.9), Cm(8.8),
          BRANCO, CINZA_FRACO, 1.25)
    forma(s, MSO_SHAPE.RECTANGLE, x, Cm(4.8), Cm(6.9), Cm(0.2), cor)
    icone(s, ic, x + Cm(0.7), Cm(5.7), Cm(2.0), cor)
    texto(s, x + Cm(3.4), Cm(6.0), Cm(3.0), Cm(1.2), n, 26, AZUL_FRACO, True,
          PP_ALIGN.RIGHT)
    texto(s, x + Cm(0.7), Cm(8.4), Cm(5.5), Cm(2.6), t, 19, AZUL, True)
    forma(s, MSO_SHAPE.RECTANGLE, x + Cm(0.7), Cm(11.3), Cm(5.5), Cm(0.05),
          CINZA_FRACO)
    texto(s, x + Cm(0.7), Cm(11.7), Cm(5.5), Cm(1.6), f"{quem}\n{tempo}", 13,
          CINZA)
    if i < 3:
        forma(s, MSO_SHAPE.RIGHT_ARROW, x + Cm(7.05), Cm(8.9), Cm(0.5),
              Cm(0.8), AZUL_FRACO)
destaque(s, Cm(14.6), "Ao final de cada bloco, um resultado do sistema rodando "
                      "de verdade — não só o conceito.", tam=16, altura=Cm(2.0))

# ====================================================== BLOCO 1 · Arthur
divisor("01", "O problema e os dados", P1, "3 minutos",
        ["Contexto", "Proposta", "Base de dados"], "planilha")

# ---- 3 · do problema a proposta
s = slide_limpo("Do problema à proposta", "Bloco 1 · contexto e resposta", P1)
texto(s, Cm(2.0), Cm(4.4), Cm(13.0), Cm(0.9), "COMO É HOJE", 13, LARANJA, True)
problemas = [
    ("planilha", "Controle em planilha", "ninguém enxerga o parque inteiro"),
    ("duvida", "Decisão subjetiva", "manter, consertar ou trocar depende de quem olhou"),
    ("crescimento", "A base cresce", "relatório manual deixa de funcionar"),
]
for i, (ic, titulo, sub) in enumerate(problemas):
    y = Cm(5.6) + i * Cm(2.9)
    icone(s, ic, Cm(2.0), y, Cm(2.0), LARANJA)
    texto(s, Cm(4.6), y + Cm(0.1), Cm(11.0), Cm(0.9), titulo, 18, AZUL, True)
    texto(s, Cm(4.6), y + Cm(1.1), Cm(11.0), Cm(1.4), sub, 14, CINZA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(16.6), Cm(4.6), Cm(0.04), Cm(9.6), CINZA_FRACO)
texto(s, Cm(18.0), Cm(4.4), Cm(14.0), Cm(0.9), "NOSSA RESPOSTA", 13, AZUL_MED, True)
respostas = [
    ("arvore", "CLASSIFICAR", "que decisão tomar?", "árvore de decisão ID3", AZUL_MED),
    ("rede", "BUSCAR", "qual o melhor caminho?", "BFS · DFS · Dijkstra", LARANJA),
    ("lista", "ORDENAR", "como listar sem travar?", "Heap · Quick · Merge", VERDE),
]
for i, (ic, titulo, perg, tec, cor) in enumerate(respostas):
    y = Cm(5.6) + i * Cm(2.9)
    icone(s, ic, Cm(18.0), y, Cm(2.0), cor)
    texto(s, Cm(20.6), y + Cm(0.05), Cm(11.4), Cm(0.9), titulo, 17, AZUL, True)
    texto(s, Cm(20.6), y + Cm(1.0), Cm(11.4), Cm(0.8), perg, 14, CINZA)
    texto(s, Cm(20.6), y + Cm(1.8), Cm(11.4), Cm(0.8), tec, 12, cor, True)
destaque(s, Cm(14.8), "Pergunta central: a escolha do algoritmo muda o resultado "
                      "quando o volume e a ordem dos dados mudam?", tam=17,
         altura=Cm(2.0))

# ---- 4 · a base
s = slide_limpo("A base que alimenta tudo", "Bloco 1 · 100% construída por nós", P1)
imagem(s, "grafico_distribuicao.png", Cm(22.2), Cm(4.4), Cm(10.4))
kpi(s, Cm(2.0), Cm(4.6), Cm(6.0), "11", "atributos por equipamento", AZUL_MED,
    42, Cm(3.0))
kpi(s, Cm(9.0), Cm(4.6), Cm(6.0), "12", "setores — viram os vértices do grafo",
    AZUL_MED, 42, Cm(3.0))
kpi(s, Cm(16.0), Cm(4.6), Cm(5.4), "3", "decisões possíveis", LARANJA, 42, Cm(3.0))
texto(s, Cm(2.0), Cm(8.6), Cm(19.0), Cm(0.9),
      "Os quatro atributos que o algoritmo usa para decidir", 16, AZUL, True)
for i, (nome, valores) in enumerate([
        ("Idade", "novo · intermediário · antigo"),
        ("Uso", "leve · moderado · intenso"),
        ("Desempenho", "alto · médio · baixo"),
        ("Estado", "bom · regular · ruim")]):
    x = Cm(2.0) + (i % 2) * Cm(9.8)
    y = Cm(9.8) + (i // 2) * Cm(2.4)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(9.2), Cm(2.0), AZUL_FRACO)
    texto(s, x + Cm(0.6), y + Cm(0.35), Cm(8.0), Cm(0.8), nome, 16, AZUL, True)
    texto(s, x + Cm(0.6), y + Cm(1.2), Cm(8.0), Cm(0.7), valores, 12, CINZA)
destaque(s, Cm(15.0), "O sistema faz o ciclo completo sobre essa base: inserir, "
                      "consultar, atualizar, remover e salvar em CSV.", tam=15,
         altura=Cm(1.8))

# ====================================================== BLOCO 2 · Luighy
divisor("02", "Classificação", P2, "4 minutos",
        ["Entropia", "Ganho de informação", "A árvore"], "arvore")

# ---- 5 · entropia + ganho de informacao
s = slide_limpo("Medir a bagunça para saber o que perguntar",
                "Bloco 2 · entropia e ganho de informação", P2)
texto(s, Cm(2.0), Cm(4.4), Cm(14.0), Cm(1.2), "H(S) = − Σ p · log₂ p", 28,
      AZUL_MED, True)
texto(s, Cm(2.0), Cm(6.2), Cm(14.0), Cm(2.6),
      "Entropia mede desordem.\nTudo igual → 0.   Tudo misturado → o máximo.",
      16, CINZA, espaco=1.35)
forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), Cm(9.4), Cm(13.4), Cm(1.1), CINZA_FRACO)
forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), Cm(9.4), Cm(13.1), Cm(1.1), LARANJA)
texto(s, Cm(2.0), Cm(8.6), Cm(6.0), Cm(0.7), "0 — tudo igual", 11, CINZA)
texto(s, Cm(9.4), Cm(8.6), Cm(6.0), Cm(0.7), "1,59 — máximo", 11, CINZA, False,
      PP_ALIGN.RIGHT)
texto(s, Cm(2.0), Cm(10.9), Cm(13.4), Cm(1.6), "1,55 bits", 34, AZUL, True)
texto(s, Cm(2.0), Cm(12.6), Cm(13.4), Cm(0.8), "a nossa base está quase no "
      "máximo de incerteza", 14, CINZA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(16.8), Cm(4.6), Cm(0.04), Cm(9.0), CINZA_FRACO)
texto(s, Cm(18.2), Cm(4.4), Cm(14.0), Cm(0.9),
      "QUANTO CADA ATRIBUTO REDUZ A INCERTEZA (BITS)", 12, AZUL_MED, True)
for i, (nome, v, cor) in enumerate([("Estado", 0.9533, LARANJA),
                                    ("Desempenho", 0.3813, AZUL_MED),
                                    ("Idade", 0.3292, AZUL_MED),
                                    ("Uso", 0.0449, CINZA)]):
    barra(s, Cm(18.2), Cm(6.0) + i * Cm(1.9), Cm(4.4), Cm(7.2), Cm(1.1), v,
          nome, seg(v, 2), cor, 16)
destaque(s, Cm(14.6), "Estado vai para a raiz: corta 61% da incerteza. Uso "
                      "parece inútil aqui — e mesmo assim decide um ramo lá na "
                      "frente, porque o critério do ID3 é guloso e local.",
         tam=16, altura=Cm(2.2))

# ---- 6 · a arvore
s = slide_limpo("A árvore que o sistema construiu",
                "Bloco 2 · regras legíveis por humanos", P2)
rotulo_na_forma(forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(13.4), Cm(4.4),
                      Cm(7.0), Cm(1.5), AZUL), "Estado?", 20)
for rotulo, x, cor, conteudo in [("Bom", Cm(2.4), AZUL_MED, "Desempenho?"),
                                 ("Regular", Cm(13.4), AZUL_MED, "Desempenho?"),
                                 ("Ruim", Cm(24.4), LARANJA, "SUBSTITUIR")]:
    linha_reta(s, Cm(16.9), Cm(5.9), x + Cm(3.5), Cm(7.6), CINZA_FRACO, 2.0)
    texto(s, x, Cm(6.7), Cm(7.0), Cm(0.8), rotulo, 13, CINZA, True, PP_ALIGN.CENTER)
    rotulo_na_forma(forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(7.6), Cm(7.0),
                          Cm(1.4), cor), conteudo, 17)
for x, conteudo, cor in [(Cm(2.4), "MANTER\n11 equipamentos", VERDE),
                         (Cm(13.4), "MANUTENÇÃO\n15 equipamentos", AZUL_MED),
                         (Cm(24.4), "decisão imediata\n18 equipamentos", LARANJA)]:
    linha_reta(s, x + Cm(3.5), Cm(9.0), x + Cm(3.5), Cm(10.2), CINZA_FRACO, 2.0)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(10.2), Cm(7.0), Cm(2.0), BRANCO,
          cor, 1.5)
    texto(s, x + Cm(0.4), Cm(10.7), Cm(6.2), Cm(1.4), conteudo, 14, cor, True,
          PP_ALIGN.CENTER)
destaque(s, Cm(13.0), "Cada caminho vira uma frase: “se o estado é ruim, "
                      "substituir”. É isso que torna a decisão auditável.",
         altura=Cm(2.0), w=Cm(20.0))
forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(23.4), Cm(13.0), Cm(8.5), Cm(2.0),
      BRANCO, VERDE, 1.5)
texto(s, Cm(23.9), Cm(13.3), Cm(7.5), Cm(1.5),
      "validação 70/30\n18 de 18 acertos", 14, VERDE, True, PP_ALIGN.CENTER)

# ====================================================== BLOCO 3 · Vitor
divisor("03", "Busca em grafos", P3, "3 minutos",
        ["A rede", "BFS · DFS · Dijkstra", "Escalabilidade"], "rede")

# ---- 7 · a rede
s = slide_limpo("A instituição vista como rede", "Bloco 3 · 12 setores, 17 enlaces",
                P3)
nos = {"CPD": (Cm(2.6), Cm(8.6)), "Admin.": (Cm(9.4), Cm(5.6)),
       "Financeiro": (Cm(16.2), Cm(5.6)), "Diretoria": (Cm(16.2), Cm(11.6)),
       "Sala de\nReuniões": (Cm(23.4), Cm(8.6))}
arestas = [("CPD", "Admin.", "5"), ("Admin.", "Financeiro", "2"),
           ("Financeiro", "Diretoria", "3"), ("Financeiro", "Sala de\nReuniões", "6"),
           ("Diretoria", "Sala de\nReuniões", "2"), ("CPD", "Diretoria", "14")]
LARG_NO, ALT_NO = Cm(4.8), Cm(2.0)
for a, b, peso in arestas:
    xa, ya = nos[a]
    xb, yb = nos[b]
    cor = LARANJA if peso == "14" else CINZA_FRACO
    linha_reta(s, xa + LARG_NO / 2, ya + ALT_NO / 2, xb + LARG_NO / 2,
               yb + ALT_NO / 2, cor, 2.5)
    mx = (xa + xb) / 2 + LARG_NO / 2 - Cm(0.6)
    my = (ya + yb) / 2 + ALT_NO / 2 - Cm(0.45)
    forma(s, MSO_SHAPE.OVAL, mx, my, Cm(1.2), Cm(0.9), BRANCO)
    texto(s, mx, my + Cm(0.1), Cm(1.2), Cm(0.7), peso, 12,
          LARANJA if peso == "14" else CINZA, True, PP_ALIGN.CENTER)
for nome, (x, y) in nos.items():
    cor = AZUL if nome in ("CPD", "Sala de\nReuniões") else AZUL_MED
    rotulo_na_forma(forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, LARG_NO, ALT_NO,
                          cor), nome, 14)
for i, (t, v) in enumerate([("setor", "vértice"), ("enlace", "aresta"),
                            ("custo do enlace", "peso")]):
    y = Cm(5.2) + i * Cm(1.3)
    texto(s, Cm(28.6), y, Cm(3.6), Cm(0.8), t, 13, CINZA)
    texto(s, Cm(28.6), y + Cm(0.6), Cm(3.6), Cm(0.8), "→ " + v, 14, AZUL_MED, True)
destaque(s, Cm(14.4), "O enlace CPD → Diretoria é direto, mas custa 14 enquanto "
                      "os outros custam 2 ou 3. É esse atalho caro que separa "
                      "os três algoritmos.", cor_texto=LARANJA,
         cor_fundo=LARANJA_FRACO, altura=Cm(2.2))

# ---- 8 · tres estrategias
s = slide_limpo("Mesmo destino, três estratégias",
                "Bloco 3 · do CPD até a Sala de Reuniões", P3)
imagem(s, "grafico_busca_slide.png", Cm(21.8), Cm(4.6), Cm(10.6))
texto(s, Cm(21.8), Cm(11.6), Cm(10.6), Cm(1.6),
      "De 100 a 10.000 vértices: os três crescem de forma linear.", 12, CINZA)
for i, (nome, estrut, saltos, custo, forca, cor) in enumerate([
        ("BFS", "fila (FIFO)", "2", "16", "menos saltos", LARANJA),
        ("DFS", "pilha (LIFO)", "3", "13", "menos visitas", AZUL_MED),
        ("Dijkstra", "fila de prioridade", "4", "12", "menor custo", VERDE)]):
    y = Cm(4.8) + i * Cm(3.0)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), y, Cm(0.14), Cm(2.5), cor)
    texto(s, Cm(2.6), y, Cm(6.0), Cm(1.0), nome, 21, AZUL, True)
    texto(s, Cm(2.6), y + Cm(1.2), Cm(6.0), Cm(0.9), estrut, 12, CINZA)
    texto(s, Cm(9.0), y + Cm(0.1), Cm(3.4), Cm(1.5), saltos, 28, cor, True,
          PP_ALIGN.CENTER)
    texto(s, Cm(9.0), y + Cm(1.7), Cm(3.4), Cm(0.8), "saltos", 11, CINZA, False,
          PP_ALIGN.CENTER)
    texto(s, Cm(12.8), y + Cm(0.1), Cm(3.4), Cm(1.5), custo, 28, cor, True,
          PP_ALIGN.CENTER)
    texto(s, Cm(12.8), y + Cm(1.7), Cm(3.4), Cm(0.8), "custo real", 11, CINZA,
          False, PP_ALIGN.CENTER)
    rotulo_na_forma(forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(16.6), y + Cm(0.3),
                          Cm(4.4), Cm(1.4), cor), forca, 14)
destaque(s, Cm(14.4), "O caminho mais curto em saltos não é o mais barato. Quem "
                      "ignora o peso escolhe errado — 25% mais caro, neste grafo.",
         altura=Cm(2.2))

# ====================================================== BLOCO 4 · Pablo
divisor("04", "Ordenação e conclusão", P4, "5 minutos",
        ["Três algoritmos", "O caso extremo", "Complexidade", "Conclusão"],
        "lista")

# ---- 9 · tres formas de ordenar
s = slide_limpo("Três formas de ordenar", "Bloco 4 · todos implementados do zero",
                P4)
for i, (nome, ideia, big_o, cor) in enumerate([
        ("Heap Sort", "Monta um monte dentro do\npróprio vetor e retira\nsempre o maior.",
         "O(n log n) sempre  ·  memória O(1)", AZUL_MED),
        ("Quick Sort", "Escolhe um pivô, separa\nmenores e maiores,\nrepete nos dois lados.",
         "O(n log n) médio  ·  O(n²) no pior caso", LARANJA),
        ("Merge Sort", "Divide ao meio até sobrar\num e vai intercalando\nde volta em ordem.",
         "O(n log n) sempre  ·  memória O(n)", VERDE)]):
    x = Cm(2.0) + i * Cm(10.0)
    card(s, x, Cm(4.6), Cm(9.3), Cm(7.8), nome, ideia, cor, 22, 15)
    forma(s, MSO_SHAPE.RECTANGLE, x + Cm(0.7), Cm(10.4), Cm(7.9), Cm(0.05),
          CINZA_FRACO)
    texto(s, x + Cm(0.7), Cm(10.8), Cm(7.9), Cm(1.4), big_o, 12, cor, True)
destaque(s, Cm(13.6), "Contamos comparações e movimentações, não só o relógio: "
                      "assim o resultado não depende da máquina que rodou.",
         tam=16, altura=Cm(2.0))

# ---- 10 · o caso extremo
s = slide_limpo("O mesmo algoritmo, dois resultados",
                "Bloco 4 · 10.000 itens que já chegam ordenados", P4)
imagem(s, "grafico_quick_pivo.png", Cm(18.0), Cm(4.6), Cm(14.2))
for i, (nome, fr, v, cor) in enumerate([
        ("Quick Sort · pivô fixo", 1.0,
         seg(ord_("Quick Sort (pivo fixo)", "ordenado"), 2) + " s", LARANJA),
        ("Quick Sort · mediana de 3", 0.0028,
         seg(ord_("Quick Sort (mediana de 3)", "ordenado"), 3) + " s", VERDE),
        ("Merge Sort", 0.0036, seg(ord_("Merge Sort", "ordenado"), 3) + " s",
         AZUL_MED),
        ("Heap Sort", 0.0058, seg(ord_("Heap Sort", "ordenado"), 3) + " s",
         AZUL_MED)]):
    barra(s, Cm(2.0), Cm(5.6) + i * Cm(1.9), Cm(6.6), Cm(5.4), Cm(1.1), fr,
          nome, v, cor, 14)
destaque(s, Cm(13.4),
         "Com pivô fixo numa lista já ordenada, toda divisão deixa um lado "
         "vazio: em vez de cortar pela metade, o algoritmo remove um por vez "
         "e cai em O(n²).\nTrocando apenas a escolha do pivô: 380× menos "
         "trabalho — mesmo algoritmo.", cor_texto=LARANJA,
         cor_fundo=LARANJA_FRACO, tam=16, altura=Cm(2.8))

# ---- 11 · complexidade
s = slide_limpo("O que a teoria previa", "Bloco 4 · notação Big O", P4)
imagem(s, "grafico_complexidade.png", Cm(1.8), Cm(4.6), Cm(15.0))
tabela(s, ["", "Médio", "Pior", "Espaço"],
       [["Heap Sort", "n log n", "n log n", "O(1)"],
        ["Quick · pivô fixo", "n log n", "n²", "O(log n)"],
        ["Merge Sort", "n log n", "n log n", "O(n)"],
        ["Bubble Sort (N1)", "n²", "n²", "O(1)"],
        ["BFS / DFS", "V + E", "V + E", "O(V)"],
        ["Dijkstra", "(V+E) log V", "(V+E) log V", "O(V)"]],
       Cm(18.4), Cm(4.6), Cm(13.8), Cm(7.6), 13, [5.0, 3.0, 3.0, 2.8],
       destacar={1})
destaque(s, Cm(13.6), "A teoria acertou todas as previsões. O que ela não diz é "
                      "em que estado os seus dados chegam — e foi isso que "
                      "decidiu o experimento.", tam=16, altura=Cm(2.2))

# ---- 12 · conclusao
s = slide_limpo("O que levamos deste projeto", "Bloco 4 · conclusão", P4)
texto(s, Cm(2.0), Cm(4.6), Cm(18.0), Cm(7.0),
      "A maior diferença que medimos não foi entre algoritmos diferentes.\n"
      "Foi entre duas versões do mesmo Quick Sort.\n\n"
      "A complexidade assintótica diz o comportamento esperado.\n"
      "Ela não substitui conhecer a ordem prévia dos seus dados.",
      19, AZUL, True, espaco=1.25)
forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(21.4), Cm(4.6), Cm(10.5), Cm(8.4),
      BRANCO, CINZA_FRACO, 1.25)
texto(s, Cm(22.2), Cm(5.2), Cm(9.0), Cm(1.0), "Escolha para o sistema", 17,
      AZUL, True)
for i, (onde, qual, cor, ic) in enumerate([
        ("Relatórios", "Merge Sort — previsível", VERDE, "lista"),
        ("Rotas de manutenção", "Dijkstra — considera o custo", AZUL_MED, "rede"),
        ("Triagem de equipamento", "ID3 — gera regra auditável", LARANJA, "arvore")]):
    y = Cm(6.8) + i * Cm(2.0)
    icone(s, ic, Cm(22.2), y, Cm(1.4), cor)
    texto(s, Cm(24.0), y, Cm(7.4), Cm(0.8), onde, 14, AZUL, True)
    texto(s, Cm(24.0), y + Cm(0.8), Cm(7.4), Cm(0.8), qual, 12, CINZA)
destaque(s, Cm(14.0), "Limites assumidos: base sem ruído, ID3 sem poda e só para "
                      "atributos categóricos. Próximo passo natural: poda e "
                      "razão de ganho (C4.5).", tam=15, altura=Cm(2.0))

# =========================================================== 17 · ENCERRAMENTO
s = prs.slides.add_slide(BRANCA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), L, A, AZUL)
texto(s, Cm(3.0), Cm(5.6), L - Cm(6.0), Cm(2.4), "Obrigado.", 48, BRANCO, True,
      PP_ALIGN.CENTER)
forma(s, MSO_SHAPE.RECTANGLE, L / 2 - Cm(1.2), Cm(8.8), Cm(2.4), Cm(0.1), LARANJA)
texto(s, Cm(3.0), Cm(9.6), L - Cm(6.0), Cm(1.2), "Perguntas?", 22,
      AZUL_CLARO_TXT, True, PP_ALIGN.CENTER)
texto(s, Cm(3.0), Cm(12.4), L - Cm(6.0), Cm(1.2), EQUIPE, 15,
      RGBColor(0x7F, 0x9C, 0xB8), False, PP_ALIGN.CENTER)
texto(s, Cm(3.0), Cm(14.6), L - Cm(6.0), Cm(2.0),
      "python main.py   ·   menu com os cinco módulos\n"
      "python testes.py   ·   45 testes automatizados", 13,
      RGBColor(0x5B, 0x78, 0x95), False, PP_ALIGN.CENTER)
transicao(s, "fade", velocidade="slow")

prs.save(SAIDA)
print(f"Apresentacao gerada: {os.path.abspath(SAIDA)} "
      f"({len(prs.slides._sldIdLst)} slides)")
