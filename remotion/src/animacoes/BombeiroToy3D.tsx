import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';
import {criarGota, rosto} from './RoupaFrio';
import {vestirBombeiro} from './RoupaBombeiro';

// vd030 — bombeiro que sai de cabeça pela janela (ladder bail). Estilo BRINQUEDO + BALÕES, personagem do canal de bombeiro, corte lateral do prédio.
// Fases: pes (de pés a cabeça fica no calor) · cabeca (de cabeça, rente ao chão, escorrega) · andar_baixo (treino no 1º andar, amarrado) · teste (debug).
// Eventos (palavras): b1, b2 = quando entra cada balão (o som de cada entrada é amarrado ao mesmo evento no cenas.json).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const SILL = 0.92;                                           // peitoril (m acima do piso)
const ESC_ANG = (75 * Math.PI) / 180;                        // escada a 75°

const Seta: React.FC<{p: [number, number, number]; esc: number; op: number}> = ({p, esc, op}) => (
  <group position={p} scale={esc}>
    <mesh position={[0, 0.2, 0]}><cylinderGeometry args={[0.05, 0.05, 0.4, 8]} /><meshStandardMaterial color={VERM} transparent opacity={op} emissive={VERM} emissiveIntensity={0.6} /></mesh>
    <mesh position={[0, 0.5, 0]}><coneGeometry args={[0.15, 0.26, 8]} /><meshStandardMaterial color={VERM} transparent opacity={op} emissive={VERM} emissiveIntensity={0.6} /></mesh>
  </group>
);
const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; op?: number; emis?: number}> = ({p, s, c, op = 1, emis = 0}) => (
  <mesh position={p}><boxGeometry args={s} /><meshStandardMaterial color={c} transparent={op < 1} opacity={op} depthWrite={op >= 1} roughness={0.9} emissive={c} emissiveIntensity={emis} /></mesh>
);

// Prédio em corte: piso em y=0, parede da janela em x=0 (abertura de SILL a 2.1), teto 2.7; chão lá fora em yChao. `andares` = quanto da fachada aparece abaixo do piso.
const Predio: React.FC<{f: number; yChao: number; heatY: number; heat: boolean; fogo: boolean}> = ({f, yChao, heatY, heat, fogo}) => {
  const prof = -yChao;
  return (
    <group>
      {/* fundo da sala e laterais */}
      <Caixa p={[-1.6, 1.35, -1.3]} s={[4.8, 2.7, 0.15]} c="#e6c9a0" />
      <Caixa p={[-4.0, 1.35, 0]} s={[0.15, 2.7, 2.7]} c="#d9b98a" />
      {/* piso e teto da sala (fatias) */}
      <Caixa p={[-1.9, -0.12, 0]} s={[4.3, 0.24, 2.7]} c="#8a5e3b" />
      <Caixa p={[-1.9, 2.78, 0]} s={[4.3, 0.16, 2.7]} c="#d6d6d6" />
      {/* parede da fachada com janela: abaixo, acima e dois lados */}
      <Caixa p={[0.12, (SILL + yChao) / 2, 0]} s={[0.28, SILL - yChao, 2.7]} c="#b5533c" />
      <Caixa p={[0.12, (2.1 + 2.86) / 2, 0]} s={[0.28, 2.86 - 2.1, 2.7]} c="#b5533c" />
      <Caixa p={[0.12, (SILL + 2.1) / 2, 1.0]} s={[0.28, 2.1 - SILL, 0.7]} c="#b5533c" />
      <Caixa p={[0.12, (SILL + 2.1) / 2, -1.0]} s={[0.28, 2.1 - SILL, 0.7]} c="#b5533c" />
      <Caixa p={[0.12, SILL - 0.04, 0]} s={[0.4, 0.08, 1.3]} c="#e9e2d6" />
      {/* tijolinhos da fachada */}
      {Array.from({length: Math.round(prof * 2.2)}, (_, i) => <Caixa key={i} p={[0.28, yChao + 0.2 + i * 0.45, 0]} s={[0.02, 0.06, 2.55]} c="#8f3d2a" />)}
      {/* camada de calor e fumaça no alto da sala */}
      {heat && (
        <group>
          <Caixa p={[-1.9, (2.7 + heatY) / 2, 0]} s={[4.3, 2.7 - heatY, 2.6]} c="#ff3b30" op={0.3} emis={0.25} />
          {Array.from({length: 9}, (_, i) => {
            const ci = (f * 0.012 + i * 0.37) % 1;
            return <mesh key={'f' + i} position={[-3.4 + (i % 5) * 0.8 + Math.sin(f * 0.05 + i) * 0.15, 2.0 + ci * 0.6, -0.8 + (i % 3) * 0.7]}><sphereGeometry args={[0.38 + (i % 3) * 0.08, 10, 8]} /><meshStandardMaterial color={i % 2 ? '#3b3b44' : '#55555e'} transparent opacity={0.55} flatShading /></mesh>;
          })}
        </group>
      )}
      {fogo && Array.from({length: 4}, (_, i) => {
        const w = 1 + Math.sin(f * 0.3 + i * 2) * 0.18;
        return <group key={i} position={[-3.4 + i * 0.5, 0, -0.9 + (i % 2) * 0.6]}><mesh position={[0, 0.3 * w, 0]}><coneGeometry args={[0.28, 0.7 * w, 6]} /><meshStandardMaterial color="#ff8a1f" emissive="#ff6a00" emissiveIntensity={0.8} flatShading /></mesh><mesh position={[0, 0.2 * w, 0.04]}><coneGeometry args={[0.15, 0.4 * w, 6]} /><meshStandardMaterial color="#ffd23f" emissive="#ffb300" emissiveIntensity={0.8} flatShading /></mesh></group>;
      })}
    </group>
  );
};

// escada encostada logo abaixo do parapeito: topo em (0.46, SILL-0.1), desce a 75° até o chão
const Escada: React.FC<{yChao: number}> = ({yChao}) => {
  const topo = new THREE.Vector3(0.5, SILL - 0.1, 0);
  const comp = (topo.y - yChao) / Math.sin(ESC_ANG);
  const dir = new THREE.Vector3(Math.cos(ESC_ANG), -Math.sin(ESC_ANG), 0);
  const ang = Math.atan2(dir.y, dir.x) + Math.PI / 2;
  return (
    <group position={[topo.x, topo.y, 0]} rotation={[0, 0, ang]}>
      {[-0.3, 0.3].map((z) => <mesh key={z} position={[0, -comp / 2 + 0.3, z]}><boxGeometry args={[0.07, comp + 0.6, 0.07]} /><meshStandardMaterial color="#cfd3da" roughness={0.4} metalness={0.5} /></mesh>)}
      {Array.from({length: Math.floor(comp / 0.3)}, (_, i) => <mesh key={i} position={[0, -0.15 - i * 0.3, 0]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.025, 0.025, 0.6, 8]} /><meshStandardMaterial color="#cfd3da" roughness={0.4} metalness={0.5} /></mesh>)}
    </group>
  );
};

export const BombeiroToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const pers = usePersonagem('pers_chibi.glb', 1.7, true, 'padrao');
  const roupa = useMemo(() => (pers ? vestirBombeiro(pers) : null), [pers]);
  const gota = useMemo(() => (pers ? criarGota(pers) : null), [pers]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const T = (a: number, b: number, ease = false) => interpolate(f / dur, [a, b], [0, 1], ease ? suave : cl);
  const alto = fase === 'pes' || fase === 'cabeca';
  const yChao = alto ? -3.2 : -0.18;
  const baloes: Balao[] = [];
  const passo = Math.sin(f * 0.5);
  const sh = (a: number) => Math.sin(f * 2.7) * a;
  // posição/rotação do corpo: H = quadril no mundo; rz = giro no plano (0 em pé; +: cabeça p/ trás-esquerda; −π/2: deitado de cabeça p/ a janela)
  let H: [number, number] = [-1.2, 1.0 - 0.08], rz = 0, rx = 0;
  let pose: Record<string, [number, number, number]> = {};
  let cam: [number, number, number] = [-1, 1.2, 9], alvo: [number, number, number] = [-0.5, 1.0, 0];
  let heatY = 1.3, suor = 0, corda = 0, rope = false;
  const ESC = new THREE.Vector3(Math.cos(ESC_ANG), -Math.sin(ESC_ANG), 0);
  const topoE = new THREE.Vector3(0.5, SILL - 0.1, 0);

  if (fase === 'pes') {
    // anda até a janela (0-0.35), senta no peitoril e passa as pernas pra fora (0.35-0.6), fica com a cabeça no calor (0.6-1)
    const a = T(0, 0.38, true), s = T(0.38, 0.62, true);
    const hipsY = 0.62;                                                  // quadril em pé (pernas 0,62 m)
    H = [interpolate(a, [0, 1], [-1.9, -0.25]) + interpolate(s, [0, 1], [0, 0.4]), interpolate(s, [0, 1], [hipsY, SILL + 0.1])];
    rz = interpolate(s, [0, 1], [0, 0.42]);
    const L = Math.max(0, Math.sin(f * 0.5)) * (1 - s), R = Math.max(0, -Math.sin(f * 0.5)) * (1 - s);
    pose = {'LeftArm': [-0.3 + 0.6 * passo * (1 - s), 0, 0.15], 'RightArm': [-0.3 - 0.6 * passo * (1 - s), 0, -0.15], 'LeftForeArm': [-0.6 - s * 0.9, 0, 0], 'RightForeArm': [-0.6 - s * 0.9, 0, 0],
      'LeftUpLeg': [-0.6 * L - s * 0.5, 0, 0], 'LeftLeg ': [0.8 * L + s * 0.5, 0, 0], 'RightUpLeg': [-0.6 * R - s * 0.5, 0, 0], 'RightLeg ': [0.8 * R + s * 0.5, 0, 0], 'Spine1': [0, 0, sh(0.01) * s], 'Head 05': [0.05, 0, Math.sin(f * 0.2) * 0.06 * s]};
    suor = T(0.55, 0.95);
    cam = [-0.8, interpolate(k, [0, 1], [1.0, 1.5]), interpolate(k, [0, 1], [9.0, 5.6])]; alvo = [-0.7, interpolate(k, [0, 1], [0.9, 1.5]), 0];
    baloes.push({txt: 'CALOR SOBE', f0: e('b2', Math.round(dur * 0.55)), s: [0.5, 0.28], cor: 'v', tam: 1.35});
  } else if (fase === 'cabeca') {
    // rente ao chão: engatinha deitado (0-0.3), sobe no peitoril e mergulha (0.3-0.55), escorrega pela escada (0.55-1)
    const a = T(0, 0.3), b = T(0.3, 0.55, true), c = T(0.55, 1, true);
    const rastejo = Math.sin(f * 0.45);
    const subY = interpolate(b, [0, 1], [0.2, SILL + 0.06]);
    const sx = interpolate(a, [0, 1], [-2.6, -0.9]) + interpolate(b, [0, 1], [0, 0.95]);
    const dist = interpolate(c, [0, 1], [0, 2.1]);                      // quanto já desceu pela escada
    H = [sx + ESC.x * dist, subY + ESC.y * dist];
    rz = interpolate(b, [0, 0.6, 1], [-1.5, -1.3, -2.88]) - 0 + (c > 0 ? 0 : 0);
    if (b >= 1) { rz = -2.88; }
    const braco = -2.9 + rastejo * 0.2;
    pose = {'LeftArm': [braco, 0, 0.12], 'RightArm': [braco, 0, -0.12], 'LeftForeArm': [-0.25, 0, 0], 'RightForeArm': [-0.25, 0, 0],
      'LeftUpLeg': [-0.1 + rastejo * 0.25 * (1 - b), 0, 0], 'RightUpLeg': [-0.1 - rastejo * 0.25 * (1 - b), 0, 0], 'LeftLeg ': [0.25 + rastejo * 0.2, 0, 0], 'RightLeg ': [0.25 - rastejo * 0.2, 0, 0], 'Head 05': [-0.35, 0, 0], 'Spine1': [-0.1, 0, 0]};
    heatY = 1.3 - Math.sin(f * 0.1) * 0.03;
    cam = [interpolate(k, [0, 0.4, 1], [-1.4, -0.2, 1.4]), interpolate(k, [0, 0.4, 1], [0.9, 1.1, -1.0]), interpolate(k, [0, 0.4, 1], [6.8, 5.6, 6.6])]; alvo = [interpolate(k, [0, 0.4, 1], [-1.2, 0.0, 1.0]), interpolate(k, [0, 0.4, 1], [0.6, 0.9, -0.9]), 0];
    baloes.push({txt: 'RENTE AO CHÃO', f0: e('b1', 4), s: [0.5, 0.2], cor: 'a', tam: 1.05}, {txt: 'FORA DO CALOR', f0: e('b2', Math.round(dur * 0.55)), s: [0.5, 0.3], cor: 'g', tam: 1.15});
  } else if (fase === 'andar_baixo') {
    // treino no 1º andar: sai de cabeça preso pela corda, escorrega até o chão baixo
    rope = true;
    const b = T(0.1, 0.4, true), c = T(0.4, 0.95, true);
    const distE = interpolate(c, [0, 1], [0, 0.9]);
    H = [-0.3 + interpolate(b, [0, 1], [0, 0.65]) + ESC.x * distE, interpolate(b, [0, 1], [0.35, SILL + 0.06]) + ESC.y * distE];
    rz = interpolate(b, [0, 1], [-1.45, -2.88]);
    const braco = -2.9;
    pose = {'LeftArm': [braco, 0, 0.12], 'RightArm': [braco, 0, -0.12], 'LeftForeArm': [-0.2, 0, 0], 'RightForeArm': [-0.2, 0, 0], 'LeftUpLeg': [-0.1, 0, 0], 'RightUpLeg': [-0.1, 0, 0], 'LeftLeg ': [0.3, 0, 0], 'RightLeg ': [0.3, 0, 0], 'Head 05': [-0.3, 0, 0]};
    corda = interpolate(c, [0, 1], [0.6, 1]);
    cam = [interpolate(k, [0, 1], [-0.9, 1.5]), interpolate(k, [0, 1], [0.9, 0.35]), interpolate(k, [0, 1], [5.4, 4.3])]; alvo = [interpolate(k, [0, 1], [-0.2, 0.5]), interpolate(k, [0, 1], [0.6, 0.35]), 0];
    baloes.push({txt: 'ANDAR BAIXO', f0: e('b1', 6), s: [0.5, 0.2], cor: 'a', tam: 1.1}, {txt: 'AMARRADO', f0: e('b2', Math.round(dur * 0.6)), s: [0.5, 0.3], cor: 'g', tam: 1.25});
  } else if (fase === 'teste') {
    H = [(eventos.hx ?? -90) / 100, (eventos.hy ?? 60) / 100]; rz = (eventos.rz ?? 0) / 100; rope = !!eventos.rope;
    cam = [(eventos.cx ?? 0) / 100, (eventos.cy ?? 120) / 100, (eventos.cz ?? 900) / 100]; alvo = [(eventos.ax ?? -50) / 100, (eventos.ay ?? 100) / 100, 0];
    heatY = 1.3;
  }
  const baixo = fase === 'andar_baixo';
  if (pers) posar(pers, pose);
  if (roupa) { roupa.camada(0, 1); roupa.camada(1, baixo ? 1 : 0); }
  if (gota && pers) {
    const t = suor, x = 0.17, y = 0.86 - t * 0.25;
    gota.pos(x, y, rosto(x, y) + 0.006, 0.022 * Math.min(1, t * 4), 1 + t * 0.8, t > 0.02);
  }
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!roupa;
  const hipsLocal = pers ? -(0.563 - 0.236) * (pers.alt / 1.126) : -0.49;      // quadril em relação ao centro do corpo
  const hipsAmb = hipsLocal; 
  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#8fd3ff 0%,#cdeeff 55%,#eaf8ff 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.5} />
        <hemisphereLight args={['#ffffff', '#c9b79a', 1.5]} />
        <directionalLight position={[6, 10, 14]} intensity={2.1} color="#ffffff" />
        {/* chão lá fora + rua + árvores + caminhão de bombeiro ao longe */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[3, yChao - 0.01, -1]}><planeGeometry args={[40, 18]} /><meshStandardMaterial color="#7fcf63" flatShading /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[5.2, yChao + 0.01, 0.8]}><planeGeometry args={[14, 2.6]} /><meshStandardMaterial color="#5b5f6a" /></mesh>
        {[[6.6, -2.4, 1.0], [8.4, -3.2, 1.3], [-6, -3.2, 1.1]].map(([x, z, s], i) => (
          <group key={i} position={[x, yChao, z]} scale={s}><mesh position={[0, 0.6, 0]}><cylinderGeometry args={[0.14, 0.2, 1.2, 8]} /><meshStandardMaterial color="#8b5a2b" flatShading /></mesh><mesh position={[0, 1.9, 0]}><coneGeometry args={[0.9, 2.2, 8]} /><meshStandardMaterial color="#2fa66a" flatShading /></mesh></group>
        ))}
        <group position={[4.4, yChao, 0.9]}>
          <Caixa p={[0, 0.5, 0]} s={[2.4, 0.8, 1.0]} c="#e3342b" />
          <Caixa p={[1.35, 0.6, 0]} s={[0.9, 1.0, 1.0]} c="#e3342b" />
          <Caixa p={[1.55, 0.78, 0]} s={[0.4, 0.4, 1.02]} c="#bfe9ff" />
          <Caixa p={[-0.2, 1.0, 0]} s={[1.6, 0.14, 0.4]} c="#d9dde3" />
          {[-0.8, 0.8, 1.45].map((x, i) => <mesh key={i} position={[x, 0.2, 0.52]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.24, 0.24, 0.12, 12]} /><meshStandardMaterial color="#222" /></mesh>)}
        </group>
        <Predio f={f} yChao={yChao} heatY={heatY} heat={alto} fogo={alto} />
        <Escada yChao={yChao} />
        {/* setas de calor subindo (camada de calor) */}
        {alto && Array.from({length: 7}, (_, i) => { const ci = (f * 0.02 + i * 0.147) % 1; return <Seta key={i} p={[-3.3 + i * 0.5, 0.2 + ci * 1.6, 0.9 - (i % 3) * 0.6]} esc={0.8} op={Math.min(1, ci * 4) * (1 - ci * 0.6)} />; })}
        {/* corda de segurança do treino: da argola do arnês até a viga acima da janela (folga some quando estica) */}
        {rope && (() => {
          const ax = -0.4, ay = 2.25;
          const ex = H[0] - 0.2 * Math.cos(rz), ey = H[1] + 0.25;
          const pts = Array.from({length: 14}, (_, i) => { const t = i / 13; return new THREE.Vector3(ax + (ex - ax) * t, ay + (ey - ay) * t - Math.sin(t * Math.PI) * 0.25 * (1 - corda), 0.15); });
          return (<group><mesh position={[ax, ay, 0.15]}><sphereGeometry args={[0.07, 10, 8]} /><meshStandardMaterial color="#444" /></mesh>
            {pts.slice(0, -1).map((p, i) => { const q = pts[i + 1], mid = p.clone().add(q).multiplyScalar(0.5), d = q.clone().sub(p); return <mesh key={i} position={mid} quaternion={new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize())}><cylinderGeometry args={[0.022, 0.022, d.length(), 6]} /><meshStandardMaterial color={VERM} /></mesh>; })}</group>);
        })()}
        {pers && (
          <group position={[H[0], H[1], 0.25]} rotation={[0, 0, rz]}>
            <group position={[0, -hipsAmb, 0]} rotation={[0, Math.PI / 2, 0]}><primitive object={pers.cena} /></group>
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
