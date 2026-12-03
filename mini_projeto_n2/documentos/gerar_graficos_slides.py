# -*- coding: utf-8 -*-
"""
Gera as figuras extras usadas apenas na apresentacao (nao no relatorio):

    relatorio/grafico_complexidade.png   curvas O(n), O(n log n), O(n^2)
    relatorio/grafico_distribuicao.png   rosca com a distribuicao das decisoes
    relatorio/grafico_quick_pivo.png     pivo fixo x mediana de 3 (escala log)

Executar antes de gerar_slides.py:
    python documentos/gerar_graficos_slides.py
"""

import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BASE = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join(BASE, "..", "relatorio")

AZUL = "#2E75B6"
AZUL_ESC = "#102A43"
LARANJA = "#E2621B"
VERDE = "#2C7A3F"
CINZA = "#555D66"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#C9CFD6",
    "axes.labelcolor": CINZA,
    "xtick.color": CINZA,
    "ytick.color": CINZA,
    "text.color": CINZA,
})


# ------------------------------------------------- 1. curvas de complexidade
def curvas():
    n = list(range(1, 51))
    fig, ax = plt.subplots(figsize=(7.4, 4.4), dpi=200)
    ax.plot(n, n, color=VERDE, lw=3, label="O(n)  —  melhor caso do Bubble")
    ax.plot(n, [x * math.log2(x) if x > 1 else 0 for x in n], color=AZUL, lw=3,
            label="O(n log n)  —  Heap, Merge, Quick médio")
    ax.plot(n, [x * x for x in n], color=LARANJA, lw=3,
            label="O(n²)  —  Quick no pior caso, Bubble")
    ax.set_xlim(0, 50)
    ax.set_ylim(0, 1200)
    ax.set_xlabel("tamanho da entrada (n)", fontsize=14)
    ax.set_ylabel("operações", fontsize=14)
    ax.set_yticks([])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color="#EDF0F3", lw=1)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=14, loc="upper left")
    ax.tick_params(labelsize=12)
    ax.annotate("aqui o relatório\ntrava", xy=(34.5, 1150), xytext=(46, 760),
                fontsize=12, color=LARANJA, ha="right",
                arrowprops=dict(arrowstyle="->", color=LARANJA, lw=1.5))
    fig.tight_layout()
    fig.savefig(os.path.join(REL, "grafico_complexidade.png"),
                transparent=True)
    plt.close(fig)


# ------------------------------------------------- 2. rosca da base de dados
def distribuicao():
    valores, rotulos, cores = [25, 20, 15], ["Substituir", "Manutenção", "Manter"], \
        [LARANJA, AZUL, VERDE]
    fig, ax = plt.subplots(figsize=(4.6, 4.6), dpi=200)
    wedges, _ = ax.pie(valores, colors=cores, startangle=90,
                       wedgeprops=dict(width=0.34, edgecolor="white", lw=3))
    for w, v, r in zip(wedges, valores, rotulos):
        ang = math.radians((w.theta1 + w.theta2) / 2)
        dx, dy = math.cos(ang), math.sin(ang)
        ax.text(1.12 * dx, 1.12 * dy, f"{r}\n{v}",
                ha="left" if dx >= 0 else "right",
                va="bottom" if dy >= 0 else "top",
                fontsize=13, color=CINZA)
    ax.text(0, 0.08, "60", ha="center", va="center", fontsize=34,
            color=AZUL_ESC, fontweight="bold")
    ax.text(0, -0.22, "equipamentos", ha="center", va="center", fontsize=11,
            color=CINZA)
    ax.set(aspect="equal")
    ax.set_xlim(-2.05, 2.05)
    ax.set_ylim(-1.75, 1.75)
    fig.tight_layout()
    fig.savefig(os.path.join(REL, "grafico_distribuicao.png"), transparent=True)
    plt.close(fig)


# ------------------------------------------------- 3. o pior caso do Quick
def quick_pivo():
    with open(os.path.join(REL, "resultados_ordenacao.csv"), encoding="utf-8") as f:
        dados = list(csv.DictReader(f))

    def serie(alg, cen="ordenado"):
        pts = [(int(r["n"]), float(r["comparacoes"]))
               for r in dados if r["algoritmo"] == alg and r["cenario"] == cen]
        pts.sort()
        return [p[0] for p in pts], [p[1] for p in pts]

    fig, ax = plt.subplots(figsize=(7.6, 4.2), dpi=200)
    for alg, cor, nome in [
            ("Quick Sort (pivo fixo)", LARANJA, "Quick Sort · pivô fixo"),
            ("Quick Sort (mediana de 3)", VERDE, "Quick Sort · mediana de 3"),
            ("Merge Sort", AZUL, "Merge Sort")]:
        x, y = serie(alg)
        ax.plot(x, y, color=cor, lw=3, marker="o", ms=6, label=nome)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("quantidade de itens, lista já ordenada", fontsize=13)
    ax.set_ylabel("comparações", fontsize=13)
    ax.tick_params(labelsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(color="#EDF0F3", lw=1)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=13, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(REL, "grafico_quick_pivo.png"), transparent=True)
    plt.close(fig)


# ------------------------------------------------- 4. escalabilidade da busca
def busca_slide():
    with open(os.path.join(REL, "resultados_busca.csv"), encoding="utf-8") as f:
        dados = [r for r in csv.DictReader(f) if r["experimento"] == "escalabilidade"]

    fig, ax = plt.subplots(figsize=(6.2, 4.0), dpi=200)
    for alg, cor in [("BFS", LARANJA), ("DFS", AZUL), ("Dijkstra", VERDE)]:
        pts = sorted((int(r["n_vertices"]), int(r["operacoes"]))
                     for r in dados if r["algoritmo"] == alg)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=cor, lw=3,
                marker="o", ms=6, label=alg)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("vértices do grafo", fontsize=13)
    ax.set_ylabel("operações", fontsize=13)
    ax.tick_params(labelsize=11)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(color="#EDF0F3", lw=1)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=13, loc="upper left")
    fig.tight_layout()
    fig.savefig(os.path.join(REL, "grafico_busca_slide.png"), transparent=True)
    plt.close(fig)


if __name__ == "__main__":
    curvas()
    busca_slide()
    distribuicao()
    quick_pivo()
    print("Figuras da apresentacao geradas em", os.path.abspath(REL))
