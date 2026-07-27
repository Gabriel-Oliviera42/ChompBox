# Como o Chompbox foi feito

Um devlog meio pessoal sobre o processo de construir o Chompbox — um montador de
encontros de D&D 5e, livre, inspirado no [Kobold Fight Club](https://koboldplus.club).
Não é documentação técnica (isso tá espalhado pelo código), é mais um "por que
eu fiz do jeito que fiz" de cada parte que mais me deu trabalho.

## Por que fazer isso

Eu uso o Kobold Fight Club direto pra montar encontro de mesa, mas sempre quis
uma versão minha — com a lógica de geração automática que eu queria (não só
sortear aleatório), com filtros do jeito que eu acho mais rápido de usar, e
sem depender de site de terceiro pra uma coisa que eu mexo toda semana. Deu
pra aprender ao longo do caminho também: banco de dados grande de verdade,
frontend com bastante estado pra sincronizar, e a parte mais chata de todas —
organizar dado que não nasceu organizado.

## O banco de dados: a parte que mais deu trabalho

4405 criaturas, cada uma com um monte de campo — CR, HP, tamanho, alinhamento,
tipo, papel tático, bioma, senciência, e por aí vai. O problema nunca foi
pouco dado, foi dado inconsistente: a mesma ideia escrita de umas 5 formas
diferentes espalhadas pelo banco.

Passei por cada campo um por um. `hit_points` tinha mais de 900 criaturas com
a fórmula de dado certa mas o número final errado — recalculei tudo a partir
do dado, que é a fonte da verdade em D&D. Sobraram uns 200 casos sem fórmula
nenhuma ("Desconhecido"), que resolvi calibrando uma fórmula própria (dado por
tamanho + mediana de HP por CR) usando as *outras* 4199 criaturas do próprio
banco como referência, e validei contra um monstro oficial conhecido (Bearded
Devil) até bater exato.

`type_base` foi de 30 valores pra 17 (juntando sinônimo tipo Fiend/Diabo/
Demônio → Corruptor). `biomes` de 86 pra 71. `roles` e `identity` tinham
"vazamento" — tag de um campo aparecendo dentro do outro — que resolvi caso a
caso, sem automatizar às cegas, porque automatizar esse tipo de mistura
sempre acerta demais e erra o resto.

Separei `system`/`source` também: originalmente era um campo só, meio
confuso, misturando "é D&D 5e" com "de que sourcebook veio". Encontrei dois
crossover de verdade escondidos no meio de "sistema próprio" — Magic: The
Gathering (uns 50 bichos de Plane Shift/Strixhaven) e até um Demogorgon de
Stranger Things, diferente do demônio D&D homônimo.

O campo que mais gostei de inventar foi o `relations` — cada criatura ganhou
uma lista de vínculos com sinal (`!` inimigo, `v` domina, `^` serve, `<>`
neutro/complexo) apontando pra outra criatura ou categoria. Isso é o que
depois virou a lógica do gerador de "chefe com lacaios" (mais disso lá
embaixo). Definir a legenda foi rápido; preencher 4405 criaturas com vínculo
de verdade (e não just chutar) foi o trabalho grande — passei por padrão de
nome ("X of Y"), grupos desenhados junto (tipo Comandante/Guerreiro/Guarda
Astral), e categoria narrativa mapeada pra tag real do banco quando não tinha
outra criatura específica pra apontar.

### Os nomes

Essa foi a parte mais devagar de propósito. Boa parte dos ~4000 nomes em
inglês eram vocabulário reconhecível (idade/cor de dragão, "Guard"/"Warrior"
genérico) — dava pra montar um glossário e traduzir em lote. Tentei isso
primeiro, mecanicamente por código: ficou estranho. Reordenar palavra
automaticamente quebra em frase com "of the" aninhado, e não dá pra
adivinhar gênero certo em português só olhando a palavra em inglês.
Depois percebi que boa parte do resto eram nomes próprios de fantasia mesmo
(tipo "Aboleth", "Aerisi Kalinoth") — não tem o que traduzir, é nome próprio,
igual não se traduz "Voldemort".

No final decidi revisar nome por nome em vez de confiar só em regra
mecânica, processando em lotes pra não estourar o orçamento de uma vez só.
Foi bem mais lento que rodar um script, mas o resultado ficou muito mais
natural — "Dragão Vermelho Jovem" em vez de word salad.

## A logo e o mímico

Queria um mascote, não só um nome bonito. Escolhi um mímico (baú de tesouro
com dentes) porque combina com o tema e dá pra fazer coisa divertida com
ele — morder, olhar pro cursor, essas coisas.

Começou num rascunho no Canva, exportado como SVG em peças separadas
(mandíbula de cima, mandíbula de baixo, olhos) pra eu poder reorganizar sem
redesenhar do zero. Esse primeiro SVG virou o ícone junto do nome "CHOMPBOX"
na fonte Mestizo — o próprio "O" de "CHOMP" é o mímico.

Depois troquei pra imagens reais (PNG) exportadas do design final, com as
duas mandíbulas e a sombra como camadas separadas, montadas em React com a
proporção de cada uma calculada pra não esticar em nenhum tamanho. Sete
olhos no total (3 em cima, 4 embaixo) com pupila seguindo o mouse. A pupila
segue sem throttle — a árvore de componentes é pequena o bastante pra não
pesar.

A mordida é toda CSS (`@keyframes`), disparada de dois jeitos: no hover
(pra quando o mímico tá dentro de um botão interativo) e sozinha, via JS
ligando/desligando uma classe em intervalo aleatório (pro estado vazio, onde
não tem mouse em cima). A mandíbula de baixo fica quase parada — só a de
cima desce bastante — porque se as duas se mexessem igual parecia o bicho
inteiro flutuando, não mordendo. Os olhos piscam em onda (delay diferente
por olho) em vez de todos juntos, e os dois de fora "cerram" quando o mouse
passa por cima, com um corte diagonal que lembra sobrancelha franzida em vez
de olho de sono.

Foi bastante ajuste fino de pixel — a sombra ficava clara demais no modo
escuro, os olhos esticavam se eu usasse % em vez de px pro tamanho, o fundo
rosa da boca precisou de outra técnica de animação (transform em vez de
top/height) porque a primeira versão travava a pupila enquanto animava.
Nada disso é complicado individualmente, só precisou de muita olhada no
navegador comparando antes/depois.

## Os tamanhos (Miúdo a Gargantuesco)

Pro filtro de Tamanho eu queria uma barra visual, tipo gráfico de silhuetas
crescendo, em vez de só botão de texto. O truque foi medir tudo pixel a
pixel numa única imagem de referência que eu mesmo desenhei (uma criatura de
cada tamanho, cor sólida, todas no mesmo espaço de coordenadas) e recortar
cada silhueta pelo próprio bounding box medido nessa imagem.

Isso importa de verdade pro Enorme e o Gargantuesco (Imenso), que se
encostam de propósito — o pescoço do bicho gigante passa atrás do Enorme.
Numa tentativa anterior eu tinha usado uns assets de detalhe que vieram de
outro recorte, e mesmo com os bounding boxes batendo matematicamente, as
formas não se tocavam de verdade (fontes de recorte diferentes, margem
interna diferente) — sobrava um vão visível. Usar as seis peças recortadas
da MESMA imagem de referência resolveu isso de vez: onde a referência mostra
contato, o filtro também mostra.

O contorno de cada silhueta também foi resolvido na unha: como o ícone é só
uma máscara (mask-image + cor atual), um `border` normal desenha um
retângulo em volta da caixa, não contorna a forma irregular. A solução foi
renderizar uma segunda cópia da mesma silhueta atrás, um pouco deslocada em
8 direções, numa cor fixa — um "dilate" manual sem depender de nenhum filtro
SVG.

## Filtros e o gerador de encontro

O resto dos filtros segue o padrão do Kobold Fight Club que eu queria imitar
de propósito: CR e HP em barra de duas alças (arrastável, sincronizada com
os selects), Alinhamento como grade de ícones 3x3 com atalho de linha/coluna/
diagonal (clicar no ícone de "Leal" liga as três combinações daquela coluna
de uma vez). Nada disso é hardcoded — as opções vêm todas do próprio banco
(`/api/meta`), então se um dia eu adicionar uma criatura com um tipo novo,
o filtro já aparece sozinho.

O gerador de encontro automático foi a parte que mais gostei de pensar a
lógica. Além dos templates óbvios (chefe único, dupla, trio, horda), tem um
de "chefe com lacaios" que usa o campo `relations` que eu inventei lá em
cima: escolhe um chefe, depois prioriza quem tem vínculo de verdade com ele
(chefe domina o tipo do lacaio, ou o lacaio serve o chefe/categoria dele).
Bota um Dragão Vermelho de chefe e ele prefere puxar Kobolds como lacaio, não
uma mistura aleatória sem tema — mas se o banco não documentou nenhum
vínculo específico pra aquele chefe, cai pro sorteio normal sem travar.

Também tem uma opção de "qualidade de itens mágicos" por grupo (Escassos/
Padrão/Abundantes) que ajusta o orçamento de XP pra cima ou pra baixo — não é
regra oficial do livro, é uma customização que fez sentido pra refletir
grupos que jogam com mais ou menos itens mágicos do que o esperado pro
nível deles.

## Stack

Frontend em React + Vite + Tailwind + Zustand (estado global simples, sem
Redux). Backend em Python puro (FastAPI) rodando como função serverless na
Vercel, servindo o banco inteiro em memória (sem banco de dados de verdade —
não precisa, é só leitura). Ícones do `lucide-react`, fonte da logo
(Mestizo) via CDN.

## O que ainda falta

Mensagens de curiosidade/piada do mímico no estado vazio: hoje tem só 8,
quero chegar em umas 15 curadas com calma. Fora isso, é ir usando em mesa de
verdade e ajustando o que incomodar.
