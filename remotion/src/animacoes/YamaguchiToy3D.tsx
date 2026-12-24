import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd062 — Tsutomu Yamaguchi: sobreviveu às duas bombas atômicas. Mapa: projetos/vd062_duas_bombas/direcao.md
// O personagem do canal faz o Yamaguchi (camisa branca; depois com faixas; no fim grisalho de óculos). Sem sangue, sem vítimas
// na tela: o drama é o clarão, a nuvem e a cara dele. Fases (uma por cena):
//   gancho    · ele de frente, assustado, uma nuvem já subindo atrás; a 2ª estoura no b1 (balão 2 BOMBAS!)
//   raio      · céu fechado; raio cai do lado dele no b1 e de novo no b2 (balão 2x!)
//   hiroshima · rua de casas japonesas, ele andando de maleta (balão HIROSHIMA no b1); clarão branco no b2
//   ferido    · com faixas, caminhando devagar, fumaça ao fundo (balão PRA CASA no b1)
//   nagasaki  · ele chega em casa e a placa diz NAGASAKI; mãos na cabeça no b1
//   chefe     · escritório, calendário 9 AGO; o chefe aponta a cabeça (balão MALUCO! no b1)
//   janela    · a janela fica branca no b1, os dois viram pra ela
//   velho     · jardim com cerejeira, ele velhinho sorrindo (balão 93 ANOS no b1)
//   cta       · o velhinho aponta pra câmera, trevos caindo (balão SORTE! no b1)
//   loop      · antes de tudo: ele de costas na rua, se vira pra câmera (emenda no gancho)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;

const canvasTex = (w: number, h: number, desenha: (x: CanvasRenderingContext2D) => void) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  desenha(c.getContext('2d')!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

// casa japonesa de brinquedo: reboco claro, vigas escuras, janelas de papel (shoji) e telhado cinza de quatro águas
const Casa: React.FC<{p: [number, number, number]; r?: number; s?: number; k?: number}> = ({p, r = 0, s = 1, k = 0}) => (
  <group position={p} rotation={[0, r, 0]} scale={s}>
    <mesh position={[0, 0.75, 0]}><boxGeometry args={[2.2, 1.5, 1.6]} /><meshStandardMaterial color={['#efe6d0', '#e4d6bb', '#d9c7a4'][k % 3]} roughness={0.9} /></mesh>
    {[-1.08, 0, 1.08].map((x) => <mesh key={x} position={[x, 0.75, 0.81]}><boxGeometry args={[0.09, 1.5, 0.05]} /><meshStandardMaterial color="#5b3b22" /></mesh>)}
    <mesh position={[0, 1.48, 0.81]}><boxGeometry args={[2.2, 0.09, 0.05]} /><meshStandardMaterial color="#5b3b22" /></mesh>
    {[-0.54, 0.54].map((x) => (
      <group key={x} position={[x, 0.72, 0.82]}>
        <mesh><planeGeometry args={[0.82, 1.0]} /><meshStandardMaterial color="#fbf6e6" emissive="#fbf6e6" emissiveIntensity={0.12} /></mesh>
        {[-0.2, 0.2].map((dx) => <mesh key={dx} position={[dx, 0, 0.005]}><boxGeometry args={[0.025, 1.0, 0.01]} /><meshStandardMaterial color="#6b4a2c" /></mesh>)}
        {[-0.25, 0.25].map((dy) => <mesh key={dy} position={[0, dy, 0.006]}><boxGeometry args={[0.82, 0.025, 0.01]} /><meshStandardMaterial color="#6b4a2c" /></mesh>)}
      </group>
    ))}
    <mesh position={[0, 1.93, 0]} rotation={[0, Math.PI / 4, 0]} scale={[1.3, 1, 1.0]}><coneGeometry args={[1.45, 0.85, 4]} /><meshStandardMaterial color="#3c4250" roughness={0.7} /></mesh>
    <mesh position={[0, 1.53, 0]}><boxGeometry args={[2.75, 0.07, 2.1]} /><meshStandardMaterial color="#2f3440" roughness={0.7} /></mesh>
  </group>
);

// nuvem-cogumelo de brinquedo: caule + chapéu de bolas (laranja por dentro, cinza-claro por fora); "g" 0→1 sobe e abre
const Nuvem: React.FC<{p: [number, number, number]; g: number; s?: number; T: number; semente: string}> = ({p, g, s = 1, T, semente}) => {
  if (g <= 0) return null;
  const cores = ['#ffb347', '#ff8a2a', '#e8673a', '#d8c4b0', '#c9b6a6', '#f0dccb'];
  const topo = 0.6 + 3.4 * g;
  return (
    <group position={p} scale={s}>
      {Array.from({length: 16}, (_, i) => {
        const y = (i / 15) * (topo - 0.5), rr = 0.34 + Math.sin(i * 1.7 + T * 2) * 0.05 + (i < 2 ? 0.35 - i * 0.15 : 0);
        return <mesh key={`c${i}`} position={[Math.sin(i * 2.3) * 0.07, y, Math.cos(i * 1.9) * 0.07]}><sphereGeometry args={[rr, 14, 10]} /><meshStandardMaterial color={cores[3 + (i % 3)]} emissive="#ff6a1a" emissiveIntensity={0.25 * (1 - i / 16)} roughness={1} /></mesh>;
      })}
      {Array.from({length: 56}, (_, i) => {
        const a = random(`${semente}a${i}`) * Math.PI * 2 + T * 0.25, rad = Math.sqrt(random(`${semente}r${i}`)) * (0.5 + 1.25 * g);
        const y = topo + (random(`${semente}y${i}`) - 0.35) * 0.9 * (1 - (rad / 2) ** 2) + 0.15;
        const fora = rad / (0.5 + 1.25 * g);
        return <mesh key={`k${i}`} position={[Math.cos(a) * rad, y, Math.sin(a) * rad * 0.8]}><sphereGeometry args={[0.28 + random(`${semente}s${i}`) * 0.26 * (0.4 + g), 14, 10]} /><meshStandardMaterial color={cores[Math.min(5, Math.floor(fora * 6))]} emissive="#ff5a10" emissiveIntensity={0.45 * (1 - fora)} roughness={1} /></mesh>;
      })}
      <mesh position={[0, 0.05, 0]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[0.4, 0.7 + 1.6 * g, 40]} /><meshStandardMaterial color="#e9dccb" transparent opacity={0.75 * (1 - 0.6 * g)} side={THREE.DoubleSide} /></mesh>
    </group>
  );
};

const raioGeo = (semente: string) => {
  const pts = [V(random(`${semente}x`) * 0.8 - 0.4, 9, 0)];
  for (let i = 1; i < 9; i++) pts.push(V((random(`${semente}${i}`) - 0.5) * 0.9 * (1 - i / 10), 9 - i * 1.0, 0));
  pts.push(V(0, 0, 0));
  const caminho = new THREE.CurvePath<THREE.Vector3>();
  for (let i = 0; i < pts.length - 1; i++) caminho.add(new THREE.LineCurve3(pts[i], pts[i + 1]));
  return new THREE.TubeGeometry(caminho, 160, 0.055, 6, false);
};

export const YamaguchiToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const T = f / fps;
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const balanco = Math.sin(T * 1.7) * 0.012;
  const interno = fase === 'chefe' || fase === 'janela';
  const rua = fase === 'hiroshima' || fase === 'loop' || fase === 'ferido' || fase === 'nagasaki' || fase === 'gancho';
  const jardim = fase === 'velho' || fase === 'cta';
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'brown_mud_02_diff', 'grass_path_2_diff']);
  const roupaY = fase === 'ferido' || fase === 'nagasaki' || interno ? 'ferido' : jardim ? 'idoso' : 'yamaguchi';
  const eu = usePersonagem('pers_chibi.glb', ALT, true, roupaY);
  const chefe = usePersonagem(interno ? 'pers_chibi.glb' : '', ALT, true, 'otis');
  const placa = useMemo(() => canvasTex(768, 384, (x) => {
    x.fillStyle = '#7a5232'; x.fillRect(0, 0, 768, 384);
    x.strokeStyle = '#4a2f1a'; x.lineWidth = 22; x.strokeRect(11, 11, 746, 362);
    x.fillStyle = '#fff6dc'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.font = 'bold 150px sans-serif'; x.fillText('長崎', 384, 118);
    x.font = 'bold 128px Anton, Impact, sans-serif'; x.fillText('NAGASAKI', 384, 278);
  }), []);
  const calendario = useMemo(() => canvasTex(384, 448, (x) => {
    x.fillStyle = '#fbf7ea'; x.fillRect(0, 0, 384, 448);
    x.fillStyle = '#c8231c'; x.fillRect(0, 0, 384, 120);
    x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = 'bold 66px Anton, Impact, sans-serif'; x.fillText('AGOSTO', 192, 62);
    x.fillStyle = '#1a1a1a'; x.font = 'bold 250px Anton, Impact, sans-serif'; x.fillText('9', 192, 292);
  }), []);
  const raios = useMemo(() => [raioGeo('r1'), raioGeo('r2')], []);

  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 1.4, 5], alvo: [number, number, number] = [0, 1.1, 0];
  const fov = 40;
  let pos: [number, number, number] = [0, 0, 0], rot = 0, pose: Pose = {};
  let cPos: [number, number, number] = [0, 0, 0], cRot = 0, cPose: Pose = {};
  let flash = 0, ceu = 'linear-gradient(180deg,#7fbdee 0%,#d8ecf8 70%)', nevoa = '#d8ecf8', sol = 2.3, amb = 1.35;
  let maleta = false, janelaBranca = 0;
  const nuvens: {p: [number, number, number]; g: number; s: number; semente: string}[] = [];
  const baixos: Pose = {'LeftArm': [0, 0, 1.1], 'RightArm': [0, 0, -1.1]};
  const passo = (vel: number, amp = 0.45): Pose => {
    const s = Math.sin(T * vel);
    return {'LeftUpLeg': [s * amp, 0, 0], 'RightUpLeg': [-s * amp, 0, 0], 'LeftLeg ': [Math.max(0, -s) * amp * 0.9, 0, 0], 'RightLeg ': [Math.max(0, s) * amp * 0.9, 0, 0]};
  };
  const susto = (q: number): Pose => ({'LeftArm': [-1.45 * q, -0.15 * q, 1.1 - 0.95 * q], 'LeftForeArm': [0, 0.7 * q, 0], 'RightArm': [-1.45 * q, 0.15 * q, -1.1 + 0.95 * q], 'RightForeArm': [0, -0.7 * q, 0], 'Head': [-0.16 * q, 0, 0]});
  const salta = (f0: number) => { const t = (f - f0) / 12; return t > 0 && t < 1 ? Math.sin(t * Math.PI) * 0.35 : 0; };

  if (fase === 'gancho') {
    const f2 = e('b1', 30);
    ceu = 'linear-gradient(180deg,#f7a14a 0%,#ffd9a0 55%,#f4e3c8 100%)'; nevoa = '#f2d2a6';
    nuvens.push({p: [-1.9, 0, -7], g: interpolate(f, [0, dur], [0.7, 1], cl), s: 1, semente: 'n1'});
    nuvens.push({p: [1.9, 0, -7.4], g: interpolate(f, [f2, f2 + 20], [0, 0.95], {...cl, easing: Easing.out(Easing.cubic)}), s: 1, semente: 'n2'});
    flash = interpolate(f, [f2, f2 + 2, f2 + 9], [0, 0.85, 0], cl);
    pose = susto(interpolate(f, [f2, f2 + 6], [0.75, 1], cl));
    pos = [0, salta(f2), 0];
    cam = [balanco * 6, 1.25, 6.4 - k * 1.5]; alvo = [0, 1.55, 0];
    baloes.push({txt: '2 BOMBAS!', f0: f2 + 4, w: V(0, 2.55, 0), cor: 'v', tam: 1.5});
  } else if (fase === 'raio') {
    const r1 = e('b1', 16), r2 = e('b2', 50), c = e('b3', 62);
    ceu = 'linear-gradient(180deg,#2c3242 0%,#5d6578 60%,#8b93a3 100%)'; nevoa = '#6a7284'; sol = 0.8; amb = 0.9;
    flash = Math.max(interpolate(f, [r1, r1 + 1, r1 + 7], [0, 0.55, 0], cl), interpolate(f, [r2, r2 + 1, r2 + 7], [0, 0.55, 0], cl));
    const s1 = salta(r1), s2 = salta(r2);
    pos = [0, s1 + s2, 0]; rot = f < r2 ? 0.15 : -0.15;
    pose = f < r1 ? {...baixos, 'Head': [-0.45, 0, 0]} : susto(interpolate(f, [r1, r1 + 5], [0, 1], cl));
    cam = [balanco * 6, 1.3, 6.2 - k * 0.8]; alvo = [0, 1.35, 0];
    baloes.push({txt: '2x!', f0: c, w: V(0, 2.45, 0), cor: 'a', tam: 1.9});
  } else if (fase === 'hiroshima') {
    const h1 = e('b1', 14), cla = e('b2', 66);
    maleta = true;
    const z = -1.2 + T * 0.55;
    pos = [0, 0, z]; rot = 0.12;
    const olha = interpolate(f, [cla, cla + 8], [0, 1], cl);
    pose = f < cla ? {...passo(8.5, 0.4), 'LeftArm': [Math.sin(T * 8.5) * 0.35, 0, 1.1], 'RightArm': [-0.1, 0, -1.15]} : {...susto(olha)};
    if (f >= cla) { pos = [0, 0, -1.2 + (cla / fps) * 0.55]; rot = 0.12 + olha * 0.9; maleta = f < cla + 4; }
    flash = interpolate(f, [cla, cla + 2, cla + 16], [0, 1, 0], cl);
    nuvens.push({p: [-5.5, 0, -14], g: interpolate(f, [cla + 3, dur], [0, 0.8], cl), s: 1.6, semente: 'n3'});
    cam = [0.5 + balanco * 5 - k * 0.4, 1.35, pos[2] + 5.4]; alvo = [0, 1.15, pos[2]];
    baloes.push({txt: 'HIROSHIMA', f0: h1, f1: cla - 2, w: V(0, 2.4, pos[2]), cor: 'a', tam: 1.3});
  } else if (fase === 'ferido') {
    ceu = 'linear-gradient(180deg,#6d5a57 0%,#b08a72 55%,#d8b795 100%)'; nevoa = '#a8886f'; sol = 1.5;
    const z = -1.6 + T * 0.75;
    pos = [0, 0, z]; rot = 0.05;
    pose = {...passo(5.2, 0.28), 'LeftArm': [-0.25, 0, 1.0], 'LeftForeArm': [0, 0.7, 0], 'RightArm': [-0.1, 0, -1.05], 'Head': [0.22, 0, 0], 'Spine': [0.1, 0, 0]};
    nuvens.push({p: [-4.5, 0, -13], g: 1, s: 1.3, semente: 'n3'});
    cam = [-0.9 + balanco * 5, 1.25, z + 4.8]; alvo = [0.1, 1.05, z];
    baloes.push({txt: 'PRA CASA', f0: e('b1', 30), w: V(0, 2.35, z), cor: 'a', tam: 1.25});
  } else if (fase === 'nagasaki') {
    const m = e('b1', 28);
    const ct = interpolate(f, [m, m + 7], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    pos = [-0.45, 0, 0.3]; rot = f < m ? 0.85 : 0.85 - ct * 0.75;
    pose = f < m ? {...baixos, 'Head': [-0.2, 0.35, 0]} : susto(ct);
    cam = [0.1 + balanco * 5, 1.4, 7.6 - k * 1.1]; alvo = [0.05, 1.3, 0];
  } else if (interno) {
    ceu = '#3a2c20'; nevoa = '#3a2c20'; sol = 1.4; amb = 1.15;
    cPos = [-0.68, 0, -0.1]; cRot = 0.75;
    pos = [0.62, 0, 0.2]; rot = -0.75;
    if (fase === 'chefe') {
      const ml = e('b1', 46);
      const ct = interpolate(f, [ml, ml + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
      pose = {'LeftArm': [-0.9 + Math.sin(T * 7) * 0.3, 0, 0.2], 'LeftForeArm': [0, 0.8, 0], 'RightArm': [-0.9 - Math.sin(T * 7) * 0.3, 0, -0.2], 'RightForeArm': [0, -0.8, 0], 'Head': [0, 0.05 * Math.sin(T * 9), 0]};
      cPose = {'LeftArm': [0, 0, 1.1], 'RightArm': [-0.4 * ct, 0, -1.1 + 1.0 * ct], 'RightForeArm': [0, -2.2 * ct, Math.sin(T * 14) * 0.15 * ct], 'Head': [0, 0, -0.12 * ct]};
      cam = [0.15 + balanco * 5, 1.4, 7.2 - k * 0.9]; alvo = [0, 1.25, 0];
      baloes.push({txt: 'MALUCO!', f0: ml + 2, w: V(-0.85, 2.35, 0), cor: 'v', tam: 1.5});
    } else {
      const j = e('b1', 8);
      const ct = interpolate(f, [j, j + 6], [0, 1], cl);
      janelaBranca = ct;
      rot = -0.75 - ct * 1.6; cRot = 0.75 + ct * 1.6;
      pose = susto(ct * 0.9); cPose = susto(ct * 0.9);
      flash = interpolate(f, [j, j + 4, dur - 6, dur], [0, 0.35, 0.35, 0.95], cl);
      cam = [balanco * 5, 1.4, 6.8 - k * 0.6]; alvo = [0, 1.35, -0.3];
    }
  } else if (fase === 'velho') {
    ceu = 'linear-gradient(180deg,#8cc8f4 0%,#f3e4ef 75%)'; nevoa = '#e8e2ee';
    pos = [0, 0, 0.2]; rot = 0.12 - k * 0.12;
    pose = {...baixos, 'Head': [0.04, 0.06 * Math.sin(T * 2), 0.08 * Math.sin(T * 1.4)]};
    cam = [0.7 - k * 0.6 + balanco * 5, 1.3, 6.0 - k * 1.3]; alvo = [0, 1.25, 0];
    baloes.push({txt: '93 ANOS', f0: e('b1', 56), w: V(0, 2.4, 0.2), cor: 'g', tam: 1.6});
  } else if (fase === 'cta') {
    ceu = 'linear-gradient(180deg,#8cc8f4 0%,#f3e4ef 75%)'; nevoa = '#e8e2ee';
    const a = e('b1', 30);
    const ct = interpolate(f, [a, a + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    pos = [0, 0, 0.6]; rot = 0;
    pose = {'LeftArm': [0, 0, 1.1], 'RightArm': [-1.35 * ct, 0.25 * ct, -1.1 + 0.8 * ct], 'RightForeArm': [0, -0.35 * ct, 0], 'Head': [0.05, 0, 0.1 * ct]};
    cam = [balanco * 5, 1.25, 5.0 - k * 0.7]; alvo = [0, 1.15, 0.4];
    baloes.push({txt: 'SORTE!', f0: e('b2', 8), f1: a - 1, w: V(0, 2.35, 0.4), cor: 'g', tam: 1.6});
    baloes.push({txt: 'VOCÊ!', f0: a, w: V(0, 2.35, 0.4), cor: 'a', tam: 1.7});
  } else if (fase === 'loop') {
    maleta = true;
    const v = e('b1', 24);
    const ct = interpolate(f, [v, dur - 2], [0, 1], {...cl, easing: Easing.inOut(Easing.cubic)});
    pos = [0, 0, -0.3]; rot = Math.PI * (1 - ct);
    pose = {...(f < v ? passo(8.5, 0.35) : {}), 'LeftArm': [0, 0, 1.1 - ct * 1.1], 'LeftForeArm': [0, ct * 1.2, 0], 'RightArm': [0, 0, -1.15], 'Head': [-0.15 * ct, 0, 0]};
    maleta = ct < 0.6;
    nuvens.push({p: [-2.7, 0, -7], g: interpolate(f, [v, dur], [0, 0.5], cl), s: 1, semente: 'n1'});
    cam = [0.3 - k * 0.3, 1.3, 7.4 - k * 1.0]; alvo = [0, 1.45, 0];
  }

  if (eu) posar(eu, pose);
  if (chefe && interno) posar(chefe, cPose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!eu && (!interno || !!chefe);
  const chao = jardim || fase === 'raio' ? rep(tex.grass_path_2_diff, 20, 20) : rep(tex.brown_mud_02_diff, 26, 26);
  const corChao = jardim ? '#b9d48a' : fase === 'raio' ? '#6f7f56' : fase === 'ferido' ? '#9a7f68' : '#c9ad86';

  return (
    <div style={{position: 'absolute', inset: 0, background: ceu}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={interno ? 0.3 : fase === 'raio' ? 0.35 : 0.75} />
        {!interno && <fog attach="fog" args={[nevoa, 16, 46]} />}
        <hemisphereLight args={[interno ? '#ffd9a8' : '#fff8e6', interno ? '#3a2a1c' : '#5a5040', amb]} />
        <directionalLight position={[4, 9, 6]} intensity={sol} color={interno ? '#ffd9a8' : '#fff4d6'} />
        {!interno && <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[200, 200]} /><meshStandardMaterial map={jardim || fase === 'raio' ? chao : null} color={corChao} roughness={1} /></mesh>}

        {rua && fase !== 'gancho' && fase !== 'nagasaki' && (
          <group>
            {Array.from({length: 6}, (_, i) => <Casa key={`e${i}`} p={[-3.6, 0, 1.5 - i * 3.1]} r={Math.PI / 2 - 0.1} k={i} />)}
            {Array.from({length: 6}, (_, i) => <Casa key={`d${i}`} p={[3.6, 0, 0.3 - i * 3.1]} r={-Math.PI / 2 + 0.1} k={i + 1} />)}
          </group>
        )}
        {fase === 'gancho' && (
          <group>
            {[[-5.2, -4.5, 0.4], [5.2, -5, -0.4], [-1.6, -9.5, 0.1], [1.9, -10, -0.2], [-7, -9, 0.5], [7, -10, -0.5]].map(([x, z, r], i) => <Casa key={i} p={[x, 0, z]} r={r} s={0.8} k={i} />)}
          </group>
        )}
        {fase === 'nagasaki' && (
          <group>
            <Casa p={[-1.7, 0, -2.6]} r={0.3} s={1.15} k={0} />
            <Casa p={[3.6, 0, -5]} r={-0.35} k={2} />
            <Casa p={[-5, 0, -6]} r={0.5} k={1} />
            <group position={[0.6, 0, 0]} rotation={[0, -0.22, 0]}>
              {[-0.55, 0.55].map((x) => <mesh key={x} position={[x, 0.7, -0.05]}><cylinderGeometry args={[0.06, 0.07, 1.4, 10]} /><meshStandardMaterial color="#5b3b22" /></mesh>)}
              <mesh position={[0, 1.55, 0]}><boxGeometry args={[1.45, 0.74, 0.08]} /><meshStandardMaterial color="#6e4a2c" /></mesh>
              <mesh position={[0, 1.55, 0.046]}><planeGeometry args={[1.4, 0.7]} /><meshStandardMaterial map={placa} emissive="#ffffff" emissiveMap={placa} emissiveIntensity={0.25} /></mesh>
            </group>
          </group>
        )}

        {interno && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[14, 10]} /><meshStandardMaterial color="#7a5636" roughness={0.8} /></mesh>
            <mesh position={[0, 2.2, -1.9]}><boxGeometry args={[9, 4.4, 0.1]} /><meshStandardMaterial color="#cdb58e" roughness={0.95} /></mesh>
            {/* janela */}
            <group position={[0.05, 1.95, -1.82]}>
              <mesh><planeGeometry args={[1.5, 1.35]} /><meshBasicMaterial color={new THREE.Color('#9fd0f2').lerp(new THREE.Color('#ffffff'), janelaBranca)} toneMapped={false} /></mesh>
              {[-0.77, 0, 0.77].map((x) => <mesh key={x} position={[x, 0, 0.03]}><boxGeometry args={[0.07, 1.45, 0.05]} /><meshStandardMaterial color="#5b3b22" /></mesh>)}
              {[-0.7, 0, 0.7].map((y) => <mesh key={y} position={[0, y, 0.03]}><boxGeometry args={[1.6, 0.07, 0.05]} /><meshStandardMaterial color="#5b3b22" /></mesh>)}
              {janelaBranca > 0 && <pointLight position={[0, 0, 0.6]} intensity={22 * janelaBranca} color="#ffffff" distance={9} />}
            </group>
            <mesh position={[-1.08, 2.12, -1.84]}><planeGeometry args={[0.62, 0.72]} /><meshStandardMaterial map={calendario} emissive="#ffffff" emissiveMap={calendario} emissiveIntensity={0.18} /></mesh>
            {/* mesa com papéis */}
            <group position={[-0.05, 0, -0.55]}>
              <mesh position={[0, 0.66, 0]}><boxGeometry args={[1.5, 0.09, 0.7]} /><meshStandardMaterial color="#8a5c36" roughness={0.6} /></mesh>
              {[-0.66, 0.66].map((x) => <mesh key={x} position={[x, 0.32, 0]}><boxGeometry args={[0.1, 0.64, 0.6]} /><meshStandardMaterial color="#6a4428" /></mesh>)}
              {[0, 1, 2].map((i) => <mesh key={i} position={[-0.3 + i * 0.3, 0.72 + i * 0.004, 0.02]} rotation={[-Math.PI / 2, 0, 0.25 - i * 0.2]}><planeGeometry args={[0.24, 0.32]} /><meshStandardMaterial color="#f4efe2" /></mesh>)}
            </group>
          </group>
        )}

        {jardim && (
          <group>
            {[[-2.3, -2.4, 1.15], [2.6, -3.4, 1.0], [-4.2, -6, 1.3], [4.5, -7.5, 1.2], [0.2, -8, 1.1]].map(([x, z, s], i) => (
              <group key={i} position={[x, 0, z]} scale={s}>
                <mesh position={[0, 0.9, 0]}><cylinderGeometry args={[0.13, 0.22, 1.8, 10]} /><meshStandardMaterial color="#5e3d2a" roughness={1} /></mesh>
                {Array.from({length: 34}, (_, j) => {
                  const a = random(`sa${i}${j}`) * Math.PI * 2, r = Math.sqrt(random(`sr${i}${j}`)) * 1.15;
                  return <mesh key={j} position={[Math.cos(a) * r, 2.0 + (random(`sy${i}${j}`) - 0.5) * 1.0, Math.sin(a) * r * 0.8]}><sphereGeometry args={[0.3 + random(`ss${i}${j}`) * 0.16, 12, 9]} /><meshStandardMaterial color={['#ffc4d8', '#ffb0cb', '#ffd9e6'][j % 3]} roughness={0.95} /></mesh>;
                })}
              </group>
            ))}
            {Array.from({length: fase === 'cta' ? 34 : 24}, (_, i) => {
              const x0 = (random(`px${i}`) - 0.5) * 6, z0 = -2 + random(`pz${i}`) * 4;
              const y = 4.5 - ((T * (0.45 + random(`pv${i}`) * 0.4) + random(`py${i}`) * 4.5) % 4.7);
              const trevo = fase === 'cta' && i % 3 === 0;
              return (
                <group key={i} position={[x0 + Math.sin(T * 1.8 + i) * 0.25, y, z0]} rotation={[Math.sin(T + i), T * 1.2 + i, Math.sin(T * 2 + i) * 0.6]}>
                  {trevo ? [0, 1, 2, 3].map((q) => <mesh key={q} position={[Math.cos(q * Math.PI / 2) * 0.055, Math.sin(q * Math.PI / 2) * 0.055, 0]}><circleGeometry args={[0.055, 12]} /><meshStandardMaterial color="#2fbf5a" emissive="#1f8a3e" emissiveIntensity={0.3} side={THREE.DoubleSide} /></mesh>)
                    : <mesh><circleGeometry args={[0.05, 8]} /><meshStandardMaterial color="#ffc4d8" side={THREE.DoubleSide} /></mesh>}
                </group>
              );
            })}
          </group>
        )}

        {fase === 'raio' && (
          <group>
            {[[e('b1', 16), -1.05, -0.6, 0], [e('b2', 50), 1.1, -0.4, 1]].map(([f0, x, z, g], i) => (f >= f0 && f < f0 + 9 && (f - f0) % 4 !== 2 ? (
              <group key={i} position={[x, 0, z]}>
                <mesh geometry={raios[g]}><meshBasicMaterial color="#fff6b0" toneMapped={false} /></mesh>
                <pointLight position={[0, 1, 0.5]} intensity={20} color="#fff2a0" distance={8} />
              </group>
            ) : null))}
            {[[e('b1', 16), -1.05, -0.6], [e('b2', 50), 1.1, -0.4]].map(([f0, x, z], i) => (f >= f0 ? (
              <mesh key={i} position={[x, 0.012 + i * 0.002, z]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.42, 24]} /><meshStandardMaterial color="#1a1612" /></mesh>
            ) : null))}
            {Array.from({length: 16}, (_, i) => {
              const x = (random(`cx${i}`) - 0.5) * 14, z = -9 - random(`cz${i}`) * 4;
              return <mesh key={i} position={[x + Math.sin(T * 0.3 + i) * 0.3, 5.4 + random(`cy${i}`) * 1.4, z]} scale={[1.8, 0.8, 1]}><sphereGeometry args={[0.9 + random(`cs${i}`) * 0.6, 14, 10]} /><meshStandardMaterial color="#454c5e" roughness={1} /></mesh>;
            })}
          </group>
        )}

        {nuvens.map((n, i) => <Nuvem key={i} p={n.p} g={n.g} s={n.s} T={T} semente={n.semente} />)}

        {eu && (
          <group position={pos} rotation={[0, rot, 0]}>
            <group position={[0, eu.alt / 2, 0]}><primitive object={eu.cena} /></group>
            {maleta && (
              <group position={[-0.36, 0.42, 0.02]}>
                <mesh><boxGeometry args={[0.13, 0.27, 0.38]} /><meshStandardMaterial color="#8a5628" roughness={0.6} /></mesh>
                <mesh position={[0, 0.17, 0]} rotation={[0, Math.PI / 2, 0]}><torusGeometry args={[0.07, 0.016, 8, 18, Math.PI]} /><meshStandardMaterial color="#4a2f16" /></mesh>
              </group>
            )}
          </group>
        )}
        {chefe && interno && (
          <group position={cPos} rotation={[0, cRot, 0]}>
            <group position={[0, chefe.alt / 2, 0]}><primitive object={chefe.cena} /></group>
          </group>
        )}
      </ThreeCanvas>
      {flash > 0 && <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: flash}} />}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
