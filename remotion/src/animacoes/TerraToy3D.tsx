import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd028 — "E se você cavar um buraco até o outro lado da Terra?" · estilo BRINQUEDO + BALÕES (aprovado 02/12).
// A TERRA de brinquedo em CORTE (discos coloridos: crosta, manto, núcleo) com um túnel reto de ponta a ponta; o personagem do canal cai,
// passa do centro, sobe, chega parado do outro lado; o ar vira parede; ele vai e volta e para no centro. Eventos em quadros (30 fps).
// Fases (uma por cena): pula · cai · nucleo · sobe · relogio · chega · reacao · ar · pendulo · espelho.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const R = 10;                                       // raio da Terra de brinquedo
const Z0 = 0.6;                                     // meia espessura da fatia

const Camada: React.FC<{r: number; z: number; cor: string}> = ({r, z, cor}) => (
  <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 0, 0]} castShadow receiveShadow>
    <cylinderGeometry args={[r, r, z * 2, 64]} /><meshStandardMaterial color={cor} flatShading roughness={0.8} />
  </mesh>
);
const Arvore: React.FC<{x: number; y: number; rot: number; s?: number}> = ({x, y, rot, s = 1}) => (
  <group position={[x, y, Z0 + 0.1]} rotation={[0, 0, rot]} scale={s}>
    <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.12, 0.17, 1, 8]} /><meshStandardMaterial color="#8b5a2b" flatShading /></mesh>
    <mesh position={[0, 1.5, 0]}><icosahedronGeometry args={[0.9, 1]} /><meshStandardMaterial color="#4cc95a" flatShading /></mesh>
  </group>
);

export const TerraToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri']);
  const pers = usePersonagem('pers_chibi.glb', 1.5, true, 'padrao');
  const mCasa = useModelo('toy_house.glb');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const casa = useMemo(() => {
    if (!mCasa) return null;
    const c = mCasa.clone(true); const t = mCasa.userData.tamanho as THREE.Vector3;
    c.scale.setScalar(2.2 / Math.max(t.x, t.y, t.z)); c.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(c); c.position.y -= b.min.y;
    const g = new THREE.Group(); g.add(c); return g;
  }, [mCasa]);
  const estrelas = useMemo(() => Array.from({length: 70}, (_, i) => [(random('ex' + i) - 0.5) * 120, (random('ey' + i) - 0.5) * 140, -22 - random('ez' + i) * 20, 0.12 + random('er' + i) * 0.28] as [number, number, number, number]), []);

  // posição/pose do personagem e câmera por fase (y ao longo do túnel; topo = +R, fundo = −R)
  let py = R, px = 0, tilt = 0, parado = false;
  let cam: [number, number, number] = [0, 6, 30], alvo: [number, number, number] = [0, 6, 0];
  const baloes: Balao[] = [];
  const mao = (a: number) => Math.sin(f * 1.5) * a;
  let setas: React.ReactNode = null;
  let gelatina: React.ReactNode = null;
  let pose: Record<string, [number, number, number]> = {'RightArm': [0, 0, -1.3], 'LeftArm': [0, 0, 1.3]};   // braços abertos (queda)
  let rotY = 0;

  if (fase === 'pula') {
    const tp = e('pula', 12);
    px = f < tp ? interpolate(f, [0, tp], [-2.4, 0], suave) : 0;
    const dt = Math.max(0, f - tp) / 30;
    py = f < tp ? R + Math.abs(Math.sin((f / tp) * Math.PI)) * 0.5 : R - 0.5 * 4.2 * dt * dt;
    pose = f < tp ? {'RightArm': [0, 0, -0.4], 'LeftArm': [0, 0, 0.4]} : {'RightArm': [0, 0, -1.4], 'LeftArm': [0, 0, 1.4]};
    cam = [interpolate(k, [0, 1], [-5, 3]) + mao(0.01), interpolate(k, [0, 1], [8, 9]), interpolate(k, [0, 1], [30, 17])];
    alvo = [0, interpolate(k, [0, 1], [8, 6.8]), 0];
    baloes.push({txt: 'QUEDA GRÁTIS', f0: tp + 4, s: [0.5, 0.2], cor: 'a', tam: 1.15});
  } else if (fase === 'cai') {
    py = interpolate(k, [0, 1], [6.5, 4.0], {...cl, easing: Easing.in(Easing.quad)});
    pose = {'RightArm': [0, 0, -1.5 + Math.sin(f * 0.5) * 0.15], 'LeftArm': [0, 0, 1.5 - Math.sin(f * 0.5) * 0.15]};
    cam = [mao(0.02), py + 1.0, 14 - k * 2.5];
    alvo = [0, py, 0];
    baloes.push({txt: 'CROSTA', f0: 2, f1: 14, s: [0.3, 0.72], cor: 'b', tam: 0.7}, {txt: 'MANTO', f0: 18, f1: 32, s: [0.3, 0.72], cor: 'b', tam: 0.7}, {txt: 'AQUI COMEÇA A VELOCIDADE', f0: 34, s: [0.5, 0.2], cor: 'a', tam: 0.8});
  } else if (fase === 'veloz') {
    py = interpolate(k, [0, 1], [4.0, 2.6]);
    pose = {'RightArm': [0, 0, -1.55], 'LeftArm': [0, 0, 1.55]};
    cam = [Math.sin(f * 2.3) * 0.05, py + 1.2, interpolate(k, [0, 1], [11, 9])];
    alvo = [0, py, 0];
    setas = Array.from({length: 22}, (_, i) => {
      const xx = (random('vx' + i) - 0.5) * 3.2, sp = 0.9 + random('vs' + i) * 1.1, y0 = random('vy' + i) * 22;
      const yy = ((y0 + f * sp * 1.4) % 22) - 11 + py;
      return Math.abs(xx) < 0.7 ? null : <mesh key={i} position={[xx, yy, 1.5]}><boxGeometry args={[0.07, 2.2 + sp, 0.05]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8} /></mesh>;
    });
    baloes.push({txt: '28 MIL KM/H', f0: 3, s: [0.5, 0.2], cor: 'v', tam: 1.7});
  } else if (fase === 'centro') {
    py = 0; parado = true;
    pose = {'RightArm': [0, 0, -0.5], 'LeftArm': [0, 0, 0.5]};
    const dist = interpolate(f, [0, dur - 4], [6, 46], {...cl, easing: Easing.inOut(Easing.cubic)});
    cam = [0, 0.6, dist]; alvo = [0, 0, 0];
    baloes.push({txt: 'PAROU NO CENTRO', f0: 6, s: [0.5, 0.18], cor: 'a', tam: 1.0});
  } else if (fase === 'nucleo') {
    py = interpolate(k, [0, 1], [2.6, -2.6]);
    const cruzou = py < 0;
    pose = {'RightArm': [0, 0, -1.4], 'LeftArm': [0, 0, 1.4]};
    cam = [interpolate(k, [0, 1], [-2.5, 2.5]) + mao(0.015), 0.4, 11];
    alvo = [0, py * 0.25, 0];
    if (cruzou) setas = [-1.9, 1.9].map((x) => <group key={x} position={[x, -0.3 + Math.sin(f * 0.4) * 0.08, 1.4]}><mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.18, 0.18, 1, 10]} /><meshStandardMaterial color="#ff3b30" flatShading /></mesh><mesh position={[0, 1.25, 0]}><coneGeometry args={[0.5, 0.8, 10]} /><meshStandardMaterial color="#ff3b30" flatShading /></mesh></group>);
    baloes.push({txt: 'AGORA A GRAVIDADE FREIA', f0: 10, s: [0.5, 0.2], cor: 'v', tam: 0.9});
  } else if (fase === 'sobe') {
    py = interpolate(k, [0, 1], [-3.6, 5.5], {...cl, easing: Easing.out(Easing.quad)});
    pose = {'RightArm': [0, 0, -1.0], 'LeftArm': [0, 0, 1.0]};
    cam = [mao(0.02), py + 0.8, 12.5];
    alvo = [0, py + 0.4, 0];
    baloes.push({txt: '⬆ SOBE FREANDO', f0: 6, s: [0.5, 0.2], cor: 'g', tam: 1.0});
  } else if (fase === 'relogio') {
    py = interpolate(k, [0, 1], [5.5, 8.6], {...cl, easing: Easing.out(Easing.cubic)});
    pose = {'RightArm': [0, 0, -0.7], 'LeftArm': [0, 0, 0.7]};
    cam = [mao(0.02), py + 0.6, 12.5];
    alvo = [0, py + 0.3, 0];
    const min = Math.round(interpolate(f, [2, dur - 6], [0, 42], cl));
    baloes.push({txt: `${min} MIN`, f0: 2, s: [0.5, 0.2], cor: 'a', tam: 1.5});
  } else if (fase === 'chega') {
    py = interpolate(f, [0, dur * 0.6], [9.2, 11.4], {...cl, easing: Easing.out(Easing.cubic)});
    parado = f > dur * 0.6;
    pose = {'RightArm': [0, 0, -0.5], 'LeftArm': [0, 0, 0.5]};
    cam = [mao(0.01), py + 0.9, interpolate(k, [0, 1], [13, 9])];
    alvo = [0, py + 0.9, 0];
    baloes.push({txt: 'CHEGOU PARADO', f0: Math.round(dur * 0.55), s: [0.5, 0.2], cor: 'g', tam: 1.1});
  } else if (fase === 'reacao') {
    py = 11.4; parado = true;
    pose = {'RightArm': [0, 0, -0.3], 'LeftArm': [0, 0, 0.3], 'Head': [0, 0, 0]};
    const tremor = f < 12 ? Math.sin(f * 2.6) * 0.06 * (1 - f / 12) : 0;
    cam = [tremor, py + 1.5, interpolate(k, [0, 1], [8.2, 6.2])];
    alvo = [0, py + 1.45, 0];
    baloes.push({txt: '?!', f0: 4, s: [0.5, 0.24], cor: 'v', tam: 2.2});
  } else if (fase === 'ar') {
    const tb = e('bate', 20);
    const queda = interpolate(f, [0, tb], [9, 4.6], {...cl, easing: Easing.in(Easing.quad)});
    const dt = Math.max(0, f - tb);
    py = f < tb ? queda : 4.6 + Math.exp(-dt / 6) * Math.abs(Math.sin(dt * 0.5)) * 0.9 - Math.min(dt, 10) * 0.0;
    pose = {'RightArm': [0, 0, -1.4 + (f >= tb ? Math.sin(dt * 0.9) * 0.2 : 0)], 'LeftArm': [0, 0, 1.4 - (f >= tb ? Math.sin(dt * 0.9) * 0.2 : 0)]};
    const wob = f >= tb ? Math.exp(-dt / 8) * Math.sin(dt * 0.7) * 0.18 : 0;
    gelatina = <mesh position={[0, 0, 1.0]} scale={[1 + wob, 1 - wob, 1]}><boxGeometry args={[2.3, 9, 0.9]} /><meshStandardMaterial color="#35b6ff" emissive="#1a86d0" emissiveIntensity={0.5} transparent opacity={0.65} roughness={0.15} /></mesh>;
    cam = [mao(0.02), 5.3, interpolate(k, [0, 1], [11, 8.5])];
    alvo = [0, 4.6, 0];
    baloes.push({txt: 'AR = PAREDE', f0: tb, s: [0.5, 0.2], cor: 'v', tam: 1.2});
  } else if (fase === 'pendulo') {
    py = 8.6 * Math.exp(-f / 30) * Math.cos(f * 0.17);
    pose = {'RightArm': [0, 0, -1.2], 'LeftArm': [0, 0, 1.2]};
    cam = [mao(0.02), 0.3 + py * 0.15, 15];
    alvo = [0, py * 0.18, 0];
    baloes.push({txt: 'NUNCA CHEGA', f0: 10, s: [0.5, 0.2], cor: 'v', tam: 1.2});
  } else if (fase === 'espelho') {
    py = R + 0.0; px = 1.5; parado = true;
    pose = {'RightArm': [0, 0, -0.35], 'LeftArm': [-1.4, 0, 0.9]};       // aponta pro buraco
    cam = [0.75 + mao(0.01), R + 1.6, interpolate(k, [0, 1], [11, 8])];
    alvo = [0.75, R + 1.4, 0];
    baloes.push({txt: 'PULARIA?', f0: 6, s: [0.5, 0.2], cor: 'a', tam: 1.5});
  }
  if (pers) posar(pers, {...pose, ...(parado ? {'Head': [0, Math.sin(f * 0.12) * 0.18, 0]} : {})});

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!mCasa && !!casa;
  const fundo = 'linear-gradient(180deg,#1d1a6b 0%,#3a2f9b 45%,#7b5fd1 100%)';
  return (
    <div style={{position: 'absolute', inset: 0, background: fundo}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo={false} forca={0.5} />
        <hemisphereLight args={['#ffffff', '#8f86d8', 1.6]} />
        <directionalLight position={[8, 14, 20]} intensity={2.2} color="#fff0d0" />
        {estrelas.map(([x, y, z, r], i) => <mesh key={i} position={[x, y, z]}><sphereGeometry args={[r, 6, 6]} /><meshBasicMaterial color="#fffbe0" /></mesh>)}
        {/* TERRA de brinquedo em corte */}
        <group>
          <Camada r={R} z={Z0} cor="#9a6334" />
          <Camada r={R - 1.3} z={Z0 + 0.06} cor="#ff9a3d" />
          <Camada r={R - 4.6} z={Z0 + 0.12} cor="#ffd23f" />
          <Camada r={2.5} z={Z0 + 0.18} cor="#ff4d4d" />
          <mesh rotation={[0, 0, 0]} position={[0, 0, 0]}><torusGeometry args={[R + 0.25, 0.32, 8, 80]} /><meshStandardMaterial color="#58c95a" flatShading /></mesh>
          {/* túnel reto de ponta a ponta */}
          <mesh position={[0, 0, Z0 + 0.3]}><boxGeometry args={[2.0, R * 2 + 1.2, 0.2]} /><meshStandardMaterial color="#2a1a14" roughness={1} /></mesh>
          {/* casinhas e árvores nas bordas, no topo e no fundo, ao lado do buraco */}
          {casa && <primitive object={casa} position={[-3.2, R + 0.35, 0.5]} rotation={[0, 0, 0.32]} />}
          {casa && <primitive object={casa.clone()} position={[3.6, -R - 0.35, 0.5]} rotation={[0, 0, Math.PI - 0.3]} />}
          <Arvore x={-5.6} y={R - 0.55} rot={0.6} s={0.9} /><Arvore x={5.4} y={R - 0.65} rot={-0.57} s={1.1} /><Arvore x={-6} y={-R + 0.7} rot={Math.PI - 0.65} /><Arvore x={6} y={-R + 0.6} rot={Math.PI + 0.6} s={0.9} />
        </group>
        {gelatina}
        {setas}
        {pers && <group position={[px, py + (fase === 'espelho' || fase === 'chega' || fase === 'reacao' ? 0.75 : 0), Z0 + 1.1]} rotation={[0, rotY, tilt]}><primitive object={pers.cena} /></group>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
