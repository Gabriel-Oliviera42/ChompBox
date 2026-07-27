import ChompboxMark, { mimicWidthForHeight } from "./Logo";

// o primeiro O de "CHOMP" vira o mímico, a palavra inteira é a hoverzone da mordida
export default function ChompboxLogo({ fontSize = 30, className = "" }) {
  const boxSize = fontSize * 1.08;
  const markHeight = boxSize * 0.95;
  const markWidth = mimicWidthForHeight(markHeight);

  return (
    <div
      className={`chompbox-hoverzone flex items-baseline select-none ${className}`}
      style={{ fontFamily: "'Mestizo Font', serif", fontSize }}
    >
      <span className="text-stone-900 dark:text-stone-100">CH</span>
      <span
        className="relative inline-block align-baseline"
        style={{
          width: markWidth,
          height: "1em",
          fontSize: boxSize,
          marginLeft: fontSize * 0.05,
          marginRight: fontSize * 0.05,
        }}
      >
        <span className="absolute" style={{ left: 0, top: "0.07em" }}>
          <ChompboxMark size={markHeight} interactive />
        </span>
      </span>
      <span className="text-stone-900 dark:text-stone-100">MP</span>
      <span className="text-amber-700 dark:text-amber-500" style={{ fontSize: boxSize }}>
        BOX
      </span>
    </div>
  );
}
