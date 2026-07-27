import { useEffect, useRef, useState } from "react";
import parteDeCima from "../../assets/mimic/ParteDeCima.png";
import parteDeBaixo from "../../assets/mimic/ParteDeBaixo.png";
import sombra from "../../assets/mimic/Sombra.png";
import MimicEye from "./MimicEye";

// proporção real dos PNGs, cada mandíbula tem a sua
const TOP_RATIO = 306 / 646;
const BOTTOM_RATIO = 311 / 621;
const GAP_RATIO = 0.45; // vão da boca em repouso
const PINK = "#F48F8F";
const LID_ORANGE = "#D97706";
const LID_BROWN = "#92400D";

// pra quem precisa reservar espaço pro mímico sem montar ele (ex.: ChompboxLogo)
export function mimicWidthForHeight(size) {
  return size / (BOTTOM_RATIO + GAP_RATIO * TOP_RATIO + TOP_RATIO);
}

// seguem a curva da cúpula em vez de ficar tudo na mesma altura
const TOP_EYES = [
  { x: 30, y: 42, size: 13, squintSide: "left" },
  { x: 50, y: 30, size: 13, squintSide: null },
  { x: 70, y: 42, size: 13, squintSide: "right" },
];
const BOTTOM_EYES = [
  { x: 17, y: 46, size: 12 },
  { x: 33, y: 58, size: 11 },
  { x: 67, y: 58, size: 11 },
  { x: 83, y: 46, size: 12 },
];

export default function ChompboxMark({ size = 32, className = "", interactive = false, hoverBite = false, autoBite = false }) {
  const ref = useRef(null);
  const [gaze, setGaze] = useState({ x: 0, y: 0 });
  const [biting, setBiting] = useState(false);

  // mordida sozinha (sem hover) pra estado vazio -- morde, espera um intervalo
  // aleatório, morde de novo. Desliga a classe entre ciclos senão o keyframe não reinicia
  useEffect(() => {
    if (!autoBite) return;
    let timeoutBite;
    let timeoutRest;

    function cycle() {
      setBiting(true);
      timeoutBite = setTimeout(() => {
        setBiting(false);
        const rest = 3200 + Math.random() * 2200;
        timeoutRest = setTimeout(cycle, rest);
      }, 900);
    }

    const initialDelay = 600 + Math.random() * 1200;
    const startTimer = setTimeout(cycle, initialDelay);

    return () => {
      clearTimeout(startTimer);
      clearTimeout(timeoutBite);
      clearTimeout(timeoutRest);
    };
  }, [autoBite]);

  // olho segue o mouse, sem throttle -- árvore pequena, não precisa
  useEffect(() => {
    if (!interactive) return;

    function handleMove(e) {
      const el = ref.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const dx = e.clientX - cx;
      const dy = e.clientY - cy;
      const radius = Math.max(rect.width, rect.height) / 2 || 1;
      const sensitivity = radius * 0.3;
      const nx = dx / sensitivity;
      const ny = dy / sensitivity;
      const mag = Math.hypot(nx, ny) || 1;
      const clamped = Math.min(mag, 1);
      const maxOffset = 3.6;
      setGaze({ x: (nx / mag) * clamped * maxOffset, y: (ny / mag) * clamped * maxOffset });
    }

    window.addEventListener("mousemove", handleMove);
    return () => window.removeEventListener("mousemove", handleMove);
  }, [interactive]);

  const width = size / (BOTTOM_RATIO + GAP_RATIO * TOP_RATIO + TOP_RATIO);
  const topHeight = width * TOP_RATIO;
  const bottomHeight = width * BOTTOM_RATIO;
  const gap = topHeight * GAP_RATIO;
  const totalHeight = topHeight + gap + bottomHeight;

  return (
    <div
      ref={ref}
      className={`${hoverBite ? "chompbox-hoverzone" : ""} ${biting ? "chompbox-biting" : ""} relative ${className}`}
      style={{ width, height: totalHeight }}
    >
      {/* sombra clara, escurece no dark mode senão parece um brilho */}
      <img
        src={sombra}
        alt=""
        draggable={false}
        className="absolute left-1/2 dark:brightness-[0.22]"
        style={{ width: width * 1.05, transform: "translateX(-50%)", top: totalHeight - width * 1.05 * (189 / 743) * 0.55 }}
      />

      {/* fundo rosa da boca, anima junto com a mordida (chompbox-mouth) */}
      <div
        className="chompbox-mouth absolute"
        style={{
          left: "10%",
          right: "10%",
          top: topHeight * 0.7,
          height: topHeight * 0.3 + gap + bottomHeight * 0.35,
          background: PINK,
        }}
      />

      {/* mandíbula de cima + seus 3 olhos */}
      <div className="chompbox-jaw-top absolute left-0 top-0" style={{ width, height: topHeight }}>
        <img src={parteDeCima} alt="" draggable={false} className="absolute inset-0 w-full h-full" />
        {TOP_EYES.map((e, i) => (
          <MimicEye
            key={i}
            xPct={e.x}
            yPct={e.y}
            size={width * (e.size / 100)}
            lidColor={LID_ORANGE}
            gaze={gaze}
            squintSide={e.squintSide}
            blinkDelay={`${-i * 0.4}s`}
          />
        ))}
      </div>

      {/* mandíbula de baixo + seus 4 olhos */}
      <div
        className="chompbox-jaw-bottom absolute left-0"
        style={{ width, height: bottomHeight, top: topHeight + gap }}
      >
        <img src={parteDeBaixo} alt="" draggable={false} className="absolute inset-0 w-full h-full" />
        {BOTTOM_EYES.map((e, i) => (
          <MimicEye
            key={i}
            xPct={e.x}
            yPct={e.y}
            size={width * (e.size / 100)}
            lidColor={LID_BROWN}
            gaze={gaze}
            blinkDelay={`${-(i + TOP_EYES.length) * 0.4}s`}
          />
        ))}
      </div>
    </div>
  );
}
