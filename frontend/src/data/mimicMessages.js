// TODO: crescer isso até uns 15
export const MIMIC_MESSAGES = [
  "Curiosidade: o mímico apareceu pela primeira vez no Manual dos Monstros original, em 1977 — já nasceu enganando aventureiro.",
  "Um Dragão Vermelho Ancião pesa por volta de 100 toneladas. Isso é mais ou menos um trem de carga inteiro.",
  "Dica de mestre: se a masmorra está silenciosa demais, ou não tem nada lá, ou tem tudo o que você não queria encontrar.",
  "\"Beholder\" nunca ganhou tradução oficial em português — nem nós vamos arriscar essa.",
  "Um kobold sozinho foge de quase tudo. Um bando de kobolds com armadilhas bem montadas é outra história.",
  "Curiosidade: o Tarrasque já apareceu em quase toda edição de D&D, sempre como a criatura que ninguém quer encontrar sem preparo.",
  "Enquanto a busca não acha nada, em algum porão um baú está fingindo ser só um baú.",
  "Fato real: gosma verde (green slime) dissolve metal, mas madeira e vidro sobrevivem — guarde isso pra próxima armadilha.",
];

export function randomMimicMessage() {
  return MIMIC_MESSAGES[Math.floor(Math.random() * MIMIC_MESSAGES.length)];
}
