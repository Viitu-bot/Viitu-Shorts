import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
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
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), mat(cor, 0.6));
  cup.scale.set(0.47 * f, 0.33 * f, 0.49 * f); cup.position.copy(P(0, 1.06, -0.03)); prender(osso('Head_05'), cup);
  const ab = new THREE.Mesh(new THREE.CylinderGeometry(0.4 * f, 0.4 * f, 0.035 * f, 24, 1, false, -Math.PI / 2 - 1.0, 2.0), mat(aba, 0.6));
  ab.position.copy(P(0, 1.07, 0.31)); prender(osso('Head_05'), ab);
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

const Mar: React.FC<{y?: number}> = ({y = 0}) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, y, 0]}><planeGeometry args={[1400, 1400]} /><meshStandardMaterial color="#2f7fae" roughness={0.35} metalness={0.15} /></mesh>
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

export const PombosBomba3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'asphalt_02_diff']);
  const usaPombo = ['nariz', 'tela', 'militares', 'loop', 'teste'].includes(fase);
  const usaBomba = ['nariz', 'bomba', 'acerto', 'loop', 'teste'].includes(fase);
  const usaNavio = ['aviao', 'bomba', 'acerto'].includes(fase) || (fase === 'teste' && eventos.navio === 1);
  const usaStuka = ['aviao'].includes(fase);
  const usaPers = ['tela', 'militares'].includes(fase);
  const nPombos = fase === 'nariz' || fase === 'loop' || fase === 'teste' ? 3 : usaPombo ? 1 : 0;
  const pombos = usePombo(usaPombo ? 'pombo.glb' : '', nPombos || 1);
  const bomba = useModelo(usaBomba ? 'bomba_planadora.glb' : '');
  const navio = useModelo(usaNavio ? 'navio.glb' : '');
  const stuka = useModelo(usaStuka ? 'stuka.glb' : '');
  const pers = usePersonagem(usaPers ? 'pers_chibi.glb' : '', ALTH, true, 'padrao');
  const mil1 = usePersonagem(fase === 'militares' ? 'pers_chibi.glb' : '', ALTH, true, 'soldado');
  const mil2 = usePersonagem(fase === 'militares' ? 'pers_chibi.glb' : '', ALTH, true, 'soldado');
  const ass = useAssinatura();
  const telaTex = useTelaTex();
  const u = Math.min(1, f / Math.max(1, dur));
  const T = (a: number, b: number, ease = true) => interpolate(u, [a, b], [0, 1], ease ? suave : cl);
  const e = (k: string, d: number) => (eventos[k] !== undefined ? eventos[k] : Math.round(dur * d));
  const baloes: Balao[] = [];
  const marcas: Marca[] = [];

  const bombaM = useMemo(() => {
    if (!bomba) return null;
    const o = bomba.clone(true);
    const t = bomba.userData.tamanho as THREE.Vector3;
    return {obj: o, tam: Math.max(t.x, t.y, t.z)};
  }, [bomba]);
  const navioM = useMemo(() => {
    if (!navio) return null;
    const o = navio.clone(true);
    const t = navio.userData.tamanho as THREE.Vector3;
    return {obj: o, tam: Math.max(t.x, t.y, t.z), t};
  }, [navio]);
  const stukaM = useMemo(() => {
    if (!stuka) return null;
    const o = stuka.clone(true);
    const t = stuka.userData.tamanho as THREE.Vector3;
    return {obj: o, tam: Math.max(t.x, t.y, t.z)};
  }, [stuka]);

  // ---- estado por fase
  let cam: [number, number, number] = [3, 1.5, 3], alvo: [number, number, number] = [0, 0.5, 0];
  let fundoCeu = true;
  let chao: 'asfalto' | 'mar' = 'asfalto';
  let bombaPose: {pos: [number, number, number]; yaw: number; pitch?: number; vis: boolean} = {pos: [0, 0.6, 0], yaw: 0, vis: false};
  let stukaPose: {pos: [number, number, number]; rot: [number, number, number]; vis: boolean; fumaca: number} = {pos: [0, 0, 0], rot: [0, 0, 0], vis: false, fumaca: 0};
  let navioPos: [number, number, number] = [0, 0, 0];
  let telaVis = false, mesaVis = false, boom = 0, carimbo = 0, flak = 0, splash = 0;
  let bicaP = 0;
  let pomboT: {pos: [number, number, number]; ry: number; tam: number; rot?: [number, number, number]} = {pos: [0, 0, 0], ry: 0, tam: 0.5};
  let heroi: {x: number; z: number; ry: number; pose: Pose; vis: boolean} = {x: -1.4, z: 0, ry: Math.PI / 2, pose: parado(f), vis: false};
  let dot = 0;                        // posição do ponto bicado (-1..1) na tela de apoio
  let mostraInset = false;

  const tNariz = (uu: number, dir = 1) => {
    // câmera independente: contorna o nariz da bomba e mergulha nos pombos
    const a = interpolate(uu, [0, 1], [38, 8], suave) * DEG;
    const r = interpolate(uu, [0, 1], [3.9, 2.6], suave);
    cam = [2.6 + Math.sin(a) * r * dir, 1.5 - uu * 0.7, Math.cos(a) * r];
    alvo = [2.4, 0.5, 0];
  };

  if (fase === 'nariz' || fase === 'loop' || fase === 'teste') {
    chao = 'asfalto';
    const uu = fase === 'loop' ? 0.16 * (1 - u) : u * 0.9;                   // o loop volta ao quadro 0
    tNariz(uu);
    bombaPose = {pos: [0, 0.62, 0], yaw: 0, vis: true};
    bicaP = uu;
    marcas.push({w: new THREE.Vector3(2.05, 0.5, 0), f0: Math.round(dur * 0.15), r: 0.3});
    pomboT = {pos: [0, 0, 0], ry: 0, tam: 0.3};
  } else if (fase === 'aviao') {
    chao = 'mar';
    const A = 1.0;
    const t = u;
    // navio no meio; avião vem baixo de longe, leva tiro, sai fumaçando e cai no mar
    navioPos = [0, 0, 0];
    const x = interpolate(t, [0, 0.62, 1], [-62, -20, -4], cl);
    const y = interpolate(t, [0, 0.55, 0.7, 1], [18, 12, 10, 0.5], cl);
    const z = interpolate(t, [0, 1], [20, 12], cl);
    const queda = T(0.62, 1);
    stukaPose = {pos: [x, y, z], rot: [queda * 0.9, 0.3 + queda * 0.4, -queda * 1.3], vis: true, fumaca: t > 0.55 ? 1 : 0};
    flak = t > 0.3 ? 1 : 0;
    splash = t > 0.93 ? (t - 0.93) / 0.07 : 0;
    cam = [interpolate(t, [0, 1], [-44, -10], suave), 6.5 + t * 2, 46];
    alvo = [x + 4, y * 0.85 + 0.5, z];
    if (t < 0.45) baloes.push({txt: 'DE PERTO...', f0: e('b0', 0.08), s: [0.5, 0.2], cor: 'a'});
    baloes.push({txt: 'ABATIDO!', f0: e('b1', 0.66), s: [0.5, 0.28], cor: 'v'});
  } else if (fase === 'tela') {
    chao = 'asfalto';
    telaVis = true; mesaVis = true;
    const uu = u;
    cam = [interpolate(uu, [0, 1], [3.6, 2.6], suave), interpolate(uu, [0, 1], [2.2, 1.6], suave), interpolate(uu, [0, 1], [7.2, 5.6], suave)];
    alvo = [-0.75, 1.1, 0.5];
    heroi = {x: -1.05, z: 1.2, ry: 0.75, pose: uu > 0.12 ? ideia(f) : parado(f), vis: true};
    bicaP = uu;
    pomboT = {pos: [0.0, 0.78, 0.7], ry: 0, tam: 0.62};
    marcas.push({w: new THREE.Vector3(0, 1.4, -0.32), f0: e('m0', 0.5), r: 0.4});
    baloes.push({txt: 'IDEIA!', f0: e('b0', 0.08), w: new THREE.Vector3(-1.05, 2.5, 1.2), cor: 'a'});
    baloes.push({txt: 'BICOU = BOMBA VIRA', f0: e('b1', 0.55), s: [0.5, 0.24], cor: 'b'});
  } else if (fase === 'bomba') {
    chao = 'mar';
    navioPos = [0, 0, 0];
    // trajetória até o navio; o ponto bicado (dot) empurra a bomba de lado, corrigindo o rumo
    const pt = (uu: number): [number, number, number] => {
      const dd = Math.sin(uu * 11) * (1 - uu * 0.7);
      return [interpolate(uu, [0, 1], [-135, -2], {...cl, easing: Easing.in(Easing.quad)}), interpolate(uu, [0, 1], [70, 8], cl), interpolate(uu, [0, 1], [40, 2], cl) + dd * 5];
    };
    const p0 = pt(u), p1 = pt(Math.min(1, u + 0.02));
    dot = Math.sin(u * 11) * (1 - u * 0.7);
    const dx = p1[0] - p0[0], dy = p1[1] - p0[1], dz = p1[2] - p0[2];
    bombaPose = {pos: p0, yaw: Math.atan2(-dz, dx), pitch: Math.atan2(dy, Math.hypot(dx, dz)), vis: true};
    cam = [p0[0] - 11 + u * 3, p0[1] + 2.6, p0[2] + 9 - u * 2];
    alvo = [p0[0] + 5, p0[1] - 0.6, p0[2] - 1];
    mostraInset = true;
    baloes.push({txt: 'BOMBA SEGUE A BICADA', f0: e('b0', 0.06), s: [0.5, 0.17], cor: 'b'});
  } else if (fase === 'militares') {
    chao = 'asfalto';
    mesaVis = true;
    cam = [interpolate(u, [0, 1], [1.0, 0.1], suave), 1.9, interpolate(u, [0, 1], [7.4, 6.0], suave)];
    alvo = [0, 1.05, 0];
    heroi = {x: -1.5, z: 0.4, ry: 0.9, pose: maluquice(f, 0), vis: true};
    bicaP = u;
    pomboT = {pos: [0, 0.86, 0.1], ry: 0, tam: 0.45};
    baloes.push({txt: 'MALUCO?!', f0: e('b0', 0.12), w: new THREE.Vector3(-1.5, 2.6, 0.4), cor: 'v'});
    baloes.push({txt: 'PIRARAM!', f0: e('b1', 0.5), w: new THREE.Vector3(1.5, 2.6, 0.4), cor: 'v'});
  } else if (fase === 'acerto') {
    chao = 'mar';
    navioPos = [0, 0, 0];
    const uu = Math.min(1, u / 0.2);
    const x = interpolate(uu, [0, 1], [-40, -6], {...cl, easing: Easing.in(Easing.quad)});
    const y = interpolate(uu, [0, 1], [26, 4.2], cl);
    boom = u > 0.2 ? Math.min(1, (u - 0.2) / 0.3) : 0;
    const dx = 34, dy = -21.8;
    bombaPose = {pos: [x, y, 1], yaw: 0, pitch: Math.atan2(dy, dx), vis: u < 0.21};
    carimbo = u > 0.42 ? Math.min(1, (u - 0.42) / 0.1) : 0;
    cam = [interpolate(u, [0, 1], [-6, -3], suave), 7.5, 40];
    alvo = [-10, 6, 0];
    baloes.push({txt: 'FUNCIONOU!', f0: e('b0', 0.22), s: [0.5, 0.2], cor: 'g'});
  }

  if (fase === 'teste' && eventos.cx !== undefined) { cam = [eventos.cx, eventos.cy, eventos.cz]; alvo = [eventos.ax, eventos.ay, eventos.az]; }
  const sh = 0.01;
  cam = [cam[0] + Math.sin(f * 1.3) * sh, cam[1] + Math.sin(f * 1.9 + 1) * sh, cam[2]];
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 2000);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };

  if (pers) { posar(pers, heroi.pose); }
  if (mil1) posar(mil1, maluquice(f, 2));
  if (mil2) posar(mil2, maluquice(f, 4));
  useMemo(() => { if (pers && ass) vestirBone(pers, ass); }, [pers, ass]);
  useMemo(() => { if (mil1) vestirBone(mil1, ass as THREE.Texture, '#556b2f', '#3b4a22'); }, [mil1]);
  useMemo(() => { if (mil2) vestirBone(mil2, ass as THREE.Texture, '#556b2f', '#3b4a22'); }, [mil2]);

  const pronta = pronto && !!ass && (!usaPombo || !!pombos) && (!usaBomba || !!bombaM) && (!usaNavio || !!navioM) && (!usaStuka || !!stukaM) && (!usaPers || !!pers) && (fase !== 'militares' || (!!mil1 && !!mil2));
  const asfaltoTex = useMemo(() => {
    if (!tex.asphalt_02_diff) return undefined;
    const t = tex.asphalt_02_diff.clone(); t.repeat.set(30, 30); t.needsUpdate = true; return t;
  }, [tex.asphalt_02_diff]);

  // escala dos modelos (1 unidade = 1 m)
  const ESC_BOMBA = bombaM ? 3.4 / bombaM.tam : 1;
  const ESC_NAVIO = navioM ? 30 / navioM.tam : 1;
  const ESC_STUKA = stukaM ? 9 / stukaM.tam : 1;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#6fb8f2 0%,#cdeeff 70%,#eaf8ff 100%)'}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 2500}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={fundoCeu} forca={0.8} />
        <fog attach="fog" args={['#cfe6f5', 160, 900]} />
        <hemisphereLight args={['#ffffff', '#9fb4c6', 1.0]} />
        <directionalLight position={[-20, 40, 30]} intensity={2.2} color="#fff6e8" />

        {chao === 'asfalto' && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[300, 300]} /><meshStandardMaterial map={asfaltoTex} color="#9a9ea3" /></mesh>}
        {chao === 'mar' && <Mar />}

        {/* bomba (nariz para +x) */}
        {bombaM && bombaPose.vis && (
          <group position={bombaPose.pos} rotation={[0, bombaPose.yaw, bombaPose.pitch ?? 0]}>
            <group scale={ESC_BOMBA * (fase === 'bomba' || fase === 'acerto' ? 1.35 : 1)} rotation={[0, -Math.PI / 2, 0]}><primitive object={bombaM.obj} /></group>
          </group>
        )}
        {/* nariz de vidro com 3 pombos dentro (gancho) */}
        {(fase === 'nariz' || fase === 'loop' || fase === 'teste') && pombos && (
          <group position={[0, 0.62, 0]}>
            <mesh position={[2.4, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.52, 0.52, 1.3, 32, 1, true]} /><meshPhysicalMaterial color="#bfe6ff" transparent opacity={0.22} roughness={0.05} side={THREE.DoubleSide} /></mesh>
            <mesh position={[1.74, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.53, 0.53, 0.04, 32]} /><meshStandardMaterial color="#555b61" metalness={0.7} roughness={0.3} /></mesh>
            {[-0.36, 0, 0.36].map((z, i) => (
              <group key={i}>
                <PombinhoUm p={pombos[i]} pos={[2.1, -0.2, z]} ry={Math.PI / 2} tam={0.4} bica={bicada(Math.round(bicaP * 90), 12, i * 4)} rot={[0, 0, 0]} />
                <mesh position={[2.92, 0.02, z]}><boxGeometry args={[0.02, 0.28, 0.28]} /><meshStandardMaterial map={telaTex} emissive="#ffffff" emissiveMap={telaTex} emissiveIntensity={0.6} /></mesh>
              </group>
            ))}
            {(f > (marcas[0]?.f0 ?? 0)) && <Seta3D p={[2.1, 0.55, 0]} f={f} />}
          </group>
        )}

        {/* navio + stuka + flak */}
        {navioM && usaNavio && (
          <group position={[navioPos[0], navioPos[1] + 1.6, navioPos[2]]}>
            <group scale={ESC_NAVIO} quaternion={eventos.sq === 1 ? new THREE.Quaternion() : QNAVIO}><primitive object={navioM.obj} /></group>
          </group>
        )}
        {stukaM && stukaPose.vis && (
          <group position={stukaPose.pos} rotation={stukaPose.rot}>
            <group scale={ESC_STUKA} rotation={[0, Math.PI, 0]}><primitive object={stukaM.obj} /></group>
            {stukaPose.fumaca > 0 && Array.from({length: 9}, (_, i) => (
              <mesh key={i} position={[4 + i * 1.7, 0.3 + i * 0.12, 0]}><sphereGeometry args={[0.5 + i * 0.18, 12, 10]} /><meshStandardMaterial color="#2b2b2b" transparent opacity={0.75 - i * 0.07} /></mesh>
            ))}
          </group>
        )}
        {flak > 0 && Array.from({length: 7}, (_, i) => {
          const fi = f - (dur * 0.3 + i * 5);
          if (fi < 0 || fi > 26) return null;
          const k = fi / 26;
          return <mesh key={i} position={[-38 + i * 6 + (i % 2) * 4, 11 + (i % 3) * 3, 16 + i]}><sphereGeometry args={[(0.4 + k * 1.5), 12, 10]} /><meshBasicMaterial color={k < 0.18 ? '#ffb43a' : '#2a2a2a'} transparent opacity={(1 - k) * 0.9} /></mesh>;
        })}
        {splash > 0 && <mesh position={[-4, 0.4 + splash * 3, 12]}><sphereGeometry args={[1 + splash * 4, 14, 10]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8 - splash * 0.6} /></mesh>}
        {boom > 0 && (
          <group position={[-6, 4, 1]}>
            <mesh><sphereGeometry args={[0.6 + boom * 3.2, 16, 12]} /><meshBasicMaterial color={boom < 0.3 ? '#fff2b0' : '#ff7a1a'} transparent opacity={Math.max(0, 1 - boom * 1.05)} /></mesh>
            <mesh position={[0, boom * 4, 0]}><sphereGeometry args={[0.5 + boom * 2.6, 14, 10]} /><meshBasicMaterial color="#2a2a2a" transparent opacity={0.6 * Math.max(0, 1 - boom * 0.9)} /></mesh>
          </group>
        )}

        {/* mesa com a tela do alvo, o pombo e o psicólogo (fases tela / militares) */}
        {mesaVis && <mesh position={[0, 0.38, 0.1]}><boxGeometry args={[3.0, 0.08, 1.6]} /><meshStandardMaterial color="#8b6a46" roughness={0.6} /></mesh>}
        {mesaVis && [[-1.4, -0.6], [1.4, -0.6], [-1.4, 0.8], [1.4, 0.8]].map(([x, z], i) => <mesh key={i} position={[x, 0.18, z]}><boxGeometry args={[0.08, 0.4, 0.08]} /><meshStandardMaterial color="#5e4630" /></mesh>)}
        {telaVis && (
          <group position={[0, 1.4, -0.35]}>
            <mesh><boxGeometry args={[1.5, 1.5, 0.08]} /><meshStandardMaterial color="#2b2f33" /></mesh>
            <mesh position={[0, 0, 0.05]}><planeGeometry args={[1.38, 1.38]} /><meshBasicMaterial map={telaTex} /></mesh>
            {bicaP > 0.1 && Array.from({length: 5}, (_, i) => {
              const nb = Math.floor(f / 14) - i; if (nb < 0) return null;
              return <mesh key={i} position={[Math.sin(nb * 2.3) * 0.12, Math.cos(nb * 1.7) * 0.1 - 0.03, 0.07]}><circleGeometry args={[0.04, 14]} /><meshBasicMaterial color="#ffd23f" /></mesh>;
            })}
          </group>
        )}
        {pombos && (fase === 'tela' || fase === 'militares') && (
          <PombinhoUm p={pombos[0]} pos={pomboT.pos} ry={pomboT.ry} tam={pomboT.tam} bica={bicada(f, 14, 0)} />
        )}
        {pers && heroi.vis && <group position={[heroi.x, ALTH / 2, heroi.z]} rotation={[0, heroi.ry, 0]}><primitive object={pers.cena} /></group>}
        {fase === 'militares' && mil1 && <group position={[1.5, ALTH / 2, 0.4]} rotation={[0, -0.9, 0]}><primitive object={mil1.cena} /></group>}
        {fase === 'militares' && mil2 && <group position={[0.0, ALTH / 2, -0.95]} rotation={[0, 0, 0]}><primitive object={mil2.cena} /></group>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {/* inset: a tela do pombo (mira + ponto bicado) enquanto a bomba segue o ponto */}
      {mostraInset && (
        <div style={{position: 'absolute', left: 54, top: 1010, width: 260, height: 260, borderRadius: 24, overflow: 'hidden', border: '8px solid #ffffff', boxShadow: '0 6px 24px rgba(0,0,0,.5)', background: '#1e5f8f'}}>
          <svg viewBox="0 0 100 100" width="100%" height="100%">
            <rect width="100" height="100" fill="#1e5f8f" />
            <polygon points="50,18 62,38 62,82 38,82 38,38" fill="#c9ced4" />
            <rect x="44" y="46" width="12" height="14" fill="#7e868e" />
            <circle cx="50" cy="55" r="26" fill="none" stroke={VERM} strokeWidth="2.2" />
            <line x1="50" y1="20" x2="50" y2="90" stroke={VERM} strokeWidth="1.6" /><line x1="16" y1="55" x2="84" y2="55" stroke={VERM} strokeWidth="1.6" />
            <circle cx={50 + dot * 22} cy={55 + Math.cos(f * 0.5) * 3} r="5" fill="#ffd23f" stroke="#111" strokeWidth="1.2" />
          </svg>
          <div style={{position: 'absolute', left: 0, right: 0, bottom: 6, textAlign: 'center', fontFamily: 'Anton, sans-serif', fontSize: 26, color: '#fff', textShadow: '0 2px 4px #000'}}>TELA DO POMBO</div>
        </div>
      )}
      {carimbo > 0 && (
        <div style={{position: 'absolute', left: 0, right: 0, top: 760, textAlign: 'center', transform: `rotate(-8deg) scale(${1.6 - carimbo * 0.6})`, opacity: carimbo}}>
          <div style={{display: 'inline-block', border: '14px solid #d11a1a', borderRadius: 18, padding: '10px 36px', fontFamily: 'Anton, sans-serif', fontSize: 120, color: '#d11a1a', background: 'rgba(255,255,255,.85)', letterSpacing: 4}}>CANCELADO<br /><span style={{fontSize: 90}}>1944</span></div>
        </div>
      )}
      {marcas.map((m, i) => {
        if (f < m.f0) return null;
        const t = Math.min(1, (f - m.f0) / 10);
        const dirC = new THREE.Vector3(alvo[0] - cam[0], alvo[1] - cam[1], alvo[2] - cam[2]).normalize();
        const dirS = new THREE.Vector3().crossVectors(dirC, new THREE.Vector3(0, 1, 0)).normalize();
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
      {eventos.dbg ? <div style={{position: 'absolute', left: 10, top: 300, color: '#fff', fontSize: 28, background: '#000a'}}>{JSON.stringify({bp: bombaPose, cam, alvo, bm: !!bombaM, esc: ESC_BOMBA, nav: navioM ? [navioM.t.x, navioM.t.y, navioM.t.z, ESC_NAVIO] : null})}</div> : null}
      <Cinema />
    </div>
  );
};
