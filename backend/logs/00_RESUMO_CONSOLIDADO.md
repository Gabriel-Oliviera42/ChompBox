# Resumo consolidado — padronização do banco de criaturas

Arquivo de trabalho: `backend/data/monsters_bank.json` (4405 criaturas)
Todos os logs detalhados por etapa continuam em `backend/logs/*.txt` — este
arquivo só reúne os números finais de cada um pra não precisar abrir 15
arquivos separados.

---

## 1. hit_points

- Formato alvo: `["N", "(NdX + Y)"]`.
- **904 criaturas** tinham a fórmula de dado certa mas o número de HP errado
  (achado: `"10"` era valor de preenchimento incorreto em 602 casos) →
  recalculado a partir do dado, que é a fonte da verdade em D&D 5e.
- **204 criaturas** sem dado aproveitável ("Desconhecido") foram resolvidas
  individualmente: calibrei uma fórmula (dado por tamanho + mediana de HP
  por CR + modificador por dado) usando os **4199 registros que já tinham
  HP real neste banco** como referência — não importei número "oficial" de
  fora, porque CR/type/size já validados aqui podem não bater com a versão
  publicada do monstro. Validado contra Bearded Devil (52 HP / 8d8+16
  oficial) — a fórmula calibrada bateu exatamente.
- **Mechanical Bird** resolvido individualmente pra um valor real (não tinha
  regra especial de verdade por trás do "Especial").
- **3 casos mantidos intactos de propósito** (não são erro, são mecânica
  real): Steel Defender x2 (HP escala com nível de Artífice — regra oficial
  de D&D 5e) e Meeseeks ("imune a dano" já é uma regra coerente).
- **HP numérico hoje: 4402 de 4405.**
- Logs: `hit_points_audit.txt`, `hit_points_normalization_log.txt`,
  `hp_desconhecido_resolvido_log.txt`

## 2. armor_class / challenge_rating

- Já estavam 100% no padrão (herança das correções manuais anteriores). Sem
  ações necessárias.

## 3. rpg_system → system + source (campo novo)

- `D&D` e `D&D 5e` unificados em `system: "D&D 5e"`.
- ~18 códigos que eram sourcebook/aventura (`ToA`, `KftGV`, os "Plane Shift"
  de Magic, etc.) viraram `source`, preservando a informação para
  diferenciar criaturas de mesmo nome e origem diferente (ex.: Demogorgon
  D&D vs. Demogorgon Stranger Things).
- Distribuição final: `D&D 5e` 3592 | `Outro/Sistema Próprio` 808 |
  `Tormenta20` 5. **130 criaturas** têm `source` preenchido.
- Log: `system_source_split_log.txt`

## 4. biomes

- De 86 para **71 bases únicas**. Fusões confirmadas por evidência (ex.:
  `Frio`/`Gelo` usados nas mesmas criaturas de gelo, `Cemitério`→`Cemitério/
  Tumba` como no seu exemplo original).
- Log: `biomes_normalization_log.txt`

## 5. roles / sapience / niche_and_community / identity

- `sapience`: já estava perfeito (8 categorias), nenhuma mudança.
- `roles`: **24 bases**, domínio 100% fechado. Os 10 (+5 achados depois:
  "Morto-vivo" também era vazamento) casos de contaminação cruzada foram
  revisados um a um (CR, outros roles, niche) e reclassificados dentro do
  domínio — nenhum ficou pendente.
- `niche_and_community`: de 46 para **45 bases** (só 1 fusão óbvia,
  já estava bem cuidado).
- `identity`: **10 bases**, domínio 100% fechado. Os 49 casos de
  contaminação cruzada revisados individualmente e reclassificados.
- Logs: `roles_normalization_log.txt`, `roles_normalization_fase2_log.txt`,
  `niche_and_community_normalization_log.txt`, `identity_normalization_log.txt`,
  `identity_roles_contaminados_resolvido_log.txt`,
  `roles_morto_vivo_residual_log.txt`

## 6. type_base

- De 30 para **17 bases**, zero pendências. Unificado `Fiend`/`Diabo`/
  `Demônio`→`Corruptor`, `Fey`→`Fada`, `Ooze`→`Lodo`, typo `Monstrosidade`→
  `Monstruosidade`, e resolvido os 19 casos ambíguos (`Insetoide`→`Besta`,
  `Reptiliano`→`Besta`/`Monstruosidade` conforme o caso).
- Logs: `type_base_normalization_log.txt`, `type_base_ambiguos_log.txt`

## 7. Nomes

- Só auditoria, tradução não iniciada (decisão explícita — tradução de
  fantasia em massa exige reordenar palavras e julgar caso a caso, não é
  troca de dicionário; risco de estragar dado bom).
- **44 nomes** já têm caractere português. O resto é inglês.
- Achado: vocabulário concentrado (3738 palavras distintas, mas as ~150 mais
  comuns cobrem a maioria das aparições) → tradução em massa é viável com
  um glossário de ~300-500 termos, quando você quiser encarar em lotes.
- **111 nomes** no padrão "X the Y" (personagem único, ex. `Xazax the
  Eyemonger`) precisam de olhar individual — não são tradução mecânica.
- Log: `names_audit_log.txt`

## 8. relations

- Sinais definidos e documentados em `backend/data/relations_legend.md`:
  `!` inimigo | `v` domina/subordinado-ou-presa | `^` serve/obedece |
  `<>` neutro/ambíguo.
- **4405/4405 criaturas com relations, 0 vazias.**
- **29467 itens** no total, **1341 apontam pro nome exato de outra criatura
  do banco** (antes eram 785, todos pré-existentes — ou seja, mais de 550
  vínculos novos por nome real).
- Método: (1) padrão "X of Y" onde Y é outra criatura do banco — 16 vínculos
  verificados um a um; (2) conjuntos pequenos desenhados juntos (ex. Astral
  Elf Commander/Warrior/Guard) usando `identity` pra achar hierarquia; (3)
  correção de 44 falsos positivos (grupos tipo "Cultist of X" onde X varia
  por membro — não é família, são cultos de deuses diferentes); (4)
  fallback por categoria pra quem sobrou sem nada.
- Categorias de texto (ex. `Mortos-vivos`, `Anjos`, `Criaturas do Pântano`)
  mapeadas contra `type_base`/`biomes`/`size` reais do banco — documentado em
  `relations_categories_reference.md`, cobre 76% do volume total de itens.
  O resto (~24%, majoritariamente categorias narrativas fechadas tipo
  `Aventureiros`/`Cultistas`, ou flavor text de 1-2 usos) também está
  documentado lá, categorizado por tipo.
- Logs: `relations_generation_log.txt`,
  `relations_correcao_falsos_positivos_log.txt`, `relations_residuais_log.txt`

## 9. Documentação de referência (nova)

- `backend/data/standard_tags_reference.md` — todo valor canônico de
  `system`, `type_base`, `identity`, `sapience`, `roles`,
  `niche_and_community` e `biomes`, com contagem de uso.
- `backend/data/relations_categories_reference.md` — correspondência das
  categorias de `relations` com `type_base`/`biomes`/`size` reais.
- `backend/data/relations_legend.md` — legenda dos 4 sinais.

## 10. Rodada 2 — refinamentos pedidos depois da primeira entrega

**`system` revisado.** Investiguei a fundo os 808 "Outro/Sistema Próprio" +
5 "Tormenta20" atrás de sistema de regras realmente diferente (pediu
Cyberpunk, Call of Cthulhu como exemplo) — não existe nada assim no banco,
é tudo D&D 5e por baixo (incluindo cenários oficiais: Spelljammer, Eberron,
Kara-Tur). Achei sim dois crossovers reais: **Magic: The Gathering** (50
criaturas — Plane Shift/Strixhaven, planos como Zendikar/Amonkhet, guildas
de Ravnica, Eldrazi) e **Stranger Things** (3 — o "Demogorgon" da série,
diferente do demônio D&D de mesmo nome, resolvendo o caso de ambiguidade que
você tinha mencionado no início). "Tormenta20" não batia com o conteúdo das
5 criaturas — reclassificadas pra D&D 5e. `system` agora: D&D 5e (4352),
Magic: The Gathering (50), Stranger Things (3). Log: `system_revisao_log.txt`

**"Desconhecido" varrido em todos os campos**, não só hit_points: achei mais
20 casos de HP com número certo mas fórmula de dado faltando (resolvidos
com a mesma calibração), e 4 criaturas com `type_base`/`sapience`/`niche`
"Desconhecido" (2 humanoides únicos → Humanoide; 2 bichos de estimação
Miúdo+Irracional → Besta). Logs: `hp_dado_faltante_log.txt`,
`type_base_desconhecido_log.txt`

**`niche_and_community` revisado a fundo.** Olhei toda categoria com 1-3
usos junto das criaturas por trás. 8 ajustes reais (contaminação de campo,
grafia inconsistente entre criaturas irmãs, sinônimo duplicado — ver seção
acima). O resto das categorias raras é flavor específico legítimo, confirmado
criatura por criatura, não sobrou lixo. Log: `niche_revisao_log.txt`

**Cobertura de `biomes` planares corrigida.** O problema não era a
categoria (`Plano Elemental do Ar` etc. fazem sentido) — era que as
criaturas nativas desses planos só tinham a localização de encontro no
mundo material marcada. Adicionei o plano de origem pra elementais/gênios/
demônios/diabos confirmados um a um (247 adições). `Abismo` foi de 2 para
133 usos, `Inferno` de 58 para 124, os 4 planos elementais de 1 cada para
9-23. `Monte Celestia`/`Elísio`/`Hades` ficaram de fora — não tem
mapeamento confiável por alinhamento como abismo/inferno tinham, precisa de
olho caso a caso. Log: `biomes_planares_expandido_log.txt`

---

## Itens em aberto (não automatizáveis com segurança — julgamento humano)

| Item | Quantidade | Onde está documentado |
|---|---|---|
| Nomes próprios únicos (tipo "X the Y") | 111 criaturas | `names_audit_log.txt` |
| Tradução em massa de nomes (glossário) | ~4000 criaturas | `names_audit_log.txt` |
| Sinônimos dentro da cauda longa de categorias de `relations` (1-2 usos cada) | ~1200 textos | `relations_categories_reference.md` |
| `Monte Celestia`/`Elísio`/`Hades` sub-representados em `biomes` | ~35 criaturas celestiais Leal e Bom | `standard_tags_reference.md` |

`identity`, `roles` contaminados, `system`, `niche_and_community` e
cobertura de `biomes` planares: **resolvidos**, não estão mais nesta lista.

## Arquivos de dados (estado atual)

- **Ativo:** `backend/data/monsters_bank.json` (usar este)
- **Suporte:** `backend/data/casos_complexos.json`, `relations_legend.md`,
  `standard_tags_reference.md`, `relations_categories_reference.md`
- **Arquivo morto (não usar):** `backend/data/_archive/*`
- **Fonte bruta original:** `backend/data/database-criaturas.jsonl`
