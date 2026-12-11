import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {Ambiente, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd042 — pombos guiando uma bomba (Projeto Pigeon, 1943). FASE 2: gancho já em ação e perto.
// Modelos reais: pombo (kenchoo, CC BY), bomba planadora (gadsby, CC BY), navio DDG-51 (WTigerTw, CC BY), Stuka (helijah, CC BY).
// Fases (cada uma é uma cena; u = quadro/dur): nariz (gancho) · aviao · tela (psicólogo + pombo bicando) · bomba (a bomba segue a bicada)
//   · militares (achavam maluquice) · acerto (testes ok, CANCELADO 1944) · loop (volta ao quadro 0 da fase nariz).
// Eventos (quadros): b0, b1 = entram os balões.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const DEG = Math.PI / 180;
const ALTH = 1.3;
const VERM = '#ff2a2a';
// o navio vem com comprimento em z e convés para +y (medido com `tamanho`): gira 90° em y para o comprimento ficar em x
const QNAVIO = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI / 2, 0));

type Marca = {w: THREE.Vector3; f0: number; r: number};
type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// boné com a ASSINATURA do canal (dono 06/12) — o psicólogo é o personagem do canal
const vestirBone = (pers: Pers, ass: THREE.Texture, cor = '#f4f4f0', aba = '#2f8fff') => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (co: string, rug = 0.7) => new THREE.MeshStandardMaterial({color: co, roughness: rug});
  const cabeca = osso('Head_05');
  // copa mais alta e inclinada para trás (boné de verdade, não cuia), com 6 gomos, botão, faixa na base e aba curva
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), mat(cor, 0.6));
  cup.scale.set(0.47 * f, 0.4 * f, 0.5 * f); cup.position.copy(P(0, 1.055, -0.045)); cup.rotation.x = -0.16; prender(cabeca, cup);
  const costura = mat('#b8c0c8', 0.8);
  for (let k = 0; k < 3; k++) {
    const arco = new THREE.Mesh(new THREE.TorusGeometry(1.004, 0.012, 6, 40, Math.PI), costura);
    arco.rotation.y = (k * Math.PI) / 3; cup.add(arco);
  }
  const botao = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 10), mat(aba, 0.5));
  botao.position.set(0, 1.0, 0); cup.add(botao);
  const faixa = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.045, 8, 48), mat(aba, 0.55));
  faixa.rotation.x = Math.PI / 2; faixa.position.y = 0.02; cup.add(faixa);
  const ab = new THREE.Mesh(new THREE.CylinderGeometry(0.43 * f, 0.43 * f, 0.03 * f, 28, 1, false, -Math.PI / 2 - 1.25, 2.5), mat(aba, 0.55));
  ab.position.copy(P(0, 1.035, 0.33)); ab.rotation.x = 0.18; prender(cabeca, ab);
  if (cor === '#f4f4f0') { const fx = faixaCapacete(ass, cup.scale.clone(), new THREE.Vector3()); cup.add(fx); fx.scale.set(1.012, 1.012, 1.012); }
};

const parado = (f: number, i = 0): Pose => ({
  'LeftArm': [-0.05, 0, 0.12], 'RightArm': [-0.05, 0, -0.12],
  'LeftForeArm': [-0.15 + Math.sin(f * 0.1 + i) * 0.03, 0, 0], 'RightForeArm': [-0.15, 0, 0],
});
// ideia: braço direito sobe com o dedo, cabeça levanta
const ideia = (f: number): Pose => ({
  'RightArm': [-2.7, 0, -0.25], 'RightForeArm': [-0.35, 0, 0], 'LeftArm': [-0.05, 0, 0.12], 'LeftForeArm': [-0.15, 0, 0],
  'Head': [-0.1 + Math.sin(f * 0.25) * 0.03, 0, 0],
});
// "maluquice": mãos na cabeça, balança a cabeça
const maluquice = (f: number, i: number): Pose => ({
  'LeftArm': [-2.5, 0, 0.55], 'RightArm': [-2.5, 0, -0.55], 'LeftForeArm': [-1.5, 0, 0], 'RightForeArm': [-1.5, 0, 0],
  'Head': [0, Math.sin(f * 0.35 + i) * 0.35, 0],
});

// ---- pombo (modelo real com esqueleto); bica girando o pescoço; orienta o bico para +x
const usePombo = (arquivo: string, n: number) => {
  const m = useModelo(arquivo);
  return useMemo(() => {
    if (!m) return null;
    return Array.from({length: n}, () => {
      const c = cloneEsqueleto(m) as THREE.Group;
      const ossos: THREE.Bone[] = [];
      c.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
      const base = new Map(ossos.map((b) => [b, b.quaternion.clone()]));
      const t = (m.userData.tamanho as THREE.Vector3) ?? new THREE.Vector3(1, 1, 1);
      return {cena: c, ossos, base, tam: Math.max(t.x, t.y, t.z)};
    });
  }, [m, n]);
};
type Pombo = NonNullable<ReturnType<typeof usePombo>>[number];
const pescoco = (p: Pombo, bica: number, cabeca = 0) => {
  p.ossos.forEach((b) => b.quaternion.copy(p.base.get(b)!));
  const g = (n: string) => p.ossos.find((o) => o.name.includes(n));
  const gira = (b: THREE.Bone | undefined, x: number, y: number, z: number) => { if (b) b.quaternion.multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z))); };
  gira(g('Neck_01_01'), 0, 0, -0.55 * bica);
  gira(g('Neck_01_02'), 0, 0, -0.5 * bica);
  gira(g('Neck_01_03'), 0, 0, -0.35 * bica);
  gira(g('Head_Jaw'), 0, cabeca, 0);
  gira(g('Chest_01_01'), 0, 0, -0.12 * bica);
};
// bicada: sobe devagar (antecipação), desce rápido, quica — período em quadros
const bicada = (f: number, per = 14, fase = 0) => {
  const t = ((f + fase) % per) / per;
  return t < 0.55 ? t / 0.55 * 0.25 : t < 0.7 ? 0.25 + (t - 0.55) / 0.15 * 0.75 : 1 - (t - 0.7) / 0.3;
};
const PombinhoUm: React.FC<{p: Pombo; pos: [number, number, number]; ry?: number; tam: number; bica: number; rot?: [number, number, number]}> = ({p, pos, ry = 0, tam, bica, rot = [0, 0, 0]}) => {
  pescoco(p, bica);
  return <group position={pos} rotation={[0, ry, 0]}><group rotation={rot} scale={tam / p.tam}><primitive object={p.cena} /></group></group>;
};

const useMarTex = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const g = c.getContext('2d')!;
  g.fillStyle = '#2a76a6'; g.fillRect(0, 0, 512, 512);
  let s = 7; const r = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  for (let i = 0; i < 260; i++) {
    const x = r() * 512, y = r() * 512, w = 18 + r() * 60;
    g.strokeStyle = r() > 0.5 ? 'rgba(190,230,255,0.20)' : 'rgba(10,60,100,0.18)'; g.lineWidth = 2 + r() * 3;
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + w / 2, y - 6 - r() * 6, x + w, y); g.stroke();
  }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(70, 70); t.colorSpace = THREE.SRGBColorSpace; return t;
}, []);
const Mar: React.FC<{mapa: THREE.Texture}> = ({mapa}) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[1400, 1400]} /><meshStandardMaterial map={mapa} roughness={0.35} metalness={0.12} /></mesh>
);

const Seta3D: React.FC<{p: [number, number, number]; f: number}> = ({p, f}) => (
  <group position={[p[0], p[1] + Math.sin(f * 0.3) * 0.04, p[2]]} rotation={[0, 0, Math.PI]}>
    <mesh position={[0, 0.12, 0]}><coneGeometry args={[0.12, 0.22, 16]} /><meshBasicMaterial color={VERM} /></mesh>
    <mesh position={[0, 0.34, 0]}><cylinderGeometry args={[0.045, 0.045, 0.24, 10]} /><meshBasicMaterial color={VERM} /></mesh>
  </group>
);

// tela do alvo (mar + navio visto de cima + mira) desenhada no canvas
const useTelaTex = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 256; c.height = 256;
  const g = c.getContext('2d')!;
  g.fillStyle = '#1e5f8f'; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = 'rgba(255,255,255,0.25)'; g.lineWidth = 3;
  for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(10, 30 + i * 42); g.bezierCurveTo(70, 10 + i * 42, 130, 50 + i * 42, 246, 30 + i * 42); g.stroke(); }
  g.fillStyle = '#c9ced4'; g.beginPath(); g.moveTo(128, 78); g.lineTo(152, 118); g.lineTo(152, 200); g.lineTo(104, 200); g.lineTo(104, 118); g.closePath(); g.fill();
  g.fillStyle = '#7e868e'; g.fillRect(114, 130, 28, 30);
  g.strokeStyle = VERM; g.lineWidth = 5; g.beginPath(); g.arc(128, 140, 52, 0, Math.PI * 2); g.stroke();
  g.beginPath(); g.moveTo(128, 76); g.lineTo(128, 204); g.moveTo(64, 140); g.lineTo(192, 140); g.stroke();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}, []);

// ============ v2 (dono 11/12): câmera dirigida por quadros-chave, cenário de laboratório/mar, bomba com pombos dentro ============
type KF = {u: number; p: [number, number, number]; a: [number, number, number]; fov?: number; cut?: boolean};
const cr = (p0: number, p1: number, p2: number, p3: number, t: number) =>
  0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t);
const kfs = (u: number, kAll: KF[]) => {
  // "cut": corte seco — o trecho antes e o depois da marca não se misturam (sem a câmera atravessar o cenário)
  let ia = 0, ib = kAll.length;
  for (let j = 0; j < kAll.length; j++) if (kAll[j].cut) { if (kAll[j].u <= u) ia = j; else { ib = j; break; } }
  const k = kAll.slice(ia, ib);
  const v = (x: KF) => [...x.p, ...x.a, x.fov ?? 40];
  let i = 0;
  while (i < k.length - 2 && u > k[i + 1].u) i++;
  const i1 = Math.min(i + 1, k.length - 1);
  const t = k[i1].u === k[i].u ? 0 : Math.min(1, Math.max(0, (u - k[i].u) / (k[i1].u - k[i].u)));
  const a = v(k[Math.max(0, i - 1)]), b = v(k[i]), c = v(k[i1]), d = v(k[Math.min(k.length - 1, i1 + 1)]);
  const r = b.map((_, j) => cr(a[j], b[j], c[j], d[j], t));
  return {p: [r[0], r[1], r[2]] as [number, number, number], a: [r[3], r[4], r[5]] as [number, number, number], fov: r[6]};
};
const Cam: React.FC<{pos: [number, number, number]; alvo: [number, number, number]; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  camera.position.set(...pos);
  camera.lookAt(...alvo);
  const pc = camera as THREE.PerspectiveCamera;
  if (pc.fov !== fov) { pc.fov = fov; pc.updateProjectionMatrix(); }
  return null;
};
const V3 = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const somaV = (a: [number, number, number], b: [number, number, number]): [number, number, number] => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

// laboratório: piso xadrez, parede com rodapé azul, janela, quadro (no lugar do asfalto)
const usePiso = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 256; c.height = 256;
  const g = c.getContext('2d')!;
  g.fillStyle = '#e4dccb'; g.fillRect(0, 0, 256, 256);
  g.fillStyle = '#a9bac6'; g.fillRect(0, 0, 128, 128); g.fillRect(128, 128, 128, 128);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(60, 60); t.colorSpace = THREE.SRGBColorSpace; return t;
}, []);
const Lab: React.FC<{piso: THREE.Texture}> = ({piso}) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={piso} roughness={0.55} /></mesh>
    <mesh position={[0, 4.5, -4.4]}><planeGeometry args={[60, 9]} /><meshStandardMaterial color="#efe3cf" roughness={0.95} /></mesh>
    <mesh position={[0, 0.65, -4.36]}><boxGeometry args={[60, 1.3, 0.06]} /><meshStandardMaterial color="#4f7595" roughness={0.7} /></mesh>
    <mesh position={[0, 1.32, -4.32]}><boxGeometry args={[60, 0.08, 0.12]} /><meshStandardMaterial color="#ffffff" /></mesh>
    <mesh position={[-2.4, 3.0, -4.34]}><boxGeometry args={[2.3, 2.1, 0.08]} /><meshStandardMaterial color="#ffffff" /></mesh>
    <mesh position={[-2.4, 3.0, -4.29]}><planeGeometry args={[2.0, 1.8]} /><meshBasicMaterial color="#a8dcff" /></mesh>
    <mesh position={[-2.4, 3.0, -4.27]}><boxGeometry args={[0.06, 1.8, 0.03]} /><meshStandardMaterial color="#ffffff" /></mesh>
    <mesh position={[-2.4, 3.0, -4.27]}><boxGeometry args={[2.0, 0.06, 0.03]} /><meshStandardMaterial color="#ffffff" /></mesh>
    <mesh position={[2.6, 3.0, -4.34]}><boxGeometry args={[1.7, 2.1, 0.06]} /><meshStandardMaterial color="#f4d35e" /></mesh>
    <mesh position={[2.6, 3.0, -4.3]}><circleGeometry args={[0.55, 28]} /><meshBasicMaterial color="#ffffff" /></mesh>
    <mesh position={[2.6, 3.0, -4.29]}><ringGeometry args={[0.18, 0.3, 28]} /><meshBasicMaterial color={VERM} /></mesh>
    <mesh position={[5.2, 1.2, -4.0]}><boxGeometry args={[1.6, 2.4, 0.7]} /><meshStandardMaterial color="#8b6a46" roughness={0.7} /></mesh>
    <mesh position={[5.2, 2.65, -4.0]}><boxGeometry args={[0.7, 0.5, 0.5]} /><meshStandardMaterial color="#c0492f" roughness={0.7} /></mesh>
    <mesh position={[-5.0, 0.7, -3.8]}><boxGeometry args={[1.2, 1.4, 0.9]} /><meshStandardMaterial color="#6d8f5e" roughness={0.7} /></mesh>
  </group>
);
const Mesa: React.FC = () => (
  <group>
    <mesh position={[0, 0.38, 0.1]}><boxGeometry args={[3.0, 0.08, 1.6]} /><meshStandardMaterial color="#9a7347" roughness={0.55} /></mesh>
    {[[-1.4, -0.6], [1.4, -0.6], [-1.4, 0.8], [1.4, 0.8]].map(([x, z], i) => <mesh key={i} position={[x, 0.18, z]}><boxGeometry args={[0.08, 0.4, 0.08]} /><meshStandardMaterial color="#5e4630" /></mesh>)}
  </group>
);

// trinca da tela (aparece quando o pombo "quebra" a tela de tanto bicar)
const useTrinca = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const g = c.getContext('2d')!;
  g.lineCap = 'round';
  const raio = (ang: number, len: number, ramos: number) => {
    let x = 256, y = 250, a = ang;
    g.beginPath(); g.moveTo(x, y);
    const n = 7;
    for (let i = 1; i <= n; i++) {
      a += Math.sin(i * 12.9 + ang * 7) * 0.28; x += Math.cos(a) * len / n; y += Math.sin(a) * len / n; g.lineTo(x, y);
      if (i === 3 && ramos) { g.stroke(); const bx = x, by = y; g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + Math.cos(a + 0.9) * len * 0.35, by + Math.sin(a + 0.9) * len * 0.35); }
    }
    g.stroke();
  };
  for (const [w, cor] of [[9, '#10161c'], [4, '#f2fbff']] as [number, string][]) {
    g.lineWidth = w; g.strokeStyle = cor;
    for (let k = 0; k < 9; k++) raio((k / 9) * Math.PI * 2 + 0.3, 150 + (k % 3) * 55, k % 2);
    g.beginPath(); g.arc(256, 250, 34, 0, Math.PI * 2); g.stroke();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}, []);

const Traco: React.FC<{a: THREE.Vector3; b: THREE.Vector3; t: number; len?: number}> = ({a, b, t, len = 3}) => {
  if (t <= 0 || t >= 1) return null;
  const dir = b.clone().sub(a); const dist = dir.length(); dir.normalize();
  const mid = a.clone().add(dir.clone().multiplyScalar(dist * t)).sub(dir.clone().multiplyScalar(len / 2));
  const q = new THREE.Quaternion().setFromUnitVectors(V3(0, 1, 0), dir);
  return <mesh position={mid} quaternion={q}><cylinderGeometry args={[0.09, 0.09, len, 6]} /><meshBasicMaterial color="#ffe27a" /></mesh>;
};

// bomba com o nariz de vidro, 3 pombos de costas bicando 3 telas com o alvo (origem no centro da bomba, nariz em +x)
const BombaPombo: React.FC<{bombaM: {obj: THREE.Object3D; tam: number}; esc: number; pombos: Pombo[] | null; telaTex: THREE.Texture; f: number; s: number; trinca?: number}> = ({bombaM, esc, pombos, telaTex, f, s, trinca = 0}) => (
  <group scale={s}>
    <group scale={esc} rotation={[0, -Math.PI / 2, 0]}><primitive object={bombaM.obj} /></group>
    <mesh position={[2.4, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.52, 0.52, 1.3, 32, 1, true]} /><meshPhysicalMaterial color="#bfe6ff" transparent opacity={0.34} roughness={0.05} side={THREE.DoubleSide} /></mesh>
    <mesh position={[3.04, 0, 0]} rotation={[0, 0, Math.PI / 2]}><torusGeometry args={[0.52, 0.03, 8, 32]} /><meshStandardMaterial color="#555b61" metalness={0.7} roughness={0.3} /></mesh>
    <mesh position={[2.4, 0, 0]} rotation={[0, 0, Math.PI / 2]}><torusGeometry args={[0.52, 0.022, 8, 32]} /><meshStandardMaterial color="#555b61" metalness={0.7} roughness={0.3} /></mesh>
    <mesh position={[2.4, -0.37, 0]}><boxGeometry args={[1.25, 0.04, 0.75]} /><meshStandardMaterial color="#d8dde2" /></mesh>
    <mesh position={[1.7, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.53, 0.53, 0.04, 32]} /><meshStandardMaterial color="#555b61" metalness={0.7} roughness={0.3} /></mesh>
    {[-0.36, 0, 0.36].map((z, i) => (
      <group key={i}>
        {pombos && <PombinhoUm p={pombos[i]} pos={[2.1, -0.2, z]} ry={Math.PI / 2} tam={0.4} bica={bicada(f, 12, i * 4)} />}
        <mesh position={[2.92, 0.02, z]}><boxGeometry args={[0.02, 0.28, 0.28]} /><meshStandardMaterial map={telaTex} emissive="#ffffff" emissiveMap={telaTex} emissiveIntensity={0.6} /></mesh>
      </group>
    ))}
    {trinca > 0 && <mesh position={[2.935, 0.02, 0]}><planeGeometry args={[0.001, 0.001]} /><meshBasicMaterial transparent opacity={0} /></mesh>}
  </group>
);

export const PombosBomba3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const lab = ['nariz', 'tela', 'militares', 'loop'].includes(fase);
  const usaBomba = ['nariz', 'bomba', 'acerto', 'loop'].includes(fase);
  const usaNavio = ['aviao', 'bomba', 'acerto'].includes(fase);
  const usaStuka = fase === 'aviao';
  const usaPers = fase === 'tela';
  const usaMil = fase === 'militares';
  const nPombos = ['nariz', 'bomba', 'acerto', 'loop'].includes(fase) ? 3 : 1;
  const pombos = usePombo(usaBomba || fase === 'tela' || usaMil ? 'pombo.glb' : '', nPombos);
  const bomba = useModelo(usaBomba ? 'bomba_planadora.glb' : '');
  const navio = useModelo(usaNavio ? 'navio.glb' : '');
  const stuka = useModelo(usaStuka ? 'stuka.glb' : '');
  const pers = usePersonagem(usaPers ? 'pers_chibi.glb' : '', ALTH, true, 'padrao');
  const mil1 = usePersonagem(usaMil ? 'pers_chibi.glb' : '', ALTH, true, 'soldado');
  const mil2 = usePersonagem(usaMil ? 'pers_chibi.glb' : '', ALTH, true, 'soldado');
  const ass = useAssinatura();
  const telaTex = useTelaTex();
  const piso = usePiso();
  const trincaTex = useTrinca();
  const marTex = useMarTex();
  const u = Math.min(1, f / Math.max(1, dur));
  const T = (a: number, b: number) => interpolate(u, [a, b], [0, 1], suave);
  const e = (k: string, d: number) => (eventos[k] !== undefined ? eventos[k] : Math.round(dur * d));
  const baloes: Balao[] = [];
  const marcas: Marca[] = [];

  const bombaM = useMemo(() => {
    if (!bomba) return null;
    const t = bomba.userData.tamanho as THREE.Vector3;
    return {obj: bomba.clone(true), tam: Math.max(t.x, t.y, t.z)};
  }, [bomba]);
  const navioM = useMemo(() => {
    if (!navio) return null;
    const t = navio.userData.tamanho as THREE.Vector3;
    return {obj: navio.clone(true), tam: Math.max(t.x, t.y, t.z)};
  }, [navio]);
  const stukaM = useMemo(() => {
    if (!stuka) return null;
    const t = stuka.userData.tamanho as THREE.Vector3;
    return {obj: stuka.clone(true), tam: Math.max(t.x, t.y, t.z)};
  }, [stuka]);
  const ESC_BOMBA = bombaM ? 3.4 / bombaM.tam : 1;
  const ESC_NAVIO = navioM ? 48 / navioM.tam : 1;
  const ESC_STUKA = stukaM ? 9 / stukaM.tam : 1;

  // pontos do navio (coordenadas do mundo; ajustados em stills): boca do canhão e ponto onde a bomba acerta
  const GUN = V3(17.8, 2.9, 0);
  const HIT = V3(6, 5.0, 0);
  const SB = 1.5;                                        // escala da bomba no mundo do mar (≈ 5 m)

  // ---- estado
  let K: KF[] = [{u: 0, p: [3, 1.5, 3], a: [0, 0.5, 0]}];
  let chao: 'lab' | 'mar' = lab ? 'lab' : 'mar';
  let bombaPose = {pos: [0, 0.62, 0] as [number, number, number], yaw: 0, pitch: 0, vis: false, s: 1};
  let stukaPose: {pos: [number, number, number]; rot: [number, number, number]; vis: boolean; fumaca: number} = {pos: [0, 0, 0], rot: [0, 0, 0], vis: false, fumaca: 0};
  let boom = 0, flak = 0, splash = 0, rolar = 0, fogo = 0;
  let desfoque = 0;
  let trinca = 0;
  let carimbo = 0;
  let tiros = {t0: 9999};
  let heroi: {pose: Pose; y: number} = {pose: parado(f), y: 0};
  const pomboT = {pos: [0.3, 0.8, 0.3] as [number, number, number], ry: Math.PI + 0.25, tam: 0.62};

  const planoPos = (uu: number): [number, number, number] => [
    interpolate(uu, [0, 0.64, 1], [50, 24, 12], cl),
    interpolate(uu, [0, 0.5, 0.64, 1], [13, 9.6, 8.4, 0.6], cl),
    interpolate(uu, [0, 1], [12, 10], cl)];

  if (fase === 'nariz' || fase === 'loop') {
    K = [
      {u: 0, p: [5.2, 2.0, 2.8], a: [2.4, 1.05, 0], fov: 40},
      {u: 0.5, p: [3.6, 1.9, 2.7], a: [2.5, 1.05, 0], fov: 38},
      {u: 1, p: [0.7, 1.7, 1.2], a: [2.9, 1.15, -0.05], fov: 34}];
    bombaPose = {pos: [0, 1.1, 0], yaw: 0, pitch: 0, vis: true, s: 1};
    marcas.push({w: V3(2.1, 0.95, 0), f0: Math.round(dur * 0.1), r: 0.32});
  } else if (fase === 'aviao') {
    const pp = planoPos(u);
    const queda = T(0.64, 1);
    stukaPose = {pos: pp, rot: [queda * 0.9, -(0.2 + queda * 0.5), queda * 1.3 + (u < 0.64 ? Math.sin(u * 9) * 0.05 : 0)], vis: true, fumaca: u > 0.64 ? 1 : 0};
    tiros = {t0: Math.round(dur * 0.51)};
    flak = u > 0.56 ? 1 : 0;
    splash = u > 0.93 ? (u - 0.93) / 0.07 : 0;
    const P = (uu: number, o: [number, number, number]) => somaV(planoPos(uu), o);
    K = [
      {u: 0, p: P(0, [-8, 1.2, 11]), a: P(0, [-1, 0, 0]), fov: 34},
      {u: 0.28, p: P(0.28, [-9, 2, 12]), a: P(0.28, [-1, 0, 0]), fov: 36},
      {u: 0.46, p: [34, 10, 50], a: [26, 6, 6], fov: 46},
      {u: 0.5, cut: true, p: [8.5, 4.2, 5.5], a: [20, 7, 9], fov: 38},
      {u: 0.62, p: [9, 4.6, 6], a: P(0.62, [0, 0, 0]), fov: 28},
      {u: 0.665, cut: true, p: P(0.665, [-6, 1.0, 9]), a: P(0.665, [0, 0, 0]), fov: 30},
      {u: 0.8, p: P(0.8, [-10, 1.5, 14]), a: P(0.8, [0, 0, 0]), fov: 38},
      {u: 1, p: P(1, [-9, 3, 14]), a: P(1, [0, -1, 0]), fov: 40}];
    desfoque = 10 * Math.max(0, 1 - Math.abs(u - 0.5) / 0.035) + 8 * Math.max(0, 1 - Math.abs(u - 0.665) / 0.03);
    baloes.push({txt: 'DE PERTO...', f0: e('b0', 0.06), f1: e('b0', 0.06) + 36, cor: 'a', colar: true});
    baloes.push({txt: 'ABATIDO!', f0: e('b1', 0.7), cor: 'v', colar: true});
  } else if (fase === 'tela') {
    K = [
      {u: 0, p: [-0.2, 1.9, 7.0], a: [-0.2, 0.95, 0.2], fov: 40},
      {u: 0.24, p: [-0.1, 1.75, 6.0], a: [-0.1, 0.95, 0.2], fov: 40},
      {u: 0.5, p: [1.35, 1.45, 2.4], a: [0.1, 0.95, -0.15], fov: 36},
      {u: 0.8, p: [0.85, 1.3, 1.55], a: [0.13, 0.93, -0.18], fov: 32},
      {u: 1, p: [0.6, 1.2, 1.25], a: [0.13, 0.92, -0.18], fov: 30}];
    const salto = u > 0.2 && u < 0.34 ? Math.abs(Math.sin((u - 0.2) / 0.14 * Math.PI * 2)) * 0.14 : 0;
    heroi = {pose: u > 0.2 ? ideia(f) : parado(f), y: salto};
    trinca = interpolate(u, [0.84, 0.9], [0, 1], cl);
    marcas.push({w: V3(0.15, 0.98, -0.12), f0: e('m0', 0.63), r: 0.22});
    baloes.push({txt: 'IDEIA!', f0: e('b0', 0.18), f1: e('b0', 0.18) + 40, cor: 'a', colar: true});
    baloes.push({txt: 'BICOU = BOMBA VIRA', f0: e('b1', 0.72), cor: 'b', colar: true});
  } else if (fase === 'bomba') {
    const S0 = V3(-78, 30, 9), E = V3(-18, 12, 1);
    const pt = (uu: number): [number, number, number] => {
      const q = interpolate(uu, [0, 1], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
      return [S0.x + (E.x - S0.x) * q, S0.y + (E.y - S0.y) * q, S0.z + (E.z - S0.z) * q + Math.sin(uu * 13) * 1.3 * (1 - uu * 0.5)];
    };
    const p0 = pt(u), p1 = pt(Math.min(1, u + 0.02));
    const dx = p1[0] - p0[0], dy = p1[1] - p0[1], dz = p1[2] - p0[2];
    bombaPose = {pos: p0, yaw: Math.atan2(-dz, dx), pitch: Math.atan2(dy, Math.hypot(dx, dz)), vis: true, s: SB};
    const eu = new THREE.Euler(0, bombaPose.yaw, bombaPose.pitch);
    const mundo = (l: [number, number, number]): [number, number, number] => { const v = V3(l[0] * SB, l[1] * SB, l[2] * SB).applyEuler(eu).add(V3(...p0)); return [v.x, v.y, v.z]; };
    const Lk: KF[] = [
      {u: 0, p: [0.7, 0.6, 1.2], a: [2.9, 0.05, -0.05], fov: 34},
      {u: 0.4, p: [-1.2, 1.0, 3.6], a: [2.5, 0, 0], fov: 38},
      {u: 1, p: [-6, 2.6, 6.5], a: [1.2, -0.2, 0], fov: 44}];
    const kk = kfs(u, Lk);
    K = [{u: 0, p: mundo(kk.p), a: mundo(kk.a), fov: kk.fov}];
    baloes.push({txt: 'BOMBA SEGUE A BICADA', f0: e('b0', 0.06), cor: 'b', colar: true});
  } else if (fase === 'militares') {
    K = [
      {u: 0, p: [0.6, 1.2, 1.25], a: [0.13, 0.92, -0.18], fov: 30},
      {u: 0.3, p: [2.4, 1.6, 3.0], a: [1.0, 1.0, -0.4], fov: 38},
      {u: 0.65, p: [1.5, 1.55, 4.6], a: [1.1, 1.05, -0.8], fov: 40},
      {u: 1, p: [1.25, 1.5, 4.2], a: [1.1, 1.1, -0.9], fov: 38}];
    trinca = 1;
    baloes.push({txt: 'MALUCO?!', f0: e('b0', 0.37), f1: e('b0', 0.37) + 36, cor: 'v', colar: true});
    baloes.push({txt: 'PIRARAM!', f0: e('b1', 0.69), cor: 'v', colar: true});
  } else if (fase === 'acerto') {
    const uu = Math.min(1, u / 0.22);
    const q = interpolate(uu, [0, 1], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    const E = V3(-18, 12, 1);
    const pt = (x: number): [number, number, number] => { const k = interpolate(x, [0, 0.22], [0, 1], {...cl, easing: Easing.in(Easing.quad)}); return [E.x + (HIT.x - E.x) * k, E.y + (HIT.y - E.y) * k, E.z + (HIT.z - E.z) * k]; };
    const p0 = pt(u), p1 = pt(Math.min(0.22, u + 0.01));
    const dx = (p1[0] - p0[0]) || (HIT.x - E.x) * 0.02, dy = (p1[1] - p0[1]) || (HIT.y - E.y) * 0.02, dz = p1[2] - p0[2];
    bombaPose = {pos: p0, yaw: Math.atan2(-dz, dx), pitch: Math.atan2(dy, Math.hypot(dx, dz)), vis: u < 0.225 && q <= 1, s: SB};
    boom = u > 0.22 ? Math.min(1, (u - 0.22) / 0.35) : 0;
    fogo = u > 0.22 ? 1 : 0;
    rolar = u > 0.22 ? Math.sin((u - 0.22) * 40) * Math.exp(-(u - 0.22) * 9) * 0.07 : 0;
    carimbo = u > 0.5 ? Math.min(1, (u - 0.5) / 0.1) : 0;
    const P = (x: number, o: [number, number, number]) => somaV(pt(x), o);
    K = [
      {u: 0, p: P(0, [-7, 3, 12]), a: P(0, [3, -1, 0]), fov: 38},
      {u: 0.18, p: P(0.18, [-9, 5, 14]), a: P(0.18, [4, -3, 0]), fov: 38},
      {u: 0.26, p: [HIT.x - 12, HIT.y + 6, HIT.z + 24], a: [HIT.x, HIT.y + 1, HIT.z], fov: 42},
      {u: 0.6, p: [HIT.x + 3, HIT.y + 11, HIT.z + 36], a: [HIT.x, HIT.y + 3, HIT.z], fov: 46},
      {u: 1, p: [HIT.x + 9, HIT.y + 14, HIT.z + 40], a: [HIT.x - 2, HIT.y + 3, HIT.z], fov: 48}];
    baloes.push({txt: 'FUNCIONOU!', f0: e('b0', 0.22), cor: 'g', colar: true});
  }

  if (eventos.cx !== undefined) K = [{u: 0, p: [eventos.cx, eventos.cy, eventos.cz], a: [eventos.ax, eventos.ay, eventos.az], fov: eventos.fov ?? 40}];
  const cinza = kfs(u, K);
  let cam = cinza.p, alvo = cinza.a;
  const fov = cinza.fov;
  const sh = 0.012;
  cam = [cam[0] + Math.sin(f * 1.3) * sh, cam[1] + Math.sin(f * 1.9 + 1) * sh, cam[2]];
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 2000);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };

  if (pers) posar(pers, heroi.pose);
  if (mil1) posar(mil1, maluquice(f, 2));
  if (mil2) posar(mil2, maluquice(f, 4));
  useMemo(() => { if (pers && ass) vestirBone(pers, ass); }, [pers, ass]);
  useMemo(() => { if (mil1) vestirBone(mil1, ass as THREE.Texture, '#556b2f', '#3b4a22'); }, [mil1]);
  useMemo(() => { if (mil2) vestirBone(mil2, ass as THREE.Texture, '#556b2f', '#3b4a22'); }, [mil2]);

  const pronta = pronto && !!ass && (!(usaBomba || fase === 'tela' || usaMil) || !!pombos) && (!usaBomba || !!bombaM) && (!usaNavio || !!navioM) && (!usaStuka || !!stukaM) && (!usaPers || !!pers) && (!usaMil || (!!mil1 && !!mil2));

  const fim = fase === 'aviao' ? tiros.t0 : 9999;
  const plBatida = planoPos(0.64);
  const bicaTela = bicada(f, 14, 0);
  const marcaPeck = fase === 'tela' ? Math.max(0, Math.floor((u - 0.45) * dur / 14)) : 0;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#6fb8f2 0%,#cdeeff 70%,#eaf8ff 100%)'}}>
      <div style={{position: 'absolute', inset: 0, filter: desfoque > 0.3 ? `blur(${desfoque.toFixed(1)}px)` : undefined}}>
      <ThreeCanvas width={width} height={height} camera={{fov, position: cam, near: 0.05, far: 2500}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={chao === 'mar'} forca={chao === 'lab' ? 0.55 : 0.8} />
        {chao === 'mar' ? <fog attach="fog" args={['#cfe6f5', 160, 900]} /> : <fog attach="fog" args={['#efe3cf', 18, 60]} />}
        <hemisphereLight args={['#ffffff', chao === 'lab' ? '#c8b89a' : '#9fb4c6', chao === 'lab' ? 1.1 : 1.0]} />
        <directionalLight position={[-20, 40, 30]} intensity={chao === 'lab' ? 1.7 : 2.2} color="#fff6e8" />
        {chao === 'lab' && <pointLight position={[0, 4.5, 2.5]} intensity={chao === 'lab' ? 18 : 0} color="#fff1d6" />}

        {chao === 'lab' && <Lab piso={piso} />}
        {chao === 'mar' && <Mar mapa={marTex} />}
        {chao === 'mar' && usaNavio && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.06, 0]} scale={[30, 7.5, 1]}><circleGeometry args={[1, 40]} /><meshBasicMaterial color="#e9f7ff" transparent opacity={0.42} /></mesh>}

        {/* bomba (com pombos) — no laboratório (nariz), voando (bomba) ou caindo no navio (acerto) */}
        {bombaM && bombaPose.vis && (
          <group position={bombaPose.pos} rotation={[0, bombaPose.yaw, bombaPose.pitch]}>
            <BombaPombo bombaM={bombaM} esc={ESC_BOMBA} pombos={pombos} telaTex={telaTex} f={f} s={bombaPose.s} />
          </group>
        )}
        {fase === 'nariz' && <>
          {[-1.1, 1.1].map((x, i) => <mesh key={i} position={[x, 0.3, 0]}><boxGeometry args={[0.35, 0.6, 1.1]} /><meshStandardMaterial color="#5e4630" /></mesh>)}
        </>}

        {/* navio, avião, canhão e tiros */}
        {navioM && usaNavio && (
          <group position={[0, 4.0, 0]} rotation={[0, 0, rolar]}>
            <group scale={ESC_NAVIO} quaternion={QNAVIO}><primitive object={navioM.obj} /></group>
          </group>
        )}
        {fase === 'aviao' && <>
          {[0, 1, 2, 3, 4].map((k) => {
            const t0 = fim + k * 3, t = (f - t0) / 9;
            const alvoTiro = V3(plBatida[0] + k * 0.6, plBatida[1] + 0.3, plBatida[2]);
            return <React.Fragment key={k}>
              <Traco a={GUN} b={alvoTiro} t={t} len={3.2} />
              {f >= t0 && f < t0 + 3 && <mesh position={[GUN.x + 0.5, GUN.y + 0.2, GUN.z]}><sphereGeometry args={[0.55 - (f - t0) * 0.12, 10, 8]} /><meshBasicMaterial color="#ffd34a" /></mesh>}
            </React.Fragment>;
          })}
        </>}
        {stukaM && stukaPose.vis && (
          <group position={stukaPose.pos} rotation={stukaPose.rot}>
            <group scale={ESC_STUKA}><primitive object={stukaM.obj} /></group>
            {stukaPose.fumaca > 0 && Array.from({length: 9}, (_, i) => (
              <mesh key={i} position={[3 + i * 1.8, 0.3 + i * 0.12, 0]}><sphereGeometry args={[0.5 + i * 0.18, 12, 10]} /><meshStandardMaterial color="#2b2b2b" transparent opacity={0.75 - i * 0.07} /></mesh>
            ))}
          </group>
        )}
        {flak > 0 && Array.from({length: 6}, (_, i) => {
          const fi = f - (dur * 0.52 + i * 4);
          if (fi < 0 || fi > 22) return null;
          const k = fi / 22;
          return <mesh key={i} position={[plBatida[0] + 4 - i * 2 + (i % 2) * 2, plBatida[1] + (i % 3) * 1.6 - 1.6, plBatida[2] + (i % 2) * 2 - 1]}><sphereGeometry args={[(0.25 + k * 0.8), 12, 10]} /><meshBasicMaterial color={k < 0.2 ? '#ffb43a' : '#2a2a2a'} transparent opacity={(1 - k) * 0.9} /></mesh>;
        })}
        {splash > 0 && <mesh position={[planoPos(1)[0], 0.4 + splash * 2, planoPos(1)[2]]} scale={[1, 0.7, 1]}><sphereGeometry args={[1 + splash * 3, 14, 10]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8 - splash * 0.6} /></mesh>}

        {/* explosão no navio (acerto): bola de fogo, onda, fumaça subindo e fogo que fica */}
        {fase === 'acerto' && boom > 0 && (
          <group position={[HIT.x, HIT.y, HIT.z]}>
            <mesh><sphereGeometry args={[0.8 + boom * 4.2, 18, 14]} /><meshBasicMaterial color={boom < 0.25 ? '#fff6c8' : '#ff8a1f'} transparent opacity={Math.max(0, 1 - boom * 1.1)} /></mesh>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.2, 0]}><ringGeometry args={[boom * 9, boom * 9 + 0.7, 40]} /><meshBasicMaterial color="#ffffff" transparent opacity={Math.max(0, 0.8 - boom)} side={THREE.DoubleSide} /></mesh>
            {Array.from({length: 7}, (_, i) => (
              <mesh key={i} position={[Math.sin(i * 2.1) * 1.6, 1 + boom * (3 + i * 0.9), Math.cos(i * 1.7) * 1.2]}><sphereGeometry args={[0.7 + boom * (1.2 + i * 0.15), 12, 10]} /><meshBasicMaterial color={i % 2 ? '#2d2d2d' : '#444'} transparent opacity={0.8 * (1 - boom * 0.35)} /></mesh>
            ))}
          </group>
        )}
        {fase === 'acerto' && fogo > 0 && Array.from({length: 4}, (_, i) => (
          <mesh key={i} position={[HIT.x + Math.sin(i * 2.4) * 1.1, HIT.y + 0.4 + Math.abs(Math.sin(f * 0.5 + i)) * 0.6, HIT.z + Math.cos(i * 1.9) * 0.7]}><sphereGeometry args={[0.55 + Math.abs(Math.sin(f * 0.6 + i * 2)) * 0.25, 10, 8]} /><meshBasicMaterial color={i % 2 ? '#ff6a13' : '#ffc233'} transparent opacity={0.9} /></mesh>
        ))}

        {/* laboratório: mesa, monitor com o navio, pombo de costas bicando, personagem e militares */}
        {(fase === 'tela' || fase === 'militares') && <>
          <Mesa />
          <group position={[0.15, 0.98, -0.25]}>
            <mesh position={[0, -0.55, 0.0]}><boxGeometry args={[0.3, 0.1, 0.3]} /><meshStandardMaterial color="#2b2f33" /></mesh>
            <mesh><boxGeometry args={[1.12, 1.12, 0.07]} /><meshStandardMaterial color="#2b2f33" /></mesh>
            <mesh position={[0, 0, 0.04]}><planeGeometry args={[1.0, 1.0]} /><meshBasicMaterial map={telaTex} /></mesh>
            {Array.from({length: 6}, (_, i) => {
              const nb = Math.floor(f / 14) - i; const vis = fase === 'militares' || marcaPeck > 0;
              if (!vis || nb < 0) return null;
              return <mesh key={i} position={[Math.sin(nb * 2.3) * 0.1, -0.05 + Math.cos(nb * 1.7) * 0.07, 0.045]}><circleGeometry args={[0.035, 14]} /><meshBasicMaterial color="#ffd23f" /></mesh>;
            })}
            {trinca > 0 && <mesh position={[0, -0.02, 0.05]}><planeGeometry args={[1.0, 1.0]} /><meshBasicMaterial map={trincaTex} transparent opacity={trinca} /></mesh>}
          </group>
          {pombos && <PombinhoUm p={pombos[0]} pos={pomboT.pos} ry={pomboT.ry} tam={pomboT.tam} bica={bicaTela} />}
        </>}
        {pers && fase === 'tela' && <group position={[-0.8, ALTH / 2 + heroi.y, 1.45]} rotation={[0, 0.95, 0]}><primitive object={pers.cena} /></group>}
        {usaMil && mil1 && <group position={[0.55, ALTH / 2, -1.45]} rotation={[0, -0.25, 0]}><primitive object={mil1.cena} /></group>}
        {usaMil && mil2 && <group position={[1.95, ALTH / 2, -1.25]} rotation={[0, -0.55, 0]}><primitive object={mil2.cena} /></group>}
      </ThreeCanvas>
      </div>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {carimbo > 0 && (
        <div style={{position: 'absolute', left: 0, right: 0, top: 760, textAlign: 'center', transform: `rotate(-8deg) scale(${1.6 - carimbo * 0.6})`, opacity: carimbo}}>
          <div style={{display: 'inline-block', border: '14px solid #d11a1a', borderRadius: 18, padding: '10px 36px', fontFamily: 'Anton, sans-serif', fontSize: 120, color: '#d11a1a', background: 'rgba(255,255,255,.85)', letterSpacing: 4}}>CANCELADO<br /><span style={{fontSize: 90}}>1944</span></div>
        </div>
      )}
      {marcas.map((m, i) => {
        if (f < m.f0) return null;
        const t = Math.min(1, (f - m.f0) / 10);
        const dirC = V3(alvo[0] - cam[0], alvo[1] - cam[1], alvo[2] - cam[2]).normalize();
        const dirS = new THREE.Vector3().crossVectors(dirC, V3(0, 1, 0)).normalize();
        const [px, py] = projeta(m.w), [qx, qy] = projeta(m.w.clone().add(dirS.multiplyScalar(m.r)));
        const R = Math.hypot((qx - px) * width, (qy - py) * height) * (1 + 0.035 * Math.sin(f * 0.5));
        const C = 2 * Math.PI * R;
        return (
          <svg key={i} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}} width={width} height={height} viewBox={`0 0 ${width} ${height}`}>
            <g transform={`rotate(-90 ${px * width} ${py * height})`} fill="none" strokeLinecap="round">
              <circle cx={px * width} cy={py * height} r={R} stroke="#ffffff" strokeWidth={19} strokeDasharray={C} strokeDashoffset={C * (1 - t)} />
              <circle cx={px * width} cy={py * height} r={R} stroke={VERM} strokeWidth={12} strokeDasharray={C} strokeDashoffset={C * (1 - t)} />
            </g>
          </svg>
        );
      })}
      {eventos.dbg ? <div style={{position: 'absolute', left: 10, top: 300, color: '#fff', fontSize: 26, background: '#000a'}}>{JSON.stringify({cam, alvo, fov, u: +u.toFixed(2)})}</div> : null}
      <Cinema />
    </div>
  );
};
