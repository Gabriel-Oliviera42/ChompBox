import miudo from "../../assets/sizes/MiudoRef.png";
import pequeno from "../../assets/sizes/PequenoRef.png";
import medio from "../../assets/sizes/MedioRef.png";
import grande from "../../assets/sizes/GrandeRef.png";
import enorme from "../../assets/sizes/EnormeRef.png";
import imenso from "../../assets/sizes/GargantuescoOrganizacao.png";

// bbox de cada silhueta medido pixel a pixel na mesma imagem de referência
// (Organização.png, 817x622) -- tem que vir todas da mesma origem senão o
// Enorme e o Imenso (que se encostam de propósito) abrem um vão visível
const CANVAS_W = 817;
const CANVAS_H = 622;
const BOX_HEIGHT = 270; // fixa, senão a caixa cresce demais com o modal largo

function pct(px, total) {
  return (100 * px) / total;
}

const LAYOUT = [
  { label: "Miúdo", img: miudo, bbox: [41, 542, 80, 589] },
  { label: "Pequeno", img: pequeno, bbox: [112, 524, 150, 605] },
  { label: "Médio", img: medio, bbox: [175, 464, 273, 605] },
  { label: "Grande", img: grande, bbox: [269, 391, 500, 601] },
  { label: "Enorme", img: enorme, bbox: [484, 136, 666, 601] },
];

const IMENSO_BBOX = [15, 13, 794, 609];

// sem margem de segurança -- encolher o bbox quebra a sobreposição com o Enorme
function toStyle([minX, minY, maxX, maxY]) {
  return {
    left: `${pct(minX, CANVAS_W)}%`,
    top: `${pct(minY, CANVAS_H)}%`,
    width: `${pct(maxX - minX + 1, CANVAS_W)}%`,
    height: `${pct(maxY - minY + 1, CANVAS_H)}%`,
  };
}

const ALL_LABELS = [...LAYOUT.map((s) => s.label), "Imenso"];
const TODOS_LABEL = "Todos";

function maskProps(img) {
  return {
    WebkitMaskImage: `url(${img})`,
    maskImage: `url(${img})`,
    WebkitMaskSize: "contain",
    maskSize: "contain",
    WebkitMaskRepeat: "no-repeat",
    maskRepeat: "no-repeat",
    WebkitMaskPosition: "bottom center",
    maskPosition: "bottom center",
  };
}

// "dilate" manual: 8 cópias deslocadas atrás da silhueta colorida, viram contorno
const OUTLINE_OFFSETS = [
  [1.5, 0], [-1.5, 0], [0, 1.5], [0, -1.5],
  [1.1, 1.1], [-1.1, 1.1], [1.1, -1.1], [-1.1, -1.1],
];

function Silhouette({ img }) {
  const props = maskProps(img);
  return (
    <span className="relative block w-full h-full">
      {OUTLINE_OFFSETS.map(([dx, dy]) => (
        <span
          key={`${dx}-${dy}`}
          aria-hidden
          className="size-icon-outline-bg absolute inset-0"
          style={{ ...props, transform: `translate(${dx}px, ${dy}px)` }}
        />
      ))}
      <span aria-hidden className="absolute inset-0" style={{ ...props, backgroundColor: "currentColor" }} />
    </span>
  );
}

export default function SizeScale({ options, selected, onChange }) {
  const optionSet = new Set(options || []);
  const items = LAYOUT.filter((s) => optionSet.has(s.label));
  const hasImenso = optionSet.has("Imenso");
  const buttons = ALL_LABELS.filter((l) => optionSet.has(l));
  const allSelected = buttons.length > 0 && buttons.every((l) => selected.includes(l));

  function toggle(label) {
    if (selected.includes(label)) {
      onChange(selected.filter((v) => v !== label));
    } else {
      onChange([...selected, label]);
    }
  }

  function toggleTodos() {
    onChange(allSelected ? [] : buttons);
  }

  if (items.length === 0 && !hasImenso) return null;

  function itemClass(label) {
    return selected.includes(label)
      ? "text-amber-600 dark:text-amber-400"
      : "text-slate-400";
  }

  return (
    <div>
      <div
        className="relative mx-auto max-w-full overflow-hidden rounded-lg border border-slate-300 dark:border-slate-700 bg-slate-50 dark:bg-slate-800/60"
        style={{ aspectRatio: `${CANVAS_W} / ${CANVAS_H}`, height: `${BOX_HEIGHT}px` }}
      >
        <span className="absolute z-20 top-2 left-3 text-xs text-slate-500">Tamanho</span>

        {hasImenso && (
          <button
            type="button"
            title="Imenso"
            onClick={() => toggle("Imenso")}
            className={`absolute z-0 transition-colors ${itemClass("Imenso")}`}
            style={toStyle(IMENSO_BBOX)}
          >
            <Silhouette img={imenso} />
          </button>
        )}

        {items.map((s) => (
          <button
            key={s.label}
            type="button"
            title={s.label}
            onClick={() => toggle(s.label)}
            className={`absolute z-10 transition-colors ${itemClass(s.label)}`}
            style={toStyle(s.bbox)}
          >
            <Silhouette img={s.img} />
          </button>
        ))}
      </div>

      <div className="grid grid-cols-4 sm:grid-cols-7 gap-1 mt-2">
        <button
          type="button"
          onClick={toggleTodos}
          className={`text-xs py-1 rounded-full border font-medium transition-colors ${
            allSelected
              ? "border-amber-500 bg-amber-500 text-white"
              : "border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 hover:border-amber-500 hover:text-amber-600 dark:hover:text-amber-400"
          }`}
        >
          {TODOS_LABEL}
        </button>
        {buttons.map((label) => (
          <button
            key={label}
            type="button"
            onClick={() => toggle(label)}
            className={`text-xs py-1 rounded-full border transition-colors ${
              selected.includes(label)
                ? "border-amber-500 bg-amber-500 text-white"
                : "border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 hover:border-amber-500 hover:text-amber-600 dark:hover:text-amber-400"
            }`}
          >
            {label}
          </button>
        ))}
      </div>
    </div>
  );
}
