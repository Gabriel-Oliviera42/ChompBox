import { Fragment } from "react";
import { Gavel, Scale, Flame, Bird, Meh, Skull, MoveDiagonal, MoveDiagonal2 } from "lucide-react";

// grid 3x3 igual ao Kobold Fight Club -- ícones de linha/coluna ligam o eixo
// inteiro de uma vez, os dois cantos viram diagonal
export const LAW_AXIS = ["Leal", "Neutro", "Caótico"];
export const GOOD_AXIS = ["Bom", "Neutro", "Mau"];
const LAW_ICONS = [Gavel, Scale, Flame];
const GOOD_ICONS = [Bird, Meh, Skull];
export const UNALIGNED_LABEL = "Sem Alinhamento";
export const ANY_LABEL = "Variável";

export function cellLabel(law, good) {
  if (law === "Neutro" && good === "Neutro") return "Neutro";
  return `${law} e ${good}`;
}

const DIAG_MAIN = [cellLabel("Leal", "Bom"), "Neutro", cellLabel("Caótico", "Mau")];
const DIAG_ANTI = [cellLabel("Caótico", "Bom"), "Neutro", cellLabel("Leal", "Mau")];

export function standardAlignments(options) {
  const optionSet = new Set(options || []);
  const result = [];
  for (const law of LAW_AXIS) {
    for (const good of GOOD_AXIS) {
      const label = cellLabel(law, good);
      if (optionSet.has(label)) result.push(label);
    }
  }
  return result;
}

export function defaultAlignments(options) {
  const combos = standardAlignments(options);
  return (options || []).includes(ANY_LABEL) ? [...combos, ANY_LABEL] : combos;
}

export default function AlignmentGrid({ options, selected, onChange }) {
  const optionSet = new Set(options || []);
  const hasUnaligned = optionSet.has(UNALIGNED_LABEL);
  const hasAny = optionSet.has(ANY_LABEL);
  // "Qualquer" é derivado, não guarda estado próprio
  const standardCombos = standardAlignments(options);
  const allStandardSelected = standardCombos.length > 0 && standardCombos.every((l) => selected.includes(l));

  function toggle(label) {
    if (selected.includes(label)) {
      onChange(selected.filter((v) => v !== label));
    } else {
      onChange([...selected, label]);
    }
  }

  function toggleAny() {
    if (allStandardSelected) {
      onChange(selected.filter((v) => !standardCombos.includes(v) && v !== ANY_LABEL));
    } else {
      onChange([...new Set([...selected, ...standardCombos, ANY_LABEL])]);
    }
  }

  function toggleAxis(labels) {
    const existing = labels.filter((l) => optionSet.has(l));
    const allSelected = existing.length > 0 && existing.every((l) => selected.includes(l));
    if (allSelected) {
      onChange(selected.filter((v) => !existing.includes(v)));
    } else {
      onChange([...new Set([...selected, ...existing])]);
    }
  }

  function axisClass(labels) {
    const existing = labels.filter((l) => optionSet.has(l));
    const allSelected = existing.length > 0 && existing.every((l) => selected.includes(l));
    const anySelected = existing.some((l) => selected.includes(l));
    if (existing.length === 0) return "bg-slate-100 dark:bg-slate-800 text-slate-300 dark:text-slate-600 cursor-not-allowed";
    if (allSelected) return "bg-amber-500 dark:bg-amber-600 text-white hover:bg-amber-600 dark:hover:bg-amber-500";
    if (anySelected) return "bg-amber-500/50 dark:bg-amber-600/50 text-white hover:bg-amber-600 dark:hover:bg-amber-500";
    return "bg-slate-300 dark:bg-slate-700 text-slate-600 dark:text-slate-300 hover:bg-amber-500 hover:text-white";
  }

  return (
    <div>
      <label className="text-xs text-slate-500 block mb-2">Alinhamento</label>
      <div className="rounded-lg border border-slate-300 dark:border-slate-700 overflow-hidden">
        <div className="grid divide-x divide-y divide-slate-200 dark:divide-slate-700" style={{ gridTemplateColumns: "36px repeat(3, 1fr)" }}>
          <button
            type="button"
            title="Diagonal: Leal e Bom → Neutro → Caótico e Mau"
            disabled={DIAG_MAIN.every((l) => !optionSet.has(l))}
            onClick={() => toggleAxis(DIAG_MAIN)}
            className={`flex items-center justify-center transition-colors ${axisClass(DIAG_MAIN)}`}
          >
            <MoveDiagonal2 size={13} />
          </button>
          {LAW_AXIS.map((law, i) => {
            const Icon = LAW_ICONS[i];
            const labels = GOOD_AXIS.map((good) => cellLabel(law, good));
            return (
              <button
                key={law}
                type="button"
                title={`Toda a coluna: ${law}`}
                disabled={labels.every((l) => !optionSet.has(l))}
                onClick={() => toggleAxis(labels)}
                className={`flex items-center justify-center py-2 transition-colors ${axisClass(labels)}`}
              >
                <Icon size={14} />
              </button>
            );
          })}

          {GOOD_AXIS.map((good, rowIdx) => {
            const RowIcon = GOOD_ICONS[rowIdx];
            const rowLabels = LAW_AXIS.map((law) => cellLabel(law, good));
            return (
              <Fragment key={good}>
                <button
                  type="button"
                  title={`Toda a linha: ${good}`}
                  disabled={rowLabels.every((l) => !optionSet.has(l))}
                  onClick={() => toggleAxis(rowLabels)}
                  className={`flex items-center justify-center transition-colors ${axisClass(rowLabels)}`}
                >
                  <RowIcon size={14} />
                </button>
                {LAW_AXIS.map((law) => {
                  const label = cellLabel(law, good);
                  const exists = optionSet.has(label);
                  const active = selected.includes(label);
                  return (
                    <button
                      key={label}
                      type="button"
                      disabled={!exists}
                      title={label}
                      onClick={() => toggle(label)}
                      className={`text-xs font-semibold py-3.5 transition-colors ${
                        !exists
                          ? "opacity-30 cursor-not-allowed bg-slate-50 dark:bg-slate-900"
                          : active
                            ? "bg-amber-500 dark:bg-amber-600 text-white hover:bg-amber-600 dark:hover:bg-amber-500"
                            : "bg-white dark:bg-slate-900 text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800"
                      }`}
                    >
                      {law[0]}{good === "Neutro" && law === "Neutro" ? "" : good[0]}
                    </button>
                  );
                })}
              </Fragment>
            );
          })}

          {(hasUnaligned || hasAny) && (
            <>
              <button
                type="button"
                title="Diagonal: Caótico e Bom → Neutro → Leal e Mau"
                disabled={DIAG_ANTI.every((l) => !optionSet.has(l))}
                onClick={() => toggleAxis(DIAG_ANTI)}
                className={`flex items-center justify-center transition-colors ${axisClass(DIAG_ANTI)}`}
              >
                <MoveDiagonal size={13} />
              </button>
              <div className="col-span-3 grid grid-cols-2 divide-x divide-slate-200 dark:divide-slate-700">
                {hasAny && (
                  <button
                    type="button"
                    title="Marca/desmarca as 9 combinações padrão de uma vez"
                    onClick={toggleAny}
                    className={`text-xs font-semibold py-3 transition-colors ${
                      allStandardSelected
                        ? "bg-amber-500 dark:bg-amber-600 text-white hover:bg-amber-600 dark:hover:bg-amber-500"
                        : "bg-white dark:bg-slate-900 text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800"
                    }`}
                  >
                    Qualquer
                  </button>
                )}
                {hasUnaligned && (
                  <button
                    type="button"
                    onClick={() => toggle(UNALIGNED_LABEL)}
                    className={`text-xs font-semibold py-3 transition-colors ${
                      selected.includes(UNALIGNED_LABEL)
                        ? "bg-amber-500 dark:bg-amber-600 text-white hover:bg-amber-600 dark:hover:bg-amber-500"
                        : "bg-white dark:bg-slate-900 text-slate-400 hover:bg-slate-100 dark:hover:bg-slate-800"
                    }`}
                  >
                    {UNALIGNED_LABEL}
                  </button>
                )}
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
