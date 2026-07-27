# Mímico Chompbox — como está montado

Documentação de referência pra continuar mexendo nisso mais pra frente, ou
pra extrair só o mímico/logo pra um portfólio separado. O código vive no
projeto do site (`frontend/`), os assets originais e as fotos de conferência
ficam aqui nesta pasta.

## Estado atual (2026)

- **Logo "CHOMPBOX"** (mímico no lugar do primeiro "O"): tamanho e
  espaçamento **finalizados** — não mexer mais sem pedido explícito.
- **Mímico grande** da tela "Nenhuma criatura adicionada ainda." (dentro do
  encontro): ainda em aberto, vamos continuar ajustando esse.

## Peças (2 arquivos de código + 1 CSS)

| Arquivo | Papel |
|---|---|
| `frontend/src/components/layout/Logo.jsx` | O mímico em si (`ChompboxMark`): monta as duas mandíbulas, a sombra, o fundo da boca e os 7 olhos a partir dos PNGs. Também exporta `mimicWidthForHeight(size)`, a fórmula de proporção real (largura a partir da altura desejada) — qualquer lugar que precise reservar espaço pro mímico deve usar essa função, não uma proporção aproximada (foi bug real: ver "Erros que já caçamos" abaixo). |
| `frontend/src/components/layout/MimicEye.jsx` | Um olho: esclera (`Olho.png`) + pupila (`Pupila.png`, segue o mouse) + pálpebra (`div` colorido animado por CSS). |
| `frontend/src/components/layout/ChompboxLogo.jsx` | A palavra "CHOMPBOX" completa na fonte Mestizo, com `ChompboxMark` no lugar do primeiro "O". Essa é a versão pequena, usada no header (`Header.jsx`). |
| `frontend/src/index.css` (seção "Mímico Chompbox...") | Todas as `@keyframes`: mordida (`chompbox-bite-top/bottom`), fundo da boca encolhendo (`chompbox-bite-mouth`), piscar em onda (`chompbox-blink`), e o "cerrar de olhos" com raiva no hover (`chompbox-eye-squint-hold-left/right`). |

### Onde é usado

- **Header** (`Header.jsx` → `ChompboxLogo.jsx`): a wordmark pequena,
  `fontSize=30` por padrão, mímico com `markHeight = boxSize * 0.95` (~26px
  de largura renderizada).
- **Tela de encontro vazio** (`EncounterPanel.jsx`): `ChompboxMark` usado
  direto, `size={170}`, sem estar dentro da wordmark — é o que ainda vamos
  mexer.

## Assets

### Fonte de verdade (Canva) — `design/logo/pet mimico/`

Os PNGs exportados do Canva pela Gabriel. **Vieram com fundo branco opaco**,
não transparente — isso foi corrigido só na cópia usada pelo site (ver
abaixo), esses arquivos aqui continuam como vieram do Canva.

- `ParteDeCima.png` / `ParteDeBaixo.png` — as duas mandíbulas (646×306 e
  621×311px nativos).
- `Sombra.png` — sombra do chão (743×189px nativo).
- `Olho.png` / `Pupila.png` — esclera e pupila, reaproveitados nos 7 olhos.
- `EstadoInicial-BocaAberta.png` / `EstadoFinal-BocaFechada.png` — só
  referência visual de como o conjunto deveria ficar montado (não são
  assets usados no código).
- `EstadoInicial_FundoDaBoca.png` / `EstadoFinal_FundoDaBoca.png` — mostram
  que o fundo rosa da boca muda de tamanho conforme a mordida fecha (isso
  virou a animação `chompbox-bite-mouth`, feita com CSS, não com essas
  imagens diretamente).
- `OlhoCompletoAberto/Fechado_ParteDeCima/Baixo.png`,
  `PalpebraDeCima/Baixo.png` — referência de como a pálpebra deveria fechar;
  no código isso virou um `div` colorido animado (`chompbox-eye-lid`), não
  essas imagens.
- `Preview_Estado*.png`, `Preview_SombraModoEscuro.png` — fotos que fui
  gerando pra me autoconferir durante o desenvolvimento (renderização
  offline via PowerShell/System.Drawing, já que não tinha como tirar
  screenshot do navegador nessa sessão). Podem ser apagadas quando não
  precisar mais delas de referência.

### Usados pelo site — `frontend/src/assets/mimic/`

Cópias de **5** desses arquivos (`ParteDeCima.png`, `ParteDeBaixo.png`,
`Sombra.png`, `Olho.png`, `Pupila.png`), processadas pra remover o fundo
branco (virou transparente, via flood-fill a partir da borda). São esses 5
arquivos — só esses — que o código realmente importa e usa.

## Pra extrair só o mímico (portfólio separado)

O mínimo necessário, fora deste projeto:

1. Os 3 componentes: `Logo.jsx`, `MimicEye.jsx`, `ChompboxLogo.jsx` (esse
   último só se quiser a wordmark completa; sem ele dá pra usar só
   `ChompboxMark` sozinho, como a tela de encontro vazio faz).
2. A seção do `index.css` com as `@keyframes` (linhas com comentário
   "Mímico Chompbox" até o fim do arquivo).
3. Os 5 PNGs de `frontend/src/assets/mimic/` (já com fundo transparente).
4. A fonte Mestizo, carregada via CDN no `index.html`:
   `<link href="https://fonts.cdnfonts.com/css/mestizo-font" rel="stylesheet" />`
   — só necessária se for usar `ChompboxLogo` (a wordmark); `ChompboxMark`
   sozinho não depende de fonte nenhuma.
5. Tailwind (as classes usam utilitários dele) — ou reescrever essas
   classes em CSS puro se for tirar a dependência.

## Constantes que valem a pena conhecer (`Logo.jsx`)

- `TOP_RATIO` / `BOTTOM_RATIO` — proporção largura×altura nativa de cada
  mandíbula (vem direto dos PNGs, não mexer a menos que troque os assets).
- `GAP_RATIO` — altura do vão da boca em repouso, em % da altura da
  mandíbula de cima. Maior = boca mais aberta em repouso.
- `TOP_EYES` / `BOTTOM_EYES` — posição (`x`/`y` em %), tamanho (`size` em %
  da largura) e, nos de cima, qual lado cerra (`squintSide`) de cada um dos
  7 olhos.
- Dentro do `useEffect` do olhar: `sensitivity` (quanto do próprio raio do
  mímico equivale a "olhar no limite") e `maxOffset` (deslocamento máximo
  da pupila em px).

## Erros que já caçamos (pra não repetir)

- **Fundo branco em vez de transparente**: os PNGs do Canva vieram opacos;
  corrigido com flood-fill a partir da borda (só nos 5 usados pelo site).
- **Pupila "travando" no hover**: não era CSS pesado nem lógica errada — foi
  hot-reload do Vite servindo uma versão desatualizada do componente numa
  aba que já tinha muitas edições em sequência. Sintoma: um contador de
  debug temporário mostrava valores nunca atualizando. Se algo parecer
  "não aplicar" um ajuste, testar numa aba nova antes de desconfiar do
  código.
- **Margem "igual" que não parecia igual**: a caixa reservada pro mímico
  dentro da logo usava uma proporção aproximada (`40/58`) diferente da
  proporção real dele — o ícone transbordava pra um lado sem isso aparecer
  na medida da caixa. Resolvido com `mimicWidthForHeight()` (a fórmula
  real, exportada de `Logo.jsx`).
