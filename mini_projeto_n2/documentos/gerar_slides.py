# -*- coding: utf-8 -*-
"""
Gera a apresentacao MINIMALISTA do mini projeto:
    documentos/Apresentacao_MiniProjeto_N2.pptx

Principios desta versao:
    - pouco texto por slide (o numero fica no slide, a explicacao fica na fala)
    - elementos graficos desenhados (barras, diagramas, KPIs, arvore, grafo)
    - linguagem didatica: ~30% de termo tecnico, 70% de linguagem comum
    - divisao em 4 apresentadores (ver documentos/ROTEIRO_APRESENTACAO.md)

Tempo alvo: 15 minutos (versao de 10 min = pular os slides marcados [OPC])

Executar:  python documentos/gerar_slides.py
"""

import csv
import os

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Cm, Pt

BASE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join(BASE, "..", "relatorio")
SAIDA = os.path.join(BASE, "Apresentacao_MiniProjeto_N2.pptx")

# ------------------------------------------------------- dados do grupo
P1 = "[Pessoa 1]"
P2 = "[Pessoa 2]"
P3 = "[Pessoa 3]"
P4 = "[Pessoa 4]"
DISCIPLINA = "Complexidade de Algoritmos"
PROFESSOR = "[Nome do(a) professor(a)]"

# ------------------------------------------------------- paleta
AZUL = RGBColor(0x10, 0x2A, 0x43)        # texto forte / fundo dos divisores
AZUL_MED = RGBColor(0x2E, 0x75, 0xB6)    # acento primario
AZUL_FRACO = RGBColor(0xD6, 0xE4, 0xF2)  # preenchimento leve
LARANJA = RGBColor(0xE2, 0x62, 0x1B)     # destaque / alerta
VERDE = RGBColor(0x2C, 0x7A, 0x3F)       # confirmado / bom
CINZA = RGBColor(0x55, 0x5D, 0x66)       # texto corrido
CINZA_FRACO = RGBColor(0xE9, 0xEC, 0xEF)  # trilhos de barra
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)
AZUL_CLARO_TXT = RGBColor(0x9E, 0xC5, 0xE8)

L, A = Cm(33.87), Cm(19.05)              # 16:9


# ------------------------------------------------------- leitura dos dados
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


def rede(alg):
    for r in BUS:
        if r["experimento"] == "rede_setores" and r["algoritmo"] == alg:
            return r
    raise KeyError(alg)


def num(x):
    return f"{int(float(x)):,}".replace(",", ".")


def seg(v, casas=3):
    return f"{float(v):.{casas}f}".replace(".", ",")


prs = Presentation()
prs.slide_width, prs.slide_height = L, A
BRANCA = prs.slide_layouts[6]


# =========================================================== utilitarios
def texto(slide, x, y, w, h, conteudo, tam=18, cor=CINZA, negrito=False,
          alinhamento=PP_ALIGN.LEFT, espaco=1.2, fonte="Arial"):
    """Caixa de texto simples. Aceita \n para novas linhas."""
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
    tf.margin_left = tf.margin_right = Cm(0.2)
    tf.margin_top = tf.margin_bottom = Cm(0.1)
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


def slide_limpo(titulo, subtitulo=None, quem=None):
    """Slide de conteudo: titulo grande, regua fina, muito espaco branco."""
    s = prs.slides.add_slide(BRANCA)
    texto(s, Cm(2.0), Cm(1.3), L - Cm(4.0), Cm(1.6), titulo, 32, AZUL, True)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), Cm(3.0), Cm(2.4), Cm(0.1), LARANJA)
    if subtitulo:
        texto(s, Cm(2.0), Cm(3.4), L - Cm(4.0), Cm(0.9), subtitulo, 14, CINZA)
    if quem:
        texto(s, L - Cm(9.0), Cm(1.6), Cm(7.0), Cm(0.8), quem, 11, AZUL_MED,
              True, PP_ALIGN.RIGHT)
    return s


def divisor(numero, titulo, quem, tempo, itens):
    """Slide de transicao entre apresentadores: fundo cheio, texto minimo."""
    s = prs.slides.add_slide(BRANCA)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), L, A, AZUL)
    texto(s, Cm(2.6), Cm(5.2), Cm(6.0), Cm(2.0), numero, 72, AZUL_MED, True)
    texto(s, Cm(2.6), Cm(8.0), L - Cm(5.2), Cm(2.2), titulo, 42, BRANCO, True)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.7), Cm(10.9), Cm(2.4), Cm(0.1), LARANJA)
    texto(s, Cm(2.6), Cm(11.5), L - Cm(5.2), Cm(1.0),
          f"{quem}   •   {tempo}", 17, AZUL_CLARO_TXT, True)
    texto(s, Cm(2.6), Cm(13.2), L - Cm(5.2), Cm(1.2),
          "   /   ".join(itens), 14, RGBColor(0x7F, 0x9C, 0xB8))
    return s


def kpi(slide, x, y, w, valor, rotulo, cor=AZUL_MED, tam_valor=46):
    """Bloco grande de numero + legenda curta."""
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, Cm(0.14), Cm(3.4), cor)
    texto(slide, x + Cm(0.6), y, w, Cm(2.0), valor, tam_valor, AZUL, True)
    texto(slide, x + Cm(0.6), y + Cm(2.1), w, Cm(1.3), rotulo, 13, CINZA)


def barra(slide, x, y, w_total, h, fracao, rotulo, valor, cor=AZUL_MED,
          tam_rotulo=15):
    """Barra horizontal desenhada: trilho cinza + preenchimento proporcional."""
    texto(slide, x, y - Cm(0.05), Cm(7.2), Cm(0.8), rotulo, tam_rotulo, CINZA)
    x_bar = x + Cm(7.4)
    forma(slide, MSO_SHAPE.RECTANGLE, x_bar, y, w_total, h, CINZA_FRACO)
    larg = max(int(w_total * fracao), Cm(0.08))
    forma(slide, MSO_SHAPE.RECTANGLE, x_bar, y, larg, h, cor)
    texto(slide, x_bar + w_total + Cm(0.4), y - Cm(0.05), Cm(6.0), Cm(0.8),
          valor, tam_rotulo, cor, True)


def card(slide, x, y, w, h, titulo, corpo, cor=AZUL_MED, tam_titulo=19,
         tam_corpo=14):
    """Cartao claro com faixa de cor no topo."""
    forma(slide, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, BRANCO, CINZA_FRACO, 1.25)
    forma(slide, MSO_SHAPE.RECTANGLE, x, y, w, Cm(0.18), cor)
    texto(slide, x + Cm(0.7), y + Cm(0.8), w - Cm(1.4), Cm(1.2), titulo,
          tam_titulo, AZUL, True)
    texto(slide, x + Cm(0.7), y + Cm(2.2), w - Cm(1.4), h - Cm(2.8), corpo,
          tam_corpo, CINZA, espaco=1.3)


def imagem(slide, arquivo, x, y, largura):
    slide.shapes.add_picture(os.path.join(REL, arquivo), x, y, width=largura)


def destaque(slide, y, conteudo, cor_texto=AZUL, cor_fundo=AZUL_FRACO,
             tam=17, altura=Cm(2.2)):
    """Faixa de fechamento do slide: a frase que a plateia deve levar."""
    forma(slide, MSO_SHAPE.RECTANGLE, Cm(2.0), y, L - Cm(4.0), altura, cor_fundo)
    forma(slide, MSO_SHAPE.RECTANGLE, Cm(2.0), y, Cm(0.14), altura, LARANJA)
    texto(slide, Cm(2.6), y + Cm(0.45), L - Cm(5.4), altura - Cm(0.6),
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


# =========================================================== 1. CAPA
s = prs.slides.add_slide(BRANCA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(0.8), A, AZUL)
texto(s, Cm(2.6), Cm(3.0), L - Cm(5.2), Cm(1.0),
      "MINI PROJETO N2  ·  DESAFIO INTEGRADOR", 14, AZUL_MED, True)
texto(s, Cm(2.6), Cm(4.4), L - Cm(7.0), Cm(4.4),
      "Sistema de gestão\ninteligente de\nequipamentos de TI", 42, AZUL, True,
      espaco=1.1)
forma(s, MSO_SHAPE.RECTANGLE, Cm(2.6), Cm(10.4), Cm(5.0), Cm(0.12), LARANJA)
texto(s, Cm(2.6), Cm(11.2), L - Cm(5.2), Cm(1.0),
      "classificar   ·   buscar   ·   ordenar", 20, CINZA)
texto(s, Cm(2.6), Cm(14.6), L - Cm(5.2), Cm(2.2),
      f"{P1}  ·  {P2}  ·  {P3}  ·  {P4}\n{DISCIPLINA}  ·  Prof.(a) {PROFESSOR}",
      13, CINZA)

# =========================================================== 2. ROTEIRO
s = slide_limpo("Como vamos conduzir", "4 blocos · 15 minutos")
blocos = [
    ("01", "O problema\ne os dados", P1, "3 min"),
    ("02", "Classificação\n(ID3)", P2, "4 min"),
    ("03", "Busca\nem grafos", P3, "3 min"),
    ("04", "Ordenação\ne conclusão", P4, "5 min"),
]
for i, (n, t, quem, tempo) in enumerate(blocos):
    x = Cm(2.0) + i * Cm(7.6)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(5.0), Cm(6.9), Cm(8.2),
          BRANCO, CINZA_FRACO, 1.25)
    forma(s, MSO_SHAPE.RECTANGLE, x, Cm(5.0), Cm(6.9), Cm(0.2), AZUL_MED)
    texto(s, x + Cm(0.7), Cm(5.8), Cm(5.5), Cm(1.4), n, 34, AZUL_FRACO, True)
    texto(s, x + Cm(0.7), Cm(7.8), Cm(5.5), Cm(3.0), t, 20, AZUL, True)
    texto(s, x + Cm(0.7), Cm(11.2), Cm(5.5), Cm(1.6),
          f"{quem}\n{tempo}", 13, CINZA)
    if i < 3:
        rotulo_na_forma(
            forma(s, MSO_SHAPE.RIGHT_ARROW, x + Cm(7.0), Cm(8.7), Cm(0.5),
                  Cm(0.8), AZUL_FRACO), "")
destaque(s, Cm(14.4), "Ao final de cada bloco, um resultado do sistema rodando "
                      "de verdade — não só o conceito.", tam=16, altura=Cm(2.0))

# ====================================================== BLOCO 1 (3 min)
divisor("01", "O problema e os dados", P1, "3 minutos",
        ["Contexto", "Proposta", "Base de dados"])

# ---- 1.1 o problema (3 cartoes, quase sem texto)
s = slide_limpo("O que está errado hoje", "Bloco 1 · contexto", P1)
card(s, Cm(2.0), Cm(4.6), Cm(9.3), Cm(8.0), "Controle em planilha",
     "O parque de TI é acompanhado à mão.\nNinguém sabe o estado real do todo.",
     AZUL_MED)
card(s, Cm(12.3), Cm(4.6), Cm(9.3), Cm(8.0), "Decisão subjetiva",
     "Manter, reparar ou trocar depende\nde quem olhou o equipamento.\nO critério não fica registrado.",
     LARANJA)
card(s, Cm(22.6), Cm(4.6), Cm(9.3), Cm(8.0), "A base cresce",
     "Relatório manual deixa de funcionar\nquando o volume aumenta.",
     AZUL_MED)
destaque(s, Cm(13.4), "Resultado prático: equipamento sucateado continua em uso "
                      "e equipamento útil vai para o descarte.", cor_texto=LARANJA,
         cor_fundo=RGBColor(0xFD, 0xEE, 0xE6), altura=Cm(2.4))

# ---- 1.2 a proposta: 3 pilares
s = slide_limpo("Um dado, três perguntas", "Bloco 1 · proposta", P1)
pilares = [
    ("CLASSIFICAR", "Que decisão tomar\npara este equipamento?",
     "Árvore de decisão ID3", AZUL_MED),
    ("BUSCAR", "Qual o melhor caminho\nentre dois setores?",
     "BFS · DFS · Dijkstra", LARANJA),
    ("ORDENAR", "Como listar o inventário\nsem travar o relatório?",
     "Heap · Quick · Merge", VERDE),
]
for i, (titulo, pergunta, tec, cor) in enumerate(pilares):
    x = Cm(2.4) + i * Cm(10.0)
    forma(s, MSO_SHAPE.OVAL, x + Cm(3.3), Cm(4.4), Cm(2.4), Cm(2.4), cor)
    texto(s, x, Cm(7.3), Cm(9.0), Cm(1.0), titulo, 20, AZUL, True, PP_ALIGN.CENTER)
    texto(s, x, Cm(8.6), Cm(9.0), Cm(2.4), pergunta, 16, CINZA, False,
          PP_ALIGN.CENTER)
    texto(s, x, Cm(11.4), Cm(9.0), Cm(1.0), tec, 13, cor, True, PP_ALIGN.CENTER)
destaque(s, Cm(13.6), "Pergunta central: a escolha do algoritmo muda o resultado "
                      "quando o volume e a ordem dos dados mudam?", altura=Cm(2.2))

# ---- 1.3 a base de dados em KPIs
s = slide_limpo("A base que alimenta tudo", "Bloco 1 · 100% construída por nós", P1)
kpi(s, Cm(2.0), Cm(4.8), Cm(7.0), "60", "equipamentos cadastrados\n(mínimo exigido: 50)")
kpi(s, Cm(9.8), Cm(4.8), Cm(7.0), "11", "atributos por equipamento")
kpi(s, Cm(17.6), Cm(4.8), Cm(7.0), "12", "setores — viram os vértices do grafo")
kpi(s, Cm(25.4), Cm(4.8), Cm(6.6), "3", "decisões possíveis:\nmanter · manutenção · substituir",
    LARANJA)
texto(s, Cm(2.0), Cm(9.6), L - Cm(4.0), Cm(1.0),
      "Os quatro atributos que o algoritmo usa para decidir", 16, AZUL, True)
for i, (nome, valores) in enumerate([
        ("Idade", "novo · intermediário · antigo"),
        ("Uso", "leve · moderado · intenso"),
        ("Desempenho", "alto · médio · baixo"),
        ("Estado", "bom · regular · ruim")]):
    x = Cm(2.0) + i * Cm(7.6)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(11.0), Cm(6.9), Cm(2.4),
          AZUL_FRACO)
    texto(s, x + Cm(0.6), Cm(11.4), Cm(5.8), Cm(0.8), nome, 16, AZUL, True)
    texto(s, x + Cm(0.6), Cm(12.3), Cm(5.8), Cm(0.9), valores, 12, CINZA)
destaque(s, Cm(14.4), "O sistema faz o ciclo completo sobre essa base: inserir, "
                      "consultar, atualizar, remover e salvar em CSV.", tam=16,
         altura=Cm(2.0))

# ====================================================== BLOCO 2 (4 min)
divisor("02", "Classificação", P2, "4 minutos",
        ["Entropia", "Ganho de informação", "A árvore", "Validação"])

# ---- 2.1 entropia: termometro
s = slide_limpo("Quanta incerteza existe na base?", "Bloco 2 · entropia", P2)
texto(s, Cm(2.0), Cm(4.6), Cm(15.0), Cm(1.4),
      "H(S) = − Σ p · log₂ p", 32, AZUL_MED, True)
texto(s, Cm(2.0), Cm(6.6), Cm(15.5), Cm(5.0),
      "Entropia é uma medida de bagunça.\n\n"
      "Tudo igual → 0.\nTotalmente misturado → o máximo.\n\n"
      "Nossa base está quase no máximo: as três decisões aparecem "
      "em quantidades parecidas.", 17, CINZA, espaco=1.35)
# termometro horizontal
forma(s, MSO_SHAPE.RECTANGLE, Cm(19.0), Cm(7.6), Cm(12.8), Cm(1.1), CINZA_FRACO)
forma(s, MSO_SHAPE.RECTANGLE, Cm(19.0), Cm(7.6), Cm(12.55), Cm(1.1), LARANJA)
texto(s, Cm(19.0), Cm(6.6), Cm(4.0), Cm(0.8), "0 — tudo igual", 12, CINZA)
texto(s, Cm(27.8), Cm(6.6), Cm(4.0), Cm(0.8), "1,59 — máximo", 12, CINZA,
      False, PP_ALIGN.RIGHT)
texto(s, Cm(19.0), Cm(9.0), Cm(12.8), Cm(2.0),
      "1,55 bits", 40, AZUL, True, PP_ALIGN.CENTER)
texto(s, Cm(19.0), Cm(11.4), Cm(12.8), Cm(1.0),
      "a base é bastante impura", 15, CINZA, False, PP_ALIGN.CENTER)
destaque(s, Cm(14.0), "Base impura é boa notícia aqui: há muito a ganhar "
                      "escolhendo bem a primeira pergunta da árvore.", altura=Cm(2.2))

# ---- 2.2 ganho de informacao: barras
s = slide_limpo("Qual pergunta fazer primeiro?", "Bloco 2 · ganho de informação", P2)
texto(s, Cm(2.0), Cm(4.4), L - Cm(4.0), Cm(0.9),
      "Quanto cada atributo reduz a incerteza (em bits)", 15, CINZA)
dados_ganho = [("Estado", 0.9533, LARANJA), ("Desempenho", 0.3813, AZUL_MED),
               ("Idade", 0.3292, AZUL_MED), ("Uso", 0.0449, CINZA)]
for i, (nome, v, cor) in enumerate(dados_ganho):
    barra(s, Cm(2.6), Cm(5.9) + i * Cm(1.75), Cm(17.0), Cm(1.1),
          v / 1.0, nome, seg(v, 2), cor, tam_rotulo=17)
destaque(s, Cm(13.4), "Estado vai para a raiz: corta a incerteza em 61%. "
                      "Uso parece inútil aqui — e ainda assim decide um ramo "
                      "lá na frente, porque o critério é guloso e local.",
         altura=Cm(2.6))

# ---- 2.3 a arvore desenhada
s = slide_limpo("A árvore que o sistema construiu", "Bloco 2 · regras legíveis por humanos", P2)
# raiz
raiz = forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(13.4), Cm(4.4), Cm(7.0), Cm(1.5),
             AZUL)
rotulo_na_forma(raiz, "Estado?", 20)
ramos = [
    ("Bom", Cm(2.4), AZUL_MED, "Desempenho?", False),
    ("Regular", Cm(13.4), AZUL_MED, "Desempenho?", False),
    ("Ruim", Cm(24.4), LARANJA, "SUBSTITUIR", True),
]
for rotulo, x, cor, conteudo, folha in ramos:
    linha_reta(s, Cm(16.9), Cm(5.9), x + Cm(3.5), Cm(7.6), CINZA_FRACO, 2.0)
    texto(s, x, Cm(6.7), Cm(7.0), Cm(0.8), rotulo, 13, CINZA, True, PP_ALIGN.CENTER)
    sh = forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(7.6), Cm(7.0), Cm(1.4), cor)
    rotulo_na_forma(sh, conteudo, 17)
folhas = [
    (Cm(2.4), "MANTER\n11 equipamentos", VERDE),
    (Cm(13.4), "MANUTENÇÃO\n15 equipamentos", AZUL_MED),
    (Cm(24.4), "decisão imediata\n18 equipamentos", LARANJA),
]
for x, conteudo, cor in folhas:
    linha_reta(s, x + Cm(3.5), Cm(9.0), x + Cm(3.5), Cm(10.2), CINZA_FRACO, 2.0)
    forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, Cm(10.2), Cm(7.0), Cm(2.0),
          BRANCO, cor, 1.5)
    texto(s, x + Cm(0.4), Cm(10.7), Cm(6.2), Cm(1.4), conteudo, 14, cor, True,
          PP_ALIGN.CENTER)
destaque(s, Cm(13.0), "13 nós, profundidade 4 — e cada caminho vira uma frase: "
                      "“se o estado é ruim, substituir”. É isso que torna a "
                      "decisão auditável.", altura=Cm(2.4))

# ---- 2.4 validacao  [OPC na versao de 10 min]
s = slide_limpo("Funciona com dado que nunca viu?", "Bloco 2 · validação 70/30", P2)
kpi(s, Cm(2.0), Cm(5.0), Cm(7.4), "42", "registros para treinar")
kpi(s, Cm(10.2), Cm(5.0), Cm(7.4), "18", "registros de teste\n(nunca vistos)")
kpi(s, Cm(18.4), Cm(5.0), Cm(7.4), "100%", "de acerto no teste", VERDE, 42)
imagem(s, "grafico_id3.png", Cm(21.6), Cm(9.2), Cm(10.6))
texto(s, Cm(2.0), Cm(9.6), Cm(18.0), Cm(4.0),
      "A ressalva honesta: a base é simulada por uma regra determinística, "
      "sem ruído. Em dado real a acurácia cairia.\n\n"
      "O que o experimento mostra de fato: o algoritmo reconstruiu sozinho, "
      "a partir dos dados, a regra de negócio que usamos para gerá-los.",
      16, CINZA, espaco=1.35)
destaque(s, Cm(14.6), "Com 15 registros a árvore tinha 10 nós e 93% de acerto. "
                      "A partir de 30 ela estabiliza.", tam=15, altura=Cm(1.8))

# ====================================================== BLOCO 3 (3 min)
divisor("03", "Busca em grafos", P3, "3 minutos",
        ["A rede", "Três estratégias", "Escalabilidade"])

# ---- 3.1 o grafo desenhado
s = slide_limpo("A instituição vista como rede", "Bloco 3 · 12 setores, 17 enlaces", P3)
nos = {
    "CPD": (Cm(3.0), Cm(8.4)),
    "Admin.": (Cm(10.0), Cm(5.4)),
    "Financeiro": (Cm(17.0), Cm(5.4)),
    "Diretoria": (Cm(17.0), Cm(11.4)),
    "Sala de\nReuniões": (Cm(25.4), Cm(8.4)),
}
arestas = [("CPD", "Admin.", "5"), ("Admin.", "Financeiro", "2"),
           ("Financeiro", "Diretoria", "3"), ("Financeiro", "Sala de\nReuniões", "6"),
           ("Diretoria", "Sala de\nReuniões", "2"), ("CPD", "Diretoria", "14")]
LARG_NO, ALT_NO = Cm(5.0), Cm(2.0)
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
    rotulo_na_forma(
        forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, LARG_NO, ALT_NO, cor),
        nome, 14)
texto(s, Cm(2.0), Cm(14.0), Cm(14.0), Cm(1.6),
      "Setor = vértice.   Enlace = aresta.   Custo do enlace = peso.", 16, CINZA)
texto(s, Cm(17.0), Cm(14.0), Cm(15.0), Cm(2.0),
      "O enlace CPD → Diretoria é direto, mas custa 14: é o atalho caro "
      "que separa os três algoritmos.", 15, LARANJA, True)

# ---- 3.2 tres estrategias, mesmo destino
s = slide_limpo("Mesmo destino, três estratégias", "Bloco 3 · do CPD até a Sala de Reuniões", P3)
estrategias = [
    ("BFS", "fila (FIFO)", "2", "16", "menos saltos", LARANJA, "paga o atalho caro"),
    ("DFS", "pilha (LIFO)", "3", "13", "menos visitas", AZUL_MED, "sem garantia nenhuma"),
    ("Dijkstra", "fila de prioridade", "4", "12", "menor custo", VERDE, "o caminho que importa"),
]
for i, (nome, estrut, saltos, custo, forca, cor, nota) in enumerate(estrategias):
    y = Cm(4.8) + i * Cm(3.1)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(2.0), y, Cm(0.14), Cm(2.6), cor)
    texto(s, Cm(2.6), y, Cm(6.6), Cm(1.0), nome, 22, AZUL, True)
    texto(s, Cm(2.6), y + Cm(1.3), Cm(6.6), Cm(0.9), estrut, 13, CINZA)
    texto(s, Cm(10.0), y + Cm(0.1), Cm(4.0), Cm(1.6), saltos, 30, cor, True,
          PP_ALIGN.CENTER)
    texto(s, Cm(10.0), y + Cm(1.8), Cm(4.0), Cm(0.8), "saltos", 12, CINZA,
          False, PP_ALIGN.CENTER)
    texto(s, Cm(15.0), y + Cm(0.1), Cm(4.0), Cm(1.6), custo, 30, cor, True,
          PP_ALIGN.CENTER)
    texto(s, Cm(15.0), y + Cm(1.8), Cm(4.0), Cm(0.8), "custo real", 12, CINZA,
          False, PP_ALIGN.CENTER)
    rotulo_na_forma(forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(20.2), y + Cm(0.3),
                          Cm(5.6), Cm(1.4), cor), forca, 15)
    texto(s, Cm(26.4), y + Cm(0.6), Cm(5.6), Cm(1.4), nota, 14, CINZA)
destaque(s, Cm(14.4), "O caminho mais curto em saltos não é o mais barato. "
                      "Quem ignora o peso escolhe errado — 25% mais caro, "
                      "neste grafo.", altura=Cm(2.2))

# ---- 3.3 escalabilidade  [OPC na versao de 10 min]
s = slide_limpo("E quando a rede cresce?", "Bloco 3 · de 100 a 10.000 vértices", P3)
imagem(s, "grafico_busca.png", Cm(4.6), Cm(4.4), Cm(24.6))
destaque(s, Cm(14.6), "Os três crescem de forma linear. O Dijkstra custa mais "
                      "porque reorganiza a fila a cada passo — é o preço de "
                      "olhar o peso.", tam=16, altura=Cm(2.0))

# ====================================================== BLOCO 4 (5 min)
divisor("04", "Ordenação e conclusão", P4, "5 minutos",
        ["Três algoritmos", "O caso extremo", "Complexidade", "Conclusão"])

# ---- 4.1 os tres algoritmos em cartoes
s = slide_limpo("Três formas de ordenar", "Bloco 4 · todos implementados do zero", P4)
algs = [
    ("Heap Sort", "Monta um monte dentro do\npróprio vetor e retira sempre\no maior.",
     "O(n log n) sempre\nmemória O(1)", AZUL_MED),
    ("Quick Sort", "Escolhe um pivô, separa\nmenores e maiores, repete\nnos dois lados.",
     "O(n log n) médio\nO(n²) no pior caso", LARANJA),
    ("Merge Sort", "Divide ao meio até sobrar um\ne vai intercalando de volta\nem ordem.",
     "O(n log n) sempre\nmemória O(n)", VERDE),
]
for i, (nome, ideia, big_o, cor) in enumerate(algs):
    x = Cm(2.0) + i * Cm(10.0)
    card(s, x, Cm(4.6), Cm(9.3), Cm(7.6), nome, ideia, cor, 22, 15)
    forma(s, MSO_SHAPE.RECTANGLE, x + Cm(0.7), Cm(10.0), Cm(7.9), Cm(0.06),
          CINZA_FRACO)
    texto(s, x + Cm(0.7), Cm(10.4), Cm(7.9), Cm(1.6), big_o, 14, cor, True)
destaque(s, Cm(13.4), "Contamos comparações e movimentações, não só o relógio: "
                      "assim o resultado não depende da máquina que rodou.",
         tam=16, altura=Cm(2.0))

# ---- 4.2 o resultado que importa
s = slide_limpo("O mesmo algoritmo, dois resultados", "Bloco 4 · 10.000 itens já ordenados", P4)
texto(s, Cm(2.0), Cm(4.4), L - Cm(4.0), Cm(0.9),
      "Tempo para ordenar uma lista que já estava em ordem", 15, CINZA)
casos = [
    ("Quick Sort · pivô fixo", 1.0, seg(ord_("Quick Sort (pivo fixo)", "ordenado"), 2) + " s", LARANJA),
    ("Quick Sort · mediana de 3", 0.0028, seg(ord_("Quick Sort (mediana de 3)", "ordenado"), 3) + " s", VERDE),
    ("Merge Sort", 0.0036, seg(ord_("Merge Sort", "ordenado"), 3) + " s", AZUL_MED),
    ("Heap Sort", 0.0058, seg(ord_("Heap Sort", "ordenado"), 3) + " s", AZUL_MED),
]
for i, (nome, fr, v, cor) in enumerate(casos):
    barra(s, Cm(2.6), Cm(5.9) + i * Cm(1.7), Cm(16.0), Cm(1.0), fr, nome, v,
          cor, tam_rotulo=16)
destaque(s, Cm(13.2),
         "Com pivô fixo, cada divisão deixa um lado vazio: em vez de cortar "
         "pela metade, o algoritmo remove um elemento por vez e cai em O(n²).\n"
         "Trocando só a escolha do pivô: 380× menos trabalho.",
         cor_texto=LARANJA, cor_fundo=RGBColor(0xFD, 0xEE, 0xE6), tam=16,
         altura=Cm(2.8))

# ---- 4.3 complexidade  [OPC na versao de 10 min: comentar sem a tabela]
s = slide_limpo("O que a teoria previa", "Bloco 4 · notação Big O", P4)
tabela(s, ["", "Melhor caso", "Caso médio", "Pior caso", "Memória"],
       [["Heap Sort", "n log n", "n log n", "n log n", "O(1)"],
        ["Quick Sort (pivô fixo)", "n log n", "n log n", "n²", "O(log n)"],
        ["Merge Sort", "n log n", "n log n", "n log n", "O(n)"],
        ["Bubble Sort (projeto N1)", "n", "n²", "n²", "O(1)"],
        ["BFS / DFS", "V + E", "V + E", "V + E", "O(V)"],
        ["Dijkstra", "(V+E) log V", "(V+E) log V", "(V+E) log V", "O(V)"]],
       Cm(2.6), Cm(4.8), Cm(28.6), Cm(8.0), 15, [9.0, 4.9, 4.9, 4.9, 4.9],
       destacar={1})
destaque(s, Cm(13.6), "A teoria acertou todas as previsões. O que ela não diz "
                      "é em que estado os seus dados chegam — e foi justamente "
                      "isso que decidiu o experimento.", tam=16, altura=Cm(2.2))

# ---- 4.4 conclusao
s = slide_limpo("O que levamos deste projeto", "Bloco 4 · conclusão", P4)
texto(s, Cm(2.0), Cm(4.6), Cm(18.4), Cm(7.0),
      "A maior diferença que medimos não foi entre algoritmos diferentes.\n"
      "Foi entre duas versões do mesmo Quick Sort.\n\n"
      "A complexidade assintótica diz o comportamento esperado.\n"
      "Ela não substitui conhecer a ordem prévia dos seus dados.",
      19, AZUL, True, espaco=1.25)
forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, Cm(21.4), Cm(4.6), Cm(10.5), Cm(8.4),
      BRANCO, CINZA_FRACO, 1.25)
texto(s, Cm(22.2), Cm(5.2), Cm(9.0), Cm(1.0), "Escolha para o sistema", 17,
      AZUL, True)
for i, (onde, qual, cor) in enumerate([
        ("Relatórios", "Merge Sort — previsível", VERDE),
        ("Rotas de manutenção", "Dijkstra — considera o custo", AZUL_MED),
        ("Triagem de equipamento", "ID3 — gera regra auditável", LARANJA)]):
    y = Cm(6.8) + i * Cm(2.0)
    forma(s, MSO_SHAPE.RECTANGLE, Cm(22.2), y, Cm(0.12), Cm(1.5), cor)
    texto(s, Cm(22.7), y, Cm(8.6), Cm(0.8), onde, 14, AZUL, True)
    texto(s, Cm(22.7), y + Cm(0.8), Cm(8.6), Cm(0.8), qual, 13, CINZA)
destaque(s, Cm(14.0), "Limites assumidos: base sem ruído, ID3 sem poda e só "
                      "para atributos categóricos. Próximo passo natural: poda "
                      "e razão de ganho (C4.5).", tam=15, altura=Cm(2.2))

# =========================================================== ENCERRAMENTO
s = prs.slides.add_slide(BRANCA)
forma(s, MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), L, A, AZUL)
texto(s, Cm(3.0), Cm(6.2), L - Cm(6.0), Cm(2.4), "Obrigado.", 48, BRANCO, True,
      PP_ALIGN.CENTER)
forma(s, MSO_SHAPE.RECTANGLE, L / 2 - Cm(1.2), Cm(9.4), Cm(2.4), Cm(0.1), LARANJA)
texto(s, Cm(3.0), Cm(10.2), L - Cm(6.0), Cm(1.2), "Perguntas?", 22,
      AZUL_CLARO_TXT, True, PP_ALIGN.CENTER)
texto(s, Cm(3.0), Cm(13.4), L - Cm(6.0), Cm(2.4),
      "python main.py   ·   menu com os cinco módulos\n"
      "python testes.py   ·   45 testes automatizados",
      14, RGBColor(0x7F, 0x9C, 0xB8), False, PP_ALIGN.CENTER)

prs.save(SAIDA)
print(f"Apresentacao gerada: {os.path.abspath(SAIDA)} "
      f"({len(prs.slides._sldIdLst)} slides)")
