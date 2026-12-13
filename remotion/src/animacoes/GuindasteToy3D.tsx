import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useModelo, useTexturas, rep} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd043 — O guindaste de torre que cresce sozinho. Estilo BRINQUEDO (padrão vd027/vd033) com o mapa de direção de 13/12
// (projetos/vd043_guindaste/direcao.md): guindaste amarelo, GAIOLA azul, MACACO vermelho, seção nova com contorno verde-limão,
// operador = personagem do canal de capacete de obra tomando cafezinho, prédio em obra ao lado (régua de altura), cidade de
// brinquedo lá embaixo na neblina, placa "VIITU SHORTS" na contralança (aparece legível só na fase balanca).
// Fases (uma por cena 3D; cada uma tem 2 planos, o corte é o evento c2):
//   macaco   · 3a sobe pelo mastro até a gaiola (acende em b0) · 3b lateral: o macaco estica (b1) e a cabeça sobe, abre o vão
//   encaixa  · 4a atrás da cabine olhando a lança pra baixo: a seção sobe pendurada (b0) · 4b perfil no vão: desliza e encaixa (b1)
//   tomba    · 5a de baixo, close no macaco: círculo em "solto" (b0) · 5b o carrinho corre (b1) e a cabeça pende até "tomba" (b2)
//   balanca  · 6a o peso desce (b0) e a cabeça volta ao prumo balançando · 6b frontal afastando: balança de feira nivela (b1)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);

const SH = 1.0;                // altura de uma seção da torre
const W = 0.7;                 // largura do mastro
const ROT = 0.6;               // giro da parte de cima: a lança vem em diagonal para a câmera, apontando pra ESQUERDA da tela
const CHAO = -40;
const AMARELO = '#ffc61a', AZUL = '#2f6bff', VERMELHO = '#e8402f', LIMAO = '#4fe01f';

// ---- construção imperativa (uma vez) -------------------------------------------------------------------------------
const UNIT = new THREE.CylinderGeometry(1, 1, 1, 6);
const CUBO = new THREE.BoxGeometry(1, 1, 1);
const barra = (g: THREE.Object3D, a: THREE.Vector3, b: THREE.Vector3, r: number, mat: THREE.Material) => {
  const m = new THREE.Mesh(UNIT, mat);
  const d = b.clone().sub(a);
  m.scale.set(r, d.length(), r);
  m.position.copy(a).add(b).multiplyScalar(0.5);
  m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize());
  g.add(m);
  return m;
};
const caixa = (g: THREE.Object3D, p: [number, number, number], s: [number, number, number], mat: THREE.Material) => {
  const m = new THREE.Mesh(CUBO, mat);
  m.position.set(...p); m.scale.set(...s); g.add(m);
  return m;
};
// treliça vertical (mastro/gaiola): 4 montantes, travessas a cada "passo" e diagonais em zigue-zague nas faces pedidas
const trelica = (h: number, w: number, passo: number, r: number, mat: THREE.Material, faces = [0, 1, 2, 3]) => {
  const g = new THREE.Group();
  const c = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, z]) => [x * w / 2, z * w / 2]);
  c.forEach(([x, z]) => barra(g, V(x, 0, z), V(x, h, z), r * 1.6, mat));
  const n = Math.max(1, Math.round(h / passo));
  for (let i = 0; i <= n; i++) {
    const y = (i / n) * h;
    for (let k = 0; k < 4; k++) { const [x0, z0] = c[k], [x1, z1] = c[(k + 1) % 4]; barra(g, V(x0, y, z0), V(x1, y, z1), r, mat); }
  }
  for (let i = 0; i < n; i++) {
    const y0 = (i / n) * h, y1 = ((i + 1) / n) * h;
    faces.forEach((k) => {
      const [x0, z0] = c[k], [x1, z1] = c[(k + 1) % 4];
      if (i % 2) barra(g, V(x0, y0, z0), V(x1, y1, z1), r, mat); else barra(g, V(x1, y0, z1), V(x0, y1, z0), r, mat);
    });
  }
  return g;
};
// lança triangular ao longo de x (de x0 a x1), banzo de baixo em y=0 (z=±l), de cima em y=a
const lanca = (x0: number, x1: number, l: number, a: number, r: number, mat: THREE.Material) => {
  const g = new THREE.Group();
  const n = Math.round(Math.abs(x1 - x0) / 0.45);
  const xs = Array.from({length: n + 1}, (_, i) => x0 + (x1 - x0) * (i / n));
  barra(g, V(x0, 0, -l), V(x1, 0, -l), r * 1.5, mat); barra(g, V(x0, 0, l), V(x1, 0, l), r * 1.5, mat);
  barra(g, V(x0, a, 0), V(x1 + (x1 > x0 ? -0.3 : 0.3), a * 0.6, 0), r * 1.5, mat);
  xs.forEach((x, i) => {
    const t = Math.abs(x - x0) / Math.abs(x1 - x0), ay = a * (1 - 0.4 * t);
    barra(g, V(x, 0, -l), V(x, 0, l), r, mat);
    barra(g, V(x, 0, -l), V(x, ay, 0), r, mat); barra(g, V(x, 0, l), V(x, ay, 0), r, mat);
    if (i < n) { const xn = xs[i + 1]; barra(g, V(x, 0, l), V(xn, 0, -l), r, mat); }
  });
  return g;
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

// câmera com fov e inclinação (roll), igual à usada no projeta()
const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number; roll: number}> = ({pos, alvo, fov, roll}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

const Nuvem: React.FC<{p: [number, number, number]; s: number}> = ({p, s}) => (
  <group position={p} scale={s}>
    {[[0, 0, 0, 5], [5, -0.6, 0.5, 4], [-5, -0.8, 0, 3.6], [2.4, 1.8, 0, 3.4], [-2.4, 1.5, 0.4, 3.2]].map(([a, b, c, r], i) => (
      <mesh key={i} position={[a, b, c]}><icosahedronGeometry args={[r, 1]} /><meshBasicMaterial color="#fff6ea" /></mesh>
    ))}
  </group>
);

export const GuindasteToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'dirt_floor_diff', 'concrete_floor_02_diff']);
  const pers = usePersonagem('pers_chibi.glb', 0.78, true, 'operario');
  const mPredio = useModelo('toy_building.glb');
  const mCasa = useModelo('toy_house.glb');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.45));
  const sh = Math.sin(f * 0.25);

  // ---- materiais e peças fixas -------------------------------------------------------------------------------------
  const mats = useMemo(() => ({
    am: new THREE.MeshStandardMaterial({color: AMARELO, roughness: 0.5, flatShading: true}),
    az: new THREE.MeshStandardMaterial({color: AZUL, roughness: 0.5, emissive: AZUL, emissiveIntensity: 0}),
    vm: new THREE.MeshStandardMaterial({color: VERMELHO, roughness: 0.45, emissive: VERMELHO, emissiveIntensity: 0}),
    li: new THREE.MeshStandardMaterial({color: LIMAO, roughness: 0.5, emissive: LIMAO, emissiveIntensity: 0.35}),
    cromo: new THREE.MeshStandardMaterial({color: '#e9eef5', roughness: 0.15, metalness: 0.9}),
    cinza: new THREE.MeshStandardMaterial({color: '#8b8f96', roughness: 0.7}),
    conc: new THREE.MeshStandardMaterial({color: '#bdb7ad', roughness: 0.95}),
    laje: new THREE.MeshStandardMaterial({color: '#d9d4cc', roughness: 0.9}),
    branco: new THREE.MeshStandardMaterial({color: '#f4f4f0', roughness: 0.6}),
    vidro: new THREE.MeshStandardMaterial({color: '#7fc4ff', roughness: 0.05, metalness: 0.2, transparent: true, opacity: 0.16}),
    preto: new THREE.MeshStandardMaterial({color: '#1d1d1f', roughness: 0.6}),
    laranja: new THREE.MeshStandardMaterial({color: '#ff8a3d', roughness: 0.8, transparent: true, opacity: 0.85, side: THREE.DoubleSide}),
    ferro: new THREE.MeshStandardMaterial({color: '#c0392b', roughness: 0.6}),
    zebra: new THREE.MeshStandardMaterial({color: '#ffd23f', roughness: 0.7}),
  }), []);

  const mastro = useMemo(() => {
    const g = new THREE.Group();
    for (let i = 1; i <= 18; i++) { const s = trelica(SH, W, SH, 0.022, mats.am, [0, 1, 2, 3]); s.position.y = -i * SH; g.add(s); }
    barra(g, V(0, CHAO, 0), V(0, -18 * SH, 0), 0.32, mats.am);              // o resto do mastro, lá embaixo (some na neblina)
    return g;
  }, [mats]);
  const gaiola = useMemo(() => {
    const g = trelica(3.2, W + 0.34, 0.8, 0.03, mats.az, [0, 1, 3]);         // face da frente (+z) aberta: o vão aparece
    g.position.y = -2.1;
    // trilho de entrada da seção (sai pela frente) + plataforma com guarda-corpo
    const t = new THREE.Group();
    [-0.32, 0.32].forEach((x) => barra(t, V(x, 0, 0.35), V(x, 0, 2.0), 0.035, mats.az));
    caixa(t, [0, -0.05, 1.2], [0.9, 0.04, 1.6], mats.cinza);
    [-0.45, 0.45].forEach((x) => { barra(t, V(x, 0, 0.5), V(x, 0.45, 0.5), 0.015, mats.az); barra(t, V(x, 0, 2.0), V(x, 0.45, 2.0), 0.015, mats.az); barra(t, V(x, 0.45, 0.5), V(x, 0.45, 2.0), 0.015, mats.az); });
    t.position.y = 2.1 - 0.02;                                               // trilho na altura do vão (topo do mastro = 0)
    g.add(t);
    return g;
  }, [mats]);
  const secao = useMemo(() => trelica(SH, W, SH, 0.022, mats.li), [mats]);
  const cabeca = useMemo(() => {
    // parte de cima (giro ROT aplicado por fora): mesa giratória, cabine, torre de cima, lança, contralança, tirantes
    const g = new THREE.Group();
    caixa(g, [0, 0.07, 0], [W + 0.4, 0.14, W + 0.4], mats.am);
    const mesa = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.18, 24), mats.cinza); mesa.position.y = 0.23; g.add(mesa);
    caixa(g, [0, 0.4, 0], [W + 0.3, 0.16, W + 0.3], mats.am);
    // torre de cima (pirâmide) até o pico
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([x, z]) => barra(g, V(x * 0.3, 0.48, z * 0.3), V(0, 2.2, 0), 0.03, mats.am));
    // cabine (frente = +z), vidro grande na frente e nos lados
    const cab = new THREE.Group();
    caixa(cab, [0, 0.0, 0], [0.82, 0.06, 0.78], mats.branco);                 // piso
    caixa(cab, [0, 0.98, 0], [0.86, 0.08, 0.82], mats.branco);                // teto
    caixa(cab, [0, 0.14, 0.39], [0.82, 0.24, 0.03], mats.branco);             // painel de baixo da frente (baixo: o rosto aparece)
    caixa(cab, [0, 0.27, -0.39], [0.82, 0.96, 0.03], mats.branco).position.y = 0.49;
    caixa(cab, [0, 0.6, 0.4], [0.8, 0.72, 0.02], mats.vidro);
    [-0.41, 0.41].forEach((x) => { caixa(cab, [x, 0.14, 0], [0.03, 0.24, 0.78], mats.branco); caixa(cab, [x, 0.6, 0], [0.02, 0.72, 0.76], mats.vidro); });
    [[-0.4, 0.4], [0.4, 0.4], [-0.4, -0.38], [0.4, -0.38]].forEach(([x, z]) => caixa(cab, [x, 0.5, z], [0.05, 1.0, 0.05], mats.branco));
    cab.position.set(0.05, 0.5, 0.78);
    cab.name = 'cabine';
    g.add(cab);
    // lança para −x e contralança para +x, na altura da mesa
    const l = lanca(-0.4, -7.2, 0.24, 0.5, 0.018, mats.am); l.position.y = 0.55; g.add(l);
    const cl2 = lanca(0.4, 3.0, 0.3, 0.25, 0.018, mats.am); cl2.position.y = 0.55; g.add(cl2);
    caixa(g, [1.75, 0.56, 0], [2.6, 0.03, 0.62], mats.cinza);                 // passarela da contralança
    [-0.33, 0.33].forEach((z) => { barra(g, V(0.5, 0.56, z), V(0.5, 0.95, z), 0.012, mats.am); barra(g, V(3.0, 0.56, z), V(3.0, 0.95, z), 0.012, mats.am); barra(g, V(0.5, 0.95, z), V(3.0, 0.95, z), 0.012, mats.am); });
    // contrapesos de concreto pendurados na ponta
    [2.25, 2.55, 2.85].forEach((x) => caixa(g, [x, 0.2, 0], [0.26, 0.9, 0.56], mats.conc));
    // tirantes do pico para a lança e a contralança
    barra(g, V(0, 2.2, 0), V(-4.6, 0.95, 0), 0.014, mats.preto); barra(g, V(0, 2.2, 0), V(-7.0, 0.85, 0), 0.012, mats.preto);
    barra(g, V(0, 2.2, 0), V(2.8, 0.8, 0), 0.014, mats.preto);
    return g;
  }, [mats]);
  const placa = useMemo(() => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1.9, 0.48), new THREE.MeshBasicMaterial({map: placaTex(), toneMapped: false}));
    return m;
  }, []);
  const predio = useMemo(() => {
    const g = new THREE.Group();
    const topo = -2.5, passo = 1.25;
    for (let y = CHAO; y <= topo + 0.01; y += passo) {
      caixa(g, [0, y, 0], [4.4, 0.16, 3.6], mats.laje);
      if (y < topo - 0.1) [[-2, -1.6], [2, -1.6], [2, 1.6], [-2, 1.6], [0, 1.6], [0, -1.6]].forEach(([x, z]) => caixa(g, [x, y + passo / 2, z], [0.16, passo, 0.16], mats.laje));
    }
    // último andar: só pilares com ferros de espera vermelhos + tela laranja numa face
    [[-2, -1.6], [2, -1.6], [2, 1.6], [-2, 1.6], [0, 1.6], [0, -1.6]].forEach(([x, z]) => {
      caixa(g, [x, topo + 0.35, z], [0.16, 0.7, 0.16], mats.laje);
      [-0.05, 0.05].forEach((d) => barra(g, V(x + d, topo + 0.7, z + d), V(x + d, topo + 1.15, z + d), 0.012, mats.ferro));
    });
    const tela = new THREE.Mesh(new THREE.PlaneGeometry(4.4, passo * 3), mats.laranja);
    tela.position.set(0, topo - passo * 1.5, 1.82); g.add(tela);
    g.position.set(3.0, 0, -2.6);
    return g;
  }, [mats]);
  const cidade = useMemo(() => {
    const g = new THREE.Group();
    const lista: [number, number, number, number, number][] = [];
    for (let i = 0; i < 46; i++) {
      const a = i * 2.39996, r = 14 + ((i * 37) % 60);
      lista.push([Math.cos(a) * r, Math.sin(a) * r - 10, 0.25 + ((i * 13) % 7) * 0.08, i % 3, a]);
    }
    // quarteirões perto do pé do guindaste (vistos de cima no 4a); a rua passa embaixo do gancho
    [[-7, -3], [-7.5, 5.5], [2.5, 7], [-1.5, -7.5], [7.5, 4], [-11, 1], [6, -9], [-4, 10]].forEach(([x, z], i) =>
      lista.push([x, z, 0.3 + (i % 3) * 0.08, i % 2 ? 1 : 2, i * 1.3]));
    if (mPredio && mCasa) lista.forEach(([x, z, s, k, a]) => {
      const m = (k === 0 ? mCasa : mPredio).clone(true);
      const t = (m.userData.tamanho as THREE.Vector3) ?? V(1, 1, 1);
      const esc = (k === 0 ? 4 : 9) * s / Math.max(t.x, t.y, t.z);
      m.scale.setScalar(esc); m.position.set(x, CHAO + (t.y * esc) / 2, z); m.rotation.y = a;
      g.add(m);
    });
    return g;
  }, [mPredio, mCasa]);
  // xícara de café presa na mão direita do operador (some no tomba: ele larga tudo)
  const xicara = useMemo(() => {
    if (!pers) return null;
    const mao = pers.ossos.find((o) => o.name.startsWith('RightHand') && !o.name.includes('Dummy'));
    if (!mao) return null;
    pers.cena.updateMatrixWorld(true);
    const x = new THREE.Group();
    const corpo = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.06, 0.14, 16), new THREE.MeshStandardMaterial({color: '#ffffff', roughness: 0.4}));
    x.add(corpo);
    const cafe = new THREE.Mesh(new THREE.CircleGeometry(0.068, 16), new THREE.MeshStandardMaterial({color: '#4a2a12'}));
    cafe.rotation.x = -Math.PI / 2; cafe.position.y = 0.066; x.add(cafe);
    const asa = new THREE.Mesh(new THREE.TorusGeometry(0.04, 0.012, 6, 12), corpo.material);
    asa.position.x = 0.08; x.add(asa);
    const p = mao.getWorldPosition(new THREE.Vector3());
    x.position.copy(p).add(V(0.0, 0.05, 0.05));
    x.updateMatrix();
    mao.updateWorldMatrix(true, false);
    const local = mao.matrixWorld.clone().invert().multiply(x.matrix);
    local.decompose(x.position, x.quaternion, x.scale);
    mao.add(x);
    return x;
  }, [pers]);

  // ---- estado por fase ---------------------------------------------------------------------------------------------
  let lift = 0;             // quanto a cabeça subiu (0 → SH)
  let tilt = 0;             // inclinação da cabeça para o lado da lança (rad)
  let tx = -3.0;            // carrinho na lança (x local)
  let ganchoY = -1.5;       // gancho abaixo da lança (y local da cabeça)
  let secPos: THREE.Vector3 | null = null; let secRot = 0; let secCor = 1; // seção nova
  let carga: 'nada' | 'balde' | 'peso' = 'nada';
  let cam = V(4, 0.5, 6), alvo = V(0, 0.4, 0), fov = 40, roll = 0;
  let luz = 1; let fria = 0;
  const gole = Math.max(0, Math.sin(f * 0.13));        // o operador dá goles no cafezinho (vivo mesmo com a câmera parada)
  let pose: Pose = {'RightArm': [-1.3 - gole * 0.45, 0.3, -0.35], 'RightForeArm': [-0.9 - gole * 0.6, 0, 0], 'LeftArm': [-0.15, 0, 0.12], 'Head': [0.05 - gole * 0.18, 0, 0]};
  let persRot = 0.25;
  let mostraXic = true;
  const baloes: Balao[] = [];
  let circulo: {w: THREE.Vector3; f0: number} | null = null;
  let gaiolaBrilho = 0, macacoBrilho = 0, tremor = 0;
  let mostraPlaca = false;
  let balancaAng = 0;
  let poeira = -1;

  if (fase === 'macaco') {
    const tb = e('b1', Math.round(dur * 0.6));
    lift = interpolate(f, [tb, tb + 36], [0, SH], suave);
    gaiolaBrilho = interpolate(f, [e('b0', 10), e('b0', 10) + 6, e('b0', 10) + 30], [0, 0.55, 0.25], cl) * (f > e('b0', 10) + 30 ? 1 + 0.4 * Math.sin(f * 0.35) : 1);
    macacoBrilho = interpolate(f, [tb - 4, tb + 6, tb + 36, tb + 50], [0, 0.6, 0.6, 0.15], cl);
    if (f < c2) {
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(3.6 - k * 0.6, -6.5 + k * 5.6, 5.2 - k * 0.6); alvo = V(0, -2.6 + k * 2.4, 0.2); fov = 42;
    } else {
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(2.9 - k * 0.3, 1.3 + lift * 0.75, 4.3 - k * 0.5); alvo = V(0.35, 0.1 + lift * 0.65, 0.35); fov = 46 - k * 5;
    }
  } else if (fase === 'encaixa') {
    lift = SH;
    const tp = e('b0', 8), te = e('b1', Math.round(dur * 0.75));
    if (f < c2) {
      // a seção sobe pendurada no gancho, balançando (pêndulo amortecido)
      const k = interpolate(f, [0, c2], [0, 1], cl);
      ganchoY = interpolate(f, [tp - 6, c2], [-9.5, -2.6], {...cl, easing: Easing.out(Easing.quad)});
      secRot = Math.sin(f * 0.18) * 0.12 * (1 - k * 0.6);
      secPos = null;                                     // a seção vai presa no gancho (desenhada no grupo da cabeça)
      const dl = V(-Math.cos(ROT), 0, Math.sin(ROT)), perp = V(Math.sin(ROT), 0, Math.cos(ROT));
      const gancho = dl.clone().multiplyScalar(-tx).add(V(0, lift + 0.55, 0));
      cam = gancho.clone().add(perp.clone().multiplyScalar(1.3)).add(dl.clone().multiplyScalar(-0.9)).add(V(0, 1.5 - k * 0.3, 0));
      alvo = gancho.clone().add(V(0, -4.2 + k * 1.6, 0)); fov = 52;
    } else {
      // 4b: a seção já está no trilho e desliza para dentro do vão; encaixa em b1
      const z = interpolate(f, [c2, te], [1.75, 0], {...cl, easing: Easing.in(Easing.quad)});
      secPos = V(0, 0, z);
      secCor = interpolate(f, [te, te + 20], [1, 0.3], cl);
      tremor = f >= te && f < te + 8 ? Math.sin(f * 3.1) * 0.03 * (1 - (f - te) / 8) : 0;
      poeira = te;
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(3.3 - k * 0.3, 1.1, 3.6 - k * 0.3); alvo = V(0.05, 0.75, 0.55); fov = 44;
      ganchoY = -1.0; tx = -2.0;
      if (f >= te) pose = {'RightArm': [-2.9, 0, -0.35], 'RightForeArm': [-0.35, 0, 0], 'LeftArm': [-0.2, 0, 0.15], 'Head': [-0.15, 0, 0]};
      if (f >= te) mostraXic = false;
    }
  } else if (fase === 'tomba') {
    lift = SH + 0.06;                                    // a cabeça está SOLTA, apoiada só no macaco
    secPos = V(0, 0, 0); secCor = 0.3;
    macacoBrilho = 0.25 + 0.35 * (0.5 + 0.5 * Math.sin(f * 0.6));
    const tb = e('b1', c2), tt = e('b2', Math.round(dur * 0.85));   // o carrinho sai no corte
    tx = interpolate(f, [tb, tt], [-2.2, -6.4], {...cl, easing: Easing.inOut(Easing.quad)});
    carga = 'balde'; ganchoY = -1.2;
    tilt = interpolate(f, [tb + 4, tt], [0, 0.13], {...cl, easing: Easing.in(Easing.quad)}) + (f > tt ? Math.sin((f - tt) * 0.5) * 0.006 * Math.exp(-(f - tt) / 12) : 0);
    luz = 0.8; fria = 1;
    circulo = {w: V(0.5, SH - 0.05, 0), f0: e('b0', 6)};
    pose = {'RightArm': [-2.5 + sh * 0.05, 0, -0.5], 'RightForeArm': [-0.9, 0, 0], 'LeftArm': [-2.5 + sh * 0.05, 0, 0.5], 'LeftForeArm': [-0.9, 0, 0]};
    mostraXic = false;
    if (f < c2) {
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(1.9 + Math.sin(f * 0.37) * 0.03, -1.6 + Math.sin(f * 0.29) * 0.03, 2.3 - k * 0.2); alvo = V(0.3, 1.0, 0); fov = 34;
    } else {
      const k = interpolate(f, [c2, c2 + 14], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
      cam = V(2.2 + k * 5.0, -0.2 + k * 3.0, 2.8 + k * 1.2); alvo = V(-2.2 * k, 1.3 - k * 0.2, 1.4 * k); fov = 40 + k * 6;
      roll = interpolate(f, [tb, tt], [0, 0.085], cl);
      if (f >= Math.min(tt - 4, tb + 4)) baloes.push({txt: 'EITA…', f0: Math.min(tt - 4, tb + 4), w: V(0.05, lift + 1.9, 0.9), cor: 'a', tam: 1.05});
    }
  } else if (fase === 'balanca') {
    lift = SH; secPos = V(0, 0, 0); secCor = 0.15;
    const tp = e('b0', 8), tbal = e('b1', Math.round(dur * 0.5));
    carga = 'peso';
    tx = -3.4;
    ganchoY = interpolate(f, [tp - 4, tp + 20], [-0.7, -1.6], {...cl, easing: Easing.out(Easing.quad)});
    const t = Math.max(0, f - (tp + 6));
    tilt = f < tp + 6 ? 0.13 : 0.13 * Math.exp(-t / 16) * Math.cos(t * 0.32);
    balancaAng = -tilt * 2.2;
    mostraPlaca = true;
    if (f >= tbal) pose = {'RightArm': [-2.3, 0.2, -0.25], 'RightForeArm': [-2.0, 0, 0], 'LeftArm': [-0.15, 0, 0.12], 'Head': [0.2, 0, 0]};
    mostraXic = f < tbal;
    if (f < c2) {
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(3.8 + k * 0.4, 2.2, 8.6 + k * 0.6); alvo = V(-1.3, 1.0, 1.2); fov = 46;
    } else {
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      const ang = 0.35 + k * 0.26, r = 9.5 + k * 2.4;
      cam = V(Math.sin(ang) * r + 0.4, 1.6 + k * 0.4, Math.cos(ang) * r); alvo = V(0.5, 0.5, 0); fov = 44;
      baloes.push({txt: 'EQUILIBRADO', f0: Math.min(tbal + 8, c2 + 2), w: V(-0.6, 3.6, 0), cor: 'g', tam: 1.0});
    }
  }
  if (pers) posar(pers, pose);
  if (xicara) xicara.visible = mostraXic;
  mats.az.emissiveIntensity = gaiolaBrilho;
  mats.vm.emissiveIntensity = macacoBrilho;
  mats.li.emissiveIntensity = 0.05 + 0.22 * secCor;
  mats.li.color.set(secCor > 0.4 ? LIMAO : AMARELO);
  cam = cam.clone().add(V(tremor, tremor * 0.6, 0));

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 400);
    c.position.copy(cam); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!mPredio && !!mCasa;

  // macaco: camisa fixa na gaiola + haste que estica até a base da cabeça
  const mx = 0.5, my0 = -1.9, my1 = -0.45;
  const topoHaste = lift;
  const dirLanca = V(-Math.cos(ROT), 0, Math.sin(ROT));
  const corCeu = fria ? 'linear-gradient(180deg,#6f9cc9 0%,#a9c6df 60%,#d9d3c4 100%)' : 'linear-gradient(180deg,#4fb0ff 0%,#bfe6ff 62%,#ffe2b0 100%)';

  return (
    <div style={{position: 'absolute', inset: 0, background: corCeu}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: [4, 0.5, 6], near: 0.05, far: 400}}>
        <Cam pos={cam} alvo={alvo} fov={fov} roll={roll} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.5 * luz} />
        <fog attach="fog" args={[fria ? '#b9cbdc' : '#cfe6ff', 26, 95]} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.5 * luz]} />
        <directionalLight position={[6, 10, 8]} intensity={2.3 * luz} color={fria ? '#dfe8ff' : '#fff1d6'} />
        {/* chão do canteiro e cidade lá embaixo */}
        <mesh position={[0, CHAO, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[400, 400]} />
          <meshStandardMaterial map={rep(tex.dirt_floor_diff, 60, 60)} roughness={1} />
        </mesh>
        <primitive object={cidade} />
        {[[0, 0], [Math.PI / 2, 0]].map(([r], i) => (
          <mesh key={i} position={[-2.5, CHAO + 0.03, 1.7]} rotation={[-Math.PI / 2, 0, r + 0.6]}>
            <planeGeometry args={[60, 2.4]} />
            <meshStandardMaterial color="#4a4a50" roughness={0.95} />
          </mesh>
        ))}
        <primitive object={predio} />
        <Nuvem p={[-9, -8, -12]} s={0.32} />
        <Nuvem p={[8, -12, -6]} s={0.26} />
        <Nuvem p={[-4, -15, 6]} s={0.22} />
        <Nuvem p={[14, 6, -30]} s={0.5} />
        {/* mastro fixo, gaiola e macaco */}
        <primitive object={mastro} />
        <primitive object={gaiola} />
        <mesh position={[mx, (my0 + my1) / 2, 0]} material={mats.vm}><cylinderGeometry args={[0.09, 0.09, my1 - my0, 16]} /></mesh>
        <mesh position={[mx, (my1 + topoHaste) / 2, 0]} material={mats.cromo}><cylinderGeometry args={[0.05, 0.05, Math.max(0.01, topoHaste - my1), 12]} /></mesh>
        <mesh position={[mx, topoHaste - 0.02, 0]} material={mats.vm}><boxGeometry args={[0.26, 0.06, 0.26]} /></mesh>
        {/* seção nova: no trilho / encaixada */}
        {secPos && <primitive object={secao} position={[secPos.x, secPos.y, secPos.z]} rotation={[0, 0, 0]} />}
        {/* poeirinha do encaixe */}
        {poeira > 0 && f >= poeira && Array.from({length: 8}, (_, i) => {
          const t = (f - poeira) / 26; if (t > 1) return null;
          const a = i * 0.785;
          return (
            <mesh key={i} position={[Math.cos(a) * (0.4 + t * 0.6), 0.05 + t * 0.25, 0.35 + Math.sin(a) * (0.3 + t * 0.4)]}>
              <sphereGeometry args={[0.05 + t * 0.1, 10, 8]} />
              <meshStandardMaterial color="#e8e0d0" transparent opacity={0.7 * (1 - t)} />
            </mesh>
          );
        })}
        {/* parte de cima: sobe com o macaco, gira (ROT) e pende (tilt) */}
        <group position={[0, lift, 0]}>
          <group rotation={[0, ROT, 0]}>
            <group rotation={[0, 0, tilt]}>
              <primitive object={cabeca} />
              {mostraPlaca && <primitive object={placa} position={[1.75, 0.78, 0.34]} />}
              {pers && (
                <group position={[0.05, 0.5 + 0.03 + 0.39, 0.78]} rotation={[0, persRot, 0]}>
                  <primitive object={pers.cena} />
                </group>
              )}
              {/* carrinho, cabo e gancho (com carga) */}
              <group position={[tx, 0.55, 0]}>
                <mesh material={mats.preto}><boxGeometry args={[0.36, 0.1, 0.5]} /></mesh>
                <mesh position={[0, ganchoY / 2, 0]} material={mats.preto}><cylinderGeometry args={[0.008, 0.008, Math.abs(ganchoY), 6]} /></mesh>
                <group position={[0, ganchoY, 0]}>
                  <mesh material={mats.zebra}><boxGeometry args={[0.18, 0.2, 0.12]} /></mesh>
                  <mesh position={[0, -0.16, 0]} rotation={[0, 0, Math.PI / 2]} material={mats.preto}><torusGeometry args={[0.07, 0.02, 8, 14, Math.PI * 1.4]} /></mesh>
                  {fase === 'encaixa' && f < c2 && (
                    <group position={[0, -0.25, 0]} rotation={[0, -ROT, secRot]}>
                      {[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, z], i) => (
                        <mesh key={i} position={[x * 0.18, -0.25, z * 0.18]} rotation={[z * 0.6, 0, -x * 0.6]} material={mats.preto}><cylinderGeometry args={[0.006, 0.006, 0.6, 4]} /></mesh>
                      ))}
                      <primitive object={secao} position={[0, -1.5, 0]} />
                    </group>
                  )}
                  {carga === 'balde' && (
                    <mesh position={[0, -0.45, 0]} material={mats.cinza}><cylinderGeometry args={[0.28, 0.2, 0.45, 18]} /></mesh>
                  )}
                  {carga === 'peso' && (
                    <group position={[0, -0.55, 0]}>
                      <mesh material={mats.conc}><boxGeometry args={[0.55, 0.55, 0.55]} /></mesh>
                      {[-0.18, 0, 0.18].map((y, i) => (
                        <mesh key={i} position={[0, y, 0.28]} rotation={[0, 0, 0.6]} material={i % 2 ? mats.preto : mats.zebra}><boxGeometry args={[0.7, 0.07, 0.01]} /></mesh>
                      ))}
                    </group>
                  )}
                </group>
              </group>
            </group>
          </group>
        </group>
        {/* balança de feira de brinquedo no alto do prédio (só no 6b) */}
        {fase === 'balanca' && f >= c2 && (
          <group position={[1.9, -2.42, 0.6]} scale={1.15}>
            <mesh position={[0, 0.06, 0]} material={mats.ferro}><boxGeometry args={[0.6, 0.12, 0.34]} /></mesh>
            <mesh position={[0, 0.45, 0]} material={mats.cinza}><cylinderGeometry args={[0.03, 0.04, 0.7, 10]} /></mesh>
            <group position={[0, 0.82, 0]} rotation={[0, 0, balancaAng]}>
              <mesh material={mats.cinza}><boxGeometry args={[1.0, 0.04, 0.05]} /></mesh>
              {[-0.48, 0.48].map((x, i) => (
                <group key={i} position={[x, 0, 0]} rotation={[0, 0, -balancaAng]}>
                  <mesh position={[0, -0.18, 0]} material={mats.preto}><cylinderGeometry args={[0.004, 0.004, 0.36, 4]} /></mesh>
                  <mesh position={[0, -0.37, 0]} material={mats.cromo}><cylinderGeometry args={[0.17, 0.12, 0.04, 20]} /></mesh>
                  <mesh position={[0, -0.29, 0]} material={i ? mats.conc : mats.am}><boxGeometry args={[0.14, 0.12, 0.14]} /></mesh>
                </group>
              ))}
            </group>
          </group>
        )}
      </ThreeCanvas>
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
