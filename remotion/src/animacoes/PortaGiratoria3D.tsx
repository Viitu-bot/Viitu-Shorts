import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {useThree} from '@react-three/fiber';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd041 — por que a porta giratória tem uma porta comum do lado. TESTE 100% 3D (dono 10/12): nenhum clipe real.
// Porta REAL (porta_giratoria.glb, Devden, Sketchfab CC BY) + prédio de vidro + personagem do canal e CLONES dele (multidão).
// Fases (cada uma é uma cena): fachada · torre (efeito chaminé) · pas (vista de cima) · fila (lenta) · multidao (incêndio) · saida (porta comum) · loop (volta ao quadro 0).
// A fase usa a fração u = quadro/dur, então serve para qualquer duração da cena. Eventos (quadros): b0, b1 = quando entram os balões.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const DEG = Math.PI / 180;

const DX = -2.0;                        // centro da giratória (x)
const PX = 1.3;                         // centro da porta comum (x)
const ROT = 90 * DEG;                   // gira o modelo para a passagem ficar no eixo z (rua = +z, saguão = −z)
const R_COMP = 0.78;                    // raio do caminho de quem anda dentro da giratória
const W0 = -60 * DEG;                   // ângulo de repouso das pás (um compartimento aberto para a rua)
const A_COMP = [0, 120 * DEG, 240 * DEG]; // centros dos compartimentos no modelo (3 pás a 60°, 180°, 300°)
const ALTH = 1.5;
const NCLONES = 14;
const ESC_CLONE = 0.85;
const ALTURA_TORRE = 90;

type Marca = {w: THREE.Vector3; f0: number; r: number};
type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// boné branco com aba e a ASSINATURA do canal na frente (dono 06/12)
const vestirBone = (pers: Pers, ass: THREE.Texture) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (cor: string, rug = 0.7) => new THREE.MeshStandardMaterial({color: cor, roughness: rug});
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), mat('#f4f4f0', 0.6));
  cup.scale.set(0.47 * f, 0.33 * f, 0.49 * f); cup.position.copy(P(0, 1.06, -0.03)); prender(osso('Head_05'), cup);
  const aba = new THREE.Mesh(new THREE.CylinderGeometry(0.4 * f, 0.4 * f, 0.035 * f, 24, 1, false, -Math.PI / 2 - 1.0, 2.0), mat('#2f8fff', 0.6));
  aba.position.copy(P(0, 1.07, 0.31)); aba.scale.set(1, 1, 1.0); prender(osso('Head_05'), aba);
  const fx = faixaCapacete(ass, cup.scale.clone(), new THREE.Vector3());
  cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);
};

// ---- multidão VARIADA (dono 10/12): o personagem do canal é o protagonista; o resto tem roupa, pele, cabelo, chapéu e porte diferentes
type Var = {camisa: string; calca: string; pele: number; cabelo: string; tipo: 'bone' | 'gorro' | 'cabelo' | 'afro' | 'rabo' | 'careca'; cor: string; sx: number; sy: number};
const VARIOS: Var[] = [
  {camisa: '#d6392b', calca: '#2b3a52', pele: 1, cabelo: '#2a1b12', tipo: 'bone', cor: '#2f7fe0', sx: 0.92, sy: 0.9},
  {camisa: '#2f7fe0', calca: '#1c1c20', pele: 3, cabelo: '#1a1a1a', tipo: 'afro', cor: '#1a1a1a', sx: 1.0, sy: 0.88},
  {camisa: '#f2a516', calca: '#5b4130', pele: 0, cabelo: '#d9b25a', tipo: 'cabelo', cor: '#d9b25a', sx: 0.9, sy: 0.82},
  {camisa: '#23a559', calca: '#6e7781', pele: 2, cabelo: '#6b4423', tipo: 'gorro', cor: '#d6392b', sx: 0.95, sy: 0.9},
  {camisa: '#e9eef2', calca: '#3c4f6b', pele: 4, cabelo: '#9b3b1a', tipo: 'rabo', cor: '#9b3b1a', sx: 0.88, sy: 0.84},
  {camisa: '#8a3fc4', calca: '#2b3a52', pele: 1, cabelo: '#8d8d8d', tipo: 'careca', cor: '#8d8d8d', sx: 1.08, sy: 0.9},
  {camisa: '#ef7b1c', calca: '#1c1c20', pele: 3, cabelo: '#2a1b12', tipo: 'bone', cor: '#23a559', sx: 0.9, sy: 0.92},
  {camisa: '#14a39a', calca: '#8a7a5c', pele: 0, cabelo: '#6b4423', tipo: 'cabelo', cor: '#6b4423', sx: 0.92, sy: 0.8},
  {camisa: '#e8589b', calca: '#3c4f6b', pele: 2, cabelo: '#1a1a1a', tipo: 'afro', cor: '#2a1b12', sx: 0.95, sy: 0.86},
  {camisa: '#6b7280', calca: '#2b3a52', pele: 4, cabelo: '#2a1b12', tipo: 'gorro', cor: '#f2a516', sx: 1.04, sy: 0.9},
  {camisa: '#d6392b', calca: '#5b4130', pele: 1, cabelo: '#d9b25a', tipo: 'rabo', cor: '#d9b25a', sx: 0.86, sy: 0.84},
  {camisa: '#2f7fe0', calca: '#6e7781', pele: 3, cabelo: '#1a1a1a', tipo: 'bone', cor: '#f2a516', sx: 0.94, sy: 0.9},
  {camisa: '#23a559', calca: '#1c1c20', pele: 0, cabelo: '#9b3b1a', tipo: 'careca', cor: '#9b3b1a', sx: 1.1, sy: 0.88},
  {camisa: '#f2a516', calca: '#3c4f6b', pele: 2, cabelo: '#8d8d8d', tipo: 'cabelo', cor: '#8d8d8d', sx: 0.9, sy: 0.82},
];
const PELES: [number, number, number][] = [[1, 1, 1], [1.08, 1.16, 1.24], [0.8, 0.74, 0.7], [0.56, 0.48, 0.44], [0.92, 0.86, 0.8]];

// repinta as roupas/pele/cabelo do clone pelo tipo de cada vértice (a malha já tem cor por vértice: camisa e calça escuras, pele morena, tênis branco)
const repintar = (cena: THREE.Group, hipsY: number, alt: number, v: Var) => {
  const lin = (hex: string) => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };   // linear
  const camisa = lin(v.camisa), calca = lin(v.calca), cab = lin(v.cabelo), tenis = lin('#e8e8e8');
  const pele = PELES[v.pele];
  cena.updateMatrixWorld(true);
  cena.traverse((o) => {
    const sm = o as THREE.SkinnedMesh;
    if (!sm.isSkinnedMesh || !sm.visible || ['Object_38', 'Object_39'].includes(sm.name)) return;
    const g = sm.geometry.clone(); sm.geometry = g;
    const col = g.getAttribute('color') as THREE.BufferAttribute | undefined;
    if (!col) return;
    const novo = new Float32Array((col.array as Float32Array).length);
    sm.skeleton.update();
    const p = new THREE.Vector3();
    const cabeca = sm.name === 'Object_36';
    for (let k = 0; k < col.count; k++) {
      const lr = col.getX(k), lg = col.getY(k), lb = col.getZ(k);
      const r = 255 * Math.pow(lr, 1 / 2.2), gg = 255 * Math.pow(lg, 1 / 2.2), b = 255 * Math.pow(lb, 1 / 2.2);
      const lum = (r + gg + b) / 3;
      sm.getVertexPosition(k, p); sm.localToWorld(p);
      let out = [lr, lg, lb];
      if (r > gg && gg > b && r - b > 25 && lum >= 80) out = [Math.min(1, lr * pele[0] ** 2.2), Math.min(1, lg * pele[1] ** 2.2), Math.min(1, lb * pele[2] ** 2.2)];
      else if (lum < 70) out = cabeca ? cab : (p.y > hipsY + 0.01 * alt ? camisa : calca);
      else if (lum > 200 && p.y < hipsY * 0.45) out = tenis;
      novo[k * 3] = out[0]; novo[k * 3 + 1] = out[1]; novo[k * 3 + 2] = out[2];
    }
    g.setAttribute('color', new THREE.BufferAttribute(novo, 3));
  });
};

// chapéu/cabelo do clone (a cabeça do protagonista continua com o cabelo cacheado, a barba e o boné branco com a assinatura)
const vestirClone = (c: Pers, ass: THREE.Texture, v: Var) => {
  const cena = c.cena;
  cena.updateMatrixWorld(true);
  const osso = (n: string) => c.ossos.find((o) => o.name.startsWith(n))!;
  const f = c.alt / 1.126;
  const oy = osso('Hips_00').getWorldPosition(new THREE.Vector3()).y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (cor: string, rug = 0.7) => new THREE.MeshStandardMaterial({color: cor, roughness: rug});
  const cabeca = osso('Head_05');
  const meia = (cor: string, sx: number, sy: number, sz: number, pos: THREE.Vector3) => {
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), mat(cor, 0.75));
    m.scale.set(sx * f, sy * f, sz * f); m.position.copy(pos); prender(cabeca, m); return m;
  };
  if (v.tipo === 'bone') {
    const cup = meia(v.cor, 0.47, 0.33, 0.49, P(0, 1.06, -0.03));
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(0.4 * f, 0.4 * f, 0.035 * f, 24, 1, false, -Math.PI / 2 - 1.0, 2.0), mat('#222a33', 0.6));
    aba.position.copy(P(0, 1.07, 0.31)); prender(cabeca, aba);
    const fx = faixaCapacete(ass, cup.scale.clone(), new THREE.Vector3());
    cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);
  } else if (v.tipo === 'gorro') {
    meia(v.cor, 0.5, 0.42, 0.52, P(0, 1.04, -0.03));
    const pom = new THREE.Mesh(new THREE.SphereGeometry(0.07 * f, 12, 8), mat('#f4f4f0'));
    pom.position.copy(P(0, 1.04 + 0.43, -0.03)); prender(cabeca, pom);
  } else if (v.tipo === 'cabelo') {
    meia(v.cabelo, 0.5, 0.36, 0.52, P(0, 1.04, -0.03));
  } else if (v.tipo === 'afro') {
    const m = new THREE.Mesh(new THREE.SphereGeometry(0.6 * f, 18, 14), mat(v.cabelo, 0.9));
    m.position.copy(P(0, 1.08, -0.07)); prender(cabeca, m);
  } else if (v.tipo === 'rabo') {
    meia(v.cabelo, 0.5, 0.36, 0.52, P(0, 1.04, -0.03));
    const rb = new THREE.Mesh(new THREE.CapsuleGeometry(0.1 * f, 0.34 * f, 6, 10), mat(v.cabelo, 0.8));
    rb.position.copy(P(0, 0.84, -0.52)); rb.rotation.x = 0.35; prender(cabeca, rb);
  }
};

// o personagem do canal + NCLONES variantes (esqueleto próprio, roupa, pele, cabelo, chapéu e porte diferentes)
const useElenco = (pers: Pers | null, ass: THREE.Texture | null) => useMemo(() => {
  if (!pers || !ass) return null;
  vestirBone(pers, ass);
  pers.ossos.forEach((b) => b.quaternion.copy(pers.base.get(b)!));
  pers.cena.updateMatrixWorld(true);
  return Array.from({length: NCLONES}, (_, i) => {
    const v = VARIOS[i % VARIOS.length];
    const cena = cloneEsqueleto(pers.cena) as THREE.Group;
    const ossos: THREE.Bone[] = [];
    cena.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
    ossos.forEach((b) => { [...b.children].filter((ch) => !(ch as THREE.Bone).isBone).forEach((ch) => b.remove(ch)); });   // tira cachos, barba, corrente, lua e boné do protagonista
    const c = {cena, ossos, base: new Map(ossos.map((b) => [b, b.quaternion.clone()])), alt: pers.alt, esc: [v.sx, v.sy]} as Pers & {esc: number[]};
    cena.updateMatrixWorld(true);
    const hipsY = ossos.find((o) => o.name.startsWith('Hips_00'))!.getWorldPosition(new THREE.Vector3()).y;
    repintar(cena, hipsY, pers.alt, v);
    vestirClone(c, ass, v);
    return c;
  });
}, [pers, ass]);

const caminhar = (f: number, i: number, vel: number, amp: number, corre = 0): Pose => {
  const s = Math.sin(f * vel + i * 1.7) * amp;
  return {
    'Spine1': [0.06 + 0.2 * corre, 0, 0],
    'LeftUpLeg': [s, 0, 0.05], 'RightUpLeg': [-s, 0, -0.05],
    'LeftLeg': [Math.max(0, -s) * 0.9, 0, 0], 'RightLeg': [Math.max(0, s) * 0.9, 0, 0],
    'LeftArm': [-s * 0.7 - 0.1, 0, 0.12], 'RightArm': [s * 0.7 - 0.1, 0, -0.12],
    'LeftForeArm': [-0.25 - 0.5 * corre, 0, 0], 'RightForeArm': [-0.25 - 0.5 * corre, 0, 0],
  };
};
const parado = (f: number, i = 0): Pose => ({
  'LeftArm': [-0.05, 0, 0.12], 'RightArm': [-0.05, 0, -0.12],
  'LeftForeArm': [-0.15 + Math.sin(f * 0.1 + i) * 0.03, 0, 0], 'RightForeArm': [-0.15, 0, 0],
});
const panico = (f: number, i: number, forca = 1): Pose => {
  const s = Math.sin(f * 0.9 + i * 2.1);
  const c = Math.cos(f * 0.8 + i * 1.3);
  return {
    'Spine1': [0.1, 0, 0],
    'LeftUpLeg': [s * 0.5 * forca, 0, 0.05], 'RightUpLeg': [-s * 0.5 * forca, 0, -0.05],
    'LeftLeg': [Math.max(0, -s) * 0.7, 0, 0], 'RightLeg': [Math.max(0, s) * 0.7, 0, 0],
    'LeftArm': [-2.3 + c * 0.35, 0, 0.35 + s * 0.15], 'RightArm': [-2.3 - c * 0.35, 0, -0.35 + s * 0.15],
    'LeftForeArm': [-0.3, 0, 0], 'RightForeArm': [-0.3, 0, 0],
  };
};

// ---- prédio de vidro (textura de janelas desenhada no canvas)
const useJanelas = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 128; c.height = 128;
  const g = c.getContext('2d')!;
  g.fillStyle = '#a9cde6'; g.fillRect(0, 0, 128, 128);
  g.fillStyle = '#c9e2f3'; g.fillRect(6, 6, 116, 52);
  g.fillStyle = '#7fa9c6'; g.fillRect(6, 64, 116, 58);
  g.strokeStyle = '#33495c'; g.lineWidth = 6; g.strokeRect(3, 3, 122, 122);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}, []);

const usePiso = (cor: string, junta: string, n: number) => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 256; c.height = 256;
  const g = c.getContext('2d')!;
  g.fillStyle = cor; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = junta; g.lineWidth = 4; g.strokeRect(0, 0, 256, 256);
  g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 256); g.moveTo(0, 128); g.lineTo(256, 128); g.lineWidth = 2; g.stroke();
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.repeat.set(n, n);
  return t;
}, []);

const useSaida = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 256; c.height = 96;
  const g = c.getContext('2d')!;
  g.fillStyle = '#12b24a'; g.fillRect(0, 0, 256, 96);
  g.strokeStyle = '#ffffff'; g.lineWidth = 6; g.strokeRect(5, 5, 246, 86);
  g.fillStyle = '#ffffff'; g.font = 'bold 56px Impact, Arial Black, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.fillText('SAÍDA', 128, 52);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}, []);

const usePorta = () => {
  const m = useModelo('porta_giratoria.glb');
  return useMemo(() => {
    if (!m) return null;
    let asas: THREE.Object3D | null = null;
    const mats: THREE.Material[] = [];
    const lista: THREE.Mesh[] = [];
    m.traverse((o) => { if ((o as THREE.Mesh).isMesh) lista.push(o as THREE.Mesh); });
    lista.forEach((mm) => {
      if (/LOD[12]/.test(mm.name)) { mm.visible = false; return; }
      if (/MainDoor/.test(mm.name)) asas = mm;
      const m0 = mm.material as THREE.MeshStandardMaterial;           // metal = parte clara da textura; o vidro vira uma camada azulada transparente por cima
      const m1 = m0.clone();
      m1.alphaMap = m0.map; m1.transparent = false; m1.alphaTest = 0.35; m1.side = THREE.DoubleSide;
      m1.color = new THREE.Color('#ffffff'); m1.metalness = 0.55; m1.roughness = 0.35;
      mm.material = m1;
      const mv = new THREE.MeshStandardMaterial({color: '#bfe6ff', transparent: true, opacity: 0.24, side: THREE.DoubleSide, depthWrite: false, roughness: 0.08, metalness: 0.1});
      mm.add(new THREE.Mesh(mm.geometry, mv));
      mats.push(m1, mv);
    });
    return {raiz: m, asas: asas as THREE.Object3D | null, mats};
  }, [m]);
};

const LigaCorte: React.FC = () => { const {gl} = useThree(); gl.localClippingEnabled = true; return null; };

const Chama: React.FC<{x: number; z: number; s: number; f: number; i: number}> = ({x, z, s, f, i}) => {
  const k = 1 + Math.sin(f * 0.5 + i * 2) * 0.18 + Math.sin(f * 0.9 + i) * 0.1;
  return (
    <group position={[x, 0, z]} scale={s}>
      <mesh position={[0, 0.55 * k, 0]} scale={[1, k, 1]}><coneGeometry args={[0.45, 1.3, 7]} /><meshBasicMaterial color="#ff5a1f" /></mesh>
      <mesh position={[0.1, 0.4 * k, 0.05]} scale={[1, k * 0.9, 1]}><coneGeometry args={[0.3, 0.9, 7]} /><meshBasicMaterial color="#ffb11f" /></mesh>
      <mesh position={[0, 0.25, 0]}><coneGeometry args={[0.16, 0.5, 6]} /><meshBasicMaterial color="#fff2a8" /></mesh>
    </group>
  );
};

// seta de ar (cone + haste), apontando para `dir`
const SetaAr: React.FC<{p: [number, number, number]; dir: [number, number, number]; cor: string; esc?: number; op?: number}> = ({p, dir, cor, esc = 1, op = 1}) => {
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(...dir).normalize());
  return (
    <group position={p} quaternion={q} scale={esc}>
      <mesh position={[0, -0.35, 0]}><cylinderGeometry args={[0.11, 0.11, 0.7, 8]} /><meshBasicMaterial color={cor} transparent opacity={op} /></mesh>
      <mesh position={[0, 0.2, 0]}><coneGeometry args={[0.32, 0.5, 10]} /><meshBasicMaterial color={cor} transparent opacity={op} /></mesh>
    </group>
  );
};

export const PortaGiratoria3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'concrete_floor_02_diff', 'asphalt_02_diff']);
  const porta = usePorta();
  const pers = usePersonagem('pers_chibi.glb', ALTH, true, 'padrao');
  const ass = useAssinatura();
  const elenco = useElenco(pers, ass);
  const janelas = useJanelas();
  const saidaTex = useSaida();
  const u = Math.min(1, f / Math.max(1, dur));
  const T = (a: number, b: number, ease = true) => interpolate(u, [a, b], [0, 1], ease ? suave : cl);
  const e = (k: string, d: number) => (eventos[k] !== undefined ? eventos[k] : Math.round(dur * d));
  const baloes: Balao[] = [];
  const marcas: Marca[] = [];

  // ---- estado de cada fase
  let cam: [number, number, number] = [-0.9, 1.7, 14], alvo: [number, number, number] = [-0.9, 1.6, 0];
  let omega = W0;                     // giro das pás (rad) além do repouso: pás = ROT + omega
  let porta2 = 0;                      // abertura da porta comum (0..1)
  let fogo = 0, saidaLuz = 0, interior = false, topo = false, torre = false;
  let heroi: {x: number; z: number; ry: number; pose: Pose; vis: boolean} = {x: DX, z: 3.2, ry: Math.PI, pose: parado(f), vis: true};
  const extras: {x: number; z: number; ry: number; pose: Pose}[] = [];
  const angComp = (w: number) => A_COMP[1] - ROT - w;        // ângulo do compartimento 1 no mundo (de +x para +z)
  const noComp = (w: number, dentro = 0): {x: number; z: number; ry: number} => {
    const A = angComp(w);
    const r = R_COMP + dentro;
    return {x: DX + r * Math.cos(A), z: r * Math.sin(A), ry: Math.atan2(Math.sin(A), -Math.cos(A))};
  };

  if (fase === 'fachada' || fase === 'loop') {
    // câmera: abre larga (quadro 0), mergulha na giratória e vai até a porta comum; o loop faz o caminho de volta
    const k = fase === 'fachada' ? T(0, 1) : 1 - T(0, 1);
    const kk = fase === 'loop' ? Math.pow(k, 1.0) : k;
    cam = [interpolate(kk, [0, 0.55, 1], [-0.9, -2.3, 1.0]), interpolate(kk, [0, 0.55, 1], [1.7, 1.5, 1.45]), interpolate(kk, [0, 0.55, 1], [14, 8, 6.2])];
    alvo = [interpolate(kk, [0, 0.55, 1], [-0.9, -2.0, 1.1]), 1.5, 0];
    if (fase === 'fachada') {
      const wE = T(0.28, 0.78);                                   // giro: de W0 até meia-volta
      omega = W0 + wE * Math.PI;
      const andaZ = interpolate(u, [0, 0.12, 0.3], [3.2, 3.2, 1.35], cl);
      if (u < 0.3) {
        heroi = {x: DX, z: andaZ, ry: Math.PI, pose: u < 0.12 ? parado(f) : caminhar(f, 0, 0.5, 0.5), vis: true};
      } else if (u < 0.8) {
        const p = noComp(omega);
        heroi = {x: p.x, z: p.z, ry: p.ry, pose: caminhar(f, 0, 0.5, 0.45), vis: true};
      } else {
        const p = noComp(W0 + Math.PI);
        heroi = {x: p.x, z: p.z - T(0.8, 1, false) * 2.2, ry: Math.PI + 0.0, pose: caminhar(f, 0, 0.5, 0.45), vis: true};
        heroi.ry = 0;                                              // entrou no saguão, de costas pra gente
        heroi.ry = Math.PI;
      }
      baloes.push({txt: 'POR QUÊ?', f0: e('b0', 0.62), w: new THREE.Vector3(PX, 2.9, 0.4), cor: 'a', tam: 1.3});
      if (fase === 'fachada') marcas.push({w: new THREE.Vector3(PX, 1.15, 0.1), f0: e('m0', 0.41), r: 0.7});
    } else {
      // loop: o personagem volta ao lugar do quadro 0 e olha para as duas portas; câmera termina IGUAL ao quadro 0
      omega = W0;
      const p = T(0, 0.5);
      heroi = {x: DX, z: 3.2, ry: Math.PI + (1 - p) * 0.5, pose: parado(f), vis: true};
      baloes.push({txt: 'GIRATÓRIA?', f0: e('b0', 0.22), f1: Math.round(dur * 0.82), w: new THREE.Vector3(DX, 3.7, 1.0), cor: 'b', tam: 1.1});
      baloes.push({txt: 'COMUM?', f0: e('b1', 0.5), f1: Math.round(dur * 0.82), w: new THREE.Vector3(PX, 2.7, 0.4), cor: 'a', tam: 1.1});
    }
  } else if (fase === 'torre') {
    // câmera sobe e recua: o prédio inteiro; ar frio entra por baixo e sobe (efeito chaminé)
    torre = true;
    const k = T(0, 1);
    cam = [interpolate(k, [0, 1], [-6, 26]), interpolate(k, [0, 1], [2.2, 52]), interpolate(k, [0, 1], [12, 92])];
    alvo = [interpolate(k, [0, 1], [-1.5, 0]), interpolate(k, [0, 1], [2, 44]), -2];
    omega = W0 + 0.4 * Math.PI * T(0, 1, false);
    heroi = {x: DX + 6, z: 5, ry: Math.PI, pose: parado(f), vis: false};
    baloes.push({txt: 'AR FRIO ENTRA', f0: e('b0', 0.12), f1: e('b0', 0.12) + 40, w: new THREE.Vector3(-2, 5.5, 1), cor: 'b', tam: 1.1});
    baloes.push({txt: 'AR QUENTE SOBE', f0: e('b1', 0.5), w: new THREE.Vector3(0, 70, 0), cor: 'v', tam: 1.2});
  } else if (fase === 'pas') {
    // vista de cima (teto recortado): as pás giram e SEMPRE uma fecha o vão; o ar tenta passar e bate
    topo = true;
    const k = T(0, 1);
    cam = [DX + 0.001, interpolate(k, [0, 1], [14.0, 11.8]), interpolate(k, [0, 1], [1.0, 0.7])];
    alvo = [DX, 0, 0];
    omega = W0 + k * 1.25 * Math.PI;
    baloes.push({txt: 'PÁ FECHA O VÃO', f0: e('b0', 0.5), w: new THREE.Vector3(DX, 0.3, 1.0), cor: 'a', tam: 1.1});
    { const Ap = 60 * DEG - ROT - omega; const rr = 0.66; marcas.push({w: new THREE.Vector3(DX + rr * Math.cos(Ap), 2.7, rr * Math.sin(Ap)), f0: e('m0', 0.5), r: 0.8}); }   // a pá amarela (k=0)
    heroi.vis = false;
  } else if (fase === 'fila') {
    // «ela é lenta»: fila de personagens esperando; uma pessoa por vez
    const k = T(0, 1);
    cam = [interpolate(k, [0, 1], [DX - 9.5, DX - 7.0]), interpolate(k, [0, 1], [3.6, 3.0]), interpolate(k, [0, 1], [13.0, 11.0])];
    alvo = [DX + 0.2, 1.3, 3.4];
    omega = W0 + T(0, 1, false) * 0.55 * Math.PI;
    heroi = {x: DX, z: 1.7, ry: Math.PI, pose: caminhar(f, 0, 0.18, 0.2), vis: true};
    for (let i = 0; i < 5; i++) extras.push({x: DX + (i % 2 ? 0.3 : -0.25), z: 3.1 + i * 1.25, ry: Math.PI + (i % 2 ? 0.2 : -0.15), pose: parado(f, i)});
    baloes.push({txt: 'UMA POR VEZ', f0: e('b0', 0.45), w: new THREE.Vector3(DX, 3.6, 0.6), cor: 'v', tam: 1.1});
  } else if (fase === 'multidao') {
    // incêndio no saguão: câmera DENTRO olhando para a giratória; multidão aperta e não passa
    interior = true; fogo = 1;
    const k = T(0, 1);
    cam = [interpolate(k, [0, 1], [DX + 5.6, DX + 4.0]), interpolate(k, [0, 1], [3.6, 3.0]), interpolate(k, [0, 1], [-8.8, -7.2])];
    alvo = [DX + 0.15, 1.0, -1.6];
    omega = W0 + 0.05 * Math.PI + T(0, 1, false) * 0.12 * Math.PI;
    heroi = {x: DX + 0.4, z: -3.2 - Math.sin(f * 0.5) * 0.03, ry: 0, pose: panico(f, 0), vis: true};
    for (let i = 0; i < NCLONES; i++) {
      const lin = i % 4, fil = Math.floor(i / 4);
      const aprox = interpolate(u, [0, 0.55], [-9 - fil * 1.0, -2.6 - fil * 0.85], cl);
      const x = DX + (lin - 1.5) * 0.62 + Math.sin(i * 3.1) * 0.15 + (fil % 2 ? 0.2 : 0);
      extras.push({x, z: aprox - (lin === 0 || lin === 3 ? 0.25 : 0), ry: Math.sin(i) * 0.25, pose: u < 0.55 ? caminhar(f, i, 0.9, 0.7, 1) : panico(f, i)});
    }
    baloes.push({txt: 'ENGARRAFOU!', f0: e('b0', 0.5), w: new THREE.Vector3(DX, 3.5, -0.5), cor: 'v', tam: 1.3});
    marcas.push({w: new THREE.Vector3(DX, 1.3, -0.2), f0: e('m0', 0.59), r: 0.85});
  } else if (fase === 'saida') {
    // câmera dentro olhando a porta comum: abre, todo mundo sai por ela; placa de saída acende
    interior = true; fogo = 1; saidaLuz = 1;
    const k = T(0, 1);
    cam = [interpolate(k, [0, 1], [PX + 5.5, PX + 4.2]), interpolate(k, [0, 1], [2.2, 1.7]), interpolate(k, [0, 1], [8.5, 6.2])];
    alvo = [PX - 0.2, 1.3, 1.0];
    omega = W0 + 0.05 * Math.PI;
    porta2 = T(0.08, 0.28);
    heroi = {x: PX - 0.25, z: interpolate(u, [0.15, 0.55], [-3.4, 3.4], cl), ry: 0, pose: caminhar(f, 0, 0.9, 0.7, 1), vis: true};
    for (let i = 0; i < NCLONES; i++) {
      const t0 = 0.2 + i * 0.045;
      const zz = interpolate(u, [t0, t0 + 0.4], [-5.5 - i * 0.2, 4.5], cl);
      const x = PX + Math.sin(i * 2.3) * 0.28 + interpolate(u, [t0, t0 + 0.18], [(i % 5 - 2) * 0.7, 0], cl);
      extras.push({x, z: zz, ry: Math.atan2(PX - x, 4) * 0.6, pose: caminhar(f, i, 0.9, 0.7, 1)});
    }
    baloes.push({txt: 'SAÍDA DE EMERGÊNCIA', f0: e('b0', 0.35), w: new THREE.Vector3(PX, 3.2, 0.4), cor: 'g', tam: 1.0});
    marcas.push({w: new THREE.Vector3(PX, 1.2, 0.1), f0: e('m0', 0.5), r: 0.85});
  } else if (fase === 'teste') {
    cam = [(eventos.cx ?? -90) / 100, (eventos.cy ?? 170) / 100, (eventos.cz ?? 1400) / 100];
    alvo = [(eventos.ax ?? -90) / 100, (eventos.ay ?? 160) / 100, (eventos.az ?? 0) / 100];
    omega = W0 + (eventos.w ?? 0) * DEG;
    if (eventos.topo) topo = true;
    if (eventos.torre) torre = true;
    if (eventos.interior) { interior = true; fogo = 1; saidaLuz = 1; }
    if (eventos.porta2) porta2 = eventos.porta2 / 100;
    heroi.vis = !!eventos.heroi;
    if (eventos.frente) heroi = {x: (eventos.hx ?? -35) / 100, z: (eventos.hz ?? 420) / 100, ry: 0, pose: parado(f), vis: true};   // capa: o personagem de frente, entre as duas portas
    if (eventos.extra) extras.push({x: DX + 1.2, z: 3.4, ry: Math.PI, pose: parado(f, 1)});
    if (eventos.elenco) { heroi = {x: -3.3, z: 6, ry: 0, pose: parado(f), vis: true}; for (let i = 0; i < NCLONES; i++) extras.push({x: -2.4 + (i % 7) * 0.8, z: 6 - Math.floor(i / 7) * 1.2, ry: 0, pose: parado(f, i)}); }
  }

  // câmera com respiração leve
  const sh = 0.012;
  cam = [cam[0] + Math.sin(f * 1.3) * sh, cam[1] + Math.sin(f * 1.9 + 1) * sh, cam[2]];
  if (fase === 'teste' && eventos.cx !== undefined) { /* usa a câmera pedida */ }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };

  const plano = useMemo(() => new THREE.Plane(new THREE.Vector3(0, -1, 0), 2.95), []);
  if (porta) porta.mats.forEach((m) => { m.clippingPlanes = topo ? [plano] : []; });
  // pás giram
  if (porta?.asas) porta.asas.rotation.y = ROT + omega - ROT * 0;          // o grupo externo já tem ROT; aqui só o giro
  if (porta?.asas) porta.asas.rotation.y = omega;

  // personagens
  if (pers) posar(pers, heroi.pose);
  const gente = (elenco ?? []);
  extras.forEach((x, i) => { if (gente[i]) posar(gente[i], x.pose); });

  const concreto = usePiso('#dcdad4', '#b9b6ae', 100);
  const interiorTex = usePiso('#ece8de', '#c9c3b4', 12);
  const asfalto = null;
  const jan = (w: number, a: number) => { const t = janelas.clone(); t.repeat.set(w / 2.6, a / 3.2); t.needsUpdate = true; return t; };
  const janFrente = useMemo(() => jan(18, ALTURA_TORRE), [janelas]);
  const janFrenteBaixo = useMemo(() => jan(5, 3.4), [janelas]);
  const pronta = pronto && !!pers && !!elenco && !!porta && !!janelas && !!ass;
  const dentro = interior ? 1 : 0;
  const larguraTotal = 18;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#7cc4ff 0%,#cdeeff 60%,#eaf8ff 100%)'}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 700}}> 
        <LigaCorte />
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={interior ? 0.3 : 0.7} />
        <fog attach="fog" args={['#cfe6f5', 120, 520]} />
        <hemisphereLight args={['#ffffff', '#b7c0c9', interior ? 0.7 : 1.2]} />
        <directionalLight position={[-20, 40, 40]} intensity={2.0} color="#fff6e8" />
        {fogo ? <pointLight position={[DX - 5.5, 1.6, -4]} intensity={30} distance={14} color="#ff7a30" /> : null}

        {/* chão: calçada na frente e asfalto mais longe */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 40]}><planeGeometry args={[400, 100]} /><meshStandardMaterial map={concreto} /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 55]}><planeGeometry args={[400, 14]} /><meshStandardMaterial color="#555a60" /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.005, -6]}><planeGeometry args={[40, 40]} /><meshStandardMaterial map={interiorTex} /></mesh>

        {/* fachada: térreo com as duas aberturas + torre de vidro por cima */}
        {(() => {
          const matParede = <meshStandardMaterial color="#cfd8e0" roughness={0.6} />;
          const baixo = 3.5, esp = 0.5;
          const caixa = (x0: number, x1: number, y0: number, y1: number, key: string, mat = matParede) => (
            <mesh key={key} position={[(x0 + x1) / 2, (y0 + y1) / 2, 0]}><boxGeometry args={[x1 - x0, y1 - y0, esp]} />{mat}</mesh>
          );
          const vidro = <meshStandardMaterial map={janFrente} transparent opacity={torre ? 0.32 : 1} roughness={0.15} metalness={0.2} />;
          return (
            <group>
              {caixa(-larguraTotal / 2, DX - 1.65, 0, baixo, 'p1')}
              {caixa(DX + 1.65, PX - 0.58, 0, baixo, 'p2')}
              {caixa(PX + 0.58, larguraTotal / 2, 0, baixo, 'p3')}
              {caixa(PX - 0.58, PX + 0.58, 2.35, baixo, 'p4')}
              {/* torre acima do térreo */}
              {!topo && <mesh position={[0, baixo + (ALTURA_TORRE - baixo) / 2, -6]}><boxGeometry args={[larguraTotal, ALTURA_TORRE - baixo, 12.5]} />{vidro}</mesh>}
              {/* marquise do térreo (viseira) */}
              {!topo && <mesh position={[0, baixo + 0.08, 0.55]}><boxGeometry args={[larguraTotal, 0.16, 1.2]} /><meshStandardMaterial color="#44505c" /></mesh>}
              {/* placa da porta comum */}
              {(saidaLuz || (fase === 'teste' && !eventos.frente)) && <mesh position={[PX, 2.62, 0.3]}><boxGeometry args={[1.0, 0.36, 0.06]} /><meshStandardMaterial map={saidaTex} emissive="#12b24a" emissiveIntensity={1.2} /></mesh>}
            </group>
          );
        })()}

        {/* saguão (só quando a câmera está dentro): piso, paredes e teto */}
        {interior && (
          <group>
            <mesh position={[0, 4.2, -6]}><boxGeometry args={[larguraTotal, 0.2, 12]} /><meshStandardMaterial color="#d6dbe0" /></mesh>
            <mesh position={[-larguraTotal / 2 + 0.1, 2, -6]}><boxGeometry args={[0.2, 4.2, 12]} /><meshStandardMaterial color="#c4ccd4" /></mesh>
            <mesh position={[larguraTotal / 2 - 0.1, 2, -6]}><boxGeometry args={[0.2, 4.2, 12]} /><meshStandardMaterial color="#c4ccd4" /></mesh>
            <mesh position={[0, 2, -12]}><boxGeometry args={[larguraTotal, 4.2, 0.2]} /><meshStandardMaterial color="#b9c3cc" /></mesh>
            {fogo ? <>
              {[0, 1, 2, 3, 4].map((i) => <Chama key={i} x={DX - 6.6 + (i % 2) * 0.8} z={-1.2 - i * 1.7} s={1.7 - i * 0.1} f={f} i={i} />)}
              {[0, 1, 2].map((i) => <mesh key={'f' + i} position={[DX - 6.2 + i * 0.3, 3.5 - i * 0.1, -2.2 - i * 2.6]} scale={[1.8, 0.9, 2.2 + i * 0.4]}><sphereGeometry args={[1, 10, 8]} /><meshStandardMaterial color="#3a3a3d" transparent opacity={0.55} roughness={1} /></mesh>)}
            </> : null}
          </group>
        )}

        {/* a porta giratória (modelo real) e a porta comum */}
        {porta && (
          <group position={[DX, 0, 0]} rotation={[0, ROT, 0]}>
            <group position={[0, 1.647, 0.02]}><primitive object={porta.raiz} /></group>
          </group>
        )}
        <group position={[PX - 0.5, 0, 0.0]} rotation={[0, -porta2 * 1.45, 0]}>
          <mesh position={[0.5, 1.15, 0]}><boxGeometry args={[1.0, 2.3, 0.06]} /><meshStandardMaterial color="#9fcbe8" transparent opacity={0.55} roughness={0.1} /></mesh>
          <mesh position={[0.5, 1.15, 0]}><boxGeometry args={[1.06, 2.36, 0.04]} /><meshStandardMaterial color="#6e7a86" wireframe={false} transparent opacity={0.0} /></mesh>
          {[[0.03, 1.15, 0.04, 2.34], [0.97, 1.15, 0.04, 2.34]].map(([x, y, w, hh], i) => <mesh key={i} position={[x, y, 0]}><boxGeometry args={[w, hh, 0.09]} /><meshStandardMaterial color="#5c6773" metalness={0.6} roughness={0.35} /></mesh>)}
          <mesh position={[0.5, 2.3, 0]}><boxGeometry args={[1.0, 0.05, 0.09]} /><meshStandardMaterial color="#5c6773" metalness={0.6} roughness={0.35} /></mesh>
          <mesh position={[0.82, 1.05, 0.07]}><boxGeometry args={[0.03, 0.4, 0.04]} /><meshStandardMaterial color="#cfd5db" metalness={0.8} roughness={0.25} /></mesh>
        </group>

        {/* gente */}
        {pers && heroi.vis && <group position={[heroi.x, ALTH / 2, heroi.z]} rotation={[0, heroi.ry, 0]}><primitive object={pers.cena} /></group>}
        {extras.map((x, i) => { const g = gente[i] as (Pers & {esc: number[]}) | undefined; if (!g) return null; const [sx, sy] = g.esc; return <group key={i} position={[x.x, ALTH / 2 * ESC_CLONE * sy, x.z]} rotation={[0, x.ry, 0]} scale={[ESC_CLONE * sx, ESC_CLONE * sy, ESC_CLONE * sx]}><primitive object={g.cena} /></group>; })}

        {/* ar: frio entra por baixo e sobe (chaminé) */}
        {torre && (() => {
          const out: React.ReactNode[] = [];
          const kEsc = 3.5 + 8 * Math.min(1, f / Math.max(1, dur));
          const N = 9;
          for (let i = 0; i < N; i++) {
            const ci = (f * 0.011 + i / N) % 1;
            const y = 4 + ci * (ALTURA_TORRE - 10);
            const col = new THREE.Color().lerpColors(new THREE.Color('#3aa0ff'), new THREE.Color('#ff5a2a'), Math.min(1, ci * 1.1));
            const xx = -4.5 + (i % 3) * 4.5;
            out.push(<SetaAr key={'u' + i} p={[xx, y, 1.2 + ((i * 7) % 4) * 0.5]} dir={[0, 1, 0]} cor={'#' + col.getHexString()} esc={kEsc} op={1} />);
          }
          for (let i = 0; i < 5; i++) {
            const ci = (f * 0.03 + i / 5) % 1;
            out.push(<SetaAr key={'e' + i} p={[-6 + i * 3.1, 1.3, 7 - ci * 6.5]} dir={[0, 0, -1]} cor="#3aa0ff" esc={kEsc * 0.6} op={Math.sin(ci * Math.PI)} />);
          }
          return out;
        })()}

        {/* vista de cima: ar tenta passar e esbarra na pá */}
        {topo && Array.from({length: 4}, (_, i) => {
          const ci = (f * 0.03 + i * 0.25) % 1;
          return <SetaAr key={'t' + i} p={[DX - 0.9 + i * 0.6, 1.2, 4.2 - ci * 2.6]} dir={[0, 0, -1]} cor="#3aa0ff" esc={1.0} op={Math.sin(Math.min(1, ci * 1.2) * Math.PI) * 0.9} />;
        })}
        {topo && [0, 1, 2].map((k) => {
          const A = A_COMP[0] + 60 * DEG + k * 120 * DEG - ROT - omega;   // pás a 60°, 180°, 300° no modelo
          return <mesh key={'pa' + k} position={[DX + Math.cos(A) * 0.66, 2.7, Math.sin(A) * 0.66]} rotation={[0, -A, 0]}>
            <boxGeometry args={[1.32, 0.05, 0.1]} /><meshBasicMaterial color={k === 0 ? '#ffd23f' : '#ffffff'} /></mesh>;
        })}
        {topo && <mesh position={[DX, 1.3, 0.5]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[1.78, 1.9, 48]} /><meshBasicMaterial color="#ffd23f" /></mesh>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {/* círculo vermelho no detalhe que a voz cita: desenha-se em 10 quadros e segue o objeto (dono 06/12) */}
      {marcas.map((m, i) => {
        if (f < m.f0) return null;
        const t = Math.min(1, (f - m.f0) / 10);
        const dirC = new THREE.Vector3(alvo[0] - cam[0], alvo[1] - cam[1], alvo[2] - cam[2]).normalize();
        const dir = new THREE.Vector3().crossVectors(dirC, new THREE.Vector3(0, 1, 0));
        const dirD = dir.length() < 0.2 ? new THREE.Vector3(1, 0, 0) : dir.normalize();            // vista de cima: o «lado» é o eixo x
        const [px, py] = projeta(m.w), [qx, qy] = projeta(m.w.clone().add(dirD.multiplyScalar(m.r)));
        const R = Math.hypot((qx - px) * width, (qy - py) * height) * (1 + 0.035 * Math.sin(f * 0.5));
        const C = 2 * Math.PI * R;
        return (
          <svg key={i} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}} width={width} height={height} viewBox={`0 0 ${width} ${height}`}>
            <g transform={`rotate(-90 ${px * width} ${py * height})`} fill="none" strokeLinecap="round">
              <circle cx={px * width} cy={py * height} r={R} stroke="#ffffff" strokeWidth={19} strokeDasharray={C} strokeDashoffset={C * (1 - t)} />
              <circle cx={px * width} cy={py * height} r={R} stroke="#ff2a2a" strokeWidth={12} strokeDasharray={C} strokeDashoffset={C * (1 - t)} />
            </g>
          </svg>
        );
      })}
      <Cinema />
    </div>
  );
};
