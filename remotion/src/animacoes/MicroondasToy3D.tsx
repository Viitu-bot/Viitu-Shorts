import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd047 — A água que explode no micro-ondas (superaquecimento). Mapa: projetos/vd047_agua_microondas/direcao.md
// Tudo de brinquedo feito em código: cozinha de azulejo, micro-ondas aberto (corte), caneca branca, banquinho, colher.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   gira     · A a caneca girando no prato do micro-ondas, ele olhando; termômetro (tela) sobe até 100 em c2
//            · B (c2) close na água parada passando de 100 sem bolha nenhuma (b0: balão SEM BOLHA)
//   arranhao · A corte da caneca: no arranhão da parede nascem bolhinhas (b0: círculo no risco)
//            · B (c2) corte da caneca lisa: nenhuma bolha (b1: círculo + balão LISA)
//   vulcao   · A a colher entra na caneca no banquinho (b0: encosta na água)
//            · B (c2) nasce tudo de uma vez: jorro de água, ele pula pra trás (b1: balão VULCÃO!)
//   palito   · o palito de madeira cai na caneca (b0); bolhinhas calmas sobem por ele; ele de joinha, balão DE BOA
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const BALCAO = 0.42;     // tampo do balcão (o chibi é baixinho)
const CX = 30;           // cenário do corte da caneca (escala grande)

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(0, 1, 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

const azulejoTex = () => {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#cfd8d3'; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) {
    const v = random(`az${i}${j}`) * 10 - 5;
    c.fillStyle = `rgb(${226 + v},${236 + v},${231 + v})`; c.fillRect(i * 64 + 2, j * 64 + 2, 60, 60);
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 3); t.anisotropy = 8;
  return t;
};
const madeiraTex = () => {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 256;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#b07a45'; c.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(90,50,20,${0.15 + random(`md${i}`) * 0.2})`; c.lineWidth = 1 + random(`ml${i}`) * 2; c.beginPath(); c.moveTo(0, random(`my${i}`) * 256); c.bezierCurveTo(80, random(`m1${i}`) * 256, 170, random(`m2${i}`) * 256, 256, random(`m3${i}`) * 256); c.stroke(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};
const painelTex = (txt: string) => {
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 96;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#0d1a10'; c.fillRect(0, 0, 256, 96);
  c.fillStyle = '#5dff7a'; c.font = 'bold 64px monospace'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, 128, 52);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
};

// caneca branca (fechada) com água; altura h, raio r; base em y = 0
const fazCaneca = (r: number, h: number, mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.92, h, 28, 1, true), mats.ceramica); corpo.position.y = h / 2; g.add(corpo);
  const dentro = new THREE.Mesh(new THREE.CylinderGeometry(r * 0.9, r * 0.84, h * 0.96, 28, 1, true), mats.ceramicaDentro); dentro.position.y = h / 2 + h * 0.02; g.add(dentro);
  const borda = new THREE.Mesh(new THREE.TorusGeometry(r * 0.95, r * 0.05, 8, 32), mats.ceramica); borda.rotation.x = Math.PI / 2; borda.position.y = h; g.add(borda);
  const fundo = new THREE.Mesh(new THREE.CircleGeometry(r * 0.92, 28), mats.ceramica); fundo.rotation.x = -Math.PI / 2; fundo.position.y = 0.002; g.add(fundo);
  const alca = new THREE.Mesh(new THREE.TorusGeometry(h * 0.27, r * 0.12, 8, 20, Math.PI), mats.ceramica); alca.rotation.z = -Math.PI / 2; alca.position.set(r * 1.0, h * 0.52, 0); g.add(alca);
  const agua = new THREE.Mesh(new THREE.CircleGeometry(r * 0.88, 28), mats.agua); agua.rotation.x = -Math.PI / 2; agua.position.y = h * 0.85; g.add(agua);
  return {g, agua};
};

export const MicroondasToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.5));
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');

  const mats = useMemo(() => ({
    ceramica: new THREE.MeshStandardMaterial({color: '#f6f4ef', roughness: 0.25}),
    ceramicaDentro: new THREE.MeshStandardMaterial({color: '#eceae4', roughness: 0.3, side: THREE.BackSide}),
    agua: new THREE.MeshStandardMaterial({color: '#3d9be0', roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.9, emissive: '#0d4a7a', emissiveIntensity: 0.3}),
    aguaVol: new THREE.MeshStandardMaterial({color: '#8fd0ff', roughness: 0.05, transparent: true, opacity: 0.45, emissive: '#1d5f8f', emissiveIntensity: 0.2, side: THREE.DoubleSide, depthWrite: false}),
    corte: new THREE.MeshStandardMaterial({color: '#f6f4ef', roughness: 0.3, side: THREE.DoubleSide}),
    bolha: new THREE.MeshStandardMaterial({color: '#ffffff', roughness: 0.1, transparent: true, opacity: 0.8}),
    espuma: new THREE.MeshStandardMaterial({color: '#e9f7ff', roughness: 0.4, transparent: true, opacity: 0.9}),
    vapor: new THREE.MeshStandardMaterial({color: '#ffffff', roughness: 1, transparent: true, opacity: 0.12, depthWrite: false}),
    branco: new THREE.MeshStandardMaterial({color: '#f1f1ee', roughness: 0.4}),
    cinza: new THREE.MeshStandardMaterial({color: '#3b3f44', roughness: 0.5, metalness: 0.3}),
    luz: new THREE.MeshStandardMaterial({color: '#ffe7a3', emissive: '#ffcf5a', emissiveIntensity: 0.55, roughness: 0.6, side: THREE.BackSide}),
    vidro: new THREE.MeshStandardMaterial({color: '#e8f4ff', roughness: 0.05, transparent: true, opacity: 0.35}),
    inox: new THREE.MeshStandardMaterial({color: '#c9d0d6', roughness: 0.2, metalness: 0.9}),
    risco: new THREE.MeshStandardMaterial({color: '#6b5a4a', roughness: 0.9}),
    madeira: new THREE.MeshStandardMaterial({map: madeiraTex(), roughness: 0.7}),
    azulejo: new THREE.MeshStandardMaterial({map: azulejoTex(), roughness: 0.5}),
  }), []);

  // ---- objetos fixos ----------------------------------------------------------------------------------------------
  const cozinha = useMemo(() => {
    const g = new THREE.Group();
    const parede = new THREE.Mesh(new THREE.PlaneGeometry(8, 4), mats.azulejo); parede.position.set(0, 2, -0.7); g.add(parede);
    const chao = new THREE.Mesh(new THREE.PlaneGeometry(8, 6), new THREE.MeshStandardMaterial({color: '#8c6b4f', roughness: 0.8})); chao.rotation.x = -Math.PI / 2; chao.position.set(0, 0, 1.5); g.add(chao);
    const tampo = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.05, 0.62), mats.madeira); tampo.position.set(0.3, BALCAO - 0.025, -0.38); g.add(tampo);
    const armario = new THREE.Mesh(new THREE.BoxGeometry(2.2, BALCAO - 0.05, 0.56), new THREE.MeshStandardMaterial({color: '#5b8fb0', roughness: 0.6})); armario.position.set(0.3, (BALCAO - 0.05) / 2, -0.4); g.add(armario);
    return g;
  }, [mats]);
  const microondas = useMemo(() => {
    const g = new THREE.Group();                // base em y = 0, frente aberta (+z), 0.72 × 0.44 × 0.5
    const W = 0.72, H = 0.44, D = 0.5;
    const caixa = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), mats.branco); caixa.position.y = H / 2; g.add(caixa);
    const cav = new THREE.Mesh(new THREE.BoxGeometry(W * 0.68, H * 0.8, D * 0.9), mats.luz); cav.position.set(-W * 0.12, H / 2, 0.03); g.add(cav);
    // recorte da frente: a caixa branca não tapa a cavidade porque desenhamos só as bordas da frente
    caixa.visible = false;
    const lados = [
      [W, 0.04, D, 0, H - 0.02], [W, 0.04, D, 0, 0.02],
    ];
    lados.forEach(([w, hh, d, x, y]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, hh, d), mats.branco); m.position.set(x, y, 0); g.add(m); });
    const esq = new THREE.Mesh(new THREE.BoxGeometry(0.04, H, D), mats.branco); esq.position.set(-W / 2 + 0.02, H / 2, 0); g.add(esq);
    const painel = new THREE.Mesh(new THREE.BoxGeometry(W * 0.22, H, D), mats.branco); painel.position.set(W / 2 - W * 0.11, H / 2, 0); g.add(painel);
    const fundo = new THREE.Mesh(new THREE.BoxGeometry(W, H, 0.03), mats.branco); fundo.position.set(0, H / 2, -D / 2); g.add(fundo);
    const tela = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.045), new THREE.MeshBasicMaterial({map: painelTex('1:30'), toneMapped: false})); tela.position.set(W / 2 - W * 0.11, H * 0.78, D / 2 + 0.002); g.add(tela);
    for (let i = 0; i < 6; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.035, 0.022, 0.01), mats.cinza); b.position.set(W / 2 - W * 0.11 + ((i % 2) - 0.5) * 0.05, H * 0.6 - Math.floor(i / 2) * 0.05, D / 2 + 0.005); g.add(b); }
    // porta aberta pra esquerda (vidro com moldura)
    const porta = new THREE.Group(); porta.position.set(-W / 2, H / 2, D / 2);
    const vid = new THREE.Mesh(new THREE.BoxGeometry(W * 0.76, H * 0.9, 0.02), mats.vidro); vid.position.set(-W * 0.38, 0, 0); porta.add(vid);
    const mold = new THREE.Mesh(new THREE.BoxGeometry(W * 0.78, 0.03, 0.03), mats.cinza); mold.position.set(-W * 0.38, H * 0.44, 0); porta.add(mold);
    const mold2 = mold.clone(); mold2.position.y = -H * 0.44; porta.add(mold2);
    porta.rotation.y = -1.9; g.add(porta);
    const prato = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.012, 32), mats.vidro); prato.position.set(-W * 0.12, 0.05, 0.02); g.add(prato);
    g.userData.prato = prato;
    return g;
  }, [mats]);
  const canecaP = useMemo(() => fazCaneca(0.05, 0.11, mats), [mats]);          // caneca de brinquedo (no micro-ondas / banquinho)
  const banco = useMemo(() => {
    const g = new THREE.Group();
    const tampo = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.12, 0.04, 24), mats.madeira); tampo.position.y = 0.5; g.add(tampo);
    [0, 1, 2].forEach((i) => { const a = (i / 3) * Math.PI * 2; const p = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.02, 0.5, 8), mats.madeira); p.position.set(Math.cos(a) * 0.08, 0.25, Math.sin(a) * 0.08); g.add(p); });
    return g;
  }, [mats]);
  const colher = useMemo(() => {
    const g = new THREE.Group();                // ponta (concha) na origem, cabo pra cima (+y)
    const cabo = new THREE.Mesh(new THREE.CylinderGeometry(0.006, 0.008, 0.2, 8), mats.inox); cabo.position.y = 0.11; g.add(cabo);
    const concha = new THREE.Mesh(new THREE.SphereGeometry(0.018, 12, 8), mats.inox); concha.scale.set(1, 0.4, 1.5); g.add(concha);
    return g;
  }, [mats]);
  // corte grande da caneca (meia caneca, parede de dentro virada pra câmera): r 0.6, h 1.2
  const corte = useMemo(() => {
    const g = new THREE.Group();
    const R = 0.6, H = 1.2;
    const parede = new THREE.Mesh(new THREE.CylinderGeometry(R, R * 0.92, H, 40, 1, true, Math.PI / 2, Math.PI), mats.corte); parede.position.y = H / 2; g.add(parede);
    const fora = new THREE.Mesh(new THREE.CylinderGeometry(R + 0.06, R * 0.92 + 0.06, H, 40, 1, true, Math.PI / 2, Math.PI), mats.ceramica); fora.position.y = H / 2; g.add(fora);
    const fundo = new THREE.Mesh(new THREE.CircleGeometry(R * 0.92, 40, Math.PI / 2, Math.PI), mats.corte); fundo.rotation.x = -Math.PI / 2; fundo.position.y = 0.005; g.add(fundo);
    const agua = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.985, R * 0.92 * 0.99, H * 0.85, 40, 1, false, Math.PI / 2, Math.PI), mats.aguaVol); agua.position.y = H * 0.85 / 2; g.add(agua);
    const topo = new THREE.Mesh(new THREE.CircleGeometry(R * 0.985, 40, Math.PI / 2, Math.PI), mats.agua); topo.rotation.x = -Math.PI / 2; topo.position.y = H * 0.85; g.add(topo);
    // borda do corte (espessura da cerâmica)
    [-1, 1].forEach((s) => { const b = new THREE.Mesh(new THREE.BoxGeometry(0.07, H, 0.02), mats.ceramica); b.position.set(s * (R + 0.03), H / 2, 0); g.add(b); });
    const alcaG = new THREE.Mesh(new THREE.TorusGeometry(0.32, 0.06, 10, 24, Math.PI), mats.ceramica); alcaG.rotation.z = -Math.PI / 2; alcaG.position.set(R + 0.06, H * 0.55, -0.15); g.add(alcaG);
    const risco = new THREE.Group();          // o arranhão na parede de dentro, de frente pra câmera
    for (let i = 0; i < 4; i++) { const r = new THREE.Mesh(new THREE.BoxGeometry(0.16 - i * 0.02, 0.012, 0.01), mats.risco); r.position.set(i * 0.015, i * 0.025, 0); r.rotation.z = 0.35 + i * 0.05; risco.add(r); }
    risco.position.set(-0.05, 0.4, -R * 0.96 + 0.005); g.add(risco);
    g.userData.risco = risco;
    return g;
  }, [mats]);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);

  // ---- estado do quadro ---------------------------------------------------------------------------------------------
  let cam = V(0.4, 1.0, 1.8), alvo = V(0, 0.6, -0.4), fov = 44;
  let pPos: THREE.Vector3 | null = V(-0.75, ALT / 2, -0.05), pRotY = 0.5;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
  let modo: 'cozinha' | 'corte' = 'cozinha';
  let temp = -1, giro = 0, noMicro = true, noBanco = false, mostraColher = false, mostraPalito = false, palitoY = 0, calmas = 0, colherY = 0.3, jorro = 0, tremor = 0, bolhasCorte = 0, riscoVis = true, nascem = 0, vapor = 0.3;
  const baloes: Balao[] = [];
  let circulo: {w: THREE.Vector3; f0: number} | null = null;
  const MW = V(0.35, BALCAO, -0.42);                          // micro-ondas no balcão
  const BANCO = V(0.1, 0, 0.35);                              // banquinho com a caneca (fase vulcão)
  if (fase === 'gira') giro = Math.min(f, c2) * 0.06;                   // em c2 o prato para (o micro-ondas apita)
  const caneca = V(MW.x - 0.72 * 0.12 + Math.cos(giro) * 0.06, MW.y + 0.056, MW.z + 0.02 + Math.sin(giro) * 0.06);

  if (fase === 'gira') {
    const tb = e('b0', Math.round(dur * 0.8));
    if (f < c2) {
      // A: a caneca girando no micro-ondas aceso; ele olha do lado; o termômetro sobe até 100
      temp = interpolate(f, [0, c2], [22, 100], cl);
      pPos = V(-0.85, ALT / 2, -0.25); pRotY = 0.9;
      pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, -0.12], 'Head': [0.2, 0.35, 0]};
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(0.42 - k * 0.04, 0.86 - k * 0.04, 1.45 - k * 0.4); alvo = V(0.34, 0.62, -0.42); fov = 42 - k * 4;
    } else {
      // B: close na água parada, sem bolha nenhuma, passando de 100
      temp = interpolate(f, [c2, dur], [100, 106], cl);
      pPos = null; vapor = 0.6;
      if (f >= tb) baloes.push({txt: 'SEM BOLHA', f0: tb, w: V(caneca.x + 0.02, caneca.y + 0.2, caneca.z), cor: 'a', tam: 1.0});
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(caneca.x + 0.05, caneca.y + 0.24 - k * 0.03, caneca.z + 0.26 - k * 0.06); alvo = V(caneca.x, caneca.y + 0.08, caneca.z - 0.02); fov = 46;
    }
  } else if (fase === 'arranhao') {
    modo = 'corte'; pPos = null;
    const tb = e('b0', Math.round(dur * 0.3)), tl = e('b1', Math.round(dur * 0.85));
    if (f < c2) {
      // A: corte da caneca: o arranhão na parede; em "arranhão" nascem bolhinhas dele
      riscoVis = true; bolhasCorte = interpolate(f, [tb - 4, tb + 6], [0, 1], cl);
      if (f >= tb) circulo = {w: V(CX - 0.02, 0.43, -0.56), f0: tb};
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(CX + 0.2 - k * 0.15, 1.25 - k * 0.45, 3.5 - k * 1.5); alvo = V(CX - 0.02 * k, 0.6 - k * 0.12, -0.25 - k * 0.15); fov = 44;
    } else {
      // B: a caneca lisa: nenhuma bolha; em "lisa" círculo na parede e balão LISA
      riscoVis = false; bolhasCorte = 0;
      if (f >= tl) { circulo = {w: V(CX - 0.02, 0.45, -0.56), f0: tl}; baloes.push({txt: 'LISA', f0: tl, w: V(CX + 0.25, 1.1, -0.4), cor: 'v', tam: 1.1}); }
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(CX - 0.15 + k * 0.1, 1.0, 3.2 - k * 0.5); alvo = V(CX, 0.6, -0.25); fov = 44;
    }
  } else if (fase === 'vulcao') {
    noMicro = false; noBanco = true; mostraColher = true; vapor = 0.4;
    const tm = e('b0', Math.round(dur * 0.25)), tv = e('b1', Math.round(dur * 0.75));
    const can = V(BANCO.x, 0.52, BANCO.z);
    if (f < c2) {
      // A: a colher desce na caneca; encosta na água em "mexer"
      pPos = null;   // close só na caneca: o cabeção chibi tapava tudo (testes 13/12)
      colherY = interpolate(f, [0, tm], [0.22, 0.04], {...cl, easing: Easing.out(Easing.quad)});
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(can.x - 0.1 + k * 0.03, can.y + 0.33 - k * 0.03, can.z + 0.42 - k * 0.08); alvo = V(can.x, can.y + 0.07, can.z); fov = 48;   // de cima: a água parada aparece dentro
    } else {
      // B: nasce tudo de uma vez: jorro, ele pula pra trás com os braços pra cima
      jorro = interpolate(f, [c2, c2 + 6, tv + 10, dur], [0, 1, 0.85, 0.5], cl);
      nascem = interpolate(f, [c2 - 2, c2 + 3], [0, 1], cl);
      colherY = 0.04 + jorro * 0.12;
      tremor = jorro * 0.012;
      const recua = interpolate(f, [c2, c2 + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.5))});
      pPos = V(BANCO.x + 0.7 + recua * 0.25, ALT / 2 + recua * 0.06 * Math.max(0, Math.sin((f - c2) * 0.35)), BANCO.z - 0.25 - recua * 0.1); pRotY = -0.5 + recua * 0.3;
      pose = {'RightArm': [-1.6, 0.2, -0.4], 'LeftArm': [-1.6, -0.2, 0.4], 'Head': [-0.25, 0, 0], 'Spine': [-0.15, 0, 0]};
      if (f >= tv) baloes.push({txt: 'VULCÃO!', f0: tv, w: V(can.x + 0.05, can.y + 1.05, can.z), cor: 'v', tam: 1.2});
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(can.x + 0.25 + k * 0.05, 1.0, can.z + 3.2 - k * 0.25); alvo = V(can.x + 0.55, 0.78, can.z - 0.15); fov = 52;   // aberto: o jorro e ele pulando, o cabeção na beira
    }
  } else if (fase === 'palito') {
    // o truque: o palito de madeira cai na caneca (b0); bolhinhas calmas sobem pelo palito; ele de joinha, balão DE BOA
    noMicro = false; noBanco = true; mostraPalito = true; vapor = 0.5;
    const tp = e('b0', Math.round(dur * 0.45));
    const can = V(BANCO.x, 0.52, BANCO.z);
    palitoY = interpolate(f, [tp - 8, tp], [0.25, 0], {...cl, easing: Easing.in(Easing.quad)});
    calmas = interpolate(f, [tp, tp + 8], [0, 1], cl);
    pPos = null;   // close só na caneca (o cabeção tapava)
    if (f >= tp) baloes.push({txt: 'DE BOA', f0: tp, w: V(can.x, can.y + 0.24, can.z), cor: 'g', tam: 1.1});
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(can.x - 0.1 + k * 0.03, can.y + 0.22, can.z + 0.5 - k * 0.08); alvo = V(can.x, can.y + 0.1, can.z); fov = 48;
  }

  // ---- aplica ------------------------------------------------------------------------------------------------------
  const canPos = noBanco ? V(BANCO.x, 0.52, BANCO.z) : caneca;
  if (pers) posar(pers, pose);
  if (corpo && pPos) { corpo.position.copy(pPos); corpo.rotation.set(0, pRotY, 0); corpo.updateMatrixWorld(true); }
  (microondas.userData.prato as THREE.Mesh).rotation.y = giro;
  canecaP.g.position.copy(canPos);
  canecaP.g.rotation.y = noMicro ? giro : 0.6;
  (corte.userData.risco as THREE.Group).visible = riscoVis;
  if (tremor) { cam = cam.clone().add(V(Math.sin(f * 2.3) * tremor, Math.cos(f * 1.9) * tremor, 0)); }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.01, 300);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;
  const cp = canecaP.g.position;

  return (
    <div style={{position: 'absolute', inset: 0, background: modo === 'corte' ? 'radial-gradient(circle at 50% 45%, #2c4a63 0%, #0e1b26 100%)' : '#cfd8d3'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 44, position: [1, 1, 2], near: 0.01, far: 300}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#5a4a3a', 1.0]} />
        <directionalLight position={[2, 4, 3]} intensity={1.6} color="#fff3e0" />
        {modo === 'cozinha' && noMicro && <pointLight position={[MW.x - 0.08, MW.y + 0.3, MW.z + 0.05]} intensity={1.4} distance={1.2} color="#ffcf6a" />}
        {modo === 'corte' && <pointLight position={[CX + 0.6, 1.6, 1.2]} intensity={6} distance={6} color="#ffffff" />}

        {/* ---- COZINHA ---- */}
        {modo === 'cozinha' && <primitive object={cozinha} />}
        {modo === 'cozinha' && noMicro && <primitive object={microondas} position={MW} />}
        {modo === 'cozinha' && noBanco && <primitive object={banco} position={BANCO} />}
        {modo === 'cozinha' && <primitive object={canecaP.g} />}
        {modo === 'cozinha' && mostraColher && <primitive object={colher} position={[cp.x + 0.015, cp.y + 0.11 * 0.85 + colherY - 0.04, cp.z + 0.01]} rotation={[0.15, 0, -0.35]} />}
        {modo === 'cozinha' && mostraPalito && (
          <group position={[cp.x - 0.01, cp.y + 0.03 + palitoY, cp.z]} rotation={[0.1, 0, 0.28]}>
            <mesh position={[0, 0.09, 0]} material={mats.madeira}><cylinderGeometry args={[0.005, 0.005, 0.18, 8]} /></mesh>
          </group>
        )}
        {modo === 'cozinha' && calmas > 0 && Array.from({length: 10}, (_, i) => {
          const t = ((f * 0.03 + random(`pc${i}`)) % 1);
          return <mesh key={`pc${i}`} position={[cp.x - 0.01 + t * 0.012 + (random(`pq${i}`) - 0.5) * 0.02, cp.y + 0.04 + t * 0.054, cp.z + (random(`pz${i}`) - 0.5) * 0.02]} material={mats.bolha}><sphereGeometry args={[0.004 * calmas, 6, 5]} /></mesh>;
        })}
        {/* vapor fraquinho (água quente parada) */}
        {modo === 'cozinha' && Array.from({length: 8}, (_, i) => {
          const t = ((f * 0.01 + random(`vp${i}`)) % 1);
          return <mesh key={i} position={[cp.x + (random(`vx${i}`) - 0.5) * 0.05 + t * 0.03, cp.y + 0.11 + t * 0.25, cp.z + (random(`vz${i}`) - 0.5) * 0.05]} material={mats.vapor} scale={vapor * (0.5 + t)}><sphereGeometry args={[0.016, 8, 6]} /></mesh>;
        })}
        {/* o jorro: coluna de água + gotas em arco + bolhas estourando na boca */}
        {modo === 'cozinha' && jorro > 0 && (
          <group position={[cp.x, cp.y + 0.1, cp.z]}>
            <mesh position={[0, 0.4 * jorro, 0]} material={mats.agua}><cylinderGeometry args={[0.025, 0.05, 0.8 * jorro, 14, 1, true]} /></mesh>
            {Array.from({length: 60}, (_, i) => {
              const t = ((f * 0.045 + random(`jg${i}`)) % 1);
              const a = random(`ja${i}`) * Math.PI * 2, v = 0.2 + random(`jv${i}`) * 0.35;
              return <mesh key={i} position={[Math.cos(a) * v * t, (1.6 * t - 1.5 * t * t) * 1.0 * jorro, Math.sin(a) * v * t]} material={i % 3 ? mats.agua : mats.espuma}><sphereGeometry args={[0.012 + random(`js${i}`) * 0.014, 8, 6]} /></mesh>;
            })}
            {Array.from({length: 14}, (_, i) => <mesh key={`b${i}`} position={[(random(`jb${i}`) - 0.5) * 0.07, 0.005 + random(`jy${i}`) * 0.02 * nascem, (random(`jz${i}`) - 0.5) * 0.07]} material={mats.espuma}><sphereGeometry args={[0.012 * nascem + 0.001, 8, 6]} /></mesh>)}
            <mesh position={[0, -0.1 - 0.4, 0.04]} rotation={[-Math.PI / 2, 0, 0]} material={mats.agua}><circleGeometry args={[0.22 * jorro, 24]} /></mesh>
          </group>
        )}
        {corpo && pPos && modo === 'cozinha' && <primitive object={corpo} />}

        {/* ---- CORTE DA CANECA ---- */}
        {modo === 'corte' && <primitive object={corte} position={[CX, 0, 0]} />}
        {modo === 'corte' && bolhasCorte > 0 && Array.from({length: 18}, (_, i) => {
          const t = ((f * 0.025 + random(`cb${i}`)) % 1);
          const s = (0.012 + t * 0.03) * bolhasCorte;
          return <mesh key={i} position={[CX - 0.05 + (random(`cx${i}`) - 0.5) * 0.12 + t * 0.06, 0.42 + t * 0.6, -0.5 + t * 0.12]} material={mats.bolha}><sphereGeometry args={[s, 10, 8]} /></mesh>;
        })}
      </ThreeCanvas>
      {/* termômetro na tela (gira) */}
      {temp >= 0 && (() => {
        const x = width * 0.8, y0 = height * 0.62, alt = height * 0.3, frac = Math.min(1, (temp - 20) / 90);
        const passou = temp >= 100;
        const pul = passou ? 1 + 0.06 * Math.sin(f * 0.6) : 1;
        return (
          <svg width={width} height={height} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
            <rect x={x - 26} y={y0 - alt} width={52} height={alt} rx={26} fill="#ffffff" stroke="#111" strokeWidth={8} />
            <rect x={x - 12} y={y0 - alt * frac} width={24} height={alt * frac} fill="#e8231b" />
            <circle cx={x} cy={y0 + 30} r={46} fill="#e8231b" stroke="#111" strokeWidth={8} />
            <line x1={x - 44} x2={x + 44} y1={y0 - alt * (80 / 90)} y2={y0 - alt * (80 / 90)} stroke="#111" strokeWidth={6} />
            <text x={x - 60} y={y0 - alt * (80 / 90) + 14} textAnchor="end" fontFamily="Anton, Impact, sans-serif" fontSize={44} fill="#111" stroke="#fff" strokeWidth={8} paintOrder="stroke">100</text>
            <text x={x} y={y0 - alt - 40} textAnchor="middle" fontFamily="Anton, Impact, sans-serif" fontSize={96 * pul} fill={passou ? '#ff2d2d' : '#ffffff'} stroke="#111" strokeWidth={14} paintOrder="stroke">{`${Math.round(temp)}°C`}</text>
          </svg>
        );
      })()}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {circulo && f >= circulo.f0 && (() => {
        const [px, py] = projeta(circulo.w);
        const t = f - circulo.f0;
        const s = interpolate(t, [0, 6, 10], [1.6, 0.92, 1], cl);
        const op = interpolate(t, [0, 4, 40, 50], [0, 1, 1, 0], cl);
        return (
          <svg width={width} height={height} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
            <circle cx={px * width} cy={py * height} r={120 * s} fill="none" stroke="#ff2d2d" strokeWidth={14} opacity={op} />
          </svg>
        );
      })()}
      <Cinema />
    </div>
  );
};
