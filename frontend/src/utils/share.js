// Codifica o encontro atual (só nomes + quantidade, dados completos vêm da
// API na hora de carregar) na URL, sem precisar de servidor pra compartilhar.
export function encodeEncounterToUrl(encounter, partyGroups) {
  const payload = {
    e: encounter.map((entry) => [entry.monster.name, entry.quantity]),
    p: partyGroups.map((g) => [g.count, g.level, g.countsForXp ? 1 : 0]),
  };
  const json = JSON.stringify(payload);
  const encoded = btoa(unescape(encodeURIComponent(json)));
  const url = new URL(window.location.href);
  url.searchParams.set("share", encoded);
  return url.toString();
}

export function decodeEncounterFromUrl() {
  const url = new URL(window.location.href);
  const encoded = url.searchParams.get("share");
  if (!encoded) return null;
  try {
    const json = decodeURIComponent(escape(atob(encoded)));
    const payload = JSON.parse(json);
    return {
      entries: payload.e || [],
      groups: (payload.p || []).map(([count, level, countsForXp]) => ({
        count, level, countsForXp: !!countsForXp,
      })),
    };
  } catch {
    return null;
  }
}
