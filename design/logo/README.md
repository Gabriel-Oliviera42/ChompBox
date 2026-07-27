# Logo Chompbox — arquivos separados

Essa pasta não faz parte do código do site (não é importada em nada) — é só
material fonte pra você editar visualmente. São os mesmos desenhos que estão
em `frontend/src/components/layout/Logo.jsx` e `ChompboxLogo.jsx`,
exportados como `.svg` puro porque JSX não abre em programa de design nenhum.

**Versão atual (v3):** voltou pro formato de baú largo (a v2 com a letra "O"
em pílula não ficou boa) — mandíbula de cima e de baixo com fileira de
dentes finos, dois olhos espreitando na fresta, sem língua por enquanto.
Ícone e o nome "CHOMPBOX" ficam lado a lado (não é mais o mímico substituindo
uma letra). A palavra usa a fonte **Mestizo** (a mesma que você usou no
rascunho do Canva) — carregada via CDN de terceiro (cdnfonts.com) porque a
Mestizo não está no Google Fonts e é uma fonte de uso pessoal; se algum dia
quiser hospedar o arquivo da fonte você mesmo (mais garantido a longo prazo
que depender do CDN de terceiro), me avisa que eu troco pra `@font-face`
local.

`5th-edition-mimic-600x390.webp` é a arte oficial de referência que você
mandou (mímico de carta de D&D) — guardei aqui pra continuar usando de
referência visual.

## Arquivos

- **`mark-full.svg`** — o mímico inteiro, uma peça só (as duas mandíbulas + olhos). Ponto de partida mais fácil.
- **`mark-top-jaw.svg`** — só a mandíbula de cima (cor mais clara, `#c2731d`).
- **`mark-bottom-jaw.svg`** — só a mandíbula de baixo (cor mais escura, `#7c3f16`).
- **`mark-eyes.svg`** — só os dois olhos (branco + pupila).
- **`wordmark.svg`** — a palavra "CHOMPBOX" na fonte Mestizo, sem o mímico, só pra referência de tipografia.
- **`logo-combined.svg`** — ícone + nome lado a lado, do jeito que aparece no site hoje.
- **`Chompbox.png`** — seu rascunho feito no Canva.
- **`5th-edition-mimic-600x390.webp`** — arte de referência oficial do mímico.

Separei o mímico em peças (`mark-*`) pra você poder reorganizar, redimensionar
ou recolorir cada parte individualmente no Canva sem precisar redesenhar do
zero. Empilhando na ordem certa (de trás pra frente): cavidade escura →
mandíbula de baixo → mandíbula de cima → olhos.

## Ainda faltam (planejadas, não implementadas ainda)

Você mencionou querer depois: língua, olho piscando, boca mordendo quando
passa o mouse, e um efeito sonoro na mordida. A língua eu tirei por pedido
seu (ficou ruim); as outras três são animação/interação, não dá pra exportar
num `.svg` estático — ficam pra próxima rodada, direto no código.

## Como importar no Canva

1. Entre em [canva.com](https://canva.com) e crie/abra um design (ou comece um "Logo" novo).
2. No menu lateral, clique em **Enviar** (Uploads) → **Enviar arquivo**.
3. Selecione um ou mais desses `.svg` da pasta.
4. Arraste pro canvas — o Canva importa como elemento editável (dá pra mudar
   cor, tamanho, posição). Pra montar peça por peça, importe os `mark-*.svg`
   separados e empilhe na ordem acima.
5. Pra fonte, procure por **"Mestizo"** na busca de fontes do Canva.

## Cores usadas (pra copiar exato no Canva)

| Parte | Cor |
|---|---|
| Mandíbula de cima | `#c2731d` |
| Mandíbula de baixo | `#7c3f16` |
| Cavidade da boca | `#2a1a12` |
| Branco do olho | `#fff7ed` |
| Pupila | `#1c1917` |
| "CHOMP" (texto) | `#1c1917` |
| "BOX" (texto) | `#b45309` |
