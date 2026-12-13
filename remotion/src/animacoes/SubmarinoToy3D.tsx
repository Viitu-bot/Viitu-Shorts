import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd046 — O submarino que afundou por causa da privada (U-1206, 1945). Mapa: projetos/vd046_submarino_privada/direcao.md
// Submarino real (Sketchfab CC BY 4.0, "Type VII D U-boat" by martyn169 → assets/modelos/submarino.glb) + interior de brinquedo em código:
// casco verde-acinzentado, privada de inox com painel de 3 válvulas numeradas, baterias embaixo do piso.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   privada  · A o submarino deslizando no fundo do mar · B (c2) por dentro: a privada nova, ele lendo a placa (b0: ponteiro de profundidade)
//   valvulas · o painel 1-2-3; acende a ordem certa (b0); ele gira a errada (b1)
//   jato     · o mar entra pela privada com tudo (b0), alarme vermelho
//   bateria  · A corte de lado: a água desce pelo piso nas baterias (b0: círculo) · B (c2) sobe gás verde, ele tosse (b1: balão GÁS!)
//   afunda   · A no mar: o submarino emerge, o avião passa e a bomba explode na água (b0) · B (c2) ele no bote, o submarino afunda (b1)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const UX = 60;          // fundo do mar (cena externa submersa)
const MX = -80;         // superfície do mar
const HY = 0.45;        // centro do casco (interior)
const HR = 1.6;         // raio do casco

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(0, 1, 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

// ---- texturas desenhadas ---------------------------------------------------------------------------------------------
const cascoTex = () => {                       // chapas pintadas com rebites
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#9aa894'; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    const v = random(`ch${i}${j}`) * 14 - 7;
    c.fillStyle = `rgb(${150 + v},${165 + v},${145 + v})`; c.fillRect(i * 128 + 3, j * 128 + 3, 122, 122);
    c.fillStyle = '#5d6858';
    for (let k = 0; k < 8; k++) { c.beginPath(); c.arc(i * 128 + 8 + k * 15.5, j * 128 + 8, 2.4, 0, 7); c.fill(); c.beginPath(); c.arc(i * 128 + 8, j * 128 + 8 + k * 15.5, 2.4, 0, 7); c.fill(); }
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 3); t.anisotropy = 8;
  return t;
};
const textoTex = (txt: string, w: number, h: number, fundo: string, cor: string, tam: number, borda = '#111') => {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const c = cv.getContext('2d')!;
  c.fillStyle = borda; c.fillRect(0, 0, w, h);
  c.fillStyle = fundo; c.fillRect(8, 8, w - 16, h - 16);
  c.fillStyle = cor; c.font = `bold ${tam}px Anton, Impact, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(txt, w / 2, h / 2 + 4);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
};
const marTex = () => {                         // ondinhas do mar (superfície)
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  const g = c.createLinearGradient(0, 0, 0, 512); g.addColorStop(0, '#1d4f6e'); g.addColorStop(1, '#245f80');
  c.fillStyle = g; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 260; i++) {
    const x = random(`mx${i}`) * 512, y = random(`my${i}`) * 512, w = 10 + random(`mw${i}`) * 40;
    c.strokeStyle = `rgba(220,240,255,${0.12 + random(`ma${i}`) * 0.25})`; c.lineWidth = 1.5;
    c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + w / 2, y - 4, x + w, y); c.stroke();
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30, 30); t.anisotropy = 8;
  return t;
};
const VIITU = () => textoTex('VIITU SHORTS', 640, 160, '#111', '#ffd23f', 92, '#ffd23f');

// válvula de volante (vermelha) com número
const fazValvula = (n: number, mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  const roda = new THREE.Group();
  const aro = new THREE.Mesh(new THREE.TorusGeometry(0.13, 0.022, 8, 24), mats.vermelho); roda.add(aro);
  for (let k = 0; k < 3; k++) { const r = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.022, 0.022), mats.vermelho); r.rotation.z = (k * Math.PI) / 3; roda.add(r); }
  const cubo = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.06, 12), mats.inox); cubo.rotation.x = Math.PI / 2; roda.add(cubo);
  roda.position.z = 0.08; g.add(roda);
  const haste = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.12, 10), mats.inox); haste.rotation.x = Math.PI / 2; haste.position.z = 0.03; g.add(haste);
  const num = new THREE.Mesh(new THREE.PlaneGeometry(0.16, 0.16), new THREE.MeshBasicMaterial({map: textoTex(String(n), 128, 128, '#ffffff', '#111', 100), toneMapped: false}));
  num.position.set(0, 0.24, 0.02); g.add(num);
  return {g, roda};
};

// aviãozinho de brinquedo (cinza, hélice) — passa por cima
const fazAviao = (mat: THREE.Material, preto: THREE.Material) => {
  const g = new THREE.Group();
  const fus = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.3, 6, 12), mat); fus.rotation.z = Math.PI / 2; g.add(fus);
  const asa = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.12, 9), mat); asa.position.set(0.6, 0, 0); g.add(asa);
  const cauda = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.1, 3), mat); cauda.position.set(-2.7, 0.2, 0); g.add(cauda);
  const leme = new THREE.Mesh(new THREE.BoxGeometry(0.9, 1.3, 0.1), mat); leme.position.set(-2.7, 0.8, 0); g.add(leme);
  const helice = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.2, 0.2), preto); helice.position.set(3.05, 0, 0); g.add(helice);
  return {g, helice};
};

export const SubmarinoToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.45));
  const precisaSub = fase === 'privada' || fase === 'afunda';
  const mSub = useModelo(precisaSub ? 'submarino.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const sh = (fr: number, s: number) => Math.sin(f * fr + s * 1.7);

  const mats = useMemo(() => ({
    casco: new THREE.MeshStandardMaterial({map: cascoTex(), roughness: 0.7, metalness: 0.2, side: THREE.BackSide}),
    piso: new THREE.MeshStandardMaterial({color: '#4b5158', roughness: 0.6, metalness: 0.5}),
    inox: new THREE.MeshStandardMaterial({color: '#c9d0d6', roughness: 0.25, metalness: 0.85}),
    branco: new THREE.MeshStandardMaterial({color: '#f3f3ef', roughness: 0.3}),
    vermelho: new THREE.MeshStandardMaterial({color: '#d4221c', roughness: 0.45, emissive: '#3a0000', emissiveIntensity: 0.4}),
    cano: new THREE.MeshStandardMaterial({color: '#7c8a8f', roughness: 0.4, metalness: 0.7}),
    bateria: new THREE.MeshStandardMaterial({color: '#3b4a5a', roughness: 0.45, metalness: 0.2}),
    agua: new THREE.MeshStandardMaterial({color: '#7fc8ff', roughness: 0.05, transparent: true, opacity: 0.75, emissive: '#1a5a8a', emissiveIntensity: 0.3}),
    espuma: new THREE.MeshStandardMaterial({color: '#ffffff', roughness: 0.6, transparent: true, opacity: 0.85}),
    gas: new THREE.MeshStandardMaterial({color: '#8dff5a', roughness: 0.9, transparent: true, opacity: 0.35, emissive: '#3fae17', emissiveIntensity: 0.6, depthWrite: false}),
    mar: new THREE.MeshStandardMaterial({map: marTex(), roughness: 0.25, metalness: 0.1}),
    aviao: new THREE.MeshStandardMaterial({color: '#6b7568', roughness: 0.6, metalness: 0.3}),
    preto: new THREE.MeshStandardMaterial({color: '#151515', roughness: 0.6}),
    bote: new THREE.MeshStandardMaterial({color: '#ffb000', roughness: 0.55}),
    lampada: new THREE.MeshStandardMaterial({color: '#ff2a1a', emissive: '#ff2a1a', emissiveIntensity: 0.2}),
  }), []);

  // ---- objetos fixos -------------------------------------------------------------------------------------------------
  const sub = useMemo(() => {                  // submarino com 12 m de comprimento ao longo do eixo X, quilha em y = 0
    if (!mSub) return null;
    const t = mSub.userData.tamanho as THREE.Vector3;
    const g = new THREE.Group(); const inner = new THREE.Group(); inner.add(mSub); g.add(inner);
    if (t.z > t.x && t.z > t.y) inner.rotation.y = Math.PI / 2;
    else if (t.y > t.x && t.y > t.z) inner.rotation.z = Math.PI / 2;
    const comp = Math.max(t.x, t.y, t.z);
    inner.scale.setScalar(12 / comp);
    mSub.traverse((o) => {
      o.frustumCulled = false;
      const m = (o as THREE.Mesh).material as THREE.Material | undefined;
      if (m && /Screenshot/i.test(m.name)) o.visible = false;      // plano de referência do autor
    });
    return g;
  }, [mSub]);
  const valvulas = useMemo(() => [1, 2, 3].map((n) => fazValvula(n, mats)), [mats]);
  const placaOrdem = useMemo(() => new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.26), new THREE.MeshBasicMaterial({map: textoTex('ORDEM: 1 → 2 → 3', 720, 200, '#fff6d8', '#111', 110), toneMapped: false})), []);
  const placaViitu = useMemo(() => new THREE.Mesh(new THREE.PlaneGeometry(1.6, 0.4), new THREE.MeshBasicMaterial({map: VIITU(), toneMapped: false})), []);
  const aviao = useMemo(() => fazAviao(mats.aviao, mats.preto), [mats]);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);

  const interior = useMemo(() => {
    const g = new THREE.Group();
    const casco = new THREE.Mesh(new THREE.CylinderGeometry(HR, HR, 7, 32, 1, true), mats.casco); casco.rotation.z = Math.PI / 2; casco.position.y = HY; g.add(casco);
    const fundoA = new THREE.Mesh(new THREE.CircleGeometry(HR, 32), new THREE.MeshStandardMaterial({map: cascoTex(), roughness: 0.7})); fundoA.position.set(-3.4, HY, 0); fundoA.rotation.y = Math.PI / 2; g.add(fundoA);
    const piso = new THREE.Mesh(new THREE.BoxGeometry(7, 0.08, 2.6), mats.piso); piso.position.set(0, -0.04, 0); g.add(piso); g.userData.piso = piso;
    for (let i = 0; i < 14; i++) { const r = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.01, 2.6), mats.preto); r.position.set(-3.3 + i * 0.5, 0.005, 0); g.add(r); }
    // canos no teto e na parede
    [[1.6, -0.9], [1.85, -0.55]].forEach(([y, z], i) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 7, 10), mats.cano); c.rotation.z = Math.PI / 2; c.position.set(0, y, z); g.add(c); void i; });
    // privada de inox (bacia branca + caixa de inox atrás) em x = 0.75, encostada na parede do fundo
    const bacia = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.13, 0.38, 20), mats.branco); bacia.position.set(0.75, 0.19, -0.85); g.add(bacia);
    const borda = new THREE.Mesh(new THREE.TorusGeometry(0.19, 0.035, 8, 24), mats.branco); borda.rotation.x = Math.PI / 2; borda.position.set(0.75, 0.39, -0.85); g.add(borda);
    const dentro = new THREE.Mesh(new THREE.CircleGeometry(0.16, 20), new THREE.MeshStandardMaterial({color: '#6aa8c8', roughness: 0.1})); dentro.rotation.x = -Math.PI / 2; dentro.position.set(0.75, 0.33, -0.85); g.add(dentro);
    const caixa = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.55, 0.22), mats.inox); caixa.position.set(0.75, 0.5, -1.12); g.add(caixa);
    const cano = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 1.2, 10), mats.cano); cano.position.set(1.5, 0.75, -1.15); g.add(cano);
    // painel das válvulas na parede (acima da privada)
    const painel = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.55, 0.05), new THREE.MeshStandardMaterial({color: '#5e6b61', roughness: 0.6, metalness: 0.4})); painel.position.set(0.75, 1.08, -1.22); g.add(painel);
    // manômetro
    const man = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.04, 24), mats.inox); man.rotation.x = Math.PI / 2; man.position.set(-0.1, 1.35, -1.2); g.add(man);
    const mostrador = new THREE.Mesh(new THREE.CircleGeometry(0.095, 24), mats.branco); mostrador.position.set(-0.1, 1.35, -1.175); g.add(mostrador);
    // lâmpada de alarme no teto
    const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.09, 16, 10), mats.lampada); lamp.position.set(0.0, 1.85, -0.4); g.add(lamp);
    // compartimento das baterias embaixo do piso (y < 0)
    for (let i = 0; i < 10; i++) for (let j = 0; j < 3; j++) {
      const b = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.5, 0.36), mats.bateria); b.position.set(-1.9 + i * 0.42, -0.36, -0.75 + j * 0.5); g.add(b);
      const tp = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.05, 8), mats.vermelho); tp.position.set(-1.95 + i * 0.42, -0.09, -0.75 + j * 0.5); g.add(tp);
      const tn = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 0.05, 8), mats.preto); tn.position.set(-1.85 + i * 0.42, -0.09, -0.75 + j * 0.5); g.add(tn);
    }
    return g;
  }, [mats]);

  // ---- estado do quadro --------------------------------------------------------------------------------------------
  let cam = V(1.2, 1.2, 2.2), alvo = V(0.4, 0.8, -0.6), fov = 46;
  let pPos: THREE.Vector3 | null = V(-0.15, ALT / 2, -0.2), pRotY = 0.5;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, -0.12]};
  let modo: 'fundo' | 'dentro' | 'mar' = 'dentro';
  let subPos = V(UX, 0, 0), subRot = new THREE.Euler(0, 0, 0);
  let ponteiro = 0, giro = [0, 0, 0], acende = [0, 0, 0], errada = -1, jato = 0, alarme = 0, aguaDesce = 0, gas = 0, tosse = 0, tremor = 0;
  let aviaoZ = 999, semPiso = false, splash = -1, bote: THREE.Vector3 | null = null, cortePiso = false, mostraViitu = false;
  const baloes: Balao[] = [];
  let circulo: {w: THREE.Vector3; f0: number} | null = null;

  if (fase === 'privada') {
    const tb = e('b0', Math.round(dur * 0.8));
    if (f < c2) {
      // A: fundo do mar, o submarino passa da direita pra esquerda, a câmera acompanha de lado
      modo = 'fundo'; pPos = null;
      const k = interpolate(f, [0, c2], [0, 1], suave);
      subPos = V(UX - 2 + k * 3, -1.0, 0); subRot = new THREE.Euler(0, 0, 0.02 * sh(0.05, 0));
      cam = V(subPos.x + 9.5 - k * 1.5, 0.2, 7.5 - k * 1.2); alvo = V(subPos.x + 1.5, -1.1, 0); fov = 44;
    } else {
      // B: por dentro, a privada nova de inox; ele aponta orgulhoso; o ponteiro desce pro fundo em "fundo"
      pPos = V(-0.75, ALT / 2, -0.45); pRotY = 1.2;
      // vivo (nota 5b): o braço que aponta balança e a cabeça vai da privada pra câmera
      pose = {'RightArm': [-1.0 + sh(0.35, 0) * 0.18, 0.6, -1.2 + sh(0.35, 1) * 0.12], 'LeftArm': [-0.1, 0, 0.12 + sh(0.25, 2) * 0.1], 'Head': [0.05 + sh(0.3, 1) * 0.06, -0.35 + sh(0.2, 0) * 0.25, sh(0.22, 3) * 0.06]};
      ponteiro = interpolate(f, [tb - 6, tb + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(1.4))});
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(0.3 - k * 0.1, 1.4, 3.6 - k * 0.35); alvo = V(-0.08, 0.85, -0.8); fov = 52 - k * 3;
    }
  } else if (fase === 'valvulas') {
    // o painel: a ordem certa acende 1-2-3 (b0); em "errou" ele gira a 3 primeiro e ela fica vermelha piscando (b1)
    const tb = e('b0', Math.round(dur * 0.35)), te = e('b1', Math.round(dur * 0.85));
    pPos = V(-0.3, ALT / 2, -0.5); pRotY = 1.3;
    pose = {'RightArm': [-1.0, 0.6, -1.2], 'LeftArm': [-0.1, 0, 0.12], 'Head': [-0.2, -0.3, 0]};
    acende = [0, 1, 2].map((i) => interpolate(f, [tb + i * 6, tb + i * 6 + 4, tb + i * 6 + 14, tb + i * 6 + 18], [0, 1, 1, 0.25], cl));
    errada = f >= te - 8 ? 2 : -1;
    giro = [0, 0, interpolate(f, [te - 8, te + 6], [0, Math.PI * 1.5], {...cl, easing: Easing.out(Easing.cubic)})];
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(0.9 - k * 0.1, 1.3, 1.25 - k * 0.25); alvo = V(0.75, 1.05, -1.2); fov = 50 - k * 4;
  } else if (fase === 'jato') {
    // o mar entra pela privada com tudo: jato branco-azul pra cima, alarme vermelho, a câmera treme
    const tb = e('b0', 6);
    pPos = V(0.05, ALT / 2, -0.15); pRotY = 0.55;
    pose = {'RightArm': [-1.3, 0.2, -0.6], 'LeftArm': [-1.3, -0.2, 0.6], 'Head': [-0.35, 0.3, 0]};
    jato = interpolate(f, [tb - 4, tb + 4], [0, 1], cl);
    alarme = f >= tb ? 1 : 0; tremor = jato * 0.03;
    cam = V(1.25, 1.05, 1.7); alvo = V(0.5, 0.75, -0.7); fov = 52;
  } else if (fase === 'bateria') {
    const tb = e('b0', Math.round(dur * 0.32)), tv = e('b1', Math.round(dur * 0.84));
    alarme = 1; jato = 0.6; cortePiso = true;
    aguaDesce = interpolate(f, [0, c2], [0.15, 1], cl);
    if (f < c2) {
      // A: corte de lado: a água atravessa o piso e cai nas baterias; círculo nas baterias em "baterias"
      pPos = null; semPiso = true;
      if (f >= tb) circulo = {w: V(0.3, -0.2, -0.25), f0: tb};
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(1.0 - k * 0.15, 1.35 - k * 0.2, 1.5 - k * 0.3); alvo = V(0.2, -0.3, -0.35); fov = 52;
    } else {
      // B: sobe gás verde das baterias; ele tosse com a mão na boca; balão GÁS! em "venenoso"
      gas = interpolate(f, [c2, dur], [0.2, 1], cl);
      pPos = V(-0.2, ALT / 2, -0.25); pRotY = 0.3;
      tosse = sh(0.6, 0);
      pose = {'RightArm': [-1.0, 0.6, -1.2], 'RightForeArm': [0, 0, -0.9], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.25 + tosse * 0.12, 0, 0], 'Spine': [0.15 + tosse * 0.08, 0, 0]};
      if (f >= tv) baloes.push({txt: 'GÁS!', f0: tv, w: V(-0.2, ALT + 0.25, -0.25), cor: 'v', tam: 1.1});
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(1.3 - k * 0.15, 1.6, 4.9 - k * 0.4); alvo = V(-0.15, 0.75, -0.5); fov = 48;
    }
  } else if (fase === 'afunda') {
    const tb = e('b0', Math.round(dur * 0.3)), tf = e('b1', Math.round(dur * 0.7));
    modo = 'mar'; pPos = null;
    if (f < c2) {
      // A: o submarino emerge (sobe da água), o avião passa por cima e a bomba explode do lado (b0)
      const sobe = interpolate(f, [0, 16], [-2.2, 0.08], {...cl, easing: Easing.out(Easing.cubic)});
      subPos = V(MX, sobe, 0); subRot = new THREE.Euler(0, 0, interpolate(f, [0, 16], [0.12, 0], cl));
      aviaoZ = interpolate(f, [tb - 16, tb + 14], [38, -38], cl);
      splash = tb + 4;
      cam = V(MX + 10.5, 2.0, 5.5); alvo = V(MX + 1.5, 0.6, 0); fov = 46;
    } else {
      // B: ele no bote amarelo, o submarino de proa pra cima afundando atrás (b1); placa VIITU boiando na caixa
      const tl = interpolate(f, [tf - 4, dur + 10], [0, 1], cl), af = tl * tl;     // primeiro a proa empina, depois afunda
      subPos = V(MX - 2.4, 0.08 - af * 4.0, -8.5); subRot = new THREE.Euler(0, -0.9, 0.65 * Math.min(1, tl * 2.5), 'YXZ');
      bote = V(MX + 1.7, 0, 3.3);
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(MX + 3.6 - k * 0.3, 3.0, 8.6 - k * 0.6); alvo = V(MX - 0.4, 0.0, -2.4); fov = 48;
    }
  }

  // ---- aplica ------------------------------------------------------------------------------------------------------
  if (pers) posar(pers, pose);
  if (corpo && pPos) { corpo.position.copy(pPos); corpo.rotation.set(0, pRotY, 0); corpo.updateMatrixWorld(true); }
  if (sub) { sub.position.copy(subPos); sub.rotation.copy(subRot); }
  (interior.userData.piso as THREE.Mesh).visible = !semPiso;
  valvulas.forEach((v, i) => { v.roda.rotation.z = giro[i]; });
  aviao.helice.rotation.x = f * 1.3;
  if (tremor) { cam = cam.clone().add(V(Math.sin(f * 2.1) * tremor, Math.cos(f * 1.7) * tremor, 0)); }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.02, 600);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (!precisaSub || !!sub);
  const fundoDiv = modo === 'fundo' ? 'linear-gradient(180deg,#2b7fb0 0%,#0d3550 55%,#05141f 100%)' : modo === 'mar' ? '#9cc7e6' : '#2a2f2b';
  const pisca = alarme ? (Math.sin(f * 0.5) > 0 ? 1 : 0.15) : 0;

  return (
    <div style={{position: 'absolute', inset: 0, background: fundoDiv}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 46, position: [2, 1.4, 2], near: 0.02, far: 600}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={modo === 'mar'} forca={modo === 'fundo' ? 0.25 : modo === 'mar' ? 1.0 : 0.6} />
        {modo === 'fundo' && <fog attach="fog" args={['#0f4566', 4, 26]} />}
        <hemisphereLight args={[modo === 'fundo' ? '#7fc4ff' : '#ffffff', modo === 'fundo' ? '#06202f' : '#3a3f3a', modo === 'fundo' ? 0.9 : 1.1]} />
        <directionalLight position={[3, 8, 5]} intensity={modo === 'dentro' ? 1.2 : 2.2} color={modo === 'fundo' ? '#bfe6ff' : '#fff3dc'} />
        {modo === 'dentro' && <pointLight position={[0.2, 1.7, 0.3]} intensity={2.2} distance={6} color="#fff1d6" />}
        {modo === 'dentro' && alarme > 0 && <pointLight position={[0, 1.75, -0.4]} intensity={4 * pisca} distance={5} color="#ff2010" />}
        {modo === 'dentro' && gas > 0 && <pointLight position={[0, -0.2, 0]} intensity={2 * gas} distance={4} color="#7dff3a" />}
        {modo === 'dentro' && semPiso && <pointLight position={[0.3, 0.9, 0.3]} intensity={1.6} distance={4} color="#d8ecff" />}

        {/* ---- INTERIOR ---- */}
        {modo === 'dentro' && <primitive object={interior} />}
        {modo === 'dentro' && valvulas.map((v, i) => (
          <group key={i} position={[0.45 + i * 0.3, 1.02, -1.18]}>
            <primitive object={v.g} />
            {(acende[i] > 0.01 || errada === i) && <pointLight position={[0, 0, 0.25]} intensity={errada === i ? 2.5 * (0.5 + 0.5 * Math.sin(f * 0.9)) : 1.5 * acende[i]} distance={0.6} color={errada === i ? '#ff1a1a' : '#7dff8a'} />}
          </group>
        ))}
        {modo === 'dentro' && <primitive object={placaOrdem} position={[0.75, 1.47, -1.17]} />}
        {modo === 'dentro' && (
          <mesh position={[-0.1, 1.35, -1.16]} rotation={[0, 0, 1.2 - ponteiro * 2.6]}>
            <boxGeometry args={[0.012, 0.08, 0.005]} /><meshBasicMaterial color="#d4221c" />
          </mesh>
        )}
        {modo === 'dentro' && mostraViitu && <primitive object={placaViitu} position={[-1.6, 1.4, -1.2]} />}
        {/* jato do mar saindo da privada */}
        {modo === 'dentro' && jato > 0 && (
          <group position={[0.75, 0.38, -0.85]}>
            <mesh position={[0, 0.55 * jato, 0]} material={mats.agua}><cylinderGeometry args={[0.07, 0.15, 1.1 * jato, 14, 1, true]} /></mesh>
            {Array.from({length: 28}, (_, i) => {
              const t = ((f * 0.07 + random(`gj${i}`)) % 1);
              const a = random(`ga${i}`) * Math.PI * 2, r = t * (0.3 + random(`gr${i}`) * 0.5);
              return <mesh key={i} position={[Math.cos(a) * r, (1.2 * t - 1.0 * t * t) * 1.4 * jato, Math.sin(a) * r * 0.8]} material={mats.espuma}><sphereGeometry args={[0.025 + random(`gs${i}`) * 0.03, 8, 6]} /></mesh>;
            })}
            <mesh position={[0, -0.36, 0.35]} rotation={[-Math.PI / 2, 0, 0]} material={mats.agua}><circleGeometry args={[0.6 * jato, 24]} /></mesh>
          </group>
        )}
        {/* água descendo pelo piso nas baterias + faíscas */}
        {modo === 'dentro' && cortePiso && (
          <group>
            {Array.from({length: 22}, (_, i) => {
              const t = ((f * 0.05 + random(`dw${i}`)) % 1);
              return <mesh key={i} position={[0.1 + random(`dx${i}`) * 0.6, -0.02 - t * 0.5, -0.35 + random(`dz${i}`) * 0.3]} material={mats.agua}><sphereGeometry args={[0.02, 6, 5]} /></mesh>;
            })}
            <mesh position={[0.3, -0.58 + aguaDesce * 0.12, -0.25]} material={mats.agua}><boxGeometry args={[4.4, aguaDesce * 0.24, 1.6]} /></mesh>
            {aguaDesce > 0.4 && Array.from({length: 6}, (_, i) => (Math.sin(f * 0.9 + i * 2.3) > 0.6 ? <mesh key={i} position={[-1.7 + i * 0.7, -0.08, -0.25 + (i % 3) * 0.5 - 0.5]}><sphereGeometry args={[0.03, 6, 5]} /><meshBasicMaterial color="#fff27a" /></mesh> : null))}
          </group>
        )}
        {/* gás verde subindo */}
        {modo === 'dentro' && gas > 0 && Array.from({length: 26}, (_, i) => {
          const t = ((f * 0.012 + random(`gz${i}`)) % 1);
          const s = (0.18 + random(`gq${i}`) * 0.3) * (0.4 + t) * gas;
          return <mesh key={i} position={[-1.8 + random(`gx${i}`) * 3.6, -0.1 + t * 2.0, -1.0 + random(`gy${i}`) * 1.6]} material={mats.gas}><sphereGeometry args={[s, 12, 10]} /></mesh>;
        })}
        {corpo && pPos && <primitive object={corpo} />}

        {/* ---- FUNDO DO MAR ---- */}
        {modo === 'fundo' && sub && <primitive object={sub} />}
        {modo === 'fundo' && (
          <group>
            <mesh position={[UX, -5, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[200, 200]} /><meshStandardMaterial color="#3d5a4a" roughness={1} /></mesh>
            {Array.from({length: 30}, (_, i) => {
              const t = ((f * 0.015 + random(`bb${i}`)) % 1);
              return <mesh key={i} position={[subPos.x + 3 - random(`bx${i}`) * 7, subPos.y + 0.8 + t * 4, (random(`bz${i}`) - 0.5) * 2]} material={mats.espuma}><sphereGeometry args={[0.04 + random(`bs${i}`) * 0.05, 8, 6]} /></mesh>;
            })}
            {Array.from({length: 5}, (_, i) => (
              <mesh key={i} position={[UX - 6 + i * 3.5, 4, -3]} rotation={[0, 0, 0.35]}><planeGeometry args={[0.8, 14]} /><meshBasicMaterial color="#bfe6ff" transparent opacity={0.07} depthWrite={false} /></mesh>
            ))}
          </group>
        )}

        {/* ---- SUPERFÍCIE ---- */}
        {modo === 'mar' && sub && <primitive object={sub} />}
        {modo === 'mar' && (
          <group>
            <mesh position={[MX, 0, 0]} rotation={[-Math.PI / 2, 0, 0]} material={mats.mar}><planeGeometry args={[600, 600]} /></mesh>
            {/* espuma em volta do casco */}
            {!bote && f < 40 && Array.from({length: 60}, (_, i) => {
              const a = random(`ea${i}`) * Math.PI * 2, rr = 0.85 + random(`er${i}`) * 0.3, s = interpolate(f, [4, 14, 40], [0, 1, 0], cl);
              return <mesh key={i} position={[subPos.x + Math.cos(a) * 6.1 * rr, 0.02, subPos.z + Math.sin(a) * 1.0 * rr]} scale={[s, s * 0.12, s]} material={mats.espuma}><sphereGeometry args={[0.12 + random(`ef${i}`) * 0.18, 10, 6]} /></mesh>;
            })}
            <group position={[MX - 7, 5.5, aviaoZ]} rotation={[0, Math.PI / 2, 0.1]}><primitive object={aviao.g} /></group>
            {splash >= 0 && f >= splash && (() => {
              const t = f - splash;
              const k = interpolate(t, [0, 8, 30], [0, 1, 0.7], cl);
              return (
                <group position={[MX - 5, 0, 3]}>
                  <mesh position={[0, 2.2 * k, 0]} material={mats.espuma}><coneGeometry args={[1.4 * k, 4.4 * k, 14, 1, true]} /></mesh>
                  {Array.from({length: 16}, (_, i) => { const a = random(`sp${i}`) * 6.28, r = 0.4 + random(`sr${i}`) * 1.6; return <mesh key={i} position={[Math.cos(a) * r * k, (2 + random(`sy${i}`) * 3) * k - t * t * 0.004, Math.sin(a) * r * k]} material={mats.espuma}><sphereGeometry args={[0.2, 8, 6]} /></mesh>; })}
                </group>
              );
            })()}
            {bote && (
              <group position={bote} rotation={[0, 0.4, Math.sin(f * 0.12) * 0.05]}>
                <mesh position={[0, 0.12, 0]} rotation={[Math.PI / 2, 0, 0]} material={mats.bote}><torusGeometry args={[0.75, 0.22, 12, 28]} /></mesh>
                <mesh position={[0, 0.02, 0]} rotation={[-Math.PI / 2, 0, 0]} material={mats.bote}><circleGeometry args={[0.75, 24]} /></mesh>
              </group>
            )}
          </group>
        )}
        {modo === 'mar' && bote && corpo && (() => {
          // o personagem sentado no bote, de joinha
          posar(pers!, {'RightArm': [-1.0, 0.6, -1.2], 'LeftArm': [-0.1, 0, 0.12], 'LeftUpLeg': [-1.3, 0, 0], 'RightUpLeg': [-1.3, 0, 0], 'LeftLeg': [1.2, 0, 0], 'RightLeg': [1.2, 0, 0], 'Head': [0.05, -0.3, 0]});
          corpo.position.set(bote.x, 0.55 + Math.sin(f * 0.12) * 0.03, bote.z); corpo.rotation.set(0, -0.35, 0); corpo.updateMatrixWorld(true);
          return <primitive object={corpo} />;
        })()}
      </ThreeCanvas>
      {modo === 'fundo' && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: 'radial-gradient(circle at 50% 40%, rgba(0,0,0,0) 40%, rgba(0,10,20,0.55) 100%)'}} />}
      {modo === 'dentro' && gas > 0 && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: `rgba(90,220,60,${0.18 * gas})`}} />}
      {modo === 'dentro' && alarme > 0 && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: `rgba(255,20,10,${0.12 * pisca})`}} />}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {circulo && f >= circulo.f0 && (() => {
        const [px, py] = projeta(circulo.w);
        const t = f - circulo.f0;
        const s = interpolate(t, [0, 6, 10], [1.6, 0.92, 1], cl);
        const op = interpolate(t, [0, 4, 40, 50], [0, 1, 1, 0], cl);
        return (
          <svg width={width} height={height} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
            <circle cx={px * width} cy={py * height} r={130 * s} fill="none" stroke="#ff2d2d" strokeWidth={14} opacity={op} />
          </svg>
        );
      })()}
      <Cinema />
    </div>
  );
};
