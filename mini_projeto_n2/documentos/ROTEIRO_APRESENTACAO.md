# Roteiro da apresentação — Mini Projeto N2

**Sistema de gestão inteligente de equipamentos de TI**
4 apresentadores · 21 slides · **15 minutos** (versão de 10 min indicada ao longo do texto)

> Como usar: o texto em *itálico* é fala sugerida — adapte para a sua voz, não decore.
> O que está entre colchetes é instrução de palco, não é para falar.
> Onde aparecer **[CORTE 10 min]**, pule aquele slide/trecho na versão curta.

---

## Divisão geral

| Bloco | Slides | Quem | Tempo | Entrega |
|---|---|---|---|---|
| Abertura + Bloco 1 | 1 – 6 | **Pessoa 1** | 3:00 | problema, proposta e base de dados |
| Bloco 2 | 7 – 11 | **Pessoa 2** | 4:00 | entropia, ganho de informação, árvore ID3 |
| Bloco 3 | 12 – 15 | **Pessoa 3** | 3:00 | grafo, BFS/DFS/Dijkstra |
| Bloco 4 + fechamento | 16 – 21 | **Pessoa 4** | 5:00 | ordenação, Big O, conclusão |

**Versão de 10 minutos:** Pessoa 1 → 2:00 · Pessoa 2 → 2:30 · Pessoa 3 → 2:00 · Pessoa 4 → 3:30.
Cortes: slide 11 (validação), slide 15 (escalabilidade), e a tabela do slide 19 só comentada.

**Regra de ouro:** nenhum número do slide precisa ser lido em voz alta. O número está lá
para a plateia ver; a sua fala explica **o que ele significa**.

---

# PESSOA 1 — Abertura e o problema (3:00)

### Slide 1 — Capa · 20s

*"Boa noite. Nosso projeto é um sistema de gestão de equipamentos de TI. Mas a parte
interessante não é o cadastro: é que a gente pega o mesmo conjunto de dados e faz três
perguntas diferentes para ele — classificar, buscar e ordenar. Cada pergunta dessas é
resolvida por um grupo de algoritmos diferente, e é isso que nós viemos comparar."*

[Diga os quatro nomes do grupo e passe o slide. Não leia o nome da disciplina.]

### Slide 2 — Como vamos conduzir · 15s

*"São quatro blocos. Eu abro com o problema e os dados, o [Pessoa 2] mostra a parte de
classificação, o [Pessoa 3] a parte de busca em grafos e o [Pessoa 4] fecha com ordenação
e conclusão. Em cada bloco a gente mostra um resultado do sistema rodando de verdade."*

### Slide 3 — Divisor 01 · 5s

[Slide de transição. Só respira e segue.]

### Slide 4 — O que está errado hoje · 40s

*"O cenário é uma instituição de médio porte. O parque de TI é controlado em planilha,
na mão. Isso gera três problemas.*

*Primeiro: ninguém tem a visão do todo — você sabe de um computador, não sabe do parque.*

*Segundo, e esse é o grave: a decisão de manter, consertar ou trocar depende de quem
olhou o equipamento naquele dia. O critério não fica registrado em lugar nenhum.*

*Terceiro: a base cresce. Relatório manual funciona com cinquenta itens, não funciona
com cinco mil.*

*O resultado prático é o que está aqui embaixo — e todo mundo que trabalha com TI já viu
isso: máquina sucateada continuando em uso, e máquina boa indo para o descarte."*

### Slide 5 — Um dado, três perguntas · 45s

*"A nossa proposta ataca isso por três lados, usando a mesma base.*

*Classificar: dado um equipamento, que decisão tomar? Isso é árvore de decisão — a gente
usou o algoritmo ID3.*

*Buscar: qual o melhor caminho entre dois setores, para planejar manutenção? Isso é busca
em grafo — BFS, DFS e Dijkstra.*

*Ordenar: como listar esse inventário sem travar o relatório? Heap, Quick e Merge Sort.*

*E a pergunta que amarra tudo é essa aqui embaixo: a escolha do algoritmo muda mesmo o
resultado, quando o volume e a ordem dos dados mudam? Adianto que sim — e muito mais do
que a gente esperava."*

[Essa última frase é o gancho. Faça uma pausa curta depois dela.]

### Slide 6 — A base que alimenta tudo · 50s

*"A base é nossa, construída por nós. São 60 equipamentos, o mínimo pedido era 50. Cada
um com 11 atributos, espalhados por 12 setores — e esses 12 setores vão virar os vértices
do grafo lá no bloco 3. Para cada equipamento existe uma entre três decisões possíveis:
manter, mandar para manutenção ou substituir.*

*Desses 11 atributos, quatro são os que o algoritmo de classificação realmente usa:
idade, uso, desempenho e estado. Todos categóricos — repare que a gente não fala
'7 anos', fala 'antigo'. Isso importa e o [Pessoa 2] vai voltar nesse ponto.*

*E o sistema faz o ciclo completo em cima dessa base: inserir, consultar, atualizar,
remover e salvar em CSV."*

**[CORTE 10 min]** No slide 6, fale só a primeira frase e os quatro atributos. Corte o ciclo CRUD.

**Transição:** *"Com a base de pé, a primeira pergunta: dá para o sistema decidir sozinho
o que fazer com um equipamento? [Pessoa 2]."*

---

# PESSOA 2 — Classificação (4:00)

### Slide 7 — Divisor 02 · 5s

### Slide 8 — Quanta incerteza existe na base? · 60s

*"Para a árvore decidir, ela precisa primeiro medir o quanto a base está bagunçada. Essa
medida tem nome: entropia.*

*A ideia é simples. Se todos os 60 equipamentos tivessem a mesma decisão, a entropia
seria zero — não há incerteza, não há o que decidir. Quanto mais misturadas as decisões,
mais alta a entropia.*

*Na nossa base, as três decisões aparecem em quantidades parecidas. A entropia deu
1,55 bits, e o máximo possível com três classes é 1,59. Ou seja: a gente está quase no
topo da bagunça.*

*E isso aqui é uma boa notícia, não uma má. Base impura quer dizer que tem muita
incerteza para ganhar — basta escolher bem a primeira pergunta que a árvore vai fazer."*

[Aponte a barra laranja enquanto diz "quase no topo". Não leia a fórmula em voz alta —
ela está no slide para quem quiser conferir.]

### Slide 9 — Qual pergunta fazer primeiro? · 55s

*"E aí entra o ganho de informação: quanto cada atributo reduz a incerteza, se a gente
perguntar por ele primeiro.*

*Olhem a diferença. Perguntar pelo estado de conservação derruba quase um bit inteiro de
incerteza — corta 61% da bagunça de uma vez só. Desempenho e idade ajudam, mas bem menos.
E o atributo uso, sozinho, não diz praticamente nada.*

*Então o estado vai para a raiz da árvore. Mas tem um detalhe bonito aqui: o uso, que
parece inútil nessa foto, é justamente quem decide um ramo lá na frente. Isso acontece
porque o critério do ID3 é guloso e local — ele escolhe o melhor atributo para aquele
pedaço da base, não para a base inteira."*

### Slide 10 — A árvore que o sistema construiu · 70s

*"Essa é a árvore que saiu. São 13 nós e profundidade 4 — ela cabe na tela, e isso é
proposital.*

*A primeira pergunta é o estado. Se o estado é ruim, acabou: substituir. Dezoito
equipamentos caem direto aí, sem precisar de mais nenhuma pergunta.*

*Se o estado é bom ou regular, a árvore pergunta o desempenho, e aí chega em manter ou
manutenção.*

*O ponto que eu quero deixar é esse: cada caminho da raiz até a folha vira uma frase em
português. 'Se o estado é ruim, substituir.' 'Se o estado é bom e o desempenho é alto,
manter.' É uma regra que o gestor consegue ler, discutir e contestar. Comparado com um
modelo de caixa-preta, isso é o que torna a decisão auditável — e em compra pública,
auditável não é um detalhe."*

### Slide 11 — Funciona com dado que nunca viu? · 50s **[CORTE 10 min — pule inteiro]**

*"A gente testou de forma honesta: separou a base em 70/30. Treinou a árvore com 42
registros e testou com 18 que ela nunca tinha visto. Acertou os 18.*

*Só que 100% é um número que pede desconfiança, então a ressalva é nossa mesmo: a base é
simulada por uma regra determinística, sem ruído. Em dado real, a acurácia cairia.*

*O que o experimento prova de fato é outra coisa, e continua valendo: o algoritmo
reconstruiu sozinho, a partir dos dados, a regra de negócio que a gente usou para
gerá-los."*

[Se cortar este slide, encaixe a frase "a gente validou com 70/30 e a árvore acertou
todos os casos de teste" no fim do slide 10, e siga.]

**Transição:** *"Decidido o que fazer com o equipamento, falta chegar até ele. [Pessoa 3]."*

---

# PESSOA 3 — Busca em grafos (3:00)

### Slide 12 — Divisor 03 · 5s

### Slide 13 — A instituição vista como rede · 55s

*"Para planejar manutenção, a gente modelou a instituição como um grafo. Cada setor é um
vértice, cada enlace de rede é uma aresta, e o peso da aresta é o custo daquele enlace.
Doze setores, dezessete ligações.*

*Guardamos isso em lista de adjacência, não em matriz. Com grafo esparso como esse, a
lista ocupa bem menos memória.*

*E eu quero que vocês olhem essa linha laranja aqui. Do CPD existe uma ligação direta
para a Diretoria. Direta, mas cara: custa 14, quando quase todas as outras custam 2 ou 3.
É esse atalho caro que vai separar os três algoritmos no próximo slide."*

### Slide 14 — Mesmo destino, três estratégias · 75s

*"Mesmo ponto de partida, CPD, e mesmo destino, Sala de Reuniões. Três algoritmos.*

*O BFS usa uma fila e explora por camadas. Ele acha o caminho com menos saltos: dois.
Parece o vencedor — mas um desses dois saltos é o atalho caro, e a conta final sai 16.*

*O DFS usa uma pilha e vai fundo num ramo até não dar mais. Ele visitou menos vértices
que todo mundo, e isso é vantagem de memória. Mas ele não garante nada: o caminho que ele
achou poderia ter sido péssimo, deu certo por sorte.*

*O Dijkstra é o único que olha o peso. Ele aceita dar quatro saltos em vez de dois, e
paga 12 em vez de 16 — 25% mais barato.*

*Aqui está a confusão mais comum da matéria, e eu quero desfazer ela: BFS e DFS são
estratégias de exploração. Dijkstra é algoritmo de caminho mínimo com peso. Não são três
versões da mesma coisa. Se você ignora o peso, você escolhe o caminho errado achando que
escolheu o certo."*

[Essa última frase é o ponto alto do seu bloco. Pausa depois dela.]

### Slide 15 — E quando a rede cresce? · 40s **[CORTE 10 min — pule inteiro]**

*"A gente também testou escala, de 100 até 10 mil vértices. Os três crescem de forma
linear, sem surpresa.*

*A diferença é que o Dijkstra custa consistentemente mais tempo. E tem explicação: ele
mantém uma fila de prioridade e reorganiza essa fila a cada passo. É o preço de olhar o
peso — e, pelo que a gente viu no slide anterior, é um preço que compensa."*

**Transição:** *"Falta a terceira pergunta: e quando é só para listar? [Pessoa 4]."*

---

# PESSOA 4 — Ordenação e conclusão (5:00)

### Slide 16 — Divisor 04 · 5s

### Slide 17 — Três formas de ordenar · 60s

*"Três algoritmos, todos implementados do zero, sem usar o sort pronto da linguagem.*

*O Heap Sort monta um 'monte' dentro do próprio vetor e vai retirando sempre o maior.
Vantagem: ele é n log n sempre, e não gasta memória extra.*

*O Quick Sort escolhe um elemento como pivô, joga os menores de um lado e os maiores do
outro, e repete. Na média é o mais rápido de todos. No pior caso ele vira n² — e a gente
vai ver esse pior caso daqui a pouco, porque ele é o resultado mais interessante do
trabalho.*

*O Merge Sort divide ao meio até sobrar um elemento e vai intercalando de volta. Também
é n log n sempre, mas gasta memória proporcional ao tamanho da entrada.*

*E um detalhe de método: além do tempo, a gente contou comparações e movimentações.
Tempo depende da máquina que rodou; contagem de operação, não."*

### Slide 18 — O mesmo algoritmo, dois resultados · 80s

*"Agora o resultado que mais nos surpreendeu.*

*Dez mil itens, e um detalhe: a lista já chega ordenada. É o caso mais comum do mundo
real — você reordena um relatório que já estava ordenado.*

*O Quick Sort com pivô fixo levou quatro segundos e meio. As outras três versões ficaram
na casa dos milésimos. A barra laranja não está em escala errada: é isso mesmo.*

*O motivo é o seguinte. Com pivô fixo numa lista já ordenada, toda divisão deixa um lado
vazio e o outro com tudo menos um. Em vez de cortar o problema pela metade, o algoritmo
remove um elemento por vez. A recursão que deveria ter profundidade log n passa a ter
profundidade n — e ele cai em n².*

*Agora o essencial: a gente não trocou de algoritmo. Continua sendo Quick Sort. A única
mudança foi escolher o pivô pela mediana de três em vez de pegar sempre o primeiro.
Resultado: 380 vezes menos trabalho."*

[Pausa. Esse é o clímax da apresentação inteira — não corra.]

### Slide 19 — O que a teoria previa · 40s **[CORTE 10 min — não leia a tabela, só a frase final]**

*"Essa tabela fecha a conta com a teoria. Tudo o que a gente mediu bateu com o Big O
previsto: o n² do Quick Sort no pior caso, o n log n estável do Merge e do Heap, o V mais
E das buscas, o log V que o Dijkstra paga na fila.*

*Mas repare no que a notação não diz. Ela te dá o comportamento esperado em função do
tamanho. Ela não te diz em que estado os seus dados chegam. E foi justamente o estado dos
dados — já ordenados — que decidiu o nosso experimento."*

### Slide 20 — O que levamos deste projeto · 70s

*"Três coisas.*

*A primeira, que a gente não esperava: a maior diferença de desempenho que medimos não
foi entre algoritmos diferentes. Foi entre duas versões do mesmo Quick Sort.*

*A segunda: complexidade assintótica é indispensável, mas não substitui conhecer os seus
dados. Saber que é n log n na média não ajuda se a sua entrada cai sempre no pior caso.*

*E a terceira, que é a resposta prática para o sistema: Merge Sort nos relatórios, porque
é previsível e não surpreende; Dijkstra nas rotas de manutenção, porque é o único que
considera custo; e ID3 na triagem, não por ser o mais preciso, mas por gerar uma regra que
uma pessoa consegue ler e contestar.*

*Nossos limites, para ser honesto: base sem ruído, ID3 sem poda e só para atributos
categóricos. O próximo passo natural seria poda e razão de ganho — o C4.5."*

### Slide 21 — Obrigado · 20s

*"Era isso. O sistema roda em Python, tem menu com os cinco módulos e 45 testes
automatizados. Obrigado — e estamos à disposição para as perguntas."*

---

## Perguntas prováveis — quem responde o quê

| Pergunta | Quem | Resposta curta |
|---|---|---|
| "100% de acurácia não é overfitting?" | P2 | Sim, e nós mesmos levantamos isso: a base é determinística e sem ruído. O resultado mostra que o ID3 reconstruiu a regra, não que ele generaliza bem. |
| "Por que ID3 e não uma rede neural?" | P2 | Porque o requisito aqui é decisão auditável. A árvore vira regra em português; a rede, não. |
| "Por que não usaram o sort da linguagem?" | P4 | Porque o objetivo era medir comparações e movimentações de cada estratégia — o sort pronto esconde isso. |
| "O pior caso do Quick Sort não é raro?" | P4 | É o contrário: lista já ordenada é o caso mais frequente em relatório, e é exatamente o pior caso do pivô fixo. |
| "Por que a lista de adjacência e não matriz?" | P3 | 12 vértices e 17 arestas é grafo esparso. Lista gasta V + E; matriz gastaria V² quase todo vazio. |
| "Dijkstra funciona com peso negativo?" | P3 | Não. Para peso negativo seria Bellman-Ford. No nosso caso custo de enlace nunca é negativo. |
| "Onde entra o Bubble Sort do N1?" | P4 | Ele é a nossa linha de base n². Serve de referência para mostrar o ganho dos n log n. |
| "A base é real?" | P1 | Não, é simulada por nós seguindo uma regra de negócio, com 60 registros. É a maior limitação do trabalho e está declarada. |

---

## Checklist de palco

- [ ] Substituir `[Pessoa 1..4]` e `[Nome do(a) professor(a)]` em `gerar_slides.py` e gerar de novo
- [ ] Ensaiar uma vez cronometrado — se passar de 15, corte o slide 15 primeiro, depois o 11
- [ ] Quem não está falando fica em pé, de lado, sem mexer no celular
- [ ] Transição = uma frase + o nome do próximo. Nada de "é isso", "acho que acabei"
- [ ] Abrir o terminal com `python main.py` antes de começar, já na pasta certa
- [ ] Levar o PDF num pendrive: se o PowerPoint da sala quebrar a fonte, o PDF salva
