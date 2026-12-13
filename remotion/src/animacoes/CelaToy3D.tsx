import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd050 — A janela da cela mais segura dos EUA tem 10 cm, de propósito. Mapa: projetos/vd050_prisao_janela/direcao.md
// Cela de brinquedo feita em código; o personagem do canal é o PRESO (macacão laranja).
// Fases (uma por cena 3D):
//   janela  · o preso de perfil olha a fresta; a régua de 10 cm aparece (b0); a câmera atravessa a fresta: céu (b1) e depois a quina de um telhado
//   perdido · de frente: o prédio de brinquedo aparece com X (b0), some, e brotam pontos de interrogação + balão ONDE ESTOU? (b1)
//   palpite · visto de cima: o complexo cheio de celas iguais; o preso pula de uma em uma (b0) e bate no muro (b1) com NO CHUTE?
//   moveis  · corte da cela: cama (b0), mesa (b1) e banco (c2) sobem do chão, todos de concreto, balão TUDO DE CONCRETO
//   pose    · teste de pose
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const pop = {...cl, easing: Easing.out(Easing.back(1.8))};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const SLIT = 0.28;          // largura da fresta (exagerada pra ler; a régua dá a escala)
const ZP = 2.2;             // parede do fundo

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(0, 1, 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

const caixa = (w: number, h: number, d: number, mat: THREE.Material, x: number, y: number, z: number) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); return m;
};

const fazCela = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(3.4, 0.1, 4.6, mats.piso, 0, -0.05, 0));
  const teto = caixa(3.4, 0.1, 4.6, mats.parede, 0, 2.65, 0); g.add(teto); g.userData.teto = teto;
  [-1, 1].forEach((sx) => g.add(caixa(0.1, 2.6, 4.6, mats.parede, sx * 1.7, 1.3, 0)));
  // parede do fundo com a fresta: 2 lados + embaixo + em cima
  const ladoW = (3.4 - SLIT) / 2;
  [-1, 1].forEach((sx) => g.add(caixa(ladoW, 2.6, 0.2, mats.parede, sx * (SLIT / 2 + ladoW / 2), 1.3, ZP)));
  g.add(caixa(SLIT, 0.8, 0.2, mats.parede, 0, 0.4, ZP));
  g.add(caixa(SLIT, 0.25, 0.2, mats.parede, 0, 2.475, ZP));
  // moldura escura da fresta
  [-1, 1].forEach((sx) => g.add(caixa(0.03, 1.6, 0.24, mats.escuro, sx * (SLIT / 2 + 0.015), 1.6, ZP)));
  // lado de fora: céu, nuvens e a quina de um telhado
  const fora = new THREE.Group();
  const ceu = new THREE.Mesh(new THREE.PlaneGeometry(14, 8), mats.ceu); ceu.position.set(0, 2.4, ZP + 1.6); ceu.rotation.y = Math.PI; fora.add(ceu);
  [[-1.2, 2.2, 0.9], [0.6, 2.9, 1.1], [1.6, 2.0, 0.8]].forEach(([x, y, s]) => {
    const n = new THREE.Mesh(new THREE.SphereGeometry(0.5, 12, 8), mats.nuvem); n.scale.set(s * 1.6, s * 0.5, 0.3); n.position.set(x, y, ZP + 1.5); fora.add(n);
  });
  const telhado = caixa(8, 0.7, 2.2, mats.telhado, 0, 0.55, ZP + 1.2); telhado.rotation.z = 0.12; fora.add(telhado);
  const quina = caixa(8, 0.12, 0.3, mats.escuro, 0, 0.98, ZP + 0.2); quina.rotation.z = 0.12; fora.add(quina);
  g.add(fora);
  // cama de concreto (esquerda), mesa e banco (direita)
  const cama = new THREE.Group();
  cama.add(caixa(1.0, 0.45, 2.0, mats.concreto, 0, 0.225, 0));
  cama.add(caixa(0.92, 0.07, 1.9, mats.colchao, 0, 0.485, 0));
  cama.position.set(-1.1, 0, 0.9); g.add(cama);
  const mesa = new THREE.Group();
  mesa.add(caixa(0.9, 0.12, 0.7, mats.concreto, 0, 0.8, 0));
  mesa.add(caixa(0.18, 0.8, 0.5, mats.concreto, 0, 0.4, -0.05));
  mesa.position.set(1.15, 0, 1.2); g.add(mesa);
  const banco = new THREE.Group();
  banco.add(caixa(0.55, 0.1, 0.4, mats.concreto, 0, 0.5, 0));
  banco.add(caixa(0.14, 0.5, 0.3, mats.concreto, 0, 0.25, 0));
  banco.position.set(0.55, 0, 1.2); g.add(banco);
  g.userData = {teto, cama, mesa, banco, fora};
  return g;
};

// o complexo visto de cima: grade de celas iguais dentro de um muro
const fazComplexo = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(5.4, 0.1, 8.4, mats.piso, 0, -0.05, 0));
  const NX = 3, NZ = 5;
  for (let i = 0; i < NX; i++) for (let j = 0; j < NZ; j++) {
    const x = (i - (NX - 1) / 2) * 1.5, z = (j - (NZ - 1) / 2) * 1.5;
    g.add(caixa(1.1, 0.5, 1.1, mats.concreto, x, 0.25, z));
    g.add(caixa(0.08, 0.34, 0.02, mats.escuro, x, 0.3, z - 0.56));
  }
  [-1, 1].forEach((s) => { g.add(caixa(5.6, 0.7, 0.18, mats.muro, 0, 0.35, s * 4.2)); g.add(caixa(0.18, 0.7, 8.6, mats.muro, s * 2.8, 0.35, 0)); });
  g.userData.celas = {NX, NZ};
  return g;
};

const fazPredio = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(0.9, 1.3, 0.6, mats.predio, 0, 0.65, 0));
  for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) g.add(caixa(0.14, 0.14, 0.02, mats.janelaP, -0.27 + i * 0.27, 0.25 + j * 0.28, -0.31));
  g.add(caixa(1.0, 0.1, 0.7, mats.escuro, 0, 1.35, 0));
  return g;
};

const fazXis = (mat: THREE.Material) => {
  const g = new THREE.Group();
  [Math.PI / 4, -Math.PI / 4].forEach((a) => { const b = new THREE.Mesh(new THREE.BoxGeometry(1.5, 0.16, 0.12), mat); b.rotation.z = a; g.add(b); });
  return g;
};

const fazRegua = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(SLIT + 0.2, 0.09, 0.03, mats.regua, 0, 0, 0));
  for (let i = 0; i <= 10; i++) g.add(caixa(0.012, i % 5 === 0 ? 0.06 : 0.035, 0.035, mats.escuro, -(SLIT + 0.2) / 2 + 0.05 + i * ((SLIT + 0.1) / 10), -0.01, 0));
  return g;
};

export const CelaToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri', 'concrete_floor_02_diff']);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'preso');

  const mats = useMemo(() => {
    const conc = tex.concrete_floor_02_diff.clone(); conc.needsUpdate = true; conc.repeat.set(2, 2);
    return {
      parede: new THREE.MeshStandardMaterial({color: '#9d9fa3', roughness: 0.95}),
      piso: new THREE.MeshStandardMaterial({color: '#6c6f74', roughness: 1}),
      concreto: new THREE.MeshStandardMaterial({color: '#adafb3', roughness: 0.9, emissive: '#000000'}),
      colchao: new THREE.MeshStandardMaterial({color: '#6d7a8c', roughness: 1}),
      escuro: new THREE.MeshStandardMaterial({color: '#1b1c1f', roughness: 0.7}),
      muro: new THREE.MeshStandardMaterial({color: '#8c8e91', roughness: 1}),
      ceu: new THREE.MeshBasicMaterial({color: '#6cc2ff'}),
      nuvem: new THREE.MeshBasicMaterial({color: '#ffffff'}),
      telhado: new THREE.MeshStandardMaterial({color: '#7a4a3a', roughness: 0.9}),
      predio: new THREE.MeshStandardMaterial({color: '#c9c3b6', roughness: 0.9}),
      janelaP: new THREE.MeshBasicMaterial({color: '#25384f'}),
      xis: new THREE.MeshStandardMaterial({color: '#ff2d2d', emissive: '#ff2d2d', emissiveIntensity: 0.7}),
      regua: new THREE.MeshStandardMaterial({color: '#ffd23f', roughness: 0.5, emissive: '#aa8800', emissiveIntensity: 0.4}),
      pino: new THREE.MeshStandardMaterial({color: '#ff3b30', emissive: '#ff3b30', emissiveIntensity: 0.8}),
      trilha: new THREE.MeshStandardMaterial({color: '#ffe34d', emissive: '#ffe34d', emissiveIntensity: 0.6}),
    };
  }, [tex]);
  const cela = useMemo(() => fazCela(mats), [mats]);
  const complexo = useMemo(() => fazComplexo(mats), [mats]);
  const predio = useMemo(() => fazPredio(mats), [mats]);
  const xis = useMemo(() => fazXis(mats.xis), [mats]);
  const regua = useMemo(() => fazRegua(mats), [mats]);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);
  const trilha = useMemo(() => Array.from({length: 16}, () => new THREE.Mesh(new THREE.SphereGeometry(0.09, 8, 6), mats.trilha)), [mats]);

  let cam = V(0, 1.5, -1.8), alvo = V(0, 1.4, 2), fov = 50;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
  let mostraCela = false, mostraComp = false, mostraCorpo = false;
  let interrog = 0, preUp = 0;
  const baloes: Balao[] = [];
  let pers_pos = V(0, 0, 0), pers_rot = 0, pers_s = 1.15;
  const marcas: {w: THREE.Vector3; t: string; k: number}[] = [];   // pontos de interrogação em 3D projetados

  if (fase === 'janela' || fase === 'fresta') {
    // fresta: só a janela e a régua (sem atravessar) · janela: atravessa a fresta em b1 (régua só se b0 vier)
    mostraCela = true; mostraCorpo = true;
    const temRegua = fase === 'fresta' || 'b0' in eventos;
    const b0 = e('b0', Math.round(dur * 0.12)), b1 = fase === 'fresta' ? dur + 100 : e('b1', Math.round(dur * 0.55)), c2 = b1 + Math.round((dur - b1) * 0.45);
    const k1 = interpolate(f, [0, Math.min(b1 - 4, dur)], [0, 1], suave), k2 = interpolate(f, [b1 - 4, b1 + 10], [0, 1], suave);
    const k3 = c2 < dur - 1 ? interpolate(f, [c2, dur], [0, 1], suave) : 0;
    pers_pos = V(0.1, 0, 1.25); pers_rot = 0.35; pers_s = 1.0;
    pose = {'Head': [-0.25 + Math.sin(f * 0.12) * 0.04, 0.1, 0], 'LeftArm': [-0.1, 0, 0.12 + Math.sin(f * 0.15) * 0.05], 'RightArm': [-0.1, 0, 0.12]};
    if (f < b1 - 4) { cam = V(1.4 - k1 * 0.2, 1.2, -1.8 + k1 * 0.3); alvo = V(-0.2, 1.3, 1.9); fov = 58; }
    else {
      cam = V(1.2 - 1.2 * k2, 1.2 + 0.35 * k2, -1.0 + 2.7 * k2); alvo = V(-0.2 + 0.2 * k2, 1.5 + k3 * -0.35, 1.9 + 1.4 * k2); fov = 48 - k2 * 6;
      pers_s = 1.0 * (1 - k2);
    }
    const rg = interpolate(f, [b0, b0 + 8], [0, 1], pop);
    regua.visible = temRegua && rg > 0.02 && f < b1 + 8; regua.scale.setScalar(Math.max(0.01, rg)); regua.position.set(0, 1.45, ZP - 0.12);
    if (temRegua && f >= b0 && f < b1) baloes.push({txt: '10 CM', f0: b0, f1: b1, w: V(0, 2.05, ZP - 0.1), cor: 'a', tam: 1.2});
    if (f >= b1) baloes.push({txt: 'CÉU E TELHADO', f0: b1, s: [0.5, 0.43], cor: 'b', tam: 1.0});
  } else if (fase === 'perdido') {
    mostraCela = true; mostraCorpo = true;
    const b0 = e('b0', Math.round(dur * 0.3)), b1 = e('b1', Math.round(dur * 0.62));
    const k = interpolate(f, [0, dur], [0, 1], suave);
    pers_pos = V(-0.2, 0, 0.9); pers_rot = Math.PI; pers_s = 1.0;
    cam = V(0.25 - k * 0.1, 0.9, -2.8 + k * 0.3); alvo = V(-0.2, 0.8, 1.0); fov = 58;
    pose = {'Head': [0.04, 0, Math.sin(f * 0.2) * 0.18], 'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
    const pp = interpolate(f, [b0, b0 + 8], [0, 1], pop), sai = interpolate(f, [b1 - 2, b1 + 6], [1, 0], cl);
    predio.visible = f >= b0 && f < b1 + 6; predio.scale.setScalar(Math.max(0.01, pp * sai * 0.5)); predio.position.set(-0.2, 1.7 + Math.sin(f * 0.15) * 0.03, 0.9);
    xis.visible = predio.visible; xis.position.set(-0.2, 2.0, 0.55); xis.scale.setScalar(Math.max(0.01, interpolate(f, [b0 + 6, b0 + 14], [0, 1], pop) * sai * 0.4));
    if (f >= b1) {
      interrog = interpolate(f, [b1, b1 + 8], [0, 1], pop);
      [[-0.95, 1.2], [-0.2, 1.95], [0.55, 1.15]].forEach(([x, y], i) => marcas.push({w: V(x, y + Math.sin(f * 0.2 + i) * 0.06, 0.9), t: '?', k: interrog}));
      baloes.push({txt: 'ONDE ESTOU?', f0: b1, s: [0.5, 0.15], cor: 'v', tam: 1.1});
    }
  } else if (fase === 'palpite') {
    mostraComp = true; mostraCorpo = true;
    const b0 = e('b0', Math.round(dur * 0.1)), b1 = e('b1', Math.round(dur * 0.7));
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(0.4 + k * 0.9, 5.0 - k * 0.3, -9.6 + k * 0.6); alvo = V(1.3 * k, 0, 0.6); fov = 46;
    // trajeto de pulos (celas) até o muro
    const rota: [number, number][] = [[-1.5, -3.0], [0.0, -1.5], [-1.5, 0.0], [0.0, 1.5], [1.5, 0.0], [2.5, 0.0]];
    const passo = Math.max(4, Math.floor((b1 - b0) / (rota.length - 1)));
    const t = Math.max(0, f - b0) / passo, i0 = Math.min(rota.length - 2, Math.floor(t)), fr = Math.min(1, t - i0);
    const a = rota[Math.min(rota.length - 1, i0)], b = rota[Math.min(rota.length - 1, i0 + 1)];
    const batido = f >= b1;
    xis.visible = false;
    const x = a[0] + (b[0] - a[0]) * fr, z = a[1] + (b[1] - a[1]) * fr;
    pers_pos = V(x, 0.5 + Math.abs(Math.sin(fr * Math.PI)) * 0.7 * (f >= b0 && !batido ? 1 : 0), z); pers_rot = Math.PI + (b[0] - a[0]) * 0.3; pers_s = 1.3;
    trilha.forEach((m, n) => { const q = n / trilha.length * (rota.length - 1); const vis = f >= b0 && q < t; m.visible = vis; if (vis) { const j = Math.floor(q), ff = q - j; m.position.set(rota[j][0] + (rota[Math.min(rota.length - 1, j + 1)][0] - rota[j][0]) * ff, 0.62, rota[j][1] + (rota[Math.min(rota.length - 1, j + 1)][1] - rota[j][1]) * ff); } });
    if (f >= b0) marcas.push({w: V(x, 1.75, z), t: '?', k: 1});
    if (batido) {
      xis.visible = true; xis.position.set(2.6, 1.3, 0); xis.scale.setScalar(Math.max(0.01, interpolate(f, [b1, b1 + 8], [0, 1], pop) * 0.8));
      baloes.push({txt: 'NO CHUTE?', f0: b1, s: [0.5, 0.44], cor: 'v', tam: 1.2});
    }
    pose = {'LeftArm': [-0.3, 0, 0.4], 'RightArm': [-0.3, 0, -0.4]};
  } else if (fase === 'moveis') {
    mostraCela = true;
    const b0 = e('b0', 10), b1 = e('b1', Math.round(dur * 0.4)), c2 = e('c2', Math.round(dur * 0.7));
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(1.0 - k * 1.0, 3.5 - k * 0.3, -3.9 + k * 0.2); alvo = V(0, 0.5, 1.0); fov = 56;
    const up = (t0: number) => interpolate(f, [t0, t0 + 9], [0, 1], pop);
    const brilho = (t0: number) => Math.max(0, 1 - (f - t0) / 22) * (f >= t0 ? 1 : 0);
    const peca = (g: THREE.Object3D, t0: number) => {
      const u = up(t0); g.scale.set(1, Math.max(0.001, u), 1); g.position.y = 0;
      g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && (m.material as THREE.MeshStandardMaterial).emissive && m.material === mats.concreto) { /* material compartilhado */ } });
      return brilho(t0);
    };
    const ud = cela.userData;
    const bc = peca(ud.cama, b0), bm = peca(ud.mesa, b1), bb = peca(ud.banco, c2);
    (mats.concreto as THREE.MeshStandardMaterial).emissive.set('#ffffff').multiplyScalar(0);
    (mats.concreto as THREE.MeshStandardMaterial).emissive.setRGB(0.5, 0.55, 0.65).multiplyScalar(Math.max(bc, bm, bb) * 0.9);
    if (f >= b0) baloes.push({txt: 'TUDO DE CONCRETO', f0: b0, s: [0.5, 0.45], cor: 'a', tam: 1.0});
  } else if (fase === 'pose') {
    mostraCela = true; mostraCorpo = true;
    const g = (k: string) => (eventos[k] ?? 0) / 100;
    pers_pos = V(0, 0, 0.8); pers_rot = Math.PI;
    pose = {'RightArm': [g('ax'), g('ay'), g('az')], 'LeftArm': [g('ax'), -g('ay'), -g('az')]};
    cam = V(0, 1.4, -2.6); alvo = V(0, 1.2, 0.8); fov = 46;
  }

  if (pers) posar(pers, pose);
  if (corpo && mostraCorpo) { corpo.position.copy(pers_pos).add(V(0, ALT / 2 * pers_s, 0)); /* a origem do modelo é o meio do corpo */ corpo.rotation.set(0, pers_rot, 0); corpo.scale.setScalar(pers_s); corpo.visible = pers_s > 0.02; corpo.updateMatrixWorld(true); }
  if (mostraCela) {
    cela.userData.teto.visible = fase !== 'moveis';
    cela.userData.fora.visible = true;
    [cela.userData.cama, cela.userData.mesa, cela.userData.banco].forEach((m: THREE.Object3D) => { if (fase !== 'moveis') { m.scale.set(1, 1, 1); } });
    if (fase !== 'moveis') (mats.concreto as THREE.MeshStandardMaterial).emissive.setRGB(0, 0, 0);
  }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 400);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;

  return (
    <div style={{position: 'absolute', inset: 0, background: fase === 'palpite' ? '#5b5e63' : '#2a2b2e'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 50, position: [0, 1.6, -3], near: 0.05, far: 400}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#6d7076', 0.8]} />
        <directionalLight position={[2, 6, -3]} intensity={fase === 'palpite' ? 2.2 : 1.1} color="#ffffff" />
        {fase !== 'palpite' && <pointLight position={[0, 1.9, -0.5]} intensity={4} distance={9} color="#ffe9c4" />}
        {mostraCela && <primitive object={cela} />}
        {mostraComp && <primitive object={complexo} />}
        {fase === 'perdido' && <primitive object={predio} />}
        {(fase === 'perdido' || fase === 'palpite') && <primitive object={xis} />}
        {(fase === 'janela' || fase === 'fresta') && <primitive object={regua} />}
        {fase === 'palpite' && trilha.map((m, i) => <primitive key={`t${i}`} object={m} />)}
        {mostraCorpo && corpo && <primitive object={corpo} />}
      </ThreeCanvas>
      {marcas.map((m, i) => { const [px, py] = projeta(m.w); return (
        <div key={i} style={{position: 'absolute', left: `${px * 100}%`, top: `${py * 100}%`, transform: `translate(-50%,-50%) scale(${m.k})`, fontFamily: 'Anton, Impact, sans-serif', fontSize: 150, color: '#ff3b30', WebkitTextStroke: '8px #111', paintOrder: 'stroke fill', lineHeight: 1}}>{m.t}</div>
      ); })}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
