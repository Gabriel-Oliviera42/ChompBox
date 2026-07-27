import olho from "../../assets/mimic/Olho.png";
import pupila from "../../assets/mimic/Pupila.png";

// size em px, não % -- a mandíbula não é quadrada, % esticaria o olho
export default function MimicEye({ xPct, yPct, size, lidColor, gaze, blinkDelay = "0s", squintSide = null }) {
  const squintClass = squintSide ? ` chompbox-eye-squint-${squintSide}` : "";
  return (
    <div
      className="absolute rounded-full overflow-hidden"
      style={{
        left: `${xPct}%`,
        top: `${yPct}%`,
        width: `${size}px`,
        height: `${size}px`,
        transform: "translate(-50%, -50%)",
      }}
    >
      <img src={olho} alt="" className="absolute inset-0 w-full h-full" draggable={false} />
      <img
        src={pupila}
        alt=""
        draggable={false}
        className="absolute w-[62%] h-[62%] rounded-full"
        style={{
          left: "50%",
          top: "50%",
          transform: `translate(calc(-50% + ${gaze.x}px), calc(-50% + ${gaze.y}px))`,
        }}
      />
      {/* pálpebra: cobre de cima pra baixo, a piscada roda sozinha via CSS */}
      <div
        className={`chompbox-eye-lid absolute left-0 top-0 w-full${squintClass}`}
        style={{ background: lidColor, animationDelay: blinkDelay }}
      />
    </div>
  );
}
