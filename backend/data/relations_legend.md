# Legenda do campo `relations`

Cada item de `relations` segue o formato `"<sinal> <alvo>"`, onde `<alvo>` é
uma categoria (ex.: `Aventureiros`, `Mortos-vivos`) **ou** o nome exato de
outra criatura presente no banco (ex.: `Demogorgon`), para permitir navegação
cruzada na busca do site.

## Sinais

| Sinal | Significado | Direção |
|---|---|---|
| `!` | **Inimigo.** Hostilidade direta, luta quando encontra. | — |
| `v` | **Domina.** Esta criatura tem o alvo como subordinado, seguidor, presa ou adorador. | esta criatura está *acima* do alvo |
| `^` | **Serve.** Esta criatura obedece, responde a, foi criada por, ou venera o alvo. | esta criatura está *abaixo* do alvo |
| `<>` | **Neutro/complexo.** Nem claramente aliado nem inimigo — inclui alianças de conveniência, parentesco de espécie sem hierarquia, ou relação situacional. | — |

`^` e `v` são o mesmo tipo de vínculo visto de dois lados: se A tem
`v Nome-de-B`, o esperado é que B tenha `^ Nome-de-A` (e vice-versa).

## Origem das categorias

As categorias (ex.: `Aventureiros`, `Cultistas`, `Criaturas Celestiais`,
`Mortos-vivos`) já existiam no banco antes desta padronização — foram
mantidas como estão (vocabulário orgânico já em uso), só corrigidos
typos/variações óbvias.

## Vínculos com nome de criatura

Quando um grupo de criaturas forma um conjunto pequeno e claramente desenhado
junto (ex.: `Astral Elf Commander` / `Astral Elf Honor Guard` / `Astral Elf
Star Priest` / `Astral Elf Warrior`, todas do mesmo suplemento), a hierarquia
entre elas é expressa com o nome exato uma da outra, usando `identity`
(Chefe > Subchefe > Brutamontes/Líder > Lacaio > Não-combatente) para decidir
a direção do `^`/`v`.

Espécies genéricas muito grandes e espalhadas por várias fontes/aventuras
diferentes (ex.: Drow, Goblin, Orc — dezenas de aparições em contextos sem
ligação entre si) **não** são tratadas como uma família única — não existe
"o Drow chefe de todos os Drow" no banco. Essas seguem por categoria.
