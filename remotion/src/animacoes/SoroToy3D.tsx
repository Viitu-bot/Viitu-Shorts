import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useModelo, useTexturas, rep} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd045 — O soro da picada de cobra sai de um cavalo. Mapa: projetos/vd045_soro_cavalo/direcao.md
// Laboratório de brinquedo (azulejo branco, bancada de inox, béquer com película) e baia de madeira com o cavalo real
// (Sketchfab CC BY). Personagem do canal de JALECO. Cobra feita em código (tubo com escamas desenhadas) para poder se mexer.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   extrai  · bancada: ele segura a cobra pela cabeça, as presas furam a película do béquer (b0) e pinga o veneno (b1)
//   injeta  · baia: seringa grande no pescoço do cavalo, o êmbolo desce (b0)
//   dose    · A o cavalo comendo feno, de boa (b0: balão) · B três seringas crescendo em escada (b1: seta sobe)
//   sangue  · A dentro da veia: anticorpos em Y agarram o veneno verde (b0) · B a bolsa separa o amarelo que pinga no frasco SORO (b1)
//   frascos · A dois frascos, jararaca × cascavel (b0 acende) · B o médico pergunta (b1: balão)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const BX = 9;                      // a baia fica em x = BX (o laboratório em x = 0)
const VX = -30;                    // a veia fica longe (x = VX)
const MESA = 0.42;                 // altura da bancada (o chibi é baixinho)
const MZ = -0.63;                  // centro da bancada em z (ele fica ATRÁS dela, de frente pra câmera, em z = -1.0; braço do chibi é curto)

// ---- texturas desenhadas ---------------------------------------------------------------------------------------------
const azulejoTex = (base = '#e9eef0') => {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 256;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#b9c4c8'; c.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { c.fillStyle = base; c.fillRect(i * 64 + 2, j * 64 + 2, 60, 60); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};
const madeiraTex = () => {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  for (let i = 0; i < 8; i++) {
    const v = 120 + Math.floor(random(`md${i}`) * 40);
    c.fillStyle = `rgb(${v + 40},${v - 5},${v - 50})`; c.fillRect(0, i * 64, 512, 62);
    c.strokeStyle = 'rgba(60,30,10,0.35)'; c.lineWidth = 2;
    for (let k = 0; k < 6; k++) { c.beginPath(); const y = i * 64 + 8 + k * 9; c.moveTo(0, y); c.bezierCurveTo(170, y + 6 * random(`mb${i}${k}`), 340, y - 6, 512, y + 3); c.stroke(); }
    c.fillStyle = '#3b2412'; c.fillRect(0, i * 64 + 62, 512, 2);
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};
// escamas da cobra: u = comprimento, v = volta do tubo. jararaca: marrom com "V" escuros · cascavel: losangos claros
const escamaTex = (tipo: 'jararaca' | 'cascavel') => {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 128;
  const c = cv.getContext('2d')!;
  c.fillStyle = tipo === 'jararaca' ? '#8a6a44' : '#a58a5c'; c.fillRect(0, 0, 1024, 128);
  c.fillStyle = tipo === 'jararaca' ? '#d9c39b' : '#efe0b8'; c.fillRect(0, 54, 1024, 20);      // barriga clara
  for (let i = 0; i < 16; i++) {
    const x = 20 + i * 64;
    c.fillStyle = tipo === 'jararaca' ? '#3a2614' : '#5b4126';
    if (tipo === 'jararaca') {
      [0, 64].forEach((y0) => { c.beginPath(); c.moveTo(x, y0 + 64); c.lineTo(x + 26, y0 + 30); c.lineTo(x + 52, y0 + 64); c.lineTo(x + 40, y0 + 64); c.lineTo(x + 26, y0 + 44); c.lineTo(x + 12, y0 + 64); c.fill(); });
    } else {
      [32, 96].forEach((y0) => { c.beginPath(); c.moveTo(x, y0); c.lineTo(x + 28, y0 - 22); c.lineTo(x + 56, y0); c.lineTo(x + 28, y0 + 22); c.closePath(); c.fill(); c.strokeStyle = '#f3e7c6'; c.lineWidth = 4; c.stroke(); });
    }
  }
  for (let i = 0; i < 1400; i++) { c.fillStyle = `rgba(0,0,0,${0.08 + random(`es${i}`) * 0.1})`; c.fillRect(random(`ex${i}`) * 1024, random(`ey${i}`) * 128, 3, 3); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};
const textoTex = (txt: string, w: number, h: number, fundo: string, cor: string, tam: number, borda?: string) => {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const c = cv.getContext('2d')!;
  c.fillStyle = fundo; c.fillRect(0, 0, w, h);
  if (borda) { c.strokeStyle = borda; c.lineWidth = 12; c.strokeRect(7, 7, w - 14, h - 14); }
  c.fillStyle = cor; c.font = `bold ${tam}px Anton, Impact, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(txt, w / 2, h / 2 + 4);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
};
const placaTex = () => {
  const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 256;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#111'; c.fillRect(0, 0, 1024, 256);
  c.strokeStyle = '#ffc61a'; c.lineWidth = 14; c.strokeRect(10, 10, 1004, 236);
  c.fillStyle = '#fff3a8'; c.beginPath(); c.arc(140, 128, 70, Math.PI * 0.55, Math.PI * 1.65); c.arc(170, 118, 58, Math.PI * 1.65, Math.PI * 0.55, true); c.fill();
  c.fillStyle = '#ffffff'; c.font = 'bold 120px Anton, Impact, sans-serif'; c.textBaseline = 'middle';
  c.fillText('VIITU SHORTS', 240, 134);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
};

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(0, 1, 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

// ---- cobra em código: tubo afinando (cabeça grossa → rabo fino) seguindo uma curva, recalculado por quadro ------------
type Cobra = {grupo: THREE.Group; corpo: THREE.Mesh; cabeca: THREE.Group; boca: THREE.Group; guizo: THREE.Group | null};
const N_SEG = 90, N_VOLTA = 14;
const fazCobra = (tipo: 'jararaca' | 'cascavel', R: number): Cobra => {
  const grupo = new THREE.Group();
  const geo = new THREE.BufferGeometry();
  const pos = new Float32Array((N_SEG + 1) * (N_VOLTA + 1) * 3), uv = new Float32Array((N_SEG + 1) * (N_VOLTA + 1) * 2), idx: number[] = [];
  for (let i = 0; i <= N_SEG; i++) for (let j = 0; j <= N_VOLTA; j++) { const k = i * (N_VOLTA + 1) + j; uv[k * 2] = (i / N_SEG) * 3; uv[k * 2 + 1] = j / N_VOLTA; }
  for (let i = 0; i < N_SEG; i++) for (let j = 0; j < N_VOLTA; j++) {
    const a = i * (N_VOLTA + 1) + j, b = a + N_VOLTA + 1;
    idx.push(a, b, a + 1, b, b + 1, a + 1);
  }
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3)); geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); geo.setIndex(idx);
  const mat = new THREE.MeshStandardMaterial({map: escamaTex(tipo), roughness: 0.45, metalness: 0.05});
  const corpo = new THREE.Mesh(geo, mat); corpo.frustumCulled = false; corpo.userData.R = R; grupo.add(corpo);
  // cabeça triangular (jararaca/cascavel têm cabeça em "pá"), olhos e boca com presas
  const cabeca = new THREE.Group();
  const cMat = new THREE.MeshStandardMaterial({color: tipo === 'jararaca' ? '#7a5c3a' : '#9a7f52', roughness: 0.45});
  const cranio = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), cMat); cranio.scale.set(R * 1.75, R * 0.95, R * 2.3); cranio.position.z = R * 1.1; cabeca.add(cranio);
  [-1, 1].forEach((s) => {
    const o = new THREE.Mesh(new THREE.SphereGeometry(R * 0.32, 12, 8), new THREE.MeshStandardMaterial({color: '#d8b02a', roughness: 0.2, emissive: '#3a2a00'}));
    o.position.set(s * R * 1.25, R * 0.45, R * 1.6); cabeca.add(o);
    const p = new THREE.Mesh(new THREE.BoxGeometry(R * 0.08, R * 0.4, R * 0.1), new THREE.MeshBasicMaterial({color: '#111'}));
    p.position.set(s * R * 1.5, R * 0.45, R * 1.7); cabeca.add(p);
  });
  const boca = new THREE.Group();                                         // maxilar de baixo (abre) com as presas na de cima
  const mand = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), new THREE.MeshStandardMaterial({color: '#e8a3a0', roughness: 0.6}));
  mand.scale.set(R * 1.5, R * 0.6, R * 2.0); boca.add(mand);
  boca.position.set(0, -R * 0.2, R * 1.1); cabeca.add(boca);
  [-1, 1].forEach((s) => {
    const pr = new THREE.Mesh(new THREE.ConeGeometry(R * 0.16, R * 1.1, 8), new THREE.MeshStandardMaterial({color: '#fbfaf2', roughness: 0.3}));
    pr.rotation.x = Math.PI; pr.position.set(s * R * 0.6, -R * 0.65, R * 2.7); cabeca.add(pr);
  });
  grupo.add(cabeca);
  let guizo: THREE.Group | null = null;
  if (tipo === 'cascavel') {
    guizo = new THREE.Group();
    for (let i = 0; i < 6; i++) { const g = new THREE.Mesh(new THREE.SphereGeometry(R * 0.55, 10, 8), new THREE.MeshStandardMaterial({color: '#d9c7a0', roughness: 0.5})); g.scale.set(1, 0.75, 0.6); g.position.z = -i * R * 0.6; guizo.add(g); }
    grupo.add(guizo);
  }
  return {grupo, corpo, cabeca, boca, guizo};
};
// pontos: da cabeça (0) ao rabo (último). abre: 0–1 (boca)
const moldaCobra = (c: Cobra, pontos: THREE.Vector3[], abre = 0) => {
  const curva = new THREE.CatmullRomCurve3(pontos);
  const fr = curva.computeFrenetFrames(N_SEG, false);
  const pos = c.corpo.geometry.getAttribute('position') as THREE.BufferAttribute;
  const R = c.corpo.userData.R as number;
  for (let i = 0; i <= N_SEG; i++) {
    const t = i / N_SEG;
    const p = curva.getPointAt(t);
    const r = R * (t < 0.05 ? 0.7 + t * 6 : t > 0.7 ? Math.max(0.12, 1 - (t - 0.7) * 2.9) : 1);
    const n = fr.normals[i], b = fr.binormals[i];
    for (let j = 0; j <= N_VOLTA; j++) {
      const a = (j / N_VOLTA) * Math.PI * 2;
      const k = i * (N_VOLTA + 1) + j;
      pos.setXYZ(k, p.x + (n.x * Math.cos(a) + b.x * Math.sin(a)) * r, p.y + (n.y * Math.cos(a) + b.y * Math.sin(a)) * r * 0.85, p.z + (n.z * Math.cos(a) + b.z * Math.sin(a)) * r);
    }
  }
  pos.needsUpdate = true; c.corpo.geometry.computeVertexNormals(); c.corpo.geometry.computeBoundingSphere();
  // cabeça na ponta, olhando para fora da curva
  const p0 = curva.getPointAt(0), d0 = curva.getTangentAt(0).negate();
  c.cabeca.position.copy(p0);
  c.cabeca.quaternion.setFromUnitVectors(V(0, 0, 1), d0);
  c.boca.rotation.x = abre * 0.9;
  if (c.guizo) {
    const pf = curva.getPointAt(1), df = curva.getTangentAt(1);
    c.guizo.position.copy(pf); c.guizo.quaternion.setFromUnitVectors(V(0, 0, -1), df);
  }
};

// seringa de brinquedo (comprimento L no eixo +Y, agulha pra baixo), líquido amarelo; devolve o êmbolo para animar
const fazSeringa = (L: number, liq: THREE.Material, vidro: THREE.Material, cromo: THREE.Material, azul: THREE.Material) => {
  const g = new THREE.Group();
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.11, L * 0.11, L * 0.62, 20, 1, true), vidro); corpo.position.y = L * 0.31; g.add(corpo);
  const liquido = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.095, L * 0.095, 1, 16), liq); g.add(liquido);
  const bico = new THREE.Mesh(new THREE.ConeGeometry(L * 0.11, L * 0.08, 16), vidro); bico.rotation.x = Math.PI; bico.position.y = -L * 0.04; g.add(bico);
  const ag = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.012, L * 0.004, L * 0.32, 8), cromo); ag.position.y = -L * 0.22; g.add(ag);
  const aba = new THREE.Mesh(new THREE.BoxGeometry(L * 0.38, L * 0.03, L * 0.12), azul); aba.position.y = L * 0.62; g.add(aba);
  const emb = new THREE.Group();
  const haste = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.03, L * 0.03, L * 0.5, 8), azul); haste.position.y = L * 0.25; emb.add(haste);
  const topo = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.13, L * 0.13, L * 0.03, 20), azul); topo.position.y = L * 0.5; emb.add(topo);
  const borr = new THREE.Mesh(new THREE.CylinderGeometry(L * 0.1, L * 0.1, L * 0.04, 16), new THREE.MeshStandardMaterial({color: '#222'})); emb.add(borr);
  g.add(emb);
  const ajusta = (cheio: number) => {          // 0 vazio – 1 cheio
    const h = Math.max(0.001, L * 0.6 * cheio);
    liquido.scale.y = h; liquido.position.y = h / 2 + 0.002;
    emb.position.y = h + 0.004;
  };
  ajusta(1);
  return {g, ajusta};
};

// frasco de vidro com tampa colorida e rótulo
const fazFrasco = (h: number, tampa: string, rotulo: THREE.Texture | null, vidro: THREE.Material, liq: THREE.Material) => {
  const g = new THREE.Group();
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(h * 0.3, h * 0.3, h * 0.8, 24, 1, true), vidro); corpo.position.y = h * 0.4; g.add(corpo);
  const fundo = new THREE.Mesh(new THREE.CircleGeometry(h * 0.3, 24), vidro); fundo.rotation.x = -Math.PI / 2; fundo.position.y = 0.002; g.add(fundo);
  const liquido = new THREE.Mesh(new THREE.CylinderGeometry(h * 0.28, h * 0.28, 1, 20), liq); g.add(liquido);
  const gargalo = new THREE.Mesh(new THREE.CylinderGeometry(h * 0.13, h * 0.3, h * 0.12, 20, 1, true), vidro); gargalo.position.y = h * 0.86; g.add(gargalo);
  const tp = new THREE.Mesh(new THREE.CylinderGeometry(h * 0.15, h * 0.15, h * 0.12, 20), new THREE.MeshStandardMaterial({color: tampa, roughness: 0.4})); tp.position.y = h * 0.98; g.add(tp);
  if (rotulo) {
    const r = new THREE.Mesh(new THREE.CylinderGeometry(h * 0.305, h * 0.305, h * 0.34, 24, 1, true, -Math.PI * 0.45, Math.PI * 0.9), new THREE.MeshBasicMaterial({map: rotulo, toneMapped: false}));
    r.position.y = h * 0.4; g.add(r);
  }
  const ajusta = (n: number) => { const hh = Math.max(0.001, h * 0.78 * n); liquido.scale.y = hh; liquido.position.y = hh / 2 + 0.003; };
  ajusta(0);
  return {g, ajusta};
};

export const SoroToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'dirt_floor_diff']);
  const precisaCavalo = fase === 'injeta' || fase === 'dose';
  const mCavalo = useModelo(precisaCavalo ? 'cavalo.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'jaleco');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.45));
  const sh = (fr: number, s: number) => Math.sin(f * fr + s * 1.7);

  const mats = useMemo(() => ({
    inox: new THREE.MeshStandardMaterial({color: '#cfd6dc', roughness: 0.25, metalness: 0.85}),
    vidro: new THREE.MeshStandardMaterial({color: '#dff4ff', roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.32, side: THREE.DoubleSide, depthWrite: false}),
    veneno: new THREE.MeshStandardMaterial({color: '#f2d43a', roughness: 0.15, emissive: '#7a6200', emissiveIntensity: 0.35, transparent: true, opacity: 0.92}),
    plasma: new THREE.MeshStandardMaterial({color: '#f7c948', roughness: 0.2, emissive: '#6b4a00', emissiveIntensity: 0.3, transparent: true, opacity: 0.9}),
    sangue: new THREE.MeshStandardMaterial({color: '#a5141c', roughness: 0.35, emissive: '#3a0005', emissiveIntensity: 0.4}),
    pelicula: new THREE.MeshStandardMaterial({color: '#f6f6f2', roughness: 0.5, transparent: true, opacity: 0.85, side: THREE.DoubleSide}),
    azul: new THREE.MeshStandardMaterial({color: '#2a6bd6', roughness: 0.5}),
    branco: new THREE.MeshStandardMaterial({color: '#f4f4f2', roughness: 0.6}),
    feno: new THREE.MeshStandardMaterial({color: '#d9b45a', roughness: 0.95}),
    madeira: new THREE.MeshStandardMaterial({map: madeiraTex(), roughness: 0.85}),
    azulejo: new THREE.MeshStandardMaterial({map: (() => { const t = azulejoTex(); t.repeat.set(6, 3); return t; })(), roughness: 0.35}),
    piso: new THREE.MeshStandardMaterial({map: (() => { const t = azulejoTex('#dfe5e8'); t.repeat.set(8, 8); return t; })(), roughness: 0.4}),
    hemacia: new THREE.MeshStandardMaterial({color: '#d02030', roughness: 0.4, emissive: '#4a0008', emissiveIntensity: 0.3}),
    venenoBola: new THREE.MeshStandardMaterial({color: '#5fd13a', roughness: 0.4, emissive: '#1c5a00', emissiveIntensity: 0.45}),
    anticorpo: new THREE.MeshStandardMaterial({color: '#e8f4ff', roughness: 0.35, emissive: '#5aa0ff', emissiveIntensity: 0.35}),
    verde: new THREE.MeshStandardMaterial({color: '#36c26a', roughness: 0.4, emissive: '#36c26a', emissiveIntensity: 0.3}),
  }), []);

  // ---- objetos fixos -------------------------------------------------------------------------------------------------
  const cobra = useMemo(() => fazCobra('jararaca', 0.045), []);
  const cobraJ = useMemo(() => fazCobra('jararaca', 0.032), []);
  const cobraC = useMemo(() => fazCobra('cascavel', 0.032), []);
  const seringa = useMemo(() => fazSeringa(0.6, mats.veneno, mats.vidro, mats.inox, mats.azul), [mats]);
  const doses = useMemo(() => [0.32, 0.5, 0.72].map((L) => fazSeringa(L, mats.veneno, mats.vidro, mats.inox, mats.azul)), [mats]);
  const frSoro = useMemo(() => fazFrasco(0.36, '#2a6bd6', textoTex('SORO', 512, 200, '#ffffff', '#c8102e', 150, '#c8102e'), mats.vidro, mats.plasma), [mats]);
  const frJ = useMemo(() => fazFrasco(0.42, '#7a5c3a', textoTex('JARARACA', 640, 200, '#ffffff', '#5a3a1a', 120, '#7a5c3a'), mats.vidro, mats.plasma), [mats]);
  const frC = useMemo(() => fazFrasco(0.42, '#c8102e', textoTex('CASCAVEL', 640, 200, '#ffffff', '#8a1010', 120, '#c8102e'), mats.vidro, mats.plasma), [mats]);
  const placa = useMemo(() => new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshBasicMaterial({map: placaTex(), toneMapped: false})), []);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);
  const mao = useMemo(() => {                                   // marcador na mão direita (onde a cobra é segurada)
    if (!pers) return null;
    const o = pers.ossos.find((b) => b.name.includes('RightHand') && !b.name.includes('Index') && !b.name.includes('Thumb'));
    if (!o) return null;
    const m = new THREE.Object3D(); o.add(m); return m;
  }, [pers]);
  const cavalo = useMemo(() => {
    if (!mCavalo) return null;
    const t = mCavalo.userData.tamanho as THREE.Vector3;
    const comp = Math.max(t.x, t.z);
    const g = new THREE.Group(); g.add(mCavalo);
    const s = 2.3 / comp; mCavalo.scale.setScalar(s);
    mCavalo.position.y = (t.y * s) / 2;                        // patas no chão (o modelo vem centrado)
    if (t.x > t.z) mCavalo.rotation.y = 0;                     // comprimento no eixo X
    else mCavalo.rotation.y = Math.PI / 2;
    let cabeca: THREE.Bone | null = null, pescoco: THREE.Bone | null = null;
    mCavalo.traverse((o) => { o.frustumCulled = false; if ((o as THREE.Bone).isBone) { if (o.name.includes('Head_') && !o.name.includes('Nub')) cabeca = o as THREE.Bone; if (o.name.includes('Neck1')) pescoco = o as THREE.Bone; } });
    const qc = cabeca ? (cabeca as THREE.Bone).quaternion.clone() : null, qp = pescoco ? (pescoco as THREE.Bone).quaternion.clone() : null;
    return {g, cabeca: cabeca as THREE.Bone | null, pescoco: pescoco as THREE.Bone | null, qc, qp, alt: t.y * s};
  }, [mCavalo]);

  const cenario = useMemo(() => {
    const g = new THREE.Group();
    // LABORATÓRIO (x = 0): piso e paredes de azulejo, bancada de inox, prateleira com frascos, janela
    const piso = new THREE.Mesh(new THREE.PlaneGeometry(8, 8), mats.piso); piso.rotation.x = -Math.PI / 2; g.add(piso);
    const fundo = new THREE.Mesh(new THREE.PlaneGeometry(8, 3.2), mats.azulejo); fundo.position.set(0, 1.6, -1.6); g.add(fundo);
    const lado = new THREE.Mesh(new THREE.PlaneGeometry(4, 3.2), mats.azulejo); lado.position.set(-2.4, 1.6, 0.4); lado.rotation.y = Math.PI / 2; g.add(lado);
    const tampo = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.06, 0.5), mats.inox); tampo.position.set(0.2, MESA, MZ); g.add(tampo);
    const armario = new THREE.Mesh(new THREE.BoxGeometry(2.5, MESA - 0.06, 0.44), mats.branco); armario.position.set(0.2, (MESA - 0.06) / 2, MZ - 0.03); g.add(armario);
    const prat = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.04, 0.3), mats.inox); prat.position.set(0.2, 1.75, -1.45); g.add(prat);
    for (let i = 0; i < 9; i++) {
      const fr = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.2 + (i % 3) * 0.05, 12), new THREE.MeshStandardMaterial({color: ['#8fd6ff', '#ffe28a', '#ffb3b3'][i % 3], roughness: 0.15, transparent: true, opacity: 0.8}));
      fr.position.set(-0.75 + i * 0.22, 1.87 + (i % 3) * 0.025, -1.45); g.add(fr);
    }
    const jan = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 0.8), new THREE.MeshStandardMaterial({color: '#bfe6ff', emissive: '#bfe6ff', emissiveIntensity: 0.5})); jan.position.set(1.7, 2.1, -1.59); g.add(jan);
    // BAIA (x = BX): chão de terra, paredes de tábua, feno, cocho
    const chao = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), new THREE.MeshStandardMaterial({map: rep(tex.dirt_floor_diff, 4, 4), roughness: 0.95}));
    chao.rotation.x = -Math.PI / 2; chao.position.set(BX, 0.003, 0); g.add(chao);
    const pa = new THREE.Mesh(new THREE.BoxGeometry(7, 2.6, 0.12), mats.madeira); pa.position.set(BX, 1.3, -1.8); g.add(pa);
    const pl = new THREE.Mesh(new THREE.BoxGeometry(0.12, 2.6, 5), mats.madeira); pl.position.set(BX - 3.2, 1.3, 0.6); g.add(pl);
    const viga = new THREE.Mesh(new THREE.BoxGeometry(7, 0.18, 0.2), new THREE.MeshStandardMaterial({color: '#5a3a1e', roughness: 0.9})); viga.position.set(BX, 2.55, -1.7); g.add(viga);
    for (let i = 0; i < 3; i++) { const fd = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.5, 0.55), mats.feno); fd.position.set(BX - 2.5 + (i % 2) * 0.3, 0.25 + Math.floor(i / 2) * 0.5, -1.35 + (i === 1 ? 0.6 : 0)); g.add(fd); }
    for (let i = 0; i < 60; i++) { const fi = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.25, 4), mats.feno); fi.position.set(BX + (random(`fx${i}`) - 0.5) * 5, 0.01, (random(`fz${i}`) - 0.5) * 3); fi.rotation.set(Math.PI / 2, random(`fr${i}`) * 3, 0); g.add(fi); }
    const cocho = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.35, 0.4), mats.madeira); cocho.position.set(BX + 1.75, 0.75, -1.5); g.add(cocho);
    const fenoC = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.12, 0.32), mats.feno); fenoC.position.set(BX + 1.75, 0.95, -1.5); g.add(fenoC);
    // HOSPITAL (x = 0, outro canto do lab): cama com lençol (só na fase frascos B)
    return g;
  }, [mats, tex.dirt_floor_diff]);
  const bequer = useMemo(() => {             // béquer com película (onde a cobra morde): base em y = 0
    const g = new THREE.Group();
    const beq = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.07, 0.1, 24, 1, true), mats.vidro); beq.position.y = 0.05; g.add(beq);
    const fu = new THREE.Mesh(new THREE.CircleGeometry(0.07, 24), mats.vidro); fu.rotation.x = -Math.PI / 2; fu.position.y = 0.002; g.add(fu);
    const pel = new THREE.Mesh(new THREE.CircleGeometry(0.083, 24), mats.pelicula); pel.rotation.x = -Math.PI / 2; pel.position.y = 0.1; g.add(pel);
    const aro = new THREE.Mesh(new THREE.TorusGeometry(0.081, 0.007, 6, 24), mats.pelicula); aro.rotation.x = Math.PI / 2; aro.position.y = 0.097; g.add(aro);
    return g;
  }, [mats]);
  const hospital = useMemo(() => {
    const g = new THREE.Group();
    const cama = new THREE.Mesh(new THREE.BoxGeometry(1.0, 0.5, 2.0), new THREE.MeshStandardMaterial({color: '#6f7f92', roughness: 0.5, metalness: 0.3})); cama.position.set(0, 0.45, 0); g.add(cama);
    const len = new THREE.Mesh(new THREE.BoxGeometry(1.02, 0.08, 1.4), new THREE.MeshStandardMaterial({color: '#9fd3ff', roughness: 0.8})); len.position.set(0, 0.73, 0.28); g.add(len);
    const trav = new THREE.Mesh(new THREE.BoxGeometry(0.6, 0.14, 0.35), mats.branco); trav.position.set(0, 0.76, -0.75); g.add(trav);
    const grade = new THREE.Mesh(new THREE.BoxGeometry(1.06, 0.6, 0.06), mats.inox); grade.position.set(0, 0.85, -1.02); g.add(grade);
    const sup = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 1.9, 8), mats.inox); sup.position.set(0.7, 0.95, -0.8); g.add(sup);
    const bolsa = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.32, 0.05), mats.plasma); bolsa.position.set(0.7, 1.75, -0.8); g.add(bolsa);
    return g;
  }, [mats]);

  // ---- estado do quadro --------------------------------------------------------------------------------------------
  let cam = V(1.2, 1.4, 1.6), alvo = V(0.2, 1.0, -0.8), fov = 42;
  let semCabeca = false;
  let pPos: THREE.Vector3 | null = V(0, ALT / 2, -0.2), pRotY = 0;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, -0.12]};
  let cobraVis = false, cobraJC = false, cavPos: THREE.Vector3 | null = null, cavRotY = 0, cabCav = 0, pescCav = 0;
  let ser: {p: THREE.Vector3; r: THREE.Euler; cheio: number} | null = null;
  let serMao: {P: THREE.Vector3; entra: number; cheio: number} | null = null;   // seringa: agulha em P, corpo apontando pra mão
  let fardo: THREE.Vector3 | null = null;
  let gotas: THREE.Vector3[] = [];
  let mostraDoses = 0, setaDose = -1, veia = false, bolsa = -1, frascos = -1, hosp = false, mostraPlaca = false;
  let pingo = 0, nivelSoro = 0;
  const baloes: Balao[] = [];
  let circulo: {w: THREE.Vector3; f0: number} | null = null;
  let abre = 0;
  let pontosCobra: THREE.Vector3[] = [];

  let bqPos: THREE.Vector3 | null = null;
  let dbg = 'sem mao';
  if (fase === 'extrai' || fase === 'pose') {
    // bancada: ele ATRÁS dela, de frente pra câmera, segura a cobra pela nuca; as presas furam a película do béquer (b0), pinga (b1)
    const tb = e('b0', Math.round(dur * 0.3)), tg = e('b1', Math.round(dur * 0.75));
    pPos = V(0.05, ALT / 2, -1.0); pRotY = 0;
    pose = {'RightArm': [-1.0, 0.6, -1.2], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.22, 0.25, 0]};
    if (fase === 'pose') {
      const g = (k: string) => (eventos[k] ?? 0) / 100;
      pose = {'RightArm': [g('ax'), g('ay'), g('az')], 'RightForeArm': [g('fx'), g('fy'), g('fz')], 'Head': [0.35, 0, 0]};
    }
    cobraVis = true;
    abre = interpolate(f, [0, tb - 6, tb, tb + 4], [0.2, 0.75, 0.75, 0.5], cl);
    // 2 planos: ABERTO (ele inteiro atrás da bancada, a cobra na mão) → em tb-8 CLOSE na cobra mordendo o béquer.
    // O cabeção chibi fica EM CIMA do béquer (raio ~0,5 m): no close a cabeça some (escala ~0) e o quadro não chega no pescoço.
    const tz = Math.max(8, tb - 8);
    if (f < tz || fase === 'pose') {
      const k = interpolate(f, [0, tz], [0, 1], suave);
      cam = V(0.05 - k * 0.1, 1.0, 2.5 - k * 0.3); alvo = V(-0.05, 0.75, -0.9); fov = 44;
    } else {
      semCabeca = true;
      const k = interpolate(f, [tz, dur], [0, 1], suave);
      cam = V(-0.85 + k * 0.08, 0.62 - k * 0.03, -0.2 - k * 0.08); alvo = V(-0.14, 0.5, -0.72); fov = 36;   // de lado e de cima: presas na película e o veneno no fundo
    }
    if (fase === 'pose') { cam = V(1.7, 0.95, -0.6); alvo = V(0, 0.65, -0.95); fov = 46; }
  } else if (fase === 'injeta') {
    // baia: cavalo de lado (cabeça pra esquerda da tela), ele no pescoço com a seringa grande
    const ti = e('b0', 6);
    cavPos = V(BX, 0, -0.4); cavRotY = 0;
    // ele em cima de um fardo de feno (chibi não alcança o pescoço), de 3/4 pra câmera; a agulha entra na base do pescoço
    fardo = V(BX - 0.1, 0.25, 0.2);
    pPos = V(BX - 0.1, 0.5 + ALT / 2, 0.2); pRotY = 1.9;
    pose = {'RightArm': [-1.0, 0.6, -1.2], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.15, 0.3, 0]};
    const emp = interpolate(f, [ti, ti + 18], [1, 0.15], {...cl, easing: Easing.inOut(Easing.quad)});
    const entra = interpolate(f, [0, ti], [0.07, 0], {...cl, easing: Easing.out(Easing.quad)});
    const P = V(BX + 0.78, 1.2, -0.2);
    serMao = {P, entra, cheio: emp};
    cabCav = sh(0.12, 0) * 0.04;
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(BX + 1.3 - k * 0.2, 1.45, 3.3 - k * 0.5); alvo = V(BX + 0.4, 1.1, -0.1); fov = 48 - k * 5;
    circulo = {w: P, f0: ti + 2};
  } else if (fase === 'dose') {
    const tm = e('b0', 12), tsu = e('b1', Math.round(dur * 0.75));
    cavPos = V(BX, 0, -0.4); cavRotY = 0;
    if (f < c2) {
      // A: o cavalo de boa, comendo feno no cocho; ele dá tapinha no pescoço
      // ele na traseira do cavalo, de joinha, fora da frente do cavalo (o cabeção tapava o cavalo na prévia de 13/12)
      pPos = V(BX - 1.0, ALT / 2, 0.5); pRotY = 0.5;
      pose = {'RightArm': [-1.0, 0.6, -1.2], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.05 + sh(0.3, 1) * 0.05, -0.35 + sh(0.2, 0) * 0.12, 0]};
      cabCav = 0.35 + sh(0.35, 0) * 0.08; pescCav = 0.15;
      if (f >= tm) baloes.push({txt: 'TÁ DE BOA', f0: tm, w: V(BX + 0.85, 2.1, -0.4), cor: 'g', tam: 1.2});
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(BX - 0.15 + k * 0.15, 1.4, 4.8 - k * 0.35); alvo = V(BX - 0.15, 1.0, -0.4); fov = 50;
    } else {
      // B: três seringas crescendo em escada (dose 1, 2, 3) na frente da parede de tábua; seta verde sobe
      pPos = null; cavPos = null;
      mostraDoses = f;
      setaDose = f >= tsu ? tsu : -1;
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(BX, 1.2 + k * 0.06, 1.3 - k * 0.2); alvo = V(BX, 1.12 + k * 0.05, -1.0); fov = 44;
    }
  } else if (fase === 'sangue') {
    const td = e('b0', 30), ts = e('b1', Math.round(dur * 0.85));
    if (f < c2) {
      // A: dentro da veia (túnel vermelho), hemácias passando; em "defesa" os anticorpos em Y chegam e agarram o veneno verde
      veia = true; pPos = null;
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(VX - 1.6 + k * 0.6, 0.12, 0.0); alvo = V(VX + 2, -0.05, 0); fov = 58 - k * 6;
      circulo = null;
    } else {
      // B: na bancada, a bolsa de sangue separada (vermelho embaixo, amarelo em cima); o amarelo desce pelo tubo e enche o frasco SORO
      bolsa = f;
      pPos = V(-0.55, ALT / 2, -1.05); pRotY = 0.5;
      pose = {'RightArm': [-0.9, 0.2, -0.2], 'RightForeArm': [0, 0, -0.4], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.25, 0.35, 0]};
      nivelSoro = interpolate(f, [c2 + 6, ts], [0, 0.85], cl);
      pingo = 1;
      if (f >= ts) circulo = {w: V(0.25, MESA + 0.2, -0.62), f0: ts};
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(0.75 - k * 0.15, 1.1 - k * 0.12, 1.35 - k * 0.35); alvo = V(0.25, 1.02 - k * 0.3, -0.7); fov = 46 - k * 6;
    }
  } else if (fase === 'frascos') {
    const tf = e('b0', 30), tmd = e('b1', Math.round(dur * 0.6));
    if (f < c2) {
      // A: dois frascos na bancada, cada um com a sua cobra na frente: jararaca × cascavel; acendem em "seu"
      frascos = f; cobraJC = true; pPos = null;
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(0.21, MESA + 0.42 - k * 0.04, 1.05 - k * 0.25); alvo = V(0.21, MESA + 0.2, -0.65); fov = 42 - k * 3;
      if (f >= tf) mostraPlaca = false;
    } else {
      // B: o médico (o personagem de jaleco) do lado da cama, pergunta; balão em "médico"
      hosp = true;
      pPos = V(-0.3, ALT / 2, 0.35); pRotY = 0.3;
      const fala = Math.sin(f * 0.45), olha = Math.sin(f * 0.16);   // o médico gesticula e mexe a cabeça enquanto pergunta (cena viva)
      pose = {'RightArm': [-0.9 + fala * 0.18, 0.1, -0.5], 'RightForeArm': [0, 0, -0.9 - fala * 0.3], 'LeftArm': [-0.6, -0.5, 0.6], 'LeftForeArm': [0, 0, 0.9], 'Head': [0.05 + fala * 0.06, 0.15 + olha * 0.22, 0]};
      if (f >= tmd) baloes.push({txt: 'JARARACA OU CASCAVEL?', f0: tmd, s: [0.5, 0.5], cor: 'v', tam: 1.1});   // fixo na tela: abaixo da legenda (y≈29%) e acima da cabeça
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(0.15 - k * 0.1, 1.55, 6.4 - k * 0.4); alvo = V(0.05, 1.45, -0.1); fov = 46;   // mais longe e mirando acima: ele inteiro na metade de baixo, o balão no meio, a legenda em cima   // ele inteiro do lado da cama, o balão no meio (antes batia na tarja do canal)
      mostraPlaca = true;
    }
  }

  // ---- aplica ------------------------------------------------------------------------------------------------------
  if (pers) {
    posar(pers, pose);
    const cab = pers.ossos.find((o) => /Head$/.test(o.name));
    if (cab) cab.scale.setScalar(semCabeca ? 0.001 : 1);
  }
  if (corpo) corpo.visible = !semCabeca;   // no close da extração some o corpo inteiro (só a cobra e o béquer)
  if (corpo && pPos) { corpo.position.copy(pPos); corpo.rotation.set(0, pRotY, 0); corpo.updateMatrixWorld(true); }
  if (cobraVis && mao) {
    const m = mao.getWorldPosition(new THREE.Vector3());
    if (fase === 'pose') dbg = `${mao.parent?.name} ${m.x.toFixed(2)} ${m.y.toFixed(2)} ${m.z.toFixed(2)}`;
    const tb = e('b0', Math.round(dur * 0.3)), tg = e('b1', Math.round(dur * 0.75));
    const morde = interpolate(f, [tb - 6, tb], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    const H = V(m.x + 0.03, MESA + 0.03 + 0.1 + 0.05 - morde * 0.04, m.z + 0.24);
    bqPos = V(H.x, MESA + 0.03, H.z + 0.02);
    const ond = (i: number) => Math.sin(f * 0.18 + i * 0.9) * 0.025;
    pontosCobra = [H, V(m.x + 0.02, m.y + 0.02, m.z + 0.11), V(m.x, m.y, m.z), V(m.x - 0.08, m.y - 0.07, m.z + 0.02), V(m.x - 0.2, MESA + 0.06, m.z + 0.12 + ond(1)),
      V(m.x - 0.38, MESA + 0.05, m.z + 0.2 + ond(2)), V(m.x - 0.5, MESA + 0.05, m.z + 0.36), V(m.x - 0.32, MESA + 0.05, m.z + 0.46 + ond(3)), V(m.x - 0.12, MESA + 0.05, m.z + 0.42)];
    moldaCobra(cobra, pontosCobra, abre);
    if (f >= tg) for (let i = 0; i < 4; i++) { const t = (f - tg - i * 7) / 9; if (t >= 0 && t < 1) gotas.push(V(H.x + (i % 2 ? 0.015 : -0.015), MESA + 0.03 + 0.1 - t * 0.08, H.z + 0.03)); }
    pingo = interpolate(f, [tg, dur], [0.05, 0.25], cl);
  }
  if (cobraJC) {
    const ondJ = (i: number) => Math.sin(f * 0.14 + i) * 0.02;
    const enrola = (cx: number, o: number) => [V(cx - 0.02, MESA + 0.1, -0.42), V(cx - 0.03, MESA + 0.06, -0.47), V(cx + 0.03, MESA + 0.045, -0.53 + ondJ(o)), V(cx + 0.1, MESA + 0.04, -0.6), V(cx + 0.02, MESA + 0.04, -0.66 + ondJ(o + 1)), V(cx - 0.09, MESA + 0.04, -0.6), V(cx - 0.1, MESA + 0.04, -0.5), V(cx - 0.02, MESA + 0.04, -0.45)];
    moldaCobra(cobraJ, enrola(0.03, 1), 0.15 + Math.max(0, sh(0.2, 1)) * 0.3);
    moldaCobra(cobraC, enrola(0.39, 3), 0.15 + Math.max(0, sh(0.2, 2)) * 0.3);
    if (cobraC.guizo) cobraC.guizo.rotation.z += Math.sin(f * 1.7) * 0.25;
  }
  if (cavalo && cavPos) {
    cavalo.g.position.copy(cavPos); cavalo.g.rotation.set(0, cavRotY, 0);
    if (cavalo.cabeca && cavalo.qc) cavalo.cabeca.quaternion.copy(cavalo.qc).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, cabCav)));
    if (cavalo.pescoco && cavalo.qp) cavalo.pescoco.quaternion.copy(cavalo.qp).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(0, 0, pescCav)));
  }
  if (serMao && mao) {
    const m = mao.getWorldPosition(new THREE.Vector3());
    const a = m.clone().sub(serMao.P).normalize();
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), a);
    ser = {p: serMao.P.clone().addScaledVector(a, 0.6 * 0.38 - 0.03 + serMao.entra), r: new THREE.Euler().setFromQuaternion(q), cheio: serMao.cheio};
  }
  if (ser) { seringa.g.position.copy(ser.p); seringa.g.rotation.copy(ser.r); seringa.ajusta(ser.cheio); }
  doses.forEach((d, i) => {
    const t0 = c2 + 4 + i * 14;
    const sc = interpolate(f, [t0, t0 + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
    d.g.visible = fase === 'dose' && f >= c2 && sc > 0.01;
    d.g.position.set(BX - 0.36 + i * 0.36, 0.78 + i * 0.16, -1.0); d.g.scale.setScalar(sc); d.g.rotation.set(0, 0, 0);
    d.ajusta(1);
  });
  frSoro.ajusta(nivelSoro);
  const acesa = frascos >= 0 ? interpolate(f, [e('b0', 30), e('b0', 30) + 6], [0, 1], cl) : 0;
  frJ.ajusta(0.75); frC.ajusta(0.75);

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.02, 400);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (!precisaCavalo || !!cavalo);
  const fundoDiv = veia ? 'radial-gradient(circle at 50% 50%, #7a0710 0%, #2a0004 80%)' : 'linear-gradient(180deg,#dfeaf0 0%,#f4f1ea 100%)';

  // veia: hemácias, veneno e anticorpos (determinístico)
  const tdv = e('b0', 30);
  const venenos = Array.from({length: 7}, (_, i) => {
    const x = VX + 0.2 + i * 0.55 + Math.sin(f * 0.05 + i) * 0.05, y = (random(`vy${i}`) - 0.5) * 0.7, z = (random(`vz${i}`) - 0.5) * 0.7;
    return V(x - (f * 0.004), y + Math.sin(f * 0.08 + i * 2) * 0.03, z);
  });

  return (
    <div style={{position: 'absolute', inset: 0, background: fundoDiv}}>
      {fase === 'pose' && <div style={{position: 'absolute', left: 10, top: 10, zIndex: 9, color: '#000', fontSize: 40, background: '#fff'}}>{dbg} {pers ? pers.ossos.filter((o) => o.name.includes('Right')).map((o) => o.name).join(',').slice(0, 200) : ''}</div>}
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 42, position: [2, 1.4, 2], near: 0.02, far: 300}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={veia ? 0.2 : 0.7} />
        <hemisphereLight args={['#ffffff', veia ? '#400008' : '#c9c2b0', veia ? 0.8 : 1.3]} />
        <directionalLight position={[3, 6, 5]} intensity={veia ? 1.2 : 2.2} color="#fff3dc" />
        {veia && <pointLight position={[VX + 0.5, 0.3, 0.2]} intensity={6} distance={6} color="#ffd0d0" />}
        {!veia && <primitive object={cenario} />}
        {corpo && pPos && !veia && <primitive object={corpo} />}
        {cobraVis && <primitive object={cobra.grupo} />}
        {fase === 'pose' && mao && <mesh position={mao.getWorldPosition(new THREE.Vector3())}><sphereGeometry args={[0.03, 10, 8]} /><meshBasicMaterial color="#ff0000" /></mesh>}
        {cobraJC && <primitive object={cobraJ.grupo} />}
        {cobraJC && <primitive object={cobraC.grupo} />}
        {cavalo && cavPos && <primitive object={cavalo.g} />}
        {ser && <primitive object={seringa.g} />}
        {fardo && <mesh position={fardo} material={mats.feno}><boxGeometry args={[0.7, 0.5, 0.5]} /></mesh>}
        {fase === 'dose' && doses.map((d, i) => <primitive key={i} object={d.g} />)}
        {/* seta da dose subindo */}
        {setaDose >= 0 && (() => {
          const sc = interpolate(f - setaDose, [0, 8], [0, 1], cl);
          return (
            <group position={[BX - 0.5, 0.62, -0.85]} rotation={[0, 0, 0.62]} scale={sc * 0.75}>
              <mesh position={[0.75, 0, 0]} rotation={[0, 0, Math.PI / 2]} material={mats.verde}><cylinderGeometry args={[0.04, 0.04, 1.5, 12]} /></mesh>
              <mesh position={[1.6, 0, 0]} rotation={[0, 0, -Math.PI / 2]} material={mats.verde}><coneGeometry args={[0.1, 0.25, 14]} /></mesh>
            </group>
          );
        })()}
        {/* gotas de veneno caindo no béquer + o fundinho amarelo */}
        {gotas.map((g, i) => <mesh key={i} position={g} material={mats.veneno}><sphereGeometry args={[0.012, 10, 8]} /></mesh>)}
        {bqPos && <primitive object={bequer} position={bqPos} />}
        {bqPos && <mesh position={[bqPos.x, bqPos.y + 0.003 + pingo * 0.05, bqPos.z]} material={mats.veneno}><cylinderGeometry args={[0.066, 0.066, Math.max(0.002, pingo * 0.08), 20]} /></mesh>}
        {/* bolsa de sangue separada + tubo + frasco SORO (sangue B) */}
        {bolsa >= 0 && (
          <group>
            <mesh position={[0.25, MESA + 0.73, -0.8]} material={mats.inox}><cylinderGeometry args={[0.015, 0.015, 1.4, 8]} /></mesh>
            <mesh position={[0.25, MESA + 0.04, -0.8]} material={mats.inox}><cylinderGeometry args={[0.12, 0.12, 0.03, 16]} /></mesh>
            <mesh position={[0.25, MESA + 1.4, -0.8]} material={mats.inox}><boxGeometry args={[0.5, 0.02, 0.02]} /></mesh>
            <group position={[0.42, MESA + 1.1, -0.8]}>
              <mesh position={[0, -0.1, 0]} material={mats.sangue}><boxGeometry args={[0.26, 0.2, 0.06]} /></mesh>
              <mesh position={[0, 0.07, 0]} material={mats.plasma}><boxGeometry args={[0.26, 0.14, 0.06]} /></mesh>
              <mesh position={[0, -0.03, 0]}><boxGeometry args={[0.28, 0.42, 0.075]} /><meshStandardMaterial color="#ffffff" transparent opacity={0.25} roughness={0.1} /></mesh>
            </group>
            <mesh position={[0.34, MESA + 0.62, -0.72]} rotation={[0.25, 0, 0.3]} material={mats.plasma}><cylinderGeometry args={[0.008, 0.008, 0.6, 8]} /></mesh>
            {Array.from({length: 3}, (_, i) => { const t = ((f + i * 6) % 18) / 18; return <mesh key={i} position={[0.25, MESA + 0.5 - t * 0.2, -0.62]} material={mats.plasma}><sphereGeometry args={[0.012, 8, 6]} /></mesh>; })}
            <primitive object={frSoro.g} position={[0.25, MESA + 0.03, -0.62]} />
          </group>
        )}
        {/* frascos jararaca × cascavel (frascos A) */}
        {frascos >= 0 && (
          <group>
            <primitive object={frJ.g} position={[0.03, MESA + 0.03, -0.75]} />
            <primitive object={frC.g} position={[0.39, MESA + 0.03, -0.75]} />
            {acesa > 0 && [[0.03, '#ffb347'], [0.39, '#ff6a6a']].map(([x, c], i) => <pointLight key={i} position={[x as number, MESA + 0.32, -0.45]} intensity={0.7 * acesa} distance={0.6} color={c as string} />)}
          </group>
        )}
        {hosp && <primitive object={hospital} position={[0.85, 0, -0.1]} />}
        {mostraPlaca && <primitive object={placa} position={[0.95, 2.25, -1.58]} scale={0.7} />}
        {/* VEIA: túnel vermelho, hemácias (rosquinhas), veneno verde espinhoso, anticorpos em Y que agarram em "defesa" */}
        {veia && (
          <group>
            <mesh position={[VX + 2, 0, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.75, 0.75, 9, 32, 1, true]} /><meshStandardMaterial color="#8c0a14" roughness={0.6} side={THREE.BackSide} emissive="#3a0006" emissiveIntensity={0.5} /></mesh>
            {Array.from({length: 26}, (_, i) => {
              const x = VX - 1 + ((random(`hx${i}`) * 7 + f * 0.03 * (0.7 + random(`hv${i}`) * 0.6)) % 7);
              const r = 0.15 + random(`hr${i}`) * 0.45, a = random(`ha${i}`) * Math.PI * 2;
              return <mesh key={i} position={[x, Math.sin(a) * r, Math.cos(a) * r]} rotation={[random(`hq${i}`) * 3, random(`hw${i}`) * 3 + f * 0.02, 0]} material={mats.hemacia}><torusGeometry args={[0.07, 0.045, 10, 18]} /></mesh>;
            })}
            {venenos.map((p, i) => (
              <group key={i} position={p} rotation={[f * 0.03 + i, f * 0.02, 0]}>
                <mesh material={mats.venenoBola}><icosahedronGeometry args={[0.07, 0]} /></mesh>
                {Array.from({length: 8}, (_, k) => { const d = new THREE.Vector3(random(`sx${i}${k}`) - 0.5, random(`sy${i}${k}`) - 0.5, random(`sz${i}${k}`) - 0.5).normalize(); return <mesh key={k} position={d.clone().multiplyScalar(0.08)} quaternion={new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d)} material={mats.venenoBola}><coneGeometry args={[0.02, 0.06, 6]} /></mesh>; })}
              </group>
            ))}
            {venenos.map((p, i) => {
              const t0 = tdv - 6 + i * 2;
              const k = interpolate(f, [t0, t0 + 10], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
              if (k <= 0) return null;
              return [0, 1].map((s) => {
                const ang = (s ? 1 : -1) * 1.2 + i;
                const de = V(Math.cos(ang) * 0.9, Math.sin(ang) * 0.6, 0.4 * (s ? 1 : -1));
                const ps = p.clone().add(de.clone().multiplyScalar(1 - k)).add(de.clone().normalize().multiplyScalar(0.13));
                const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), de.clone().normalize().negate());
                return (
                  <group key={`${i}${s}`} position={ps} quaternion={q}>
                    <mesh position={[0, -0.05, 0]} material={mats.anticorpo}><cylinderGeometry args={[0.012, 0.012, 0.1, 8]} /></mesh>
                    <mesh position={[-0.03, 0.03, 0]} rotation={[0, 0, 0.6]} material={mats.anticorpo}><cylinderGeometry args={[0.012, 0.012, 0.08, 8]} /></mesh>
                    <mesh position={[0.03, 0.03, 0]} rotation={[0, 0, -0.6]} material={mats.anticorpo}><cylinderGeometry args={[0.012, 0.012, 0.08, 8]} /></mesh>
                  </group>
                );
              });
            })}
          </group>
        )}
      </ThreeCanvas>
      {veia && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: 'radial-gradient(circle at 50% 50%, rgba(0,0,0,0) 45%, rgba(40,0,5,0.55) 100%)'}} />}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {circulo && f >= circulo.f0 && (() => {
        const [px, py] = projeta(circulo.w);
        const t = f - circulo.f0;
        const s = interpolate(t, [0, 6, 10], [1.6, 0.92, 1], cl);
        const op = interpolate(t, [0, 4, 40, 50], [0, 1, 1, 0], cl);
        return (
          <svg width={width} height={height} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
            <circle cx={px * width} cy={py * height} r={110 * s} fill="none" stroke="#ff2d2d" strokeWidth={14} opacity={op} />
          </svg>
        );
      })()}
      <Cinema />
    </div>
  );
};
