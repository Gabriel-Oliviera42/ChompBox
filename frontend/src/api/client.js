const BASE = "/api";

function toQuery(params) {
  const usp = new URLSearchParams();
  for (const [key, value] of Object.entries(params || {})) {
    if (value === undefined || value === null || value === "") continue;
    if (Array.isArray(value)) {
      value.forEach((v) => usp.append(key, v));
    } else {
      usp.append(key, value);
    }
  }
  return usp.toString();
}

export async function fetchMonsters(filters, page, perPage, partyLevels, sortBy, sortDir, itemQuality) {
  const qs = toQuery({
    ...filters,
    page,
    per_page: perPage,
    party_levels: partyLevels,
    sort_by: sortBy,
    sort_dir: sortDir,
    item_quality: itemQuality,
  });
  const res = await fetch(`${BASE}/monsters?${qs}`);
  if (!res.ok) throw new Error("Falha ao buscar monstros");
  return res.json();
}

export async function fetchMonster(name) {
  const res = await fetch(`${BASE}/monster?${toQuery({ name })}`);
  if (!res.ok) throw new Error("Monstro não encontrado");
  return res.json();
}

export async function fetchMeta() {
  const res = await fetch(`${BASE}/meta`);
  if (!res.ok) throw new Error("Falha ao buscar metadados");
  return res.json();
}

export async function fetchBudget(levels, itemQuality) {
  const qs = toQuery({ levels, item_quality: itemQuality });
  const res = await fetch(`${BASE}/encounter/budget?${qs}`);
  if (!res.ok) throw new Error("Falha ao calcular orçamento");
  return res.json();
}

export async function generateEncounter({ levels, difficulty, template, filters, itemQuality }) {
  const res = await fetch(`${BASE}/encounter/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ levels, difficulty, template, filters, item_quality: itemQuality }),
  });
  if (!res.ok) throw new Error("Falha ao gerar encontro");
  return res.json();
}
