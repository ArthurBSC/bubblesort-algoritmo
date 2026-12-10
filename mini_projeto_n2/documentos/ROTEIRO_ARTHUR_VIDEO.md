# Roteiro de gravação — Arthur Silva

**Slides 1, 2 e 3** · bloco "O problema e os dados" · **≈ 4 min** (3:55 num ritmo normal, 4:20 num ritmo calmo)

> Texto corrido, para ler/falar sem parar. As marcas `⏭ SLIDE N` são só para você
> trocar o slide — não fazem parte da fala. As quebras de parágrafo são respiros naturais:
> dê um segundo de pausa em cada uma.

---

## ⏭ SLIDE 1 — capa / o problema

Boa noite, professor Ricardo. Meu nome é Arthur Silva e eu vou abrir a apresentação do
nosso Mini Projeto N2, junto com o Luighy, o Vitor e o Pablo.

O que a gente construiu foi um sistema de gestão inteligente de equipamentos de TI. Mas eu
quero começar pelo problema, porque o sistema só faz sentido depois que você entende o que
está errado hoje.

Imagina uma instituição de médio porte. O parque de TI inteiro — computadores, impressoras,
servidores — é controlado numa planilha, na mão. E daí nascem três problemas, que são
exatamente esses três aqui na tela.

O primeiro: ninguém enxerga o parque inteiro. Você fica sabendo de um equipamento quando
alguém reclama dele, mas não existe a visão do conjunto.

O segundo é o mais grave. A decisão de manter, consertar ou trocar um equipamento depende
de quem olhou para ele naquele dia. Ela é subjetiva. E, pior, esse critério não fica
registrado em lugar nenhum: se alguém perguntar seis meses depois por que aquela máquina
foi descartada, não existe resposta.

E o terceiro: a base cresce. Relatório feito à mão funciona com cinquenta equipamentos.
Não funciona com cinco mil.

O resultado disso todo mundo que trabalha com TI já viu acontecer: máquina sucateada
continuando em uso, e máquina boa indo para o descarte.

## ⏭ SLIDE 2 — nossa resposta ao problema

E é aqui que entra a nossa resposta. Em vez de tratar isso como um problema de cadastro, a
gente tratou como três perguntas diferentes feitas sobre a mesma base de dados.

A primeira pergunta é: que decisão tomar para este equipamento? Classificar. E para isso a
gente usou árvore de decisão com o algoritmo ID3 — é a parte que o Luighy vai mostrar daqui
a pouco.

A segunda: qual o melhor caminho entre dois setores, para planejar uma rota de manutenção?
Buscar. Aqui entram BFS, DFS e Dijkstra, que é o bloco do Vitor.

E a terceira: como listar esse inventário inteiro sem travar o relatório? Ordenar. Heap
Sort, Quick Sort e Merge Sort, que o Pablo fecha no final.

Três perguntas, três famílias de algoritmos, uma base só. E tudo isso serve para responder
a pergunta central do trabalho, que está aqui embaixo: a escolha do algoritmo muda mesmo o
resultado quando o volume e a ordem dos dados mudam?

Eu já adianto que sim. E muito mais do que a gente esperava quando começou.

## ⏭ SLIDE 3 — a base que alimenta tudo

Antes de passar a palavra, deixa eu mostrar rapidamente a base, porque é ela que alimenta
os três blocos.

São 60 equipamentos, construídos integralmente pelo grupo — o mínimo que o enunciado pedia
era 50. Cada equipamento tem 11 atributos, e está distribuído em 12 setores. E eu peço que
vocês guardem esse número doze: são exatamente esses setores que vão virar os vértices do
grafo quando o Vitor falar de busca.

Desses 11 atributos, quatro são os que o algoritmo de classificação realmente usa para
decidir: idade, uso, desempenho e estado de conservação. E repare que todos eles são
categóricos — a gente não diz "sete anos", a gente diz "antigo". Isso não é escolha de
estilo, é uma limitação do ID3, e o Luighy já volta nesse ponto.

E, sobre essa base, o sistema faz o ciclo completo: inserir, consultar, atualizar, remover
e salvar em CSV.

**Passagem:** Então o problema está posto e os dados estão na mesa. A primeira pergunta que
a gente faz para eles é: dá para o sistema decidir sozinho o que fazer com um equipamento?
E quem responde isso é o Luighy.

---

## Se precisar encurtar (para ~3 min 15 s)

Corte estes três trechos — eles saem sem quebrar o encadeamento:

1. Slide 1 — o parágrafo *"O primeiro: ninguém enxerga o parque inteiro..."*
   (os outros dois problemas sustentam sozinhos)
2. Slide 2 — a frase *"Três perguntas, três famílias de algoritmos, uma base só."*
3. Slide 3 — o parágrafo do ciclo CRUD (*"E, sobre essa base, o sistema faz o ciclo..."*)

## Para a gravação

- **Ritmo:** a fala tem 589 palavras. Num ritmo normal de apresentação isso dá **3 min 55 s**;
  falando com calma, 4 min 20 s. Se você terminar em menos de 3 min 30 s, está correndo — refaça.
  Se o grupo tiver 15 min no total, isso é pouco acima do seu quarto (3:45): ou você fala num
  ritmo firme, ou aplica os cortes acima.
- **Troca de slide:** troque o slide **no ponto final** do último parágrafo, antes de
  começar a primeira frase do slide seguinte. Trocar no meio da frase fica perceptível.
- **A frase que não pode sair apressada:** *"Eu já adianto que sim. E muito mais do que a
  gente esperava quando começou."* Essa é a sua deixa dramática — pausa de um segundo antes
  e depois.
- **A passagem para o Luighy** é a última coisa que você fala. Fale olhando para a câmera,
  não para o slide.
- Se errar uma frase no meio, **não recomece do zero**: pare, respire dois segundos em
  silêncio e refaça a frase. É trivial cortar isso na edição.
- Grave uma vez só para ouvir você mesmo antes de valer. Quase sempre o primeiro take tem
  duas ou três frases que você vai querer reescrever com as suas palavras — e é para isso
  que serve.

---

# ONDE CLICAR DURANTE A FALA

O deck agora tem animação de entrada: os elementos aparecem em fade, um grupo por clique.
Os seus três slides têm **4 cliques cada**. Título e subtítulo já nascem na tela — você
nunca clica para eles.

### Slide 1 — 4 cliques

| Clique | Aparece | Dispare quando disser |
|---|---|---|
| 1 | o rótulo **COMO É HOJE** | *"...e daí nascem três problemas, que são exatamente esses três aqui na tela."* |
| 2 | card **Controle em planilha** | *"O primeiro: ninguém enxerga o parque inteiro."* |
| 3 | card **Decisão subjetiva** | *"O segundo é o mais grave."* |
| 4 | card **A base cresce** | *"E o terceiro: a base cresce."* |

### Slide 2 — 4 cliques

| Clique | Aparece | Dispare quando disser |
|---|---|---|
| 1 | card **CLASSIFICAR** | *"A primeira pergunta é: que decisão tomar para este equipamento?"* |
| 2 | card **BUSCAR** | *"A segunda: qual o melhor caminho entre dois setores..."* |
| 3 | card **ORDENAR** | *"E a terceira: como listar esse inventário inteiro..."* |
| 4 | faixa da **pergunta central** | *"...a pergunta central do trabalho, que está aqui embaixo"* |

### Slide 3 — 4 cliques

| Clique | Aparece | Dispare quando disser |
|---|---|---|
| 1 | os três números **60 / 11 / 12** | *"São 60 equipamentos, construídos integralmente pelo grupo..."* |
| 2 | a **rosca** das decisões | *"...e está distribuído em 12 setores."* (a rosca entra como reforço visual) |
| 3 | os **4 atributos** | *"Desses 11 atributos, quatro são os que o algoritmo realmente usa..."* |
| 4 | faixa do **ciclo completo** | *"E, sobre essa base, o sistema faz o ciclo completo..."* |

**Regra para gravação:** clique **meio segundo antes** da frase correspondente, não depois.
O fade dura 0,5 s — se você clicar junto com a palavra, o elemento termina de aparecer
quando você já passou dela.

Se você aplicar os cortes da versão curta, o clique daquele trecho some junto: dispare o
próximo normalmente, nada quebra.

---

# DEMONSTRAÇÃO NO TERMINAL — bloco do Arthur

**Tem interface gráfica?** Não. O sistema do N2 é **linha de comando**: um menu de texto
no terminal, com cinco módulos. (O projeto N1, na pasta `sistema_estoque`, tem um
`interface.html` — mas esse não faz parte da entrega do N2.)

Isso não é um problema para a apresentação: o terminal mostra os números brutos, e é
justamente isso que o professor quer ver. Você não precisa pedir desculpa por não ter tela
bonita — a tela bonita é o slide.

## Onde encaixar

Depois do **slide 3** (a base), antes de passar para o Luighy. Você compartilha a tela do
terminal, roda a demonstração em ~50 segundos e volta para o slide.

## Preparação (antes de gravar)

1. Abra o terminal na pasta certa:

```bash
cd mini_projeto_n2
```

2. Aumente a fonte do terminal para uns 18–20pt. No vídeo, fonte pequena é ilegível.
3. Limpe a tela:

```bash
clear
```

4. **Não** deixe o sistema já aberto. Comece do prompt limpo: ver o programa subir faz
   parte da demonstração.

## Jeito recomendado: a demonstração automática

Existe um script que **roda a demonstração sozinho**: ele digita os comandos letra por
letra, chama os algoritmos de verdade e mostra os resultados. Você não digita nada durante
a gravação — só fala por cima.

```bash
python documentos/demo.py --manual
```

Com `--manual`, a demo **só avança quando você aperta ENTER**. É o modo certo para gravar
narrando: você fala, aperta, fala, aperta. Sem `--manual` ela corre sozinha em 59 segundos
(ou `--lento`, 87 s).

Ela cobre os cinco módulos em sequência, então serve para o grupo inteiro — cada um narra
o seu bloco, ou você grava tudo de uma vez.

| Bloco da demo | O que aparece | Quem narra |
|---|---|---|
| Módulo 1 | base carregada, consulta do setor CPD, resumo 15/20/25 | Arthur |
| Módulo 2 | entropia 1,5546, tabela de ganho, a árvore, validação 18/18 | Luighy |
| Módulo 3 | BFS, DFS e Dijkstra com caminho e custo lado a lado | Vitor |
| Módulo 4 | Quick Sort rodando **ao vivo**: 4,7 s contra 0,013 s | Pablo |
| Módulo 5 | tabela de complexidade Big O | Pablo |

O módulo 4 é o melhor momento: o Quick Sort com pivô fixo trava a tela por quase cinco
segundos de verdade enquanto ordena. Não corte esse silêncio na edição — ele é o argumento.

### Narração sugerida para o seu bloco (Módulo 1)

> "Isso aqui é o sistema rodando. Primeira coisa: ele carrega os 60 equipamentos do CSV.
> Agora uma consulta — todos os equipamentos do setor CPD, cinco deles. Olhem a última
> coluna: cada equipamento tem uma decisão registrada, e é esse campo que o módulo do
> Luighy vai aprender a prever sozinho. E no resumo, embaixo: quinze para manter, vinte
> para manutenção, vinte e cinco para substituir — exatamente a rosca do slide anterior.
> Doze setores, que viram os vértices do grafo do Vitor."

---

## Alternativa: digitar na mão

Se preferir mostrar o menu real em vez do script de demonstração:

### A sequência — o que digitar e o que falar

### MOTION 1 — subir o sistema

**Digite:**

```bash
python main.py
```

**Aparece:** o cabeçalho `SISTEMA INTELIGENTE DE GESTAO E ANALISE DE EQUIPAMENTOS DE TI`,
a linha `Base carregada: 60 equipamentos | Arvore ID3: nao treinada` e o menu de 5 módulos.

**Fale:**

> "Esse é o sistema. Ele é de linha de comando — a entrega do projeto é a implementação dos
> algoritmos, não uma interface. Repare na segunda linha: ele já subiu com os 60
> equipamentos carregados do CSV. E os cinco módulos do menu são exatamente os cinco que o
> enunciado pedia — e são os que a gente vai percorrer nesta apresentação."

### MOTION 2 — entrar no módulo 1 e consultar

**Digite:** `1` ⏎ · depois `3` ⏎ · depois `Setor` ⏎ · depois `CPD` ⏎

**Aparece:** `5 registro(s):` e a tabela com EQ001, EQ013, EQ025, EQ037 e EQ049.

**Fale:**

> "Módulo 1, opção de consulta. Vou pedir todos os equipamentos do setor CPD. Ele achou
> cinco. E repare na última coluna: cada equipamento já tem uma decisão — manutenção,
> substituir, manter. Esse campo é o que o módulo de classificação vai aprender a prever
> sozinho, daqui a pouco."

### MOTION 3 — o resumo da base

**Digite:** ⏎ (para voltar ao menu) · `1` ⏎ · `1` ⏎ · e **role a tela até o fim**

**Aparece**, embaixo das 60 linhas:

```
  Total: 60 registros
  Por decisao: Manter=15, Manutencao=20, Substituir=25
  Por setor  : Administrativo=5, Almoxarifado=5, Biblioteca=5, CPD=5, ...
```

**Fale:**

> "E aqui a base inteira. Não precisa ler as sessenta linhas — o que importa é o resumo no
> rodapé. Quinze para manter, vinte para manutenção, vinte e cinco para substituir: é
> exatamente a rosca que eu mostrei no slide anterior. E doze setores com cinco
> equipamentos cada, que são os doze vértices do grafo do Vitor."

### MOTION 4 — sair e voltar ao slide

**Digite:** ⏎ · `0` ⏎ · `0` ⏎

**Fale (já voltando para o slide 3 ou direto para a passagem):**

> "Então a base existe, está carregada e o sistema opera em cima dela. A partir daqui cada
> um dos meus colegas entra num módulo diferente desse mesmo menu."

E emenda na **passagem para o Luighy** que já está no roteiro acima.

## Dicas de gravação do terminal

- Digite **devagar e sem errar**. Comando errado em vídeo obriga a cortar.
- Se quiser garantia total, treine a sequência duas vezes antes de gravar: são só 8 teclas.
- Na MOTION 3, a tabela de 60 linhas rola rápido demais. **Role de volta** devagar até o
  rodapé, ou dê um `clear` e vá direto ao ponto se a rolagem ficar feia.
- Grave o terminal em tela cheia. Alternar entre slide e terminal fica melhor se os dois
  estiverem em tela cheia, com um corte seco na edição.
- Não tente mostrar os outros módulos: eles são dos seus colegas. Se você mostrar o ID3,
  rouba o bloco do Luighy.

## Divisão das demonstrações entre vocês

| Quem | Módulo no menu | O que mostrar |
|---|---|---|
| **Arthur** | 1 — Base de dados | consulta por setor e resumo dos 60 registros |
| Luighy | 2 — Classificação | opção 1 (entropia e ganho) e opção 3 (a árvore) |
| Vitor | 3 — Busca em grafos | opção 5 (comparar BFS, DFS e Dijkstra de uma vez) |
| Pablo | 4 — Ordenação | opção 4 (experimento de 100 a 10.000 registros) |

## Aviso de tempo

A fala dos slides tem 3 min 55 s e a demonstração acrescenta ~50 s: dá **4 min 45 s**. Se o
grupo tem 15 minutos no total, isso estoura o seu quarto. Aplique os três cortes da seção
"Se precisar encurtar" — com eles você fica em **4 min 05 s**, que é aceitável para quem abre.
