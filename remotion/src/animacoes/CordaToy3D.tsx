import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd069 — O alpinista que cortou a corda do parceiro. Mapa: projetos/vd069_corda/direcao.md
// O boneco do canal faz os dois: de preto (quem segura) e de laranja (o amigo da perna quebrada).
// Fases:
//   gancho   · de lado: o amigo pendurado, a lâmina na corda; ela arrebenta no b1 e ele começa a cair
//   corte    · a corda esticada, a lâmina chega e ela arrebenta no b1 (CORTOU!)
//   voce     · o boneco aponta pra quem assiste (VOCÊ TAMBÉM! no b1)
//   perna    · no alto da montanha (PERU, 1985), corte no c2, o de laranja escorrega e quebra a perna (CRAC! no b1)
//   descida  · de lado: o de preto sentado na neve desce o amigo, que fica pendurado no ar (NO AR! no b1)
//   puxa     · o de preto escorrega para a beirada (VÃO OS DOIS! no b1)
//   hora     · o relógio gira (1H30 no b1) e a corda arrebenta (b2)
//   fenda    · o de laranja cai no fundo da fenda de gelo (FENDA! no b1), vista de cima
//   rasteja  · o de laranja se arrasta até a barraca (DIA 1 → 2 → 3)
//   defende  · os dois juntos; o de laranja bate no ombro do outro (FEZ CERTO! no b1)
//   cta      · o boneco com a corda na mão olha pra câmera (CORTA? no b1, SEGURA? no b2)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.4;

const canvasTex = (w: number, h: number, desenha: (x: CanvasRenderingContext2D) => void) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  desenha(c.getContext('2d')!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

const Corda: React.FC<{pts: THREE.Vector3[]; cor?: string; r?: number}> = ({pts, cor = '#e8412c', r = 0.028}) => {
  const geo = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0.2), 60, r, 8, false), [pts, r]);
  return <mesh geometry={geo}><meshStandardMaterial color={cor} roughness={0.7} emissive={cor} emissiveIntensity={0.18} /></mesh>;
};

// montanhas ao longe, com neve no topo
const Serra: React.FC = () => (
  <group>
    {[[-9, -26, 6, 9], [-2, -32, 8, 12], [7, -28, 6.5, 10], [14, -34, 8, 11], [-16, -34, 8, 10]].map(([x, z, r, h], i) => (
      <group key={i} position={[x, -5, z]}>
        <mesh position={[0, h / 2, 0]} rotation={[0, i * 0.9, 0]}><coneGeometry args={[r, h, 6]} /><meshStandardMaterial color="#76879d" roughness={1} flatShading /></mesh>
        <mesh position={[0, h * 0.8, 0]} rotation={[0, i * 0.9, 0]}><coneGeometry args={[r * 0.42, h * 0.42, 6]} /><meshStandardMaterial color="#f4f8ff" roughness={0.9} flatShading /></mesh>
      </group>
    ))}
  </group>
);

// lâmina pequena de montanha na mão enluvada (ferramenta de cortar corda, sem detalhe de marca)
const Lamina: React.FC<{p: [number, number, number]; s?: number; rz?: number}> = ({p, s = 1, rz = 0.95}) => (
  <group position={p} scale={s} rotation={[0, 0, rz]}>
    <mesh position={[0.02, 0, 0]}><boxGeometry args={[0.34, 0.07, 0.016]} /><meshStandardMaterial color="#f2f6fb" metalness={0.85} roughness={0.18} emissive="#7a8696" emissiveIntensity={0.35} /></mesh>
    <mesh position={[0.235, 0, 0]} rotation={[0, 0, -Math.PI / 2]} scale={[1, 1, 0.25]}><coneGeometry args={[0.035, 0.09, 4]} /><meshStandardMaterial color="#f2f6fb" metalness={0.85} roughness={0.18} emissive="#7a8696" emissiveIntensity={0.35} /></mesh>
    <mesh position={[-0.24, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.052, 0.052, 0.24, 14]} /><meshStandardMaterial color="#c0272d" roughness={0.45} /></mesh>
    {[0, 1, 2].map((i) => <mesh key={i} position={[-0.3 + i * 0.065, -0.02, 0.045]}><sphereGeometry args={[0.052, 16, 12]} /><meshStandardMaterial color="#2a2d36" roughness={0.75} /></mesh>)}
    <mesh position={[-0.33, 0.045, 0.02]} scale={[1.5, 1, 1]}><sphereGeometry args={[0.055, 16, 12]} /><meshStandardMaterial color="#2a2d36" roughness={0.75} /></mesh>
  </group>
);

export const CordaToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const T = f / fps;
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const balanco = Math.sin(T * 1.7) * 0.012;
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const temPreto = fase !== 'corte' && fase !== 'rasteja' && fase !== 'fenda';
  const temLaranja = ['gancho', 'perna', 'descida', 'puxa', 'hora', 'fenda', 'rasteja', 'defende'].includes(fase);
  const eu = usePersonagem(temPreto ? 'pers_chibi.glb' : '', ALT, true, 'padrao');
  const amigo = usePersonagem(temLaranja ? 'pers_chibi.glb' : '', ALT, true, 'preso');

  const rocha = useMemo(() => canvasTex(512, 512, (x) => {
    x.fillStyle = '#5d626b'; x.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 420; i++) {
      const cx = random(`rx${i}`) * 512, cy = random(`ry${i}`) * 512, r = 6 + random(`rr${i}`) * 34;
      const t = 70 + Math.floor(random(`rc${i}`) * 70);
      x.fillStyle = `rgba(${t},${t + 4},${t + 12},0.55)`;
      x.beginPath(); x.moveTo(cx - r, cy); x.lineTo(cx - r * 0.3, cy - r * 0.6); x.lineTo(cx + r * 0.8, cy - r * 0.2); x.lineTo(cx + r * 0.4, cy + r * 0.5); x.closePath(); x.fill();
    }
    x.strokeStyle = 'rgba(235,242,255,0.75)'; x.lineWidth = 5;
    for (let i = 0; i < 26; i++) { const cx = random(`ln${i}x`) * 512, cy = random(`ln${i}y`) * 512; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + 24 + random(`ln${i}w`) * 50, cy + (random(`ln${i}h`) - 0.5) * 14); x.stroke(); }
  }), []);
  const relogio = useMemo(() => canvasTex(256, 256, (x) => {
    x.fillStyle = '#ffffff'; x.beginPath(); x.arc(128, 128, 122, 0, 7); x.fill();
    x.strokeStyle = '#1c2233'; x.lineWidth = 12; x.stroke();
    x.lineWidth = 7;
    for (let i = 0; i < 12; i++) { const a = (i / 12) * Math.PI * 2; x.beginPath(); x.moveTo(128 + Math.cos(a) * 96, 128 + Math.sin(a) * 96); x.lineTo(128 + Math.cos(a) * 112, 128 + Math.sin(a) * 112); x.stroke(); }
  }), []);

  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 1.4, 5.5], alvo: [number, number, number] = [0, 0.8, 0];
  const fov = 40;
  let flash = 0, nevasca = 0.45, ceu = 'linear-gradient(180deg,#6fa8dd 0%,#dcebf7 75%)', nevoa = '#d5e4f2';
  type Boneco = {pos: [number, number, number]; ry: number; rx: number; rz: number; pose: Pose};
  const preto: Boneco = {pos: [0, 0, 0], ry: 0, rx: 0, rz: 0, pose: {}};
  const laranja: Boneco = {pos: [0.8, 0, 0], ry: 0, rx: 0, rz: 0, pose: {}};
  const braços = (frente: number, q = 1): Pose => ({'LeftArm': [-1.35 * frente, -0.1, 1.1 - 0.85 * frente * q], 'LeftForeArm': [0, 0.55 * frente, 0], 'RightArm': [-1.35 * frente, 0.1, -1.1 + 0.85 * frente * q], 'RightForeArm': [0, -0.55 * frente, 0]});
  const sentado: Pose = {'LeftUpLeg': [-1.35, 0, 0.12], 'RightUpLeg': [-1.35, 0, -0.12], 'LeftLeg ': [0.45, 0, 0], 'RightLeg ': [0.45, 0, 0], 'Spine1': [-0.22, 0, 0]};
  let cordas: THREE.Vector3[][] = [];
  const s = (x: number) => Math.sin(x);

  if (fase === 'corte') {
    ceu = 'linear-gradient(180deg,#44566f 0%,#a9bacd 100%)'; nevoa = '#8496ad'; nevasca = 1;
    const x = e('b1', 24);
    flash = interpolate(f, [x, x + 2, x + 8], [0, 0.8, 0], cl);
    cam = [balanco * 3, 1.0, 2.6 - interpolate(f, [0, x], [0, 0.5], suave)]; alvo = [0, 0.95, 0];
    baloes.push({txt: 'CORTOU!', f0: x + 1, w: V(0, 1.62, 0), cor: 'v', tam: 1.6});
  } else if (fase === 'voce') {
    const b = e('b1', 14);
    nevasca = 0.6;
    preto.pos = [0, 0, 0];
    preto.pose = {...braços(0), 'RightArm': [-1.55 * interpolate(f, [0, b], [0.2, 1], cl), 0.25, -0.15], 'RightForeArm': [0, -0.1, 0], 'Head': [0.05, 0, 0]};
    cam = [balanco * 5, 1.15, 4.3 - k * 1.1]; alvo = [0, 0.82, 0];
    baloes.push({txt: 'VOCÊ TAMBÉM!', f0: b, w: V(0, 1.85, 0), cor: 'a', tam: 1.5});
  } else if (fase === 'perna') {
    const b = e('b1', 24);
    const cai = interpolate(f, [b - 9, b], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    preto.pos = [-0.78, 0, -0.5]; preto.ry = 0.55; preto.pose = {...braços(0.5 * cai), 'Head': [0.18 * cai, 0, 0]};
    laranja.pos = [0.28 + cai * 0.14, -cai * 0.12, 0.35]; laranja.ry = -0.35; laranja.rz = -cai * 0.35;
    laranja.pose = cai > 0.5
      ? {...sentado, 'RightUpLeg': [-1.25, 0, -0.5], 'RightLeg ': [0.2, 0, -0.9], ...braços(0.75), 'Head': [-0.3, 0, s(f * 0.5) * 0.08]}
      : {...braços(cai), 'LeftUpLeg': [-0.3 * cai, 0, 0], 'RightUpLeg': [0.3 * cai, 0, 0]};
    cam = [balanco * 5, 1.5, 7.2 - k * 1.0]; alvo = [0, 0.7, 0];
    flash = interpolate(f, [b, b + 2, b + 7], [0, 0.45, 0], cl);
    const c2 = e('c2', 0);
    if (f < c2) {
      cam = [1.6 - f * 0.02, 4.6, 8.6 - f * 0.03]; alvo = [0, 0.5, 0];
      baloes.push({txt: 'PERU, 1985', f0: 2, f1: c2 - 1, s: [0.5, 0.16], cor: 'b', tam: 1.5});
    }
    baloes.push({txt: 'CRAC!', f0: b, w: V(0.55, 1.55, 0.35), cor: 'v', tam: 1.6});
  } else if (fase === 'gancho' || fase === 'descida' || fase === 'puxa' || fase === 'hora') {
    ceu = 'linear-gradient(180deg,#4a5d78 0%,#b3c3d4 85%)'; nevoa = '#93a5bb'; nevasca = 1;
    const desce = fase === 'descida' ? interpolate(f, [0, e('b1', Math.round(dur * 0.7))], [0.12, 1], suave) : 1;
    const escorrega = fase === 'puxa' ? interpolate(f, [0, e('b1', 30), dur], [0, 0.6, 0.85], suave) : 0;
    const x = fase === 'gancho' ? e('b1', 39) : e('b2', 60);
    const cortada = (fase === 'hora' || fase === 'gancho') && f >= x;
    const queda = cortada ? Math.min(1, (f - x) / 22) : 0;
    const gira = s(T * 1.6) * 0.35;
    const px = -0.7 + escorrega * 0.36;
    preto.pos = [px, -0.02 - escorrega * 0.04, 0.05]; preto.ry = Math.PI / 2 - 0.35; preto.rx = -0.12 + escorrega * 0.1;
    preto.pose = {...sentado, ...braços(cortada ? 0.55 : 0.95), 'Head': [fase === 'descida' ? 0.1 : -0.18 + s(f * 0.6) * 0.04 * escorrega, fase === 'hora' && !cortada ? s(f * 0.12) * 0.35 : 0, 0]};
    const ay = (fase === 'gancho' ? -1.75 : -0.55 - desce * 1.5) - queda * queda * 4.5;
    laranja.pos = [0.62 + s(T * 1.6) * 0.07, ay, 0.1]; laranja.ry = gira; laranja.rz = s(T * 1.3) * 0.12 + queda * 1.6;
    laranja.pose = {...braços(queda ? 0.2 : 0.7), 'LeftArm': [-2.2, 0, 0.5], 'RightArm': [-2.2, 0, -0.5], 'RightUpLeg': [-0.3, 0, -0.25], 'RightLeg ': [0.6, 0, -0.5], 'LeftUpLeg': [-0.2 + s(f * 0.14) * 0.15, 0, 0], 'Head': [-0.25, 0, 0]};
    const mao = V(px + 0.32, 0.42, 0.1), beira = V(0.14, 0.1, 0.1);
    const peito = V(0.62 + s(T * 1.6) * 0.07, ay + ALT * 0.62, 0.12);
    cordas = cortada
      ? [[mao, beira, V(0.3 + queda * 0.1, -0.35 + queda * 0.25, 0.1)], [V(peito.x - 0.1 - queda * 0.25, peito.y + 0.5, 0.1), peito]]
      : [[mao, V((mao.x + beira.x) / 2, 0.24, 0.1), beira, V(0.34, -0.06, 0.1), peito]];
    if (fase === 'gancho') {
      flash = interpolate(f, [x, x + 2, x + 9], [0, 0.8, 0], cl);
      cam = [-0.12 + balanco * 4, 0.05, 7.4 - interpolate(f, [0, x], [0, 1.0], suave)]; alvo = [-0.13, -0.1 - queda * 0.3, 0];
      baloes.push({txt: 'CORTOU!', f0: x + 1, w: V(0, 1.55, 0), cor: 'v', tam: 1.7});
    } else if (fase === 'descida') {
      cam = [-0.1 + balanco * 4, 0.1 - desce * 0.55, 7.6 - k * 0.4]; alvo = [-0.12, 0.2 - desce * 0.6, 0];
      if (f >= e('c2', 9999)) { cam = [0.75 + balanco * 4, ay + 1.5, 4.6 - (f - e('c2', 0)) * 0.008]; alvo = [0.5, ay + 0.95, 0]; }
      baloes.push({txt: 'NO AR!', f0: e('b1', Math.round(dur * 0.7)), w: V(0.62, -0.35, 0.3), cor: 'v', tam: 1.55});
    } else if (fase === 'puxa') {
      const treme = s(f * 2.4) * 0.012 * escorrega;
      cam = [-0.1 + treme, 0.6 + treme, 7.1 - k * 0.6]; alvo = [-0.08, -0.15, 0];
      baloes.push({txt: 'VÃO OS DOIS!', f0: e('b1', 30), w: V(-0.25, 1.62, 0.1), cor: 'v', tam: 1.45});
    } else {
      flash = interpolate(f, [x, x + 2, x + 9], [0, 0.85, 0], cl);
      cam = [balanco * 4, 0.35, 7.7 - interpolate(f, [x - 20, x], [0, 1.0], suave)]; alvo = [-0.05, 0.2 - queda * 0.25, 0];
      baloes.push({txt: '1H30', f0: e('b1', 14), f1: x - 2, w: V(0.55, 1.95, 0), cor: 'a', tam: 1.7});
      baloes.push({txt: 'CORTOU!', f0: x + 1, w: V(0, 1.5, 0), cor: 'v', tam: 1.65});
    }
  } else if (fase === 'fenda') {
    ceu = 'linear-gradient(180deg,#0f2740 0%,#2f6f9c 100%)'; nevoa = '#1d4a70'; nevasca = 0.35;
    const b = e('b1', 18);
    const cai = interpolate(f, [0, b], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    laranja.pos = [0.05, 3.6 * (1 - cai), 0]; laranja.ry = 0.15; laranja.rz = (1 - cai) * 2.4;
    laranja.pose = cai < 1
      ? {'LeftArm': [-2.2, 0, 0.3], 'RightArm': [-2.2, 0, -0.3], 'LeftUpLeg': [-0.6, 0, 0.3], 'RightUpLeg': [-0.2, 0, -0.3]}
      : {...sentado, ...braços(0.35), 'Head': [-0.55, s(f * 0.09) * 0.2, 0]};
    flash = interpolate(f, [b, b + 2, b + 8], [0, 0.4, 0], cl);
    cam = [balanco * 4, 3.9 - k * 0.5, 4.9 - k * 0.6]; alvo = [0, 0.75, 0];
    baloes.push({txt: 'FENDA!', f0: b, w: V(0, 2.25, 0), cor: 'b', tam: 1.7});
  } else if (fase === 'rasteja') {
    ceu = 'linear-gradient(180deg,#8fb4d8 0%,#f2e6d8 80%)'; nevoa = '#dfe6ee'; nevasca = 0.25;
    const vai = interpolate(f, [0, dur], [1.0, -0.2], cl);
    const passo = s(f * 0.32);
    laranja.pos = [vai + 0.35, 0.22 + Math.abs(passo) * 0.03, 0.25]; laranja.ry = -Math.PI / 2 + 0.75; laranja.rx = 1.02;
    laranja.pose = {'LeftArm': [-2.3 - passo * 0.5, 0, 0.35], 'RightArm': [-2.3 + passo * 0.5, 0, -0.35], 'LeftForeArm': [0, 0.4, 0], 'RightForeArm': [0, -0.4, 0], 'LeftUpLeg': [-0.35 * Math.max(0, passo), 0, 0.15], 'LeftLeg ': [0.8 * Math.max(0, passo), 0, 0], 'RightUpLeg': [0.05, 0, -0.2], 'RightLeg ': [0.25, 0, -0.35], 'Head': [-1.05, 0, 0]};
    cam = [balanco * 4, 1.6, 6.9 - k * 0.5]; alvo = [0, 0.45, 0];
    const b = e('b1', Math.round(dur * 0.55));
    baloes.push({txt: 'DIA 1', f0: 2, f1: Math.round(b / 2) - 1, w: V(0.5, 1.45, 0), cor: 'b', tam: 1.4});
    baloes.push({txt: 'DIA 2', f0: Math.round(b / 2), f1: b - 1, w: V(0.25, 1.45, 0), cor: 'b', tam: 1.4});
    baloes.push({txt: 'DIA 3!', f0: b, w: V(0, 1.55, 0), cor: 'g', tam: 1.65});
  } else if (fase === 'defende') {
    ceu = 'linear-gradient(180deg,#6fa8dd 0%,#ffe9cc 85%)'; nevasca = 0.2;
    const b = e('b1', 16);
    const bate = interpolate(f, [b - 6, b], [0, 1], cl) + Math.max(0, s((f - b) * 0.45)) * (f > b ? 0.12 : 0);
    preto.pos = [-0.48, 0, 0]; preto.ry = 0.3; preto.pose = {...braços(0), 'Head': [0.04, 0.3 * bate, 0]};
    laranja.pos = [0.48, 0, 0]; laranja.ry = -0.3; laranja.pose = {...braços(0), 'RightArm': [-0.5 * bate, 0.3, -1.1 + 1.15 * bate], 'RightForeArm': [0, -0.2, 0], 'Head': [0, -0.25 * bate, 0]};
    cam = [balanco * 5, 1.2, 6.5 - k * 0.8]; alvo = [0, 0.82, 0];
    baloes.push({txt: 'FEZ CERTO!', f0: b, w: V(0.35, 1.85, 0), cor: 'g', tam: 1.55});
  } else if (fase === 'cta') {
    const a = e('b1', 14), b = e('b2', 34);
    nevasca = 0.5;
    preto.pos = [0, 0, 0]; preto.pose = {...braços(0.8), 'Head': [0.02, s(f * 0.1) * 0.22, 0]};
    cam = [balanco * 5, 1.15, 4.6 - k * 0.8]; alvo = [0, 0.85, 0];
    cordas = [[V(-1.6, 0.35, 0.3), V(-0.28, 0.62, 0.42), V(0, 0.56, 0.45), V(0.28, 0.62, 0.42), V(1.6, 0.35, 0.3)]];
    baloes.push({txt: 'CORTA?', f0: a, s: [0.3, 0.17], cor: 'v', tam: 1.45});
    baloes.push({txt: 'SEGURA?', f0: b, s: [0.7, 0.2], cor: 'g', tam: 1.45});
  }

  if (eu) posar(eu, preto.pose);
  if (amigo) posar(amigo, laranja.pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && (!temPreto || !!eu) && (!temLaranja || !!amigo);
  const penhasco = fase === 'gancho' || fase === 'descida' || fase === 'puxa' || fase === 'hora';

  const boneco = (p: NonNullable<ReturnType<typeof usePersonagem>>, b: Boneco) => (
    <group position={b.pos} rotation={[0, b.ry, 0]}>
      <group rotation={[b.rx, 0, b.rz]}>
        <group position={[0, p.alt / 2, 0]}><primitive object={p.cena} /></group>
      </group>
    </group>
  );

  return (
    <div style={{position: 'absolute', inset: 0, background: ceu}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.6} />
        <fog attach="fog" args={[nevoa, 14, 52]} />
        <hemisphereLight args={['#f3f8ff', '#7788a0', 1.25]} />
        <directionalLight position={[3, 6, 5]} intensity={1.7} color="#fff4e2" />
        {fase !== 'fenda' && <Serra />}

        {fase === 'fenda' && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}><planeGeometry args={[8, 6]} /><meshStandardMaterial color="#b9dcf2" roughness={0.5} /></mesh>
            {[-1, 1].map((lado) => (
              <group key={lado}>
                <mesh position={[lado * 2.05, 1.1, -0.4]} rotation={[0, 0, lado * 0.1]}><boxGeometry args={[1.8, 3.4, 4]} /><meshStandardMaterial color="#7fc3e8" roughness={0.25} metalness={0.15} /></mesh>
                {Array.from({length: 12}, (_, i) => <mesh key={i} position={[lado * (1.2 + random(`ice${lado}${i}`) * 0.25), 0.2 + (i % 6) * 0.48, -1.8 + Math.floor(i / 6) * 1.5 + random(`icz${lado}${i}`)]} rotation={[random(`ia${lado}${i}`) * 3, random(`ib${lado}${i}`) * 3, 0]}><dodecahedronGeometry args={[0.22 + random(`is${lado}${i}`) * 0.24]} /><meshStandardMaterial color={i % 3 ? '#a9dcf5' : '#e8f7ff'} roughness={0.2} metalness={0.1} flatShading /></mesh>)}
              </group>
            ))}
            <mesh position={[0, 1.4, -2.6]}><boxGeometry args={[4, 3.6, 0.5]} /><meshStandardMaterial color="#3d7fa8" roughness={0.35} /></mesh>
            <pointLight position={[0, 2.6, 0.8]} intensity={6} color="#e8f6ff" distance={6} />
          </group>
        )}

        {!penhasco && fase !== 'corte' && fase !== 'fenda' && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}><circleGeometry args={[9, 48]} /><meshStandardMaterial color="#eef4fc" roughness={0.95} /></mesh>
            {Array.from({length: 26}, (_, i) => {
              const x = -4.5 + random(`mx${i}`) * 9, z = -4 + random(`mz${i}`) * 3.2;
              return <mesh key={i} position={[x, 0, z]} scale={[1, 0.34, 1]}><sphereGeometry args={[0.3 + random(`ms${i}`) * 0.55, 16, 10]} /><meshStandardMaterial color="#f7fbff" roughness={0.95} /></mesh>;
            })}
          </group>
        )}

        {penhasco && (
          <group>
            {/* paredão: rocha com neve em cima */}
            <mesh position={[-2.06, -4.12, -0.2]}><boxGeometry args={[4.4, 8, 1.8]} /><meshStandardMaterial map={rocha} roughness={0.95} /></mesh>
            {Array.from({length: 14}, (_, i) => <mesh key={i} position={[0.1 - random(`pe${i}x`) * 0.28, -0.6 - i * 0.5, -0.3 + random(`pe${i}z`) * 0.8]} rotation={[random(`pe${i}a`) * 3, random(`pe${i}b`) * 3, 0]}><dodecahedronGeometry args={[0.2 + random(`pe${i}s`) * 0.18]} /><meshStandardMaterial map={rocha} roughness={0.95} flatShading /></mesh>)}
            <mesh position={[-2.06, -0.07, -0.2]}><boxGeometry args={[4.5, 0.18, 1.9]} /><meshStandardMaterial color="#f4f9ff" roughness={0.95} /></mesh>
            {Array.from({length: 9}, (_, i) => <mesh key={`n${i}`} position={[0.14, -0.08, -0.9 + i * 0.21]} scale={[1, 0.75, 1]}><sphereGeometry args={[0.1 + random(`nv${i}`) * 0.07, 14, 10]} /><meshStandardMaterial color="#f7fbff" roughness={0.95} /></mesh>)}
            {/* pedaços de neve caindo quando escorrega */}
            {fase === 'puxa' && Array.from({length: 16}, (_, i) => {
              const t = (f / 18 + random(`cai${i}`)) % 1;
              return <mesh key={i} position={[0.2 + random(`cx${i}`) * 0.3 + t * 0.25, -0.05 - t * t * 2.4, -0.3 + random(`cz${i}`) * 0.8]}><dodecahedronGeometry args={[0.03 + random(`cs${i}`) * 0.05]} /><meshStandardMaterial color="#ffffff" /></mesh>;
            })}
          </group>
        )}

        {cordas.map((pts, i) => <Corda key={i} pts={pts} />)}
        {fase === 'gancho' && f < e('b1', 39) + 10 && <Lamina p={[-0.02 + Math.sin(f * 0.9) * 0.035, 0.16 - Math.max(0, f - e('b1', 39)) * 0.03, 0.34]} s={1.15} rz={1.15} />}

        {eu && temPreto && boneco(eu, preto)}
        {amigo && temLaranja && boneco(amigo, laranja)}

        {fase === 'hora' && f < e('b2', 60) && (
          <group position={[0.55, 1.2, 0]} scale={interpolate(f, [0, 8], [0.4, 1], cl)}>
            <mesh><circleGeometry args={[0.42, 48]} /><meshBasicMaterial map={relogio} toneMapped={false} /></mesh>
            <group rotation={[0, 0, -f * 0.55]}><mesh position={[0, 0.16, 0.01]}><boxGeometry args={[0.035, 0.34, 0.01]} /><meshBasicMaterial color="#e8412c" toneMapped={false} /></mesh></group>
            <group rotation={[0, 0, -f * 0.55 / 12]}><mesh position={[0, 0.1, 0.02]}><boxGeometry args={[0.055, 0.22, 0.01]} /><meshBasicMaterial color="#1c2233" toneMapped={false} /></mesh></group>
          </group>
        )}

        {fase === 'rasteja' && (
          <group position={[-0.9, 0, -0.6]}>
            {/* barraca do acampamento-base */}
            <mesh position={[0, 0.42, 0]} rotation={[0, 0.5, 0]} scale={[1.15, 1, 1.15]}><coneGeometry args={[0.62, 0.85, 4]} /><meshStandardMaterial color="#f2a516" roughness={0.8} flatShading /></mesh>
            <mesh position={[0.2, 0.26, 0.38]} rotation={[-0.45, 0.5, 0]}><planeGeometry args={[0.24, 0.45]} /><meshStandardMaterial color="#5a3a0a" side={THREE.DoubleSide} /></mesh>
            <pointLight position={[0.3, 0.4, 0.6]} intensity={3} color="#ffb040" distance={3} />
          </group>
        )}
        {fase === 'rasteja' && Array.from({length: 12}, (_, i) => {
          const x = 2.2 - i * 0.22;
          return x > laranja.pos[0] + 0.25 ? <mesh key={i} position={[x, 0.005, 0.25 + (i % 2) * 0.08]} rotation={[-Math.PI / 2, 0, 0]} scale={[1.6, 1, 1]}><circleGeometry args={[0.09, 16]} /><meshStandardMaterial color="#b9c9de" /></mesh> : null;
        })}

        {fase === 'corte' && (() => {
          const x = e('b1', 24);
          const chega = interpolate(f, [0, x - 2], [0, 1], suave);
          const abre = interpolate(f, [x, x + 9], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
          const vib = f < x ? s(f * 2.9) * 0.006 * chega : 0;
          const a = [V(-1.4, 1.5 + vib, 0), V(-0.02 - abre * 0.5, 0.95 + vib - abre * 0.45, 0)];
          const b = [V(0.02 + abre * 0.45, 0.93 + vib - abre * 0.6, 0), V(1.4, 0.4 + vib, 0)];
          return (
            <group>
              <Corda pts={[a[0], V(-0.7, 1.225 + vib - abre * 0.3, 0), a[1]]} r={0.062} />
              <Corda pts={[b[0], V(0.72, 0.665 + vib - abre * 0.3, 0), b[1]]} r={0.062} />
              {/* fiapos soltando */}
              {Array.from({length: 18}, (_, i) => {
                const g = interpolate(f, [x - 14, x + 10], [0, 1], cl);
                const ang = random(`fa${i}`) * Math.PI * 2;
                return g > 0 ? <mesh key={i} position={[Math.cos(ang) * g * 0.28, 0.94 + Math.sin(ang) * g * 0.24, 0.05]} rotation={[0, 0, ang]}><boxGeometry args={[0.11, 0.009, 0.009]} /><meshStandardMaterial color="#ffb6a8" /></mesh> : null;
              })}
              <Lamina p={[0.09 - chega * 0.04, 0.55 + chega * 0.34 - abre * 0.3, 0.12]} s={1.25} />
            </group>
          );
        })()}

        {/* nevasca */}
        {Array.from({length: Math.round(260 * nevasca)}, (_, i) => {
          const vx = 1.4 + random(`fv${i}`) * 2.2, vy = 0.5 + random(`fw${i}`) * 0.9;
          const x = ((random(`fx${i}`) * 9 + T * vx * nevasca) % 9) - 4.5;
          const y = ((((random(`fy${i}`) * 7 - T * vy) % 7) + 7) % 7) - 3.2;
          const z = -3 + random(`fz${i}`) * (fase === 'corte' ? 4.4 : 5);
          return <mesh key={i} position={[x, y, z]}><sphereGeometry args={[0.008 + random(`fs${i}`) * 0.016, 6, 5]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.85} toneMapped={false} /></mesh>;
        })}
      </ThreeCanvas>
      {flash > 0 && <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: flash}} />}
      <Cinema />
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
