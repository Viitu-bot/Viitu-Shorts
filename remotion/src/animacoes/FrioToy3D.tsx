import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd029 — "Como as pessoas se vestem a 50 graus negativos?" · estilo BRINQUEDO + BALÕES (padrão aprovado 02/12).
// Mundo de gelo de desenho; o personagem do canal EM CORTE com as 3 camadas como cascas coloridas, ondas de calor, bolinhas de AR presas,
// gotas de SUOR e um termômetro gigante. Eventos em quadros (30 fps).
// Fases: termometro · globo · calor · ar · camadas · gota · suor · seca.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const AZUL = '#4aa8ff', LARANJA = '#ff9a3d', BRANCO = '#f4f7ff', VERM = '#ff3b30';

const Casca: React.FC<{r: number; cor: string; op: number; escala?: [number, number, number]; y?: number}> = ({r, cor, op, escala = [1, 1.18, 0.78], y = 0}) => (
  <mesh position={[0, y, 0]} scale={escala}><sphereGeometry args={[r, 28, 20]} /><meshStandardMaterial color={cor} transparent opacity={op} roughness={0.5} depthWrite={false} /></mesh>
);
const Bolinha: React.FC<{p: [number, number, number]; s: number; cor: string; op?: number}> = ({p, s, cor, op = 0.95}) => (
  <mesh position={p}><sphereGeometry args={[s, 12, 10]} /><meshStandardMaterial color={cor} transparent opacity={op} roughness={0.2} /></mesh>
);
// onda de calor: seta que sobe/sai do corpo
const Calor: React.FC<{x: number; y: number; z: number; rot: number; esc: number; op: number}> = ({x, y, z, rot, esc, op}) => (
  <group position={[x, y, z]} rotation={[0, 0, rot]} scale={esc}>
    <mesh position={[0, 0.25, 0]}><cylinderGeometry args={[0.07, 0.07, 0.5, 8]} /><meshStandardMaterial color={VERM} transparent opacity={op} emissive="#ff2a20" emissiveIntensity={0.5} /></mesh>
    <mesh position={[0, 0.65, 0]}><coneGeometry args={[0.2, 0.34, 8]} /><meshStandardMaterial color={VERM} transparent opacity={op} emissive="#ff2a20" emissiveIntensity={0.5} /></mesh>
  </group>
);

export const FrioToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri']);
  const pers = usePersonagem('pers_chibi.glb', 1.7, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const neve = useMemo(() => Array.from({length: 90}, (_, i) => [(random('nx' + i) - 0.5) * 16, random('ny' + i) * 14, -3 + random('nz' + i) * 6, 0.04 + random('nr' + i) * 0.07, 0.04 + random('ns' + i) * 0.06] as [number, number, number, number, number]), []);

  let cam: [number, number, number] = [0, 0.2, 9], alvo: [number, number, number] = [0, 0, 0];
  const baloes: Balao[] = [];
  let cena: React.ReactNode = null;
  let pose: Record<string, [number, number, number]> = {'RightArm': [0, 0, -0.5], 'LeftArm': [0, 0, 0.5]};
  let px = 0, py = 0, sc = 1, rotY = 0, tremor = 0;
  const mao = (a: number) => Math.sin(f * 1.5) * a;
  const TY = -0.15;                                   // centro do tronco do personagem (para as cascas)

  if (fase === 'termometro') {
    const temp = Math.round(interpolate(f, [4, dur - 8], [0, -50], {...cl, easing: Easing.in(Easing.quad)}));
    const frac = interpolate(f, [4, dur - 8], [0.62, 0.05], {...cl, easing: Easing.in(Easing.quad)});
    px = 1.25; tremor = Math.sin(f * 2.2) * 0.04;
    pose = {'RightArm': [0, 0, -0.9], 'LeftArm': [0, 0, 0.9]};
    cam = [mao(0.02), 0.2, interpolate(k, [0, 1], [15, 12.5])]; alvo = [0, 0, 0];
    cena = (
      <group position={[-1.9, 0, 0]} scale={0.8}>
        <mesh position={[0, 0.2, 0]}><cylinderGeometry args={[0.45, 0.45, 5.6, 20]} /><meshStandardMaterial color="#ffffff" transparent opacity={0.28} depthWrite={false} /></mesh>
        <mesh position={[0, -3.0, 0]}><sphereGeometry args={[0.95, 22, 18]} /><meshStandardMaterial color={VERM} emissive="#ff2a20" emissiveIntensity={0.35} /></mesh>
        <mesh position={[0, -2.9 + frac * 5.6 / 2, 0.05]} scale={[1, frac, 1]}><cylinderGeometry args={[0.28, 0.28, 5.6, 16]} /><meshStandardMaterial color={VERM} emissive="#ff2a20" emissiveIntensity={0.35} /></mesh>
        {Array.from({length: 11}, (_, i) => <mesh key={i} position={[0.55, -2.7 + i * 0.5, 0]}><boxGeometry args={[i % 5 === 0 ? 0.45 : 0.25, 0.06, 0.06]} /><meshStandardMaterial color="#334" /></mesh>)}
      </group>
    );
    baloes.push({txt: `${temp} °C`, f0: 3, s: [0.5, 0.2], cor: 'b', tam: 1.5 + (Math.abs(temp) / 50) * 0.6});
  } else if (fase === 'globo') {
    const rot = interpolate(f, [0, dur - 8], [Math.PI * 3.2, 0.9], {...cl, easing: Easing.out(Easing.cubic)});
    px = 0; py = 0;
    cam = [mao(0.02), 1.2, interpolate(k, [0, 1], [15, 12.5])]; alvo = [0, 1.2, 0];
    cena = (
      <group scale={0.62}>
        <group rotation={[0.35, rot, 0]}>
          <mesh><icosahedronGeometry args={[3.2, 2]} /><meshStandardMaterial color="#3fa3ff" flatShading /></mesh>
          {[[0.9, 0.4, 0.5, 1.5], [-1.4, 0.8, 1.2, 1.25], [0.4, -1.1, 1.8, 1.0], [-0.6, 1.7, -1.8, 1.1], [1.7, -0.5, -1.9, 0.9]].map(([x, y, z, r], i) => (
            <mesh key={i} position={[x * 0.9, y * 0.9, z * 0.9]}><icosahedronGeometry args={[r, 1]} /><meshStandardMaterial color="#6fd36a" flatShading /></mesh>
          ))}
          {/* pino da Sibéria (marcador) */}
          <group position={[0.2, 2.6, 1.7]} rotation={[-0.5, 0, 0]}>
            <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.05, 0.05, 1, 8]} /><meshStandardMaterial color="#444" /></mesh>
            <mesh position={[0.35, 0.85, 0]}><boxGeometry args={[0.7, 0.4, 0.05]} /><meshStandardMaterial color={VERM} /></mesh>
          </group>
        </group>
        {pers && f > dur * 0.5 && <group position={[0.35, 4.3, 1.6]} scale={0.8}><primitive object={pers.cena} /></group>}
      </group>
    );
    baloes.push({txt: 'ONDE MORA GENTE', f0: Math.round(dur * 0.45), s: [0.5, 0.18], cor: 'a', tam: 0.95});
  } else if (fase === 'calor') {
    tremor = Math.sin(f * 2.0) * 0.03;
    cam = [interpolate(k, [0, 1], [-2.2, 2.2]) + mao(0.02), 0.5, interpolate(k, [0, 1], [10.5, 8.8])]; alvo = [0, 0, 0];
    cena = (
      <group>
        {Array.from({length: 12}, (_, i) => {
          const a = (i / 12) * Math.PI * 2, ciclo = ((f * 0.03 + i * 0.37) % 1);
          const rr = 0.9 + ciclo * 2.6;
          return <Calor key={i} x={Math.cos(a) * rr} y={TY + Math.sin(a) * rr * 1.15} z={0.4} rot={a - Math.PI / 2} esc={0.9} op={Math.max(0, 1 - ciclo)} />;
        })}
      </group>
    );
    baloes.push({txt: 'O SEGREDO', f0: 4, s: [0.5, 0.18], cor: 'v', tam: 1.3});
  } else if (fase === 'ar') {
    cam = [interpolate(k, [0, 1], [2, -2]) + mao(0.02), 0.4, 9.2]; alvo = [0, 0, 0];
    const n = Math.round(interpolate(f, [4, dur - 10], [0, 26], cl));
    cena = (
      <group>
        <Casca r={0.8} cor={BRANCO} op={0.14} y={TY} />
        <Casca r={1.0} cor={LARANJA} op={0.1} y={TY} />
        {Array.from({length: n}, (_, i) => {
          const a = (i / 26) * Math.PI * 2 * 2.3, rr = 0.88 + (i % 2) * 0.15;
          return <Bolinha key={i} p={[Math.cos(a) * rr * 0.95, TY + Math.sin(a) * rr * 1.12, 0.35 * Math.cos(a * 1.7)]} s={0.09 + (i % 3) * 0.02} cor="#9ed8ff" />;
        })}
        {Array.from({length: 8}, (_, i) => { const a = (i / 8) * Math.PI * 2; return <Calor key={'c' + i} x={Math.cos(a) * 0.55} y={TY + Math.sin(a) * 0.62} z={0.5} rot={a - Math.PI / 2} esc={0.45} op={0.9} />; })}
      </group>
    );
    baloes.push({txt: 'AR PARADO = ISOLANTE', f0: 6, s: [0.5, 0.17], cor: 'b', tam: 0.9});
  } else if (fase === 'camadas') {
    cam = [interpolate(k, [0, 1], [-2.5, 2.5]) + mao(0.02), 0.5, interpolate(k, [0, 1], [10, 8.6])]; alvo = [0, 0, 0];
    const pop = (t0: number) => interpolate(f, [t0, t0 + 10], [0.2, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
    const op = (t0: number) => interpolate(f, [t0, t0 + 6], [0, 1], cl);
    cena = (
      <group>
        <group scale={pop(2)}><Casca r={0.8} cor={BRANCO} op={0.3 * op(2)} y={TY} /></group>
        <group scale={pop(20)}><Casca r={0.98} cor={LARANJA} op={0.26 * op(20)} y={TY} /></group>
        <group scale={pop(38)}><Casca r={1.16} cor={AZUL} op={0.3 * op(38)} y={TY} /></group>
      </group>
    );
    baloes.push({txt: '1ª BASE', f0: 3, s: [0.3, 0.2], cor: 'b', tam: 0.8}, {txt: '2ª ISOLANTE', f0: 21, s: [0.7, 0.2], cor: 'a', tam: 0.8}, {txt: '3ª CASCA', f0: 39, s: [0.5, 0.13], cor: 'g', tam: 0.8});
  } else if (fase === 'gota') {
    const tr = f < 10 ? Math.sin(f * 2.6) * 0.05 * (1 - f / 10) : 0;
    cam = [tr, 1.35, interpolate(k, [0, 1], [7.5, 5.2])]; alvo = [0, 1.15, 0];
    const gy = interpolate(f, [4, dur], [1.35, 0.72], cl);
    cena = <Bolinha p={[0.1, gy, 1.0]} s={0.085} cor="#4aa8ff" />;
    baloes.push({txt: '?!', f0: 3, s: [0.5, 0.2], cor: 'v', tam: 2.0});
  } else if (fase === 'suor') {
    cam = [interpolate(k, [0, 1], [2.5, -2.5]) + mao(0.02), 0.4, 9.4]; alvo = [0, 0, 0];
    const molha = interpolate(f, [6, dur - 20], [0, 1], cl);
    const sumiu = interpolate(f, [10, dur - 16], [1, 0], cl);
    cena = (
      <group>
        <Casca r={0.8} cor={molha > 0.3 ? '#6fb8ff' : BRANCO} op={0.32} y={TY} />
        <Casca r={0.98} cor={LARANJA} op={0.16} y={TY} />
        <Casca r={1.16} cor={AZUL} op={0.18} y={TY} />
        {Array.from({length: 26}, (_, i) => {
          if (i / 26 > sumiu) return null;
          const a = (i / 26) * Math.PI * 2 * 2.3, rr = 0.88 + (i % 2) * 0.15;
          return <Bolinha key={i} p={[Math.cos(a) * rr * 0.95, TY + Math.sin(a) * rr * 1.12, 0.35 * Math.cos(a * 1.7)]} s={0.09} cor="#9ed8ff" />;
        })}
        {Array.from({length: 14}, (_, i) => { const a = (i / 14) * Math.PI * 2, c2 = ((f * 0.04 + i * 0.29) % 1); return <Bolinha key={'g' + i} p={[Math.cos(a) * 0.7, TY + Math.sin(a) * 0.82 - c2 * 0.15, 0.55]} s={0.09 + molha * 0.05} cor="#2f8fff" op={molha} />; })}
        {Array.from({length: 10}, (_, i) => { const a = (i / 10) * Math.PI * 2, c2 = ((f * 0.035 + i * 0.41) % 1) * molha; return <Calor key={'h' + i} x={Math.cos(a) * (0.95 + c2 * 2.4)} y={TY + Math.sin(a) * (1.1 + c2 * 2.6)} z={0.4} rot={a - Math.PI / 2} esc={0.6} op={molha * (1 - c2)} />; })}
      </group>
    );
    baloes.push({txt: 'SUOR = INIMIGO', f0: 8, s: [0.5, 0.17], cor: 'v', tam: 1.05});
  } else if (fase === 'seca') {
    cam = [interpolate(k, [0, 1], [-2.5, 2.5]) + mao(0.02), 0.4, 9.2]; alvo = [0, 0, 0];
    const seca = interpolate(f, [6, dur - 12], [0, 1], cl);
    cena = (
      <group>
        <Casca r={0.8} cor={seca > 0.5 ? BRANCO : '#6fb8ff'} op={0.32} y={TY} />
        <Casca r={0.98} cor={LARANJA} op={0.16} y={TY} />
        <Casca r={1.16} cor={AZUL} op={0.18} y={TY} />
        {Array.from({length: 22}, (_, i) => {
          if (i / 22 > seca) return null;
          const a = (i / 22) * Math.PI * 2 * 2.3, rr = 0.88 + (i % 2) * 0.15;
          return <Bolinha key={i} p={[Math.cos(a) * rr * 0.95, TY + Math.sin(a) * rr * 1.12, 0.35 * Math.cos(a * 1.7)]} s={0.09} cor="#9ed8ff" />;
        })}
        {Array.from({length: 14}, (_, i) => { const a = (i / 14) * Math.PI * 2, c2 = ((f * 0.05 + i * 0.29) % 1); return <Bolinha key={'g' + i} p={[Math.cos(a) * (0.75 + c2 * 2.0), TY + Math.sin(a) * (0.85 + c2 * 2.2), 0.6]} s={0.09 * (1 - c2 * 0.5)} cor="#2f8fff" op={(1 - seca * 0.7) * (1 - c2)} />; })}
      </group>
    );
    baloes.push({txt: 'TIRA O SUOR', f0: 6, s: [0.5, 0.17], cor: 'g', tam: 1.1});
  }
  if (pers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;
  const fundo = 'linear-gradient(180deg,#9fdcff 0%,#cdeeff 45%,#f1fbff 100%)';
  return (
    <div style={{position: 'absolute', inset: 0, background: fundo}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo={false} forca={0.45} />
        <hemisphereLight args={['#ffffff', '#b6d8ff', 1.7]} />
        <directionalLight position={[6, 10, 14]} intensity={2.0} color="#ffffff" />
        {/* chão de neve, montanhas e pinheiros de desenho ao fundo */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -3.6, -2]}><planeGeometry args={[80, 40]} /><meshStandardMaterial color="#ffffff" flatShading /></mesh>
        {[[-7, -1.2, -9, 4.2], [6.5, -0.8, -11, 5.2], [-1.5, -1.6, -13, 4.6]].map(([x, y, z, s], i) => <mesh key={i} position={[x, y, z]}><coneGeometry args={[s, s * 1.6, 5]} /><meshStandardMaterial color={i % 2 ? '#bcd9f5' : '#d3e6fa'} flatShading /></mesh>)}
        {[[-4.6, -3.1, -4], [4.8, -3.1, -5], [-5.8, -3.1, -7], [6.2, -3.1, -8]].map(([x, y, z], i) => (
          <group key={i} position={[x, y, z]}><mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.15, 0.2, 1, 8]} /><meshStandardMaterial color="#8b5a2b" flatShading /></mesh><mesh position={[0, 1.7, 0]}><coneGeometry args={[0.9, 2.2, 8]} /><meshStandardMaterial color="#2fa66a" flatShading /></mesh><mesh position={[0, 2.1, 0]}><coneGeometry args={[0.55, 1.2, 8]} /><meshStandardMaterial color="#e8f6ff" flatShading /></mesh></group>
        ))}
        {neve.map(([x, y, z, r, v], i) => <mesh key={i} position={[x + Math.sin(f * 0.05 + i) * 0.3, ((y - f * v * 1.6) % 14 + 14) % 14 - 7, z]}><sphereGeometry args={[r, 6, 6]} /><meshBasicMaterial color="#ffffff" /></mesh>)}
        {cena}
        {fase !== 'globo' && pers && <group position={[px + tremor, py, 0.2]} scale={sc} rotation={[0, rotY, 0]}><primitive object={pers.cena} /></group>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
