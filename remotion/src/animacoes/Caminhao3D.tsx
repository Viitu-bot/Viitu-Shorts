import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Camera} from './comum3d';

// vd024 — pular de caminhão andando (inércia / soma de velocidades). Referencial = CHÃO.
// Parte A: boneco pula PRA FRENTE → seta amarela (caminhão) + azul (pulo) somam numa vermelha → rola no asfalto.
// Parte B: boneco pula PRA TRÁS na mesma velocidade → amarela e azul iguais e opostas → somem (anula) → cai PARADO
// enquanto o caminhão vai embora (câmera lenta no ar).
// Eventos (quadros desde o início do bloco): frente, soma, tombo, volta, tras, iguais, anula, chao.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const FPS = 30;
const VT = 4.0;        // velocidade do caminhão (unid/s)
const VJ = 2.2;        // pulo pra frente
const YB = 1.25;       // altura da carroceria

const Seta: React.FC<{x: number; y: number; z?: number; len: number; cor: string; op?: number; esp?: number}> = ({x, y, z = 0, len, cor, op = 1, esp = 1}) => {
  if (Math.abs(len) < 0.03 || op < 0.02) return null;
  const s = Math.sign(len), L = Math.abs(len), cab = Math.min(0.42, L * 0.5) * esp;
  return (
    <group position={[x, y, z]}>
      <mesh position={[s * (L - cab) / 2, 0, 0]} rotation={[0, 0, Math.PI / 2]}>
        <cylinderGeometry args={[0.07 * esp, 0.07 * esp, Math.max(0.01, L - cab), 14]} />
        <meshBasicMaterial color={cor} transparent opacity={op} />
      </mesh>
      <mesh position={[s * (L - cab / 2), 0, 0]} rotation={[0, 0, -s * Math.PI / 2]}>
        <coneGeometry args={[0.2 * esp, cab, 18]} />
        <meshBasicMaterial color={cor} transparent opacity={op} />
      </mesh>
    </group>
  );
};

const Boneco: React.FC<{x: number; y: number; z?: number; rot: number; agacha?: number; bracos?: number}> = ({x, y, z = 0, rot, agacha = 0, bracos = 0}) => {
  const perna = 0.55 * (1 - 0.35 * agacha);
  return (
    <group position={[x, y + 0.5, z]} rotation={[0, 0, rot]}><group position={[0, -0.5, 0]}>
      {/* pernas */}
      <mesh position={[-0.09, perna / 2, 0]}><capsuleGeometry args={[0.07, perna - 0.1, 4, 10]} /><meshStandardMaterial color="#26354a" /></mesh>
      <mesh position={[0.09, perna / 2, 0]}><capsuleGeometry args={[0.07, perna - 0.1, 4, 10]} /><meshStandardMaterial color="#26354a" /></mesh>
      {/* tronco laranja (macacão de dublê) */}
      <mesh position={[0, perna + 0.3, 0]}><capsuleGeometry args={[0.17, 0.38, 6, 14]} /><meshStandardMaterial color="#ff6a1a" roughness={0.6} /></mesh>
      {/* braços */}
      <mesh position={[-0.24, perna + 0.38 + bracos * 0.12, 0]} rotation={[0, 0, 0.3 + bracos * 1.9]}><capsuleGeometry args={[0.055, 0.36, 4, 10]} /><meshStandardMaterial color="#ff6a1a" /></mesh>
      <mesh position={[0.24, perna + 0.38 + bracos * 0.12, 0]} rotation={[0, 0, -0.3 - bracos * 1.9]}><capsuleGeometry args={[0.055, 0.36, 4, 10]} /><meshStandardMaterial color="#ff6a1a" /></mesh>
      {/* cabeça com capacete */}
      <mesh position={[0, perna + 0.78, 0]}><sphereGeometry args={[0.16, 20, 16]} /><meshStandardMaterial color="#f4f4f4" metalness={0.2} roughness={0.3} /></mesh>
    </group></group>
  );
};

const Caminhao: React.FC<{x: number}> = ({x}) => (
  <group position={[x, 0, 0]}>
    {/* carroceria (prancha) */}
    <mesh position={[-1.2, YB - 0.1, 0]}><boxGeometry args={[4.4, 0.2, 2.0]} /><meshStandardMaterial color="#ff8a1f" roughness={0.5} /></mesh>
    <mesh position={[-1.2, YB - 0.45, 0]}><boxGeometry args={[4.4, 0.5, 1.2]} /><meshStandardMaterial color="#2c2f35" /></mesh>
    {/* cabine */}
    <mesh position={[1.75, 1.45, 0]}><boxGeometry args={[1.5, 1.9, 2.0]} /><meshStandardMaterial color="#e9edf2" metalness={0.2} roughness={0.35} /></mesh>
    <mesh position={[2.51, 1.85, 0]}><boxGeometry args={[0.04, 0.8, 1.7]} /><meshStandardMaterial color="#1c2a3a" metalness={0.6} roughness={0.15} /></mesh>
    {/* rodas */}
    {[-2.6, -1.6, 1.8].map((wx) => [-0.95, 0.95].map((wz) => (
      <mesh key={`${wx}${wz}`} position={[wx, 0.42, wz]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.42, 0.42, 0.32, 20]} /><meshStandardMaterial color="#141414" /></mesh>
    )))}
  </group>
);

export const Caminhao3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const e = (k: string, d: number) => eventos[k] ?? d;
  const tF = e('frente', 6), tS = e('soma', 40), tT = e('tombo', 60), tV = e('volta', 77);
  const tB = e('tras', 130), tI = e('iguais', 182), tA = e('anula', 219), tC = e('chao', 266);
  const parteB = f >= tV;

  let bz = 0.5, tx = 0, bx = 0, by = YB, brot = 0, agacha = 0, bracos = 0;
  let setas: React.ReactNode = null;
  let flash = 0, flashX = 0, flashCor = '#ff4a3a';
  let cam: [number, number, number], alvo: [number, number, number];

  if (!parteB) {
    // ---------- PARTE A: pulo pra frente ----------
    const t = f / FPS;
    tx = -2 + VT * t;
    const xPe = tx - 1.6;                                   // onde ele fica na prancha
    const ar = 0.75 * FPS;                                  // tempo no ar
    if (f < tF) { bx = xPe; by = YB; agacha = interpolate(f, [tF - 6, tF], [0, 1], cl); }
    else if (f < tF + ar) {
      const p = (f - tF) / ar;
      const xJ = -2 + VT * (tF / FPS) - 1.6;
      bx = xJ + (VT + VJ) * ((f - tF) / FPS);
      by = YB * (1 - p) + 0.9 * Math.sin(Math.PI * p);
      bz = 0.5 + 2.0 * p;
      bracos = 0.7;
    } else {
      // rola pra frente, perdendo velocidade
      const xL = -2 + VT * (tF / FPS) - 1.6 + (VT + VJ) * (ar / FPS);
      const s = (f - tF - ar) / FPS;
      const v0 = VT + VJ, dec = 3.2;
      const sMax = v0 / dec, ss = Math.min(s, sMax);
      bx = xL + v0 * ss - 0.5 * dec * ss * ss;
      const rolou = (v0 * ss - 0.5 * dec * ss * ss) / 0.55;  // giros proporcionais ao chão percorrido
      brot = -Math.min(rolou, Math.PI * 4 + Math.PI / 2);
      by = -0.25 + Math.abs(Math.cos(rolou)) * 0.2;
      bz = 2.5;
      if (f >= tT) { flash = interpolate(f, [tT - 1, tT + 2, tT + 14], [0, 1, 0], cl); flashX = bx; }
    }
    const noAr = f >= tF && f < tF + ar;
    const yS = Math.max(by, 0.6) + 1.55;
    const somaOp = interpolate(f, [tS - 4, tS + 4], [0, 1], cl);
    const partes = interpolate(f, [tS - 2, tS + 8], [1, 0.25], cl);
    setas = (
      <>
        {/* velocidade do caminhão sempre em cima da cabine antes do pulo */}
        {f < tF && <Seta x={tx - 2.6} y={3.0} len={1.6} cor="#ffd23a" esp={1.1} />}
        {(noAr || f >= tF + ar) && f < tT + 20 && (
          <>
            <Seta x={bx} y={yS} z={bz} len={VT * 0.4} cor="#ffd23a" op={partes} />
            <Seta x={bx + VT * 0.4} y={yS} z={bz} len={VJ * 0.4} cor="#3aa0ff" op={partes} />
            <Seta x={bx} y={yS + 0.45} z={bz} len={(VT + VJ) * 0.4 * somaOp} cor="#ff3b2f" op={somaOp} esp={1.35} />
          </>
        )}
      </>
    );
    // câmera segue o boneco, 3/4 lateral
    const fx = f < tF ? tx - 1.2 : bx + 0.8;
    cam = [fx - 0.4, 2.8, 11.0];
    alvo = [fx, 1.6, 0.8];
  } else {
    // ---------- PARTE B: pulo pra trás (referencial do chão, câmera parada) ----------
    const XJ = 0;                                           // ponto do chão onde ele vai cair
    const lento = 0.35;                                     // câmera lenta no ar
    const sAntes = (f - tB) / FPS;                          // < 0 antes do pulo
    tx = f < tB ? XJ + 1.6 + VT * 0.45 * sAntes : XJ + 1.6 + VT * lento * sAntes;   // chega devagar: entra no quadro logo no corte
    const p = interpolate(f, [tB, tC], [0, 1], cl);
    if (f < tB) { bx = tx - 1.6; by = YB; agacha = interpolate(f, [tB - 8, tB], [0, 1], cl); }
    else if (f < tC) {
      bx = XJ;                                              // velocidade zero em relação ao chão
      bz = 0.5 + 1.3 * Math.min(1, p * 2.5);
      by = YB * (1 - p * p) + 0.55 * Math.sin(Math.PI * p) * (1 - p);
      bracos = interpolate(p, [0, 0.3, 1], [0.2, 0.8, 0.5]);
      brot = 0.12 * Math.sin(Math.PI * p);
    } else {
      bx = XJ; by = 0; bz = 1.8;
      agacha = interpolate(f, [tC, tC + 4, tC + 14], [0, 0.8, 0.15], cl);   // pouso "paradão", joelho flexiona
      bracos = interpolate(f, [tC, tC + 12], [0.5, 0.15], cl);
    }
    const voando = f >= tB && f < tC + 25;
    const cresce = interpolate(f, [tB, tB + 10], [0, 1], suave);
    const iguala = interpolate(f, [tI - 4, tI + 6], [0, 1], cl);          // pisca: são do mesmo tamanho
    const some = interpolate(f, [tA - 2, tA + 10], [1, 0], suave);        // uma anula a outra
    const L = VT * 0.32 * cresce * some;
    const yS = by + 1.25;
    const pisca = iguala > 0 && f < tA ? 1 + 0.12 * Math.sin((f - tI) * 0.9) : 1;
    setas = (
      <>
        {f < tB && <Seta x={tx + 1.4} y={3.0} len={1.6} cor="#ffd23a" esp={1.1} />}
        {voando && f < tA + 12 && (
          <>
            <Seta x={bx} y={yS + 0.25} z={bz} len={L} cor="#ffd23a" esp={pisca} />
            <Seta x={bx} y={yS - 0.25} z={bz} len={-L} cor="#3aa0ff" esp={pisca} />
          </>
        )}
      </>
    );
    if (f >= tA - 2) { flash = interpolate(f, [tA - 2, tA + 3, tA + 22], [0, 1, 0], cl); flashX = bx; flashCor = '#3dff7a'; }
    // câmera parada no chão, aproximando devagar no pouso
    const k = interpolate(f, [tV, tB, tC + 20], [0, 0.35, 1], suave);
    cam = [interpolate(k, [0, 1], [-1.6, -0.6]), interpolate(k, [0, 1], [2.6, 1.9]), interpolate(k, [0, 1], [8.8, 6.6])];
    alvo = [interpolate(k, [0, 1], [0.6, 0.1]), interpolate(k, [0, 1], [1.6, 1.3]), 0];
  }

  // corte de A para B: piscada branca curta
  const corte = interpolate(f, [tV - 3, tV, tV + 5], [0, 1, 0], cl);
  // faixas da estrada (referencial do chão: ficam paradas, o caminhão passa)
  const faixas = Array.from({length: 40}, (_, i) => -30 + i * 2.2);

  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 42, position: cam, near: 0.05, far: 200}}>
        <Camera pos={cam} alvo={alvo} />
        <color attach="background" args={['#9cc3e6']} />
        <fog attach="fog" args={['#9cc3e6', 18, 60]} />
        <hemisphereLight args={['#ffffff', '#4b5a3a', 1.1]} />
        <directionalLight position={[4, 8, 6]} intensity={2.0} />

        {/* chão: grama + asfalto + faixas */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}><planeGeometry args={[200, 80]} /><meshStandardMaterial color="#6e8f4a" /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[200, 6]} /><meshStandardMaterial color="#4a4d52" roughness={0.9} /></mesh>
        {faixas.map((x) => (
          <mesh key={x} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.005, 1.6]}><planeGeometry args={[1.1, 0.12]} /><meshBasicMaterial color="#f2f2f2" /></mesh>
        ))}

        <Caminhao x={tx} />
        <Boneco x={bx} y={by} z={bz} rot={brot} agacha={agacha} bracos={bracos} />
        {setas}

        {flash > 0.02 && (
          <mesh position={[flashX, parteB ? 1.6 : 0.8, bz + 0.1]} scale={0.2 + 0.9 * flash}>
            <ringGeometry args={[0.7, 1, 40]} /><meshBasicMaterial color={flashCor} transparent opacity={flash * 0.85} />
          </mesh>
        )}
      </ThreeCanvas>
      {corte > 0.01 && <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: corte * 0.8}} />}
    </div>
  );
};
