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
