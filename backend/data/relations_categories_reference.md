# Categorias de `relations` — correspondência com o resto do banco

`relations` tem ~2600 textos de categoria distintos (fora os que já são nome
exato de outra criatura). Documentando os ~220 que cobrem 76% do volume total
(21268 de 28126 itens), agrupados por o que eles correspondem de verdade no
banco. O objetivo: nenhuma categoria usada no filtro de busca fica "solta" —
ou ela é o mesmo conceito de um `type_base`/`biomes`/`size` já existente
(documentado aqui pra cruzar), ou é uma categoria narrativa reconhecida e
fechada (listada explicitamente, não é bagunça nem typo).

## A) Corresponde a `type_base` — cruzar direto no filtro

| Categoria(s) em relations | `type_base` correspondente |
|---|---|
| Mortos-vivos, Outros Mortos-vivos, Criaturas Não Mortas | Morto-vivo |
| Anjos, Criaturas Celestiais, Criaturas de Luz, Criaturas da Luz, Seres Celestiais, Outros Celestiais, Celestiais, Aliados Celestiais, Deuses Celestiais, Protetores da Luz, Guardiões da Luz, Luz | Celestial |
| Demônios, Outros Demônios, Fiends, Outros Fiends, Corruptores, Outros Diabos, Criaturas do Abismo, Criaturas Infernais, Criaturas do Inferno, Infernais | Corruptor |
| Elementais, Criaturas Elementais, Criaturas Elementares, Elementais do Fogo/Água/Terra/Ar, Elementais de Fogo/Água/Terra, Seres Elementais, Outros Elementais | Elemental |
| Fadas, Outros Fey | Fada |
| Dragões, Outros Dragões, Dragões Metálicos, Dragões Antigos, Dragões de Bronze, Dragões de Ouro, Criaturas Dracônicas | Dragão |
| Gigantes, Outros Gigantes | Gigante |
| Construtos, Outros Construtos | Construto |
| Aberrações, Outros Aberrações, Criaturas Aberrantes | Aberração |
| Plantas | Planta |
| Outros Lodos | Lodo |
| Aberração/Humanoide/etc. + "Outros X" | mesmo `type_base` de quem tem a relation (peer da própria espécie) |

## B) Corresponde a `biomes` — cruzar direto no filtro

| Categoria(s) em relations | `biomes` correspondente |
|---|---|
| Criaturas Aquáticas, Criaturas Marinhas, Criaturas do Mar, Predadores Marinhos, Monstros Marinhos, Criaturas Subaquáticas, Criaturas de Água | Mar Profundo / Subaquático / Água |
| Criaturas do Ar | Nuvens/Céu |
| Criaturas da Floresta, Guardiões da Floresta, Animais da Floresta, Espíritos da Floresta, Criaturas de Floresta | Floresta |
| Criaturas Subterrâneas, Criaturas do Subterrâneo | Subterrâneo |
| Criaturas Urbanas | Urbano |
| Criaturas do Pântano | Pântano |
| Criaturas do Gelo, Criaturas de Gelo | Frio / Ártico |
| Criaturas do Fogo, Criaturas de Fogo | Vulcão/Magma |
| Criaturas do Deserto | Deserto |
| Criaturas da Selva | Selva |
| Criaturas do Plano Material | Plano Material |
| Criaturas Planar | Terras Exteriores |

## C) Corresponde a `size`

| Categoria(s) | `size` |
|---|---|
| Criaturas de Grande Porte, Predadores Maiores, Criaturas Maiores | Grande/Enorme/Imenso |
| Criaturas Pequenas | Miúdo/Pequeno |

## D) Raça/subtipo dentro de Humanoide (narrativo, mais específico que `type_base`)

Humanos, Outros Humanos, Elfos, Outros Elfos, Anões, Goblins, Gnomos, Orcs,
Kobolds, Githyanki, Githzerai — todos são recortes dentro de
`type_base: Humanoide`. Mantidos como estão (mais úteis específicos do que
genéricos), só documentando que a "categoria mãe" é Humanoide.

## E) Profissão/papel social (narrativo, sem campo próprio — categoria fechada, não é erro)

Magos, Outros Magos, Clérigos, Cleriogos(sic — ver nota), Guerreiros,
Paladinos, Necromantes, Druidas, Conjuradores, Outros Conjuradores,
Bandidos, Piratas, Mercenários, Nobres, Cidadãos, Soldados, Comandantes,
Caçadores de Recompensa, Caçadores de Vampiros, Caçadores de Demônios,
Caçadores de Magos, Informantes, Membros da Guilda, Aprendizes, Estudantes,
Alunos.

## F) Relação/papel narrativo (descreve o vínculo em si, complementa o sinal ^/v/!/<>)

Aliados, Aliados Mágicos, Aliados Celestiais, Aliados Psíquicos, Inimigos,
Inimigos Naturais, Inimigos Políticos, Inimigos do Caos, Rivais, Amigos,
Protetores, Protetores da Natureza, Guardiões, Guardiões da Natureza,
Seguidores, Servos, Autoridades, Superiores, Líderes, Líderes Locais,
Comandantes, Comunidade Local, Companheiros, Criadores, Criadores de
Construtos, Defensores, Informantes.

## G) Puramente narrativo, sem correspondência de campo por design

`Aventureiros` (o grupo de jogadores — nunca vai existir "como criatura" no
banco, é conceitual) e o mesmo vale pra: Mortais, Vivos, Monstros,
Exploradores, Guardas, Criaturas Selvagens/Malignas/Corrompidas/do
Mal/do Bem/Neutras/Caóticas, Presas, Invasores, Fantasmas (quando não é
literalmente type_base Morto-vivo), Vampiros (quando genérico, não nome
próprio), Serpentes, Insetos/Insetos Gigantes (recorte de Besta, mais
específico), Animais/Animais Selvagens/Animais de Estimação/Animais de
Carga (recorte de Besta), Divindades/Deuses/Deuses Antigos/Deuses da
Morte/Deuses da Natureza/Deuses Dracônicos, Pactos, Filhotes, Espíritos/
Espíritos da Natureza, Místicos, Deuses Dracônicos, Cultistas, Cultistas do
Dragão, Cultistas do Fogo, Mentes Coletivas.

Essas são um vocabulário fechado e documentado — não apontam pra um campo
estruturado, mas também não são lixo/typo: são o jeito de descrever "esta
criatura se relaciona com [conceito narrativo]" quando não existe (e não
faz sentido existir) uma tag equivalente em type_base/biomes/size.

## Cauda longa (categorias com 1-2 aparições)

~1200 textos aparecem só 1x — geralmente detalhe de lore de uma criatura só
(ex.: `Servos de Imix`, `Titã/Força da Natureza`). Não foram forçados pra
categoria nenhuma das acima porque são intencionalmente específicos, não
erro de digitação. Se algum soar estranho na revisão, é candidato a virar
vínculo por nome de criatura (seção A do `relations_legend.md`) em vez de
categoria — mas isso exigiria checar cada um individualmente.
