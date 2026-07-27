# Tags padrão do banco (`monsters_bank.json`)

Lista de todo valor canônico usado hoje em cada campo, com quantas criaturas
usam cada um. Serve pra saber o domínio fechado de cada filtro na hora de
montar a busca do site.

## Sufixos de intensidade

Os campos `biomes`, `roles`, `sapience`, `niche_and_community` e `identity`
usam um sufixo opcional depois da tag base:

| Sufixo | Significado |
|---|---|
| (nenhum) | intensidade padrão/normal |
| `+` | intensidade alta |
| `++` | intensidade muito alta |
| `-` | intensidade baixa |
| `*` | variante especial (só usado em `identity` e raramente em `roles`) |

Ex.: `Floresta`, `Floresta+`, `Floresta++`, `Floresta-` são a mesma tag de
bioma em 4 intensidades — o filtro de busca deve agrupar todas sob "Floresta"
e opcionalmente deixar a intensidade como refinamento.

---

## system (4 valores — revisado, com reversão parcial da rodada 2)

| Valor | Criaturas |
|---|---|
| D&D 5e | 3554 |
| Homebrew/Terceiros | 798 |
| Magic: The Gathering | 50 |
| Cultura Pop (Cinema/TV) | 3 |

Investiguei a fundo os antigos "Outro/Sistema Próprio" (808) e "Tormenta20"
(5) procurando sistema de regras realmente diferente (Cyberpunk, Call of
Cthulhu etc.) — não existe nenhum no banco, é tudo D&D 5e por baixo
(inclusive os cenários oficiais: Spelljammer, Eberron, Kara-Tur, Ravenloft).
O que existe de verdade fora do D&D "puro" são dois bolsões de crossover
oficial: Magic: The Gathering (Plane Shift/Strixhaven — planos, Eldrazi,
guildas de Ravnica) e o antigo "Stranger Things", renomeado pra **Cultura
Pop (Cinema/TV)** (o "Demogorgon" da série, um monstro diferente do
demônio D&D de mesmo nome — resolvido, ver `system_revisao_log.txt`).
"Tormenta20" não batia com o conteúdo das 5 criaturas que tinham esse
rótulo — reclassificadas pra D&D 5e.

**Revertido a pedido do usuário** (rodada 3): a fusão "Outro/Sistema
Próprio → D&D 5e" da rodada 2 achatou uma distinção que fazia sentido
manter — origem oficial vs. homebrew/terceiros — reduzindo `system` a
quase uma constante (só 3 valores, 4352 numa única categoria). O valor
bruto original ("Outro/Sistema Próprio") ainda existia intacto no arquivo
fonte (`database-criaturas.jsonl`), então recuperei a distinção cruzando
por registro (nome + CR + tipo + alinhamento, já que ~40 nomes duplicados
têm uma versão oficial E uma homebrew). Ver
`backend/logs/reverter_homebrew_system_log.txt` para o log completo,
incluindo os ~13 casos onde normalizações anteriores apagaram a única
diferença de campo entre as duas versões (resolvidos por escolha
arbitrária mas com contagem correta, documentados no log).

`source` é campo livre (código de sourcebook/aventura, ex. `ToA`, `KftGV`) —
preenchido em 130 criaturas, não tem domínio fechado.

## type_base (17 valores)

Humanoide (1458), Besta (410), Monstruosidade (385), Morto-vivo (313),
Construto (310), Corruptor (305), Aberração (228), Dragão (219), Gigante
(159), Fada (143), Elemental (141), Humanoide Monstruoso (99), Planta (99),
Celestial (87), Lodo (38), Entidade Abstrata (8), Desconhecido (4)

## identity (10 valores — domínio fechado, 100% das criaturas encaixadas)

Lacaio (~2440), Chefe (~980), Não-combatente (~360), Subchefe (~300),
Brutamontes (~120), Líder (51), Familiar/Mascote (45), Enxame (42),
Armadilha/Perigo (19), Montaria/Besta de Carga (18)

As 49 criaturas que antes tinham valor de outro campo vazado em `identity`
foram revisadas uma a uma (CR, roles, niche) e reclassificadas dentro deste
domínio — ver `identity_roles_contaminados_resolvido_log.txt`.

## sapience (8 valores)

Senciente (2424), Irracional (881), Instintivo (876), Semi-senciente (229),
Onisciente/Cósmico (52), Inteligência de Colmeia (8), Inteligência Artificial
(6), Desconhecido (2)

## roles (24 valores — domínio fechado, 100% das criaturas encaixadas)

Controlador, Suporte, Brutamontes, Tanque, Escaramuçador, Artilharia,
Conjurador, Utilitário, Emboscador, Predador, Enxame, Lacaio, Líder,
Armadilha/Perigo, Atirador, Não-combatente, Predador Ápice, Solitário,
Praga/Verme, Familiar/Mascote, Explorador, Montaria/Besta de Carga,
Conjurador Inato, Horda/Enxame

As 10 (+5 achados na auditoria final: "Morto-vivo" também era contaminação,
não papel tático) criaturas com valor de outro campo vazado em `roles`
foram revisadas e reclassificadas — ver
`identity_roles_contaminados_resolvido_log.txt` e
`roles_morto_vivo_residual_log.txt`.

## niche_and_community (39 valores — revisado a fundo)

Solitário (2162), Territorial (2008), Predador Ápice (1217), Social/Matilha
(1072), Urbano/Doméstico (548), Guardião de Local (461), Onívoro (316),
Horda/Enxame (230), Nômade (129), Carnívoro (96), Necrófago (82), Divindade
Local (80), Herbívoro (72), Criatura Planar (64), Predador (60), Praga/Verme
(33), Cultista (15), Conjurador (11), Parasita (8), Corrompido/Mutante (7),
Simbionte (6), Acompanhante (3), Servos de Vampiros (3), Líder (3), Estudante
(2), Sociável (2), Servos de Imix (2), Artífice (2), Mascote (2), Líder de
Bando (2), Corrompido/Arruinado (2), Caçador de Monstros (1), Observador (1),
Espião (1), Caçador (1), Guia (1), Servente (1), Titã/Força da Natureza (1),
Montaria/Besta de Carga (1)

Revisão: removida contaminação de `type_base` (`Elemental` no Fire
Elemental), padronizado `Serviço para Vampiros`→`Servos de Vampiros` (mesmo
padrão de `Servos de Imix`), fundido `Inventor`→`Artífice`,
`Culto`→`Cultista`, `Companheiro`→`Acompanhante` (sinônimos), alinhado
`Montaria`→`Montaria/Besta de Carga` (mesmo termo de identity/roles). Ver
`niche_revisao_log.txt`. O resto das categorias raras (1-3 usos) foi
conferido criatura por criatura — são flavor específico legítimo (ex.
`Servos de Imix` só faz sentido pros firenewts que servem Imix mesmo).

## biomes (30 valores — consolidado, mínimo de ~25 usos por valor)

Floresta (2174), Urbano (2081), Masmorra (1566), Terras Ermas (890),
Subterrâneo (749), Ruínas (657), Montanha (608), Selva (562),
Cemitério/Tumba (525), Deserto (425), Pântano (379), Cavernas de Cristal
(288), Qualquer (265), Mar Profundo (241), Planície (195), Subaquático
(185), Costa (173), Savana (149), Abismo (133), Inferno (124), Ártico
(85), Terras Exteriores (74), Vulcão/Magma (67), Esgotos (63),
Nuvens/Céu (63), Plano Material (53), Plano Elemental (52), Cavernas
(45), Colina (42), Outros Planos (38)

**Consolidação (rodada 3, a pedido do usuário):** dos 71 valores originais,
43 tinham menos de ~25 usos (a maioria 1-7) — inclusive vários criados na
rodada anterior de cobertura planar (`Plano Elemental do Fogo/da Terra/da
Água/do Ar`, cada um isolado com 9-23 usos). Fundidos por proximidade
temática real, não só pra bater número:

- **Plano Elemental** (52) = os 4 planos elementais + Plano Elemental da
  Luz, unificados — perde a distinção de qual elemento específico, mas
  nenhum deles sozinho chegava a 25.
- **Outros Planos** (38) = Espaço/Espaço Selvagem, Plano Astral, Anomalia
  Planar, Faéria/Agrestia das Fadas, Horror Cósmico, Conto de Fadas —
  categorias de "plano distante/exótico" pequenas demais individualmente.
- **Urbano** absorveu Submundo/Criminal, Tecnológico, Arena, Escola,
  Biblioteca, Suburbano, Familiar, Construído, Jardins — todos contextos
  urbanos/institucionais.
- **Terras Exteriores** absorveu Celestial, Monte Celestia, Hades, Elísio
  (planos superiores/inferiores raros — resolve o "fica pra próxima
  rodada" da versão anterior deste documento).
- **Ártico** absorveu Frio e Tundra; **Subaquático** absorveu Água, Rios,
  Lagos, Recife de Coral; **Planície** absorveu Fazenda, Rural, Campo;
  **Cemitério/Tumba** absorveu Horror Gótico e Pendor das Sombras;
  **Nuvens/Céu** absorveu Tempestade e Ilhas Flutuantes; **Pântano**
  absorveu Charco (sinônimo); **Mar Profundo** absorveu Navio/Náutico;
  **Subterrâneo** absorveu Floresta de Cogumelos; **Masmorra** absorveu
  Labirinto; **Terras Ermas** absorveu Campo de Batalha; **Qualquer**
  absorveu Mundano/Natural.

Ver `backend/logs/biomas_consolidacao_log.txt` pra contagem completa
antes/depois de cada fusão.

## relations

Ver `relations_categories_reference.md` (gerado à parte, junto com a
correspondência de cada categoria a um `type_base`/`biomes` real do banco).
