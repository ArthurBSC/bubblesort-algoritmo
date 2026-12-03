# Roteiro da apresentação — Mini Projeto N2

**Sistema de gestão inteligente de equipamentos de TI**
17 slides (13 de conteúdo + 4 divisores) · 4 apresentadores · **15 minutos**

> O texto em *itálico* é fala sugerida — adapte para a sua voz, não decore.
> O que está entre colchetes é instrução de palco, não é para falar.
> **[CORTE 10 min]** marca o que sai na versão curta.

---

## Divisão geral

| Slides | Quem | Tempo | Bloco |
|---|---|---|---|
| 1 – 5 | **Arthur Silva** | 3:00 | abertura, problema, proposta, base de dados |
| 6 – 8 | **Luighy Reis** | 4:00 | entropia, ganho de informação, árvore ID3 |
| 9 – 11 | **Vitor Stival** | 3:00 | grafo da rede, BFS / DFS / Dijkstra |
| 12 – 17 | **Pablo Pinto** | 5:00 | ordenação, Big O, conclusão, encerramento |

**Versão de 10 min:** Arthur 2:00 · Luighy 2:30 · Vitor 2:00 · Pablo 3:30.

**Regra de ouro:** nenhum número do slide precisa ser lido em voz alta. O número está lá
para a plateia ver; a sua fala diz **o que ele significa**.

**Transições:** o arquivo já tem transição configurada (*fade* no conteúdo, *push* nos
divisores). Basta apresentar em modo de exibição — não precisa configurar nada.

---

# ARTHUR SILVA — Abertura e o problema (3:00)

### Slide 1 — Capa · 20s

*"Boa noite. Nosso projeto é um sistema de gestão de equipamentos de TI. Mas a parte
interessante não é o cadastro: é que a gente pega o mesmo conjunto de dados e faz três
perguntas diferentes para ele — classificar, buscar e ordenar. Cada uma dessas perguntas
é resolvida por um grupo de algoritmos diferente, e é isso que a gente veio comparar."*

[Os três ícones à direita são os três blocos técnicos. Pode apontar para eles enquanto
diz "classificar, buscar e ordenar".]

### Slide 2 — Como vamos conduzir · 15s

*"São quatro blocos. Eu abro com o problema e os dados, o Luighy mostra a classificação,
o Vitor a busca em grafos e o Pablo fecha com ordenação e conclusão. Em cada bloco a
gente mostra um resultado do sistema rodando de verdade."*

### Slide 3 — Divisor 01 · 5s

[Transição. Respira e segue.]

### Slide 4 — Do problema à proposta · 1:10

[Lado esquerdo primeiro, depois o direito. Não leia os dois ao mesmo tempo.]

*"Do lado esquerdo, como é hoje numa instituição de médio porte.*

*O parque de TI é controlado em planilha, na mão — ninguém enxerga o conjunto.*

*A decisão de manter, consertar ou trocar depende de quem olhou o equipamento naquele
dia, e esse critério não fica registrado em lugar nenhum.*

*E a base cresce: relatório manual funciona com cinquenta itens, não funciona com cinco
mil.*

*Do lado direito, a nossa resposta — três perguntas sobre a mesma base.*

*Classificar: que decisão tomar? Árvore de decisão, algoritmo ID3.*

*Buscar: qual o melhor caminho entre dois setores, para planejar manutenção? BFS, DFS e
Dijkstra.*

*Ordenar: como listar esse inventário sem travar o relatório? Heap, Quick e Merge Sort.*

*E a pergunta que amarra tudo está aqui embaixo: a escolha do algoritmo muda mesmo o
resultado quando o volume e a ordem dos dados mudam? Adianto que sim — e muito mais do
que a gente esperava."*

[Pausa curta depois dessa última frase. É o gancho da apresentação.]

### Slide 5 — A base que alimenta tudo · 1:10

*"A base é nossa, construída por nós: 60 equipamentos — o mínimo pedido era 50.*

*Cada equipamento tem 11 atributos e está em um dos 12 setores. Guardem esse número 12:
esses setores viram os vértices do grafo lá no bloco do Vitor.*

*A rosca mostra como as decisões se distribuem: 25 para substituir, 20 para manutenção,
15 para manter. Repare que é bem equilibrado — e isso vai importar no próximo bloco.*

*Desses 11 atributos, quatro são os que o algoritmo realmente usa para decidir: idade,
uso, desempenho e estado. Todos categóricos — a gente não diz 'sete anos', diz 'antigo'.
Isso é uma limitação do ID3 e o Luighy volta nesse ponto.*

*E o sistema faz o ciclo completo sobre essa base: inserir, consultar, atualizar, remover
e salvar em CSV."*

**[CORTE 10 min]** No slide 5, fale só "60 equipamentos, 11 atributos, 12 setores" e os
quatro atributos. Corte a rosca e o ciclo CRUD.

**Transição:** *"Com a base de pé, a primeira pergunta: dá para o sistema decidir sozinho
o que fazer com um equipamento? Luighy."*

---

# LUIGHY REIS — Classificação (4:00)

### Slide 6 — Divisor 02 · 5s

### Slide 7 — Medir a bagunça para saber o que perguntar · 1:50

[Esquerda primeiro — a barra laranja. Depois direita — as quatro barras.]

*"Para a árvore decidir, ela precisa primeiro medir o quanto a base está bagunçada. Essa
medida tem nome: entropia.*

*A ideia é simples. Se todos os 60 equipamentos tivessem a mesma decisão, a entropia
seria zero: não há incerteza, não há o que decidir. Quanto mais misturadas as decisões,
mais alta.*

*Como o Arthur mostrou, as três decisões aparecem em quantidades parecidas. A nossa
entropia deu 1,55 bits, e o máximo possível com três classes é 1,59. Ou seja: a gente
está quase no topo da incerteza.*

*E isso é uma boa notícia, não uma má. Base impura quer dizer que tem muita incerteza
para ganhar — basta escolher bem a primeira pergunta.*

*É o que está do lado direito: o ganho de informação, quanto cada atributo reduz essa
incerteza. Olhem a diferença. Perguntar pelo estado de conservação derruba quase um bit
inteiro — corta 61% da bagunça de uma vez. Desempenho e idade ajudam, mas bem menos. E o
atributo uso, sozinho, não diz praticamente nada.*

*Então o estado vai para a raiz. Mas tem um detalhe bonito: o uso, que parece inútil
nessa foto, é justamente quem decide um ramo lá na frente. Isso acontece porque o critério
do ID3 é guloso e local — ele escolhe o melhor atributo para aquele pedaço da base, não
para a base inteira."*

**[CORTE 10 min]** Corte o parágrafo final sobre o critério guloso e vá direto ao slide 8.

### Slide 8 — A árvore que o sistema construiu · 2:05

*"Essa é a árvore que saiu: 13 nós, profundidade 4. Ela cabe na tela, e isso é proposital.*

*A primeira pergunta é o estado. Se o estado é ruim, acabou: substituir. Dezoito
equipamentos caem direto aí, sem precisar de mais nenhuma pergunta.*

*Se o estado é bom ou regular, a árvore pergunta o desempenho, e aí chega em manter ou em
manutenção.*

*A gente validou isso de forma honesta — é o selo verde ali na direita. Separou a base em
70/30: treinou com 42 registros e testou com 18 que a árvore nunca tinha visto. Acertou
os 18. Só que 100% é um número que pede desconfiança, então a ressalva é nossa mesmo: a
base é simulada por uma regra determinística, sem ruído. Em dado real a acurácia cairia.
O que o experimento prova de fato é que o algoritmo reconstruiu sozinho, a partir dos
dados, a regra de negócio que a gente usou para gerá-los.*

*E o ponto que eu quero deixar: cada caminho da raiz até a folha vira uma frase em
português. 'Se o estado é ruim, substituir.' É uma regra que o gestor consegue ler,
discutir e contestar. Comparado com um modelo de caixa-preta, é isso que torna a decisão
auditável — e em compra pública, auditável não é detalhe."*

**[CORTE 10 min]** Corte o parágrafo da validação 70/30; aponte só para o selo verde e
diga "validamos com 70/30 e acertou todos os casos de teste".

**Transição:** *"Decidido o que fazer com o equipamento, falta chegar até ele. Vitor."*

---

# VITOR STIVAL — Busca em grafos (3:00)

### Slide 9 — Divisor 03 · 5s

### Slide 10 — A instituição vista como rede · 1:00

*"Para planejar manutenção, a gente modelou a instituição como um grafo. Cada setor é um
vértice, cada enlace de rede é uma aresta, e o peso da aresta é o custo daquele enlace.
Doze setores, dezessete ligações — aqui no slide está um recorte, para caber.*

*Guardamos isso em lista de adjacência, não em matriz. Com grafo esparso como esse, a
lista ocupa bem menos memória.*

*E eu quero que vocês olhem essa linha laranja. Do CPD existe uma ligação direta para a
Diretoria. Direta, mas cara: custa 14, quando quase todas as outras custam 2 ou 3. É esse
atalho caro que vai separar os três algoritmos no próximo slide."*

### Slide 11 — Mesmo destino, três estratégias · 1:55

*"Mesmo ponto de partida, CPD, e mesmo destino, Sala de Reuniões. Três algoritmos.*

*O BFS usa uma fila e explora por camadas. Ele acha o caminho com menos saltos: dois.
Parece o vencedor — mas um desses dois saltos é justamente o atalho caro, e a conta final
sai 16.*

*O DFS usa uma pilha e vai fundo num ramo até não dar mais. Ele visitou menos vértices que
todo mundo, e isso é vantagem de memória. Mas ele não garante nada: o caminho que ele
achou poderia ter sido péssimo, deu certo por sorte.*

*O Dijkstra é o único que olha o peso. Ele aceita dar quatro saltos em vez de dois e paga
12 em vez de 16 — 25% mais barato.*

*O gráfico à direita é a escalabilidade: de 100 a 10 mil vértices, os três crescem de
forma linear. O Dijkstra custa um pouco mais porque mantém uma fila de prioridade e
reorganiza essa fila a cada passo. É o preço de olhar o peso — e, pelo que a gente acabou
de ver, é um preço que compensa.*

*Aqui está a confusão mais comum da matéria, e eu quero desfazer ela: BFS e DFS são
estratégias de exploração. Dijkstra é algoritmo de caminho mínimo com peso. Não são três
versões da mesma coisa. Se você ignora o peso, escolhe o caminho errado achando que
escolheu o certo."*

[Pausa. É o ponto alto do seu bloco.]

**[CORTE 10 min]** Corte o parágrafo do gráfico de escalabilidade.

**Transição:** *"Falta a terceira pergunta: e quando é só para listar? Pablo."*

---

# PABLO PINTO — Ordenação e conclusão (5:00)

### Slide 12 — Divisor 04 · 5s

### Slide 13 — Três formas de ordenar · 1:00

*"Três algoritmos, todos implementados do zero, sem usar o sort pronto da linguagem.*

*O Heap Sort monta um 'monte' dentro do próprio vetor e vai retirando sempre o maior. É
n log n sempre, e não gasta memória extra.*

*O Quick Sort escolhe um pivô, joga os menores de um lado e os maiores do outro, e repete.
Na média é o mais rápido de todos. No pior caso vira n² — e esse pior caso é o resultado
mais interessante do nosso trabalho.*

*O Merge Sort divide ao meio até sobrar um elemento e vai intercalando de volta. Também é
n log n sempre, mas gasta memória proporcional à entrada.*

*E um detalhe de método: além do tempo, a gente contou comparações e movimentações. Tempo
depende da máquina que rodou; contagem de operação, não."*

### Slide 14 — O mesmo algoritmo, dois resultados · 1:30

*"Agora o resultado que mais nos surpreendeu.*

*Dez mil itens, e um detalhe: a lista já chega ordenada. É o caso mais comum do mundo real
— você reordena um relatório que já estava ordenado.*

*O Quick Sort com pivô fixo levou quatro segundos e meio. Os outros três ficaram na casa
dos milésimos. A barra laranja não está em escala errada: é isso mesmo.*

*O motivo está no gráfico ao lado, em escala logarítmica: a curva laranja se afasta das
outras conforme a entrada cresce. Com pivô fixo numa lista ordenada, toda divisão deixa um
lado vazio e o outro com tudo menos um. Em vez de cortar o problema pela metade, o
algoritmo remove um elemento por vez. A recursão que deveria ter profundidade log n passa
a ter profundidade n, e ele cai em n².*

*E o essencial: a gente não trocou de algoritmo. Continua sendo Quick Sort. A única
mudança foi escolher o pivô pela mediana de três em vez de pegar sempre o primeiro.
Resultado: 380 vezes menos trabalho."*

[Pausa. Esse é o clímax da apresentação inteira — não corra.]

### Slide 15 — O que a teoria previa · 50s

*"Esse gráfico fecha a conta com a teoria: as três curvas de crescimento. Em verde o
linear, em azul o n log n, em laranja o n². Repare que até uns dez elementos quase não há
diferença — ela explode depois, e é exatamente ali que o relatório trava.*

*A tabela confirma: tudo o que a gente mediu bateu com o Big O previsto. O n² do Quick no
pior caso, o n log n estável do Merge e do Heap, o V mais E das buscas.*

*Mas repare no que a notação não diz. Ela dá o comportamento esperado em função do
tamanho. Ela não diz em que estado os seus dados chegam. E foi justamente o estado dos
dados — já ordenados — que decidiu o nosso experimento."*

**[CORTE 10 min]** Não leia a tabela. Fale só do gráfico e vá direto ao último parágrafo.

### Slide 16 — O que levamos deste projeto · 1:15

*"Três coisas.*

*A primeira, que a gente não esperava: a maior diferença de desempenho que medimos não foi
entre algoritmos diferentes. Foi entre duas versões do mesmo Quick Sort.*

*A segunda: complexidade assintótica é indispensável, mas não substitui conhecer os seus
dados. Saber que é n log n na média não ajuda se a sua entrada cai sempre no pior caso.*

*E a terceira, que é a resposta prática para o sistema: Merge Sort nos relatórios, porque
é previsível e não surpreende; Dijkstra nas rotas de manutenção, porque é o único que
considera custo; e ID3 na triagem, não por ser o mais preciso, mas por gerar uma regra que
uma pessoa consegue ler e contestar.*

*Nossos limites, para ser honesto: base sem ruído, ID3 sem poda e só para atributos
categóricos. O próximo passo natural seria poda e razão de ganho — o C4.5."*

### Slide 17 — Obrigado · 20s

*"Era isso. O sistema roda em Python, tem menu com os cinco módulos e 45 testes
automatizados. Obrigado — e estamos à disposição para as perguntas."*

---

## Perguntas prováveis — quem responde o quê

| Pergunta | Quem | Resposta curta |
|---|---|---|
| "100% de acurácia não é overfitting?" | Luighy | Sim, e nós mesmos levantamos isso: a base é determinística e sem ruído. Mostra que o ID3 reconstruiu a regra, não que generaliza bem. |
| "Por que ID3 e não uma rede neural?" | Luighy | O requisito aqui é decisão auditável. A árvore vira regra em português; a rede, não. |
| "Por que não usaram o sort da linguagem?" | Pablo | O objetivo era medir comparações e movimentações de cada estratégia — o sort pronto esconde isso. |
| "O pior caso do Quick Sort não é raro?" | Pablo | É o contrário: lista já ordenada é o caso mais frequente em relatório, e é exatamente o pior caso do pivô fixo. |
| "Por que lista de adjacência e não matriz?" | Vitor | 12 vértices e 17 arestas é grafo esparso. Lista gasta V + E; matriz gastaria V² quase todo vazio. |
| "Dijkstra funciona com peso negativo?" | Vitor | Não. Para peso negativo seria Bellman-Ford. No nosso caso custo de enlace nunca é negativo. |
| "Onde entra o Bubble Sort do N1?" | Pablo | É a nossa linha de base n², referência para mostrar o ganho dos n log n. |
| "A base é real?" | Arthur | Não, é simulada por nós seguindo uma regra de negócio, com 60 registros. É a maior limitação do trabalho e está declarada. |

---

## Checklist de palco

- [ ] Trocar `[Nome do(a) professor(a)]` em `gerar_slides.py` (linha 38) e gerar de novo
- [ ] Ensaiar uma vez cronometrado — se passar de 15, corte primeiro a escalabilidade (slide 11) e a validação (slide 8)
- [ ] Quem não está falando fica em pé, de lado, sem mexer no celular
- [ ] Transição = uma frase + o nome do próximo. Nada de "é isso", "acho que acabei"
- [ ] Abrir o terminal com `python main.py` antes de começar, já na pasta certa
- [ ] Levar o PDF num pendrive: se o PowerPoint da sala quebrar a fonte, o PDF salva

---

## Como regerar os arquivos

```bash
python documentos/gerar_graficos_slides.py
python documentos/gerar_slides.py
```
