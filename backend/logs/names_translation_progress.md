# Progresso da tradução de nomes (monsters_bank.json)

Arquivo de retomada — qualquer sessão futura deve ler isto antes de continuar,
pra saber exatamente o que já foi decidido e não reprocessar nada.

## Como funciona

- Cada criatura recebe uma entrada no mapa `name_map` (arquivo
  `backend/data/name_translation_map.json`, `{nome_original: nome_pt}`).
- Depois que TODOS os nomes estiverem decididos, um script mecânico aplica
  o mapa de uma vez: reescreve `name` de cada criatura e reescreve as
  referências dentro de `relations` (que hoje apontam pro nome em inglês)
  usando o mesmo mapa. Isso evita ter que tratar `relations` criatura por
  criatura — é só find-and-replace guiado pelo mapa já decidido.
- Nomes de crossover (Magic: The Gathering, Cultura Pop) mantêm o nome
  próprio intocado; só a parte descritiva em inglês (quando existe) é
  traduzida (ex.: "Golgari Shaman" -> "Xamã Golgari", mas "Niv-Mizzet" fica
  "Niv-Mizzet").

## Ordem de processamento (buckets de `names_audit_log.txt`)

| Bucket | Qtd (linhas) | Únicos | Status |
|---|---|---|---|
| `ingles_vocabulario_simples` | 243 | 162 | **concluído** (Lote 1) |
| `ingles_outro_revisar` | 3990 | ~3828 | **concluído** (Lotes 2+3) |
| `ingles_nome_proprio_dificil` | 111 | 111 | **concluído** (Lote 3) |
| `provavelmente_pt` | 61 | 61 | **concluído** (Lote 3) |

## Glossário compartilhado (termos recorrentes -> tradução padrão)

Preenchido incrementalmente conforme aparecem padrões repetidos, pra manter
consistência entre lotes. Ver `backend/data/names_glossary.json`. Já cobre:
idades de dragão, cores cromáticas, metais (dragões metálicos), subtipos de
gigante, elementais, mortos-vivos comuns, e uma lista de nomes de raça
icônicos mantidos sem tradução (Goblin, Kobold, Orc, Troll, Gnoll, Lich,
Golem, Wyvern, Drake, Berserker — segue o padrão confirmado da tradução
oficial, que mantém "Goblin" sem traduzir).

## Lotes concluídos

### Lote 1 — `ingles_vocabulario_simples` (162 nomes únicos)
Vocabulário clássico de D&D (dragões por idade/cor/metal, subtipos de
gigante, mortos-vivos comuns, humanoides genéricos tipo Guard/Warrior/Scout).
Termos-base confirmados via busca (Wight=Inumano, Wraith=Aparição, cores/
metais de dragão, subtipos de gigante); "Ghast"=Carniçal Voraz é estimativa
não confirmada.

### Lote 2 — tradução mecânica em massa (rodada 3, a pedido do usuário)
`backend/scripts/Processamento/32_traduzir_nomes.py` -- tokeniza cada
nome, traduz palavra por palavra usando `names_glossary.json` (~350
termos ao final, 6 levas de frequência), com regras especiais pra
dragões (idade sempre por último) e reordenação SÓ no caso de 2 tokens
(modificador+base) -- descobri na prática que reordenar com 3+ tokens
vira sopa de letra em frases com "of the" aninhado (ex. "Cradle of the
Storm Scion"), então esses casos mantêm a ordem original em inglês, só
com as palavras traduzidas uma a uma.

Resultado: **1629 de 3833 nomes únicos mudaram** (aplicado a 1906 das
4405 linhas do banco, contando duplicatas). Aplicado de vez em
`monsters_bank.json` por `33_aplicar_traducao_nomes.py`, que também
reescreveu **800 referências dentro de `relations`** que apontavam pro
nome antigo em inglês (senão os links clicáveis do modal quebrariam).
Verificado no navegador: busca, ordenação, e clique em relação
(`Astral Elfo Comandante` -> `Astral Elfo Honor Guarda`) funcionando.

**Os outros ~2204 nomes que não mudaram são, na maioria, nomes próprios
de verdade** (monstros com nome inventado tipo "Aboleth", "Achaierai",
ou personagens únicos tipo "Aerisi Kalinoth") -- não é vocabulário
inglês esquecido, é nome próprio sem tradução natural, igual não se
traduz "Voldemort". Duas exceções que ainda precisam de atenção:
- **~111 personagens com epíteto** ("Alyxian the Absolved", "Amidor the
  Dandelion") -- de propósito NÃO mecanizado ainda, porque vira
  "Nome, o/a Epíteto" com gênero certo, que exige julgamento por nome
  (ver bucket `ingles_nome_proprio_dificil` no `names_audit_log.txt`).
- Nomes de criatura únicos com tradução oficial conhecida que eu não
  apliquei em massa (ex.: Aboleth -> Abolete) -- ficou de fora porque
  precisaria confirmar cada termo individualmente contra o Livro dos
  Monstros oficial, e prioriz ei cobertura de vocabulário comum primeiro.

### Lote 3 — nomes próprios e epítetos via subagente Haiku (concluído)
O usuário rejeitou tradução mecânica por código pra esse bucket ("analisa
cada um... da forma que fez fica estranho"): pediu julgamento por
criatura, mas sem gastar todos os tokens processando tudo no modelo
principal. Solução: delegar em lotes pro `general-purpose` agent rodando
em Haiku (barato, background), cada lote com o prompt completo de
convenções (padrão de dragão, "X the Y" -> "X, o/a Y", loanwords mantidos,
etc. -- repetido em cada chamada porque subagentes não compartilham
contexto) + um JSON de entrada pra ler e um JSON de saída
`{original: traduzido}` pra escrever.

17 lotes (`_agent_batch1.json` .. `_agent_batch17.json` + seus
`_result.json`) cobrindo os ~2160 nomes restantes de
`ingles_outro_revisar`/`ingles_nome_proprio_dificil`/`provavelmente_pt`
que o Lote 2 não tocou. Aplicado em `monsters_bank.json` (nome +
referências em `relations`) com o mesmo guard `if old != new` do Lote 2.
Os `_agent_batch*.json` de entrada foram apagados depois de aplicados;
os `_result.json` podem ter sobrado em `backend/data/`.

Sinal de cobertura: 954 de 4405 nomes no banco final contêm caractere
acentuado em português (confirmado via script, 2026-07-26) -- não é uma
contagem exata de "quantos foram traduzidos" (nem todo nome PT tem
acento, nem todo nome intocado é loanword puro), só uma prova de que o
lote rodou de verdade e não ficou só em inglês sem acento nenhum.

**Com isso, os 4 buckets do `names_audit_log.txt` estão fechados** --
não há próximo lote pendente nesta frente, a menos que o usuário peça
revisão de qualidade num bucket específico.
