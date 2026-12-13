import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useTexturas, rep} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd044 — Amarrado de mão e pé e jogado na piscina (prova de "drownproofing" dos SEALs). Mapa: projetos/vd044_seal_piscina/direcao.md
// Piscina de treino ao ar livre (2,7 m), azulejo claro, raias, bandeira, instrutor de boné azul na borda; o personagem do canal
// amarrado (cordas laranja nos pulsos e tornozelos). Embaixo d'água: neblina azul, luz dançando no fundo, bolhas.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   cai      · A na borda, amarrado, a câmera desce até o nó dos pés (b0) · B embaixo d'água: ele mergulha de cara (c2), bolhas (b1)
//   debate   · A de cima: o instrutor olha, bolhas na superfície, "2,7 m" na borda · B embaixo: se debate e afunda (b1), PÂNICO
//   mascara  · A rente ao fundo: a máscara no azulejo (círculo em b0), ele desce de cabeça · B de perto: morde a máscara (b1)
//   sobe     · A meio a meio: ele sai da água com a máscara nos dentes, instrutor de joinha, APROVADO (b0) · B grua aberta, placa
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);

const ALT = 1.7;                    // altura do personagem (m)
const PX = 3.5, PZ = 7;             // meia largura e meio comprimento da piscina
const FUNDO = -2.7, AGUA = -0.12;   // fundo (2,7 m) e nível da água
const LARANJA = '#ff7a1a';

// ---- texturas desenhadas (uma vez) -----------------------------------------------------------------------------------
const azulejoTex = () => {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#8fc3dc'; c.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 16; i++) for (let j = 0; j < 16; j++) {
    const v = 232 + Math.floor(random(`az${i}-${j}`) * 18);
    c.fillStyle = `rgb(${v - 18},${v},${Math.min(255, v + 12)})`;
    c.fillRect(i * 32 + 1.5, j * 32 + 1.5, 29, 29);
  }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8;
  return t;
};
const causticaTex = () => {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 512;
  const c = cv.getContext('2d')!;
  c.fillStyle = '#000'; c.fillRect(0, 0, 512, 512);
  c.filter = 'blur(2px)'; c.strokeStyle = 'rgba(255,255,255,0.9)'; c.lineCap = 'round';
  for (let i = 0; i < 70; i++) {
    const x = random(`cx${i}`) * 512, y = random(`cy${i}`) * 512, r = 30 + random(`cr${i}`) * 50;
    c.lineWidth = 3 + random(`cw${i}`) * 5;
    c.beginPath();
    for (let k = 0; k <= 7; k++) {
      const a = (k / 7) * Math.PI * 2, rr = r * (0.7 + 0.5 * random(`ck${i}-${k % 7}`));
      const px = x + Math.cos(a) * rr, py = y + Math.sin(a) * rr;
      if (k === 0) c.moveTo(px, py); else c.lineTo(px, py);
    }
    c.stroke();
  }
  const t = new THREE.CanvasTexture(cv); t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
};
const textoTex = (txt: string, w: number, h: number, fundo: string, cor: string, tam: number, borda?: string) => {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const c = cv.getContext('2d')!;
  c.fillStyle = fundo; c.fillRect(0, 0, w, h);
  if (borda) { c.strokeStyle = borda; c.lineWidth = 14; c.strokeRect(8, 8, w - 16, h - 16); }
  c.fillStyle = cor; c.font = `bold ${tam}px Anton, Impact, sans-serif`; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillText(txt, w / 2, h / 2 + 6);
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
const bandeiraTex = () => {
  const cv = document.createElement('canvas'); cv.width = 380; cv.height = 200;
  const c = cv.getContext('2d')!;
  for (let i = 0; i < 13; i++) { c.fillStyle = i % 2 ? '#ffffff' : '#c8102e'; c.fillRect(0, (i * 200) / 13, 380, 200 / 13 + 1); }
  c.fillStyle = '#0a3161'; c.fillRect(0, 0, 152, 108);
  c.fillStyle = '#fff';
  for (let i = 0; i < 9; i++) for (let j = 0; j < (i % 2 ? 5 : 6); j++) { c.beginPath(); c.arc(13 + j * 25 + (i % 2 ? 12 : 0), 8 + i * 11.5, 3.2, 0, Math.PI * 2); c.fill(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

// câmera com fov e roll (igual ao projeta)
const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number; roll: number}> = ({pos, alvo, fov, roll}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

// pose: braços pra trás com os pulsos juntos (amarrado) e pernas juntas
const AMARRADO: Pose = {   // pulsos cruzados na frente da barriga (o braço curto do chibi não alcança as costas — teste 13/12)
  'LeftForeArm': [0, 0, 1.55], 'RightForeArm': [0, 0, -1.55],
  'LeftUpLeg': [0, 0, -0.06], 'RightUpLeg': [0, 0, 0.06],
};
const junta = (...ps: Pose[]): Pose => {
  const r: Pose = {};
  ps.forEach((p) => Object.entries(p).forEach(([k, v]) => { const a = r[k] ?? [0, 0, 0]; r[k] = [a[0] + v[0], a[1] + v[1], a[2] + v[2]]; }));
  return r;
};

type Bolha = {p: THREE.Vector3; r: number};

export const SealToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'concrete_floor_02_diff']);
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const inst = usePersonagem('pers_chibi.glb', ALT, true, 'instrutor');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.45));

  const mats = useMemo(() => {
    const az = azulejoTex();
    return {
      azulejo: az,
      caustica: causticaTex(),
      caustica2: causticaTex(),
      raia: new THREE.MeshStandardMaterial({color: '#123a78', roughness: 0.6}),
      borda: new THREE.MeshStandardMaterial({color: '#f2efe8', roughness: 0.7}),
      corda: new THREE.MeshStandardMaterial({color: LARANJA, roughness: 0.8, emissive: LARANJA, emissiveIntensity: 0.25}),
      cromo: new THREE.MeshStandardMaterial({color: '#e9eef5', roughness: 0.15, metalness: 0.9}),
      preto: new THREE.MeshStandardMaterial({color: '#151517', roughness: 0.5}),
      vidroMasc: new THREE.MeshStandardMaterial({color: '#bfe9ff', roughness: 0.05, metalness: 0.3, transparent: true, opacity: 0.55}),
      bolha: new THREE.MeshStandardMaterial({color: '#e8fbff', roughness: 0.05, metalness: 0.1, transparent: true, opacity: 0.55, emissive: '#bff3ff', emissiveIntensity: 0.25}),
      espuma: new THREE.MeshBasicMaterial({color: '#ffffff', transparent: true, opacity: 0.8}),
      tronco: new THREE.MeshStandardMaterial({color: '#8a6a45', roughness: 0.9}),
      folha: new THREE.MeshStandardMaterial({color: '#3f9a3a', roughness: 0.8, side: THREE.DoubleSide}),
      predio: new THREE.MeshStandardMaterial({color: '#e7dcc6', roughness: 0.9}),
      vermelho: new THREE.MeshStandardMaterial({color: '#e23b3b', roughness: 0.6}),
      branco: new THREE.MeshStandardMaterial({color: '#ffffff', roughness: 0.6}),
      azul: new THREE.MeshStandardMaterial({color: '#2a55d6', roughness: 0.6}),
      amarelo: new THREE.MeshStandardMaterial({color: '#ffd23f', roughness: 0.5, emissive: '#ffd23f', emissiveIntensity: 0.2}),
    };
  }, []);

  // cordas nos pulsos e tornozelos, presas nos ossos (seguem a pose); máscara na boca (aparece depois da mordida)
  const extras = useMemo(() => {
    if (!pers) return null;
    const c = pers.cena; c.updateMatrixWorld(true);
    const osso = (n: string) => pers.ossos.find((o) => o.name.includes(n) && !o.name.includes('Dummy') && !o.name.includes('End'));
    const anel = (o: THREE.Bone | undefined, raio: number) => {
      if (!o) return;
      const s = o.getWorldScale(new THREE.Vector3()).x;
      const g = new THREE.Group();
      for (let k = 0; k < 3; k++) {
        const m = new THREE.Mesh(new THREE.TorusGeometry(raio / s, 0.024 / s, 8, 20), mats.corda);
        m.rotation.x = Math.PI / 2; m.position.y = (k - 1) * 0.04 / s; g.add(m);
      }
      o.add(g);
    };
    anel(osso('LeftHand'), 0.075); anel(osso('RightHand'), 0.075);
    // corda ligando os dois pulsos (a pose dos braços é fixa em todas as fases): presa no osso do quadril
    {
      posar(pers, AMARRADO); c.updateMatrixWorld(true);
      const mE = osso('LeftHand'), mD = osso('RightHand'), q = osso('Spine');
      if (mE && mD && q) {
        const a = mE.getWorldPosition(new THREE.Vector3()), b = mD.getWorldPosition(new THREE.Vector3());
        const fr = V(0, -0.02, 0.13);   // a corda passa NA FRENTE da barriga (de pulso a pulso)
        const pts = [a, a.clone().add(fr), b.clone().add(fr), b];
        const pecas: THREE.Object3D[] = [];
        for (let i = 0; i < 3; i++) {
          const d = pts[i + 1].clone().sub(pts[i]);
          const m = new THREE.Mesh(new THREE.CylinderGeometry(0.026, 0.026, d.length(), 8), mats.corda);
          m.position.copy(pts[i]).add(pts[i + 1]).multiplyScalar(0.5);
          m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize());
          pecas.push(m);
        }
        const no = new THREE.Mesh(new THREE.SphereGeometry(0.055, 10, 8), mats.corda); no.position.copy(pts[1]).add(pts[2]).multiplyScalar(0.5); pecas.push(no);
        pecas.forEach((o) => {
          o.updateMatrix();
          const local = q.matrixWorld.clone().invert().multiply(o.matrix);
          local.decompose(o.position, o.quaternion, o.scale);
          q.add(o);
        });
      }
    }
    anel(osso('LeftFoot'), 0.08); anel(osso('RightFoot'), 0.08);
    // máscara de mergulho na boca, presa na cabeça
    const cab = osso('Head');
    const topo = pers.ossos.find((o) => o.name.includes('HeadTop'));
    let boca: THREE.Object3D | null = null, masc: THREE.Object3D | null = null;
    if (cab && topo) {
      const pc = cab.getWorldPosition(new THREE.Vector3()), pt = topo.getWorldPosition(new THREE.Vector3());
      const H = pt.distanceTo(pc);
      const s = cab.getWorldScale(new THREE.Vector3()).x;
      boca = new THREE.Object3D();
      boca.position.set(0, H * 0.16 / s, H * 0.5 / s);
      cab.add(boca);
      masc = mascara(mats); masc.scale.setScalar(1.7 / s); masc.position.set(0, H * 0.1 / s, H * 0.62 / s); masc.rotation.x = 0.2;
      masc.visible = false; cab.add(masc);
    }
    const corpo = new THREE.Group(); corpo.add(c);
    return {boca, masc, corpo};
  }, [pers, mats]);
  const corpoInst = useMemo(() => { if (!inst) return null; const g = new THREE.Group(); g.add(inst.cena); return g; }, [inst]);

  const cenario = useMemo(() => {
    const g = new THREE.Group();
    // fundo e paredes de azulejo
    const azc = (x: number, y: number) => { const t = mats.azulejo.clone(); t.repeat.set(x, y); t.needsUpdate = true; return t; };
    const piso = new THREE.Mesh(new THREE.PlaneGeometry(PX * 2, PZ * 2), new THREE.MeshStandardMaterial({map: azc(PX, PZ), roughness: 0.4}));
    piso.rotation.x = -Math.PI / 2; piso.position.y = FUNDO; g.add(piso);
    const prof = -FUNDO;
    const parede = (w: number, x: number, z: number, ry: number) => {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, prof), new THREE.MeshStandardMaterial({map: azc(w / 2, prof / 2), roughness: 0.4}));
      m.position.set(x, FUNDO / 2, z); m.rotation.y = ry; g.add(m);
    };
    parede(PX * 2, 0, -PZ, 0); parede(PX * 2, 0, PZ, Math.PI); parede(PZ * 2, -PX, 0, Math.PI / 2); parede(PZ * 2, PX, 0, -Math.PI / 2);
    // faixas das raias no fundo (com o "T" perto das paredes)
    [-1.2, 1.2].forEach((x) => {
      const r = new THREE.Mesh(new THREE.PlaneGeometry(0.25, PZ * 2 - 2.2), mats.raia); r.rotation.x = -Math.PI / 2; r.position.set(x, FUNDO + 0.005, 0); g.add(r);
      [-1, 1].forEach((sz) => { const t = new THREE.Mesh(new THREE.PlaneGeometry(1.0, 0.25), mats.raia); t.rotation.x = -Math.PI / 2; t.position.set(x, FUNDO + 0.005, sz * (PZ - 1.1)); g.add(t); });
    });
    // borda (pedra branca) e deck de concreto em volta
    const bw = 0.45;
    [[0, PZ + bw / 2, PX * 2 + bw * 2, bw], [0, -PZ - bw / 2, PX * 2 + bw * 2, bw], [PX + bw / 2, 0, bw, PZ * 2], [-PX - bw / 2, 0, bw, PZ * 2]].forEach(([x, z, w, d]) => {
      const m = new THREE.Mesh(new THREE.BoxGeometry(w, 0.1, d), mats.borda); m.position.set(x, -0.02, z); g.add(m);
    });
    // raias boiando (cordas de boias vermelho/branco/azul)
    [-1.2, 1.2].forEach((x) => {
      for (let i = 0; i < 56; i++) {
        const b = new THREE.Mesh(new THREE.SphereGeometry(0.06, 10, 8), [mats.vermelho, mats.branco, mats.azul][Math.floor(i / 3) % 3]);
        b.scale.set(1, 0.8, 1.3); b.position.set(x, AGUA + 0.01, -PZ + 0.2 + (i / 55) * (PZ * 2 - 0.4)); g.add(b);
      }
    });
    // escada de inox
    [-0.25, 0.25].forEach((dz) => {
      const t = new THREE.Mesh(new THREE.TorusGeometry(0.35, 0.025, 8, 16, Math.PI), mats.cromo);
      t.position.set(PX - 0.05, 0.3, -3 + dz); t.rotation.y = Math.PI / 2; g.add(t);
      const h2 = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.6, 8), mats.cromo); h2.position.set(PX - 0.4, -0.5, -3 + dz); g.add(h2);
    });
    // marca de profundidade "2,7 m" pintada na borda
    const marca = new THREE.Mesh(new THREE.PlaneGeometry(0.9, 0.35), new THREE.MeshBasicMaterial({map: textoTex('2,7 m', 512, 200, '#f2efe8', '#c8102e', 150), toneMapped: false}));
    marca.rotation.x = -Math.PI / 2; marca.position.set(1.8, 0.035, PZ + 0.23); g.add(marca);
    const marca2 = marca.clone(); marca2.position.set(PX + 0.23, 0.035, PZ - 2.0); marca2.rotation.z = Math.PI / 2; g.add(marca2);
    // prédio baixo do centro de treino (fundo) com a placa
    const pr = new THREE.Mesh(new THREE.BoxGeometry(22, 4, 3), mats.predio); pr.position.set(0, 2, -PZ - 6); g.add(pr);
    const telhado = new THREE.Mesh(new THREE.BoxGeometry(22.6, 0.3, 3.6), mats.borda); telhado.position.set(0, 4.15, -PZ - 6); g.add(telhado);
    for (let i = -4; i <= 4; i++) { const j = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.0), new THREE.MeshStandardMaterial({color: '#4c6f8f', roughness: 0.2, metalness: 0.4})); j.position.set(i * 2.3, 2.3, -PZ - 4.49); g.add(j); }
    // palmeiras
    [[-7, -PZ - 2], [7.5, -PZ - 1], [-8, PZ + 2], [9, 3]].forEach(([x, z], k) => {
      const tr = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.2, 6, 8), mats.tronco); tr.position.set(x, 3, z); tr.rotation.z = 0.08 * (k % 2 ? 1 : -1); g.add(tr);
      for (let i = 0; i < 7; i++) {
        const fo = new THREE.Mesh(new THREE.ConeGeometry(0.35, 2.6, 4, 1, true), mats.folha);
        const a = (i / 7) * Math.PI * 2;
        fo.position.set(x + Math.cos(a) * 1.0, 6.0, z + Math.sin(a) * 1.0); fo.rotation.set(Math.sin(a) * 1.9, 0, -Math.cos(a) * 1.9); fo.scale.set(1, 1, 0.25); g.add(fo);
      }
    });
    // mastro da bandeira
    const ms = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 7, 10), mats.cromo); ms.position.set(-PX - 2.6, 3.5, PZ - 1.5); g.add(ms);
    return g;
  }, [mats]);
  const placa = useMemo(() => new THREE.Mesh(new THREE.PlaneGeometry(4.2, 1.05), new THREE.MeshBasicMaterial({map: placaTex(), toneMapped: false})), []);
  const bandeira = useMemo(() => new THREE.Mesh(new THREE.PlaneGeometry(1.9, 1.0, 12, 4), new THREE.MeshStandardMaterial({map: bandeiraTex(), side: THREE.DoubleSide, roughness: 0.8})), []);
  const mascChao = useMemo(() => mascara(mats), [mats]);

  // ---- estado de cada quadro --------------------------------------------------------------------------------------
  let cam = V(2, 1.4, PZ - 2), alvo = V(0, 1, PZ), fov = 42, roll = 0;
  let pPos = V(0, ALT / 2, PZ + 0.35), pRot = new THREE.Euler(0, Math.PI, 0, 'YXZ');
  let pose: Pose = AMARRADO;
  let iPos: THREE.Vector3 | null = V(0.75, ALT / 2, PZ + 1.2), iRot = Math.PI, iPose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, -0.12]};
  let mascNoChao = fase === 'mascara' || fase === 'debate' || fase === 'cai', mascNaBoca = fase === 'sobe';
  let bolhaInicio = -1, bolhaRitmo = 3, entrada = -1, panico = 0, mostraPlaca = false, saida = -1, pulmao = 0, pe = -1, sopro = -1;
  let seta: {p: THREE.Vector3; f0: number} | null = null;
  const baloes: Balao[] = [];
  let circulo: {w: THREE.Vector3; f0: number} | null = null;
  const sh = (a: number, b: number) => Math.sin(f * a + b);

  if (fase === 'pose') {
    // teste de pose (só Teste3D): braço/antebraço esquerdo pelos eventos (÷100), o direito espelhado
    const q = (k: string) => (eventos[k] ?? 0) / 100;
    pPos = V(0, ALT / 2, PZ + 1.5); pRot = new THREE.Euler(0, Math.PI, 0, 'YXZ');
    pose = {'LeftArm': [q('ax'), q('ay'), q('az')], 'RightArm': [q('ax'), -q('ay'), -q('az')], 'LeftForeArm': [q('fx'), q('fy'), q('fz')], 'RightForeArm': [q('fx'), -q('fy'), -q('fz')], 'LeftHand': [q('hx'), q('hy'), q('hz')], 'RightHand': [q('hx'), -q('hy'), -q('hz')]};
    iPos = null; mascNoChao = false;
    const lado = eventos.lado ?? 0;
    cam = lado ? V(3.2, 1.2, PZ + 1.5) : V(-1.6, 1.3, PZ + 4.6); alvo = V(0, 0.85, PZ + 1.5); fov = 40;
  } else if (fase === 'cai') {
    const tp = e('b0', 4), tb = e('b1', c2 + 10);
    if (f < c2) {
      // A (curto): na borda, amarrado (pulsos e tornozelos), o instrutor empurra (b0) e ele tomba pra frente até o corte
      pPos = V(0, ALT / 2, PZ + 0.32);
      const queda = interpolate(f, [tp, c2], [0, 0.55], {...cl, easing: Easing.in(Easing.quad)});
      pRot = new THREE.Euler(queda + sh(0.3, 0) * 0.02, Math.PI, sh(0.21, 1) * 0.02, 'YXZ');
      pose = junta(AMARRADO, {'Head': [0.15 + sh(0.4, 0) * 0.05, sh(0.17, 2) * 0.25, 0]});
      iPos = V(0.55, ALT / 2, PZ + 1.15);
      iPose = {'RightArm': [-1.25 - interpolate(f, [tp, tp + 6], [0, 0.25], cl), 0.2, -0.1], 'RightForeArm': [-0.2, 0, 0], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.2, 0, 0]};
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(1.35 - k * 0.15, 0.95 - k * 0.1, PZ - 3.9 + k * 0.5); alvo = V(0.05, 0.85 - k * 0.1, PZ + 0.4); fov = 44;
    } else {
      // B: embaixo d'água, perto da parede da borda: ele entra de cara, rodeado de bolhas
      entrada = c2 + 1;
      const t = f - entrada;
      const y = t < 0 ? AGUA + 0.6 : AGUA + 0.6 - Math.min(1, t / 7) * 1.1 - Math.max(0, t - 7) * 0.012;
      pPos = V(0, y, PZ - 0.9 - Math.min(1, Math.max(0, t) / 16) * 0.6);
      pRot = new THREE.Euler(1.95 - Math.min(1, Math.max(0, t) / 34) * 0.7, Math.PI, sh(0.2, 0) * 0.08, 'YXZ');
      pose = junta(AMARRADO, {'Spine': [sh(0.5, 0) * 0.08, 0, 0], 'Head': [-0.3, 0, 0], 'LeftUpLeg': [sh(0.45, 1) * 0.2, 0, 0], 'RightUpLeg': [sh(0.45, 1) * 0.2, 0, 0]});
      iPos = null;
      bolhaInicio = entrada; bolhaRitmo = 2;
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      const tranco = f >= tb && f < tb + 6 ? Math.sin((f - tb) * 2.4) * 0.04 * (1 - (f - tb) / 6) : 0;
      cam = V(3.0 - k * 0.4 + tranco, -2.0 + k * 0.15, PZ - 5.6 + k * 0.5); alvo = V(0, -0.85 - k * 0.3, PZ - 1.4); fov = 48 - k * 4;
    }
  } else if (fase === 'debate') {
    const ta = e('b1', Math.round(dur * 0.85));
    iPos = V(-1.7, ALT / 2, PZ + 0.45); iRot = Math.PI - 0.35;
    iPose = {'LeftArm': [-1.0, 0.5, 0.5], 'LeftForeArm': [0, 1.6, 0], 'RightArm': [-1.0, -0.5, -0.5], 'RightForeArm': [0, -1.6, 0], 'Head': [0.45, 0, 0]};
    if (f < c2) {
      // A: de cima, a borda com o instrutor de braços cruzados, as bolhas estourando na superfície, "2,7 m" na borda
      pPos = V(0.1, -1.05, PZ - 1.6); pRot = new THREE.Euler(-0.7, Math.PI, 0.1, 'YXZ');
      pose = junta(AMARRADO, {'Spine': [sh(0.9, 0) * 0.12, 0, 0]});
      bolhaInicio = 0; bolhaRitmo = 2;
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(3.4 - k * 0.5, 5.8 - k * 0.6, PZ + 2.6 - k * 0.3); alvo = V(-0.2, -1.1, PZ - 1.9); fov = 46;
      roll = 0;
    } else {
      // B: embaixo d'água, perto: se debate (tranco no corpo, pernas chutando) e afunda; PÂNICO
      const t = f - c2;
      pPos = V(0.1 + sh(0.8, 0) * 0.04, interpolate(f, [c2, ta + 6], [-0.85, -2.05], {...cl, easing: Easing.in(Easing.quad)}), PZ - 1.6);
      pRot = new THREE.Euler(sh(0.7, 0) * 0.25, Math.PI + sh(0.53, 1) * 0.35, sh(0.9, 2) * 0.2, 'YXZ');
      pose = junta(AMARRADO, {'Spine': [sh(1.1, 0) * 0.3, sh(0.9, 1) * 0.2, 0], 'Head': [sh(1.3, 2) * 0.35, sh(1.0, 0) * 0.4, 0],
        'LeftUpLeg': [-0.4 + sh(1.2, 0) * 0.55, 0, 0], 'RightUpLeg': [-0.4 + sh(1.2, 0) * 0.55, 0, 0], 'LeftLeg': [0.5 + sh(1.2, 1) * 0.4, 0, 0], 'RightLeg': [0.5 + sh(1.2, 1) * 0.4, 0, 0]});
      bolhaInicio = c2; bolhaRitmo = 1;
      panico = interpolate(t, [0, 10], [0, 1], cl);
      iPos = null;
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(2.9 - k * 0.3 + sh(0.37, 0) * 0.03, -1.25 - k * 0.6, PZ - 5.3 + k * 0.4); alvo = V(0.1, pPos.y + 0.1, PZ - 1.6); fov = 48 - k * 4;
      baloes.push({txt: 'PÂNICO', f0: c2 + 6, w: V(0.1, pPos.y + 1.35, PZ - 1.6), cor: 'v', tam: 1.05});
    }
  } else if (fase === 'boia') {
    // relaxa (b0): para de lutar, o pulmão acende e ele sobe devagar até a superfície (b1); seta amarela do empuxo
    const tr = e('b0', 20), tbo = e('b1', Math.round(dur * 0.85));
    iPos = null;
    const calmo = interpolate(f, [tr - 4, tr + 6], [1, 0], cl);
    const subida = interpolate(f, [tr, tbo], [0, 1], {...cl, easing: Easing.inOut(Easing.quad)});
    pPos = V(0.1, -2.0 + subida * 1.25 + sh(0.12, 0) * 0.02, PZ - 1.6);
    pRot = new THREE.Euler(calmo * sh(0.7, 0) * 0.2 + 0.12, Math.PI + calmo * sh(0.53, 1) * 0.3, calmo * sh(0.9, 2) * 0.15, 'YXZ');
    pose = junta(AMARRADO, {'Spine': [calmo * sh(1.1, 0) * 0.3, 0, 0], 'Head': [0.1 + calmo * sh(1.3, 2) * 0.3, 0, 0],
      'LeftUpLeg': [calmo * sh(1.2, 0) * 0.5, 0, 0], 'RightUpLeg': [calmo * sh(1.2, 0) * 0.5, 0, 0]});
    seta = f >= tr ? {p: V(0.95, pPos.y - 0.4, PZ - 1.6), f0: tr} : null;
    bolhaInicio = 0; bolhaRitmo = 6;
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(2.6 - k * 0.2, -1.5 + subida * 1.0, PZ - 5.0 + k * 0.3); alvo = V(0.25, pPos.y + 0.1, PZ - 1.6); fov = 48;
  } else if (fase === 'respira') {
    const ts = e('b0', 25), tc = e('b1', Math.round(dur * 0.8));
    iPos = null;
    if (f < c2) {
      // A: em pé na água, o topo da cabeça na superfície; solta o ar (b0: nuvem de bolhas da boca) e afunda de propósito
      const desce = interpolate(f, [ts + 4, c2], [0, 0.55], {...cl, easing: Easing.in(Easing.quad)});
      pPos = V(0.1, AGUA - 0.78 - desce + sh(0.15, 0) * 0.02, PZ - 1.6);
      pRot = new THREE.Euler(0.08, Math.PI, 0, 'YXZ');
      pose = junta(AMARRADO, {'Head': [0.12, 0, 0]});
      bolhaInicio = ts; bolhaRitmo = 1; sopro = ts;
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(2.3 - k * 0.2, AGUA - 1.0 - k * 0.1, PZ - 5.7 + k * 0.4); alvo = V(0.15, AGUA - 0.75 - desce * 0.6, PZ - 1.6); fov = 48;
    } else {
      // B: de frente, rente ao fundo: desce em pé, dobra os joelhos no azulejo e CHUTA o fundo (b1) — sobe como foguete
      const pousa = c2 + Math.round((tc - c2) * 0.55);
      const yPe = f < pousa ? interpolate(f, [c2, pousa], [FUNDO + 1.2, FUNDO], {...cl, easing: Easing.out(Easing.quad)}) : f < tc ? FUNDO : FUNDO + interpolate(f, [tc, tc + 26], [0, 1.0], {...cl, easing: Easing.out(Easing.quad)});
      const agacha = f < pousa ? 0 : f < tc ? interpolate(f, [pousa, tc - 2], [0, 1], cl) : interpolate(f, [tc, tc + 4], [1, 0], cl);
      pPos = V(0.1, yPe + ALT / 2 - agacha * 0.14, PZ - 1.6);
      pRot = new THREE.Euler(0.05, Math.PI, 0, 'YXZ');
      pose = junta(AMARRADO, {'LeftUpLeg': [-1.0 * agacha, 0, 0], 'RightUpLeg': [-1.0 * agacha, 0, 0], 'LeftLeg': [1.6 * agacha, 0, 0], 'RightLeg': [1.6 * agacha, 0, 0], 'Spine': [0.3 * agacha, 0, 0]});
      seta = f >= tc ? {p: V(0.95, FUNDO + 0.6 + (f - tc) * 0.04, PZ - 1.6), f0: tc} : null;
      pe = f >= tc && f < tc + 30 ? tc : -1;
      bolhaInicio = c2; bolhaRitmo = 5;
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      const segue = Math.max(0, pPos.y - (FUNDO + ALT / 2)) * 0.8;
      cam = V(2.2 - k * 0.3, FUNDO + 0.55 + segue, PZ - 5.8 + k * 0.4); alvo = V(0.15, FUNDO + 0.85 + segue, PZ - 1.6); fov = 48;
    }
  } else if (fase === 'mascara') {
    const tm = e('b0', 12), td = e('b1', Math.round(dur * 0.8));
    const mx = 0, mz = PZ - 4.2;
    iPos = null;
    if (f < c2) {
      // A: rente ao fundo, a máscara no azulejo (círculo em b0); ele desce em diagonal, de cabeça, calmo
      const k = interpolate(f, [0, c2], [0, 1], cl);
      pPos = V(0.05, -0.35 - k * 1.2, mz + 1.3 - k * 0.5); pRot = new THREE.Euler(2.1, Math.PI, 0, 'YXZ');
      pose = junta(AMARRADO, {'LeftUpLeg': [sh(0.35, 0) * 0.25, 0, 0], 'RightUpLeg': [sh(0.35, 0) * 0.25, 0, 0], 'LeftLeg': [0.3 + sh(0.35, 1) * 0.2, 0, 0], 'RightLeg': [0.3 + sh(0.35, 1) * 0.2, 0, 0]});
      bolhaInicio = 0; bolhaRitmo = 7;
      const kc = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(2.7 - kc * 0.2, FUNDO + 0.5 + kc * 0.1, mz - 2.6 + kc * 0.3); alvo = V(mx, FUNDO + 0.9 + kc * 0.1, mz + 0.5); fov = 52;
      circulo = {w: V(mx, FUNDO + 0.06, mz), f0: tm};
    } else {
      // B: de lado, rente ao fundo: deitado de bruços, encosta a boca na máscara e MORDE (b1); depois sobe com ela nos dentes
      const k = interpolate(f, [c2, td], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
      const sobe = f > td ? interpolate(f, [td + 4, dur], [0, 0.4], {...cl, easing: Easing.in(Easing.quad)}) : 0;
      pPos = V(0.02, FUNDO + 0.75 - k * 0.38 + sobe, mz + 0.55 + (1 - k) * 0.3);
      pRot = new THREE.Euler(1.5 - sobe * 0.8, Math.PI, 0, 'YXZ');
      pose = junta(AMARRADO, {'Head': [-0.6 * k, 0, 0], 'LeftUpLeg': [sh(0.3, 0) * 0.2, 0, 0], 'RightUpLeg': [sh(0.3, 0) * 0.2, 0, 0]});
      if (f >= td) { mascNoChao = false; mascNaBoca = true; }
      bolhaInicio = f >= td ? td : -1; bolhaRitmo = 1;
      const kc = interpolate(f, [c2, dur], [0, 1], suave);
      const tranco = f >= td && f < td + 6 ? Math.sin((f - td) * 2.6) * 0.03 * (1 - (f - td) / 6) : 0;
      cam = V(1.0 - kc * 0.2 + tranco, FUNDO + 0.26 + kc * 0.06, mz - 3.2 + kc * 0.3); alvo = V(0, FUNDO + 0.5 + kc * 0.2, mz + 0.3); fov = 44;
    }
  } else if (fase === 'sobe') {
    const ta = e('b0', 20);
    const zz = PZ - 4.4;
    mascNoChao = false; mascNaBoca = true;
    iPos = V(PX + 0.55, ALT / 2, zz + 0.7); iRot = -Math.PI / 2;
    iPose = f >= ta ? {'RightArm': [-1.4, 0, -0.2], 'RightForeArm': [0, 0, -1.6], 'LeftArm': [-0.1, 0, 0.12], 'Head': [0.25, 0, 0]} : {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, -0.12], 'Head': [0.35, 0, 0]};
    if (f < c2) {
      // A: meio a meio — ele sai da água com a máscara nos dentes; o instrutor faz joinha; APROVADO
      saida = 3;
      const y = interpolate(f, [0, 10], [-1.1, AGUA - 0.05], {...cl, easing: Easing.out(Easing.back(1.6))}) + (f > 10 ? sh(0.2, 0) * 0.03 : 0);
      pPos = V(0.1, y, zz); pRot = new THREE.Euler(0.05, -1.55, 0, 'YXZ');
      pose = junta(AMARRADO, {'Head': [-0.05, 0.15, 0]});
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(-3.3 + k * 0.3, 1.0 + k * 0.05, zz - 1.9 + k * 0.1); alvo = V(1.5, 0.85, zz + 0.5); fov = 46;
      mostraPlaca = true;
      if (f >= ta) baloes.push({txt: 'APROVADO', f0: ta, w: V(PX + 0.55, ALT + 0.45, zz + 0.7), cor: 'g', tam: 1.05});
    } else {
      // B: grua abrindo: ele boia de costas, relaxado; a piscina inteira, a bandeira e a placa VIITU SHORTS no prédio
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      pPos = V(0.1, AGUA + 0.02 + sh(0.15, 0) * 0.02, zz); pRot = new THREE.Euler(-Math.PI / 2 + 0.05, Math.PI * 0.5, 0, 'YXZ');
      pose = junta(AMARRADO, {'Head': [-0.3, 0, 0]});
      mostraPlaca = true;
      cam = V(2.6 + k * 2.6, 1.6 + k * 5.5, zz + 3.2 + k * 6.2); alvo = V(0.2, -0.2 - k * 0.4, zz - 2.2 * k); fov = 44 + k * 4;
    }
  }

  // ---- aplica poses e transformações -----------------------------------------------------------------------------
  if (pers) posar(pers, pose);
  if (inst) posar(inst, iPose);
  if (extras) {
    extras.corpo.position.copy(pPos); extras.corpo.rotation.copy(pRot); extras.corpo.updateMatrixWorld(true);
    if (extras.masc) extras.masc.visible = mascNaBoca;
  }
  if (corpoInst && iPos) { corpoInst.position.copy(iPos); corpoInst.rotation.set(0, iRot, 0); }
  const boca = V(0, 0, 0);
  if (extras?.boca) extras.boca.getWorldPosition(boca);

  // bolhas: saem da boca, sobem com zigue-zague e estouram na superfície (determinístico pelo índice)
  const bolhas: Bolha[] = [];
  if (bolhaInicio >= 0) {
    for (let i = 0; i < 80; i++) {
      const fe = bolhaInicio + i * bolhaRitmo;
      const a = f - fe; if (a < 0) break;
      const r = 0.012 + random(`br${i}`) * 0.03;
      const y = boca.y + a * (0.03 + r * 0.6);
      if (y > AGUA - 0.02 || a > 70) continue;
      bolhas.push({p: V(boca.x + Math.sin(a * 0.35 + i) * 0.04 + (random(`bx${i}`) - 0.5) * 0.12, y, boca.z + Math.cos(a * 0.3 + i) * 0.04 + (random(`bz${i}`) - 0.5) * 0.12), r});
    }
  }
  // sopro: ele solta o ar de uma vez (respira A) — nuvem grossa de bolhas na frente do rosto
  if (sopro >= 0 && f >= sopro) {
    for (let i = 0; i < 36; i++) {
      const a = f - (sopro + Math.floor(i / 3)); if (a < 0) continue;
      const r = 0.03 + random(`sr${i}`) * 0.045;
      const y = boca.y - 0.12 + a * (0.011 + random(`sv${i}`) * 0.009);
      if (y > AGUA - 0.03) continue;
      const ab = Math.min(1, a / 10);
      bolhas.push({p: V(boca.x + (random(`sx${i}`) - 0.5) * 0.45 * ab + Math.sin(a * 0.3 + i) * 0.03, y, boca.z - 0.05 - random(`sz${i}`) * 0.2 * ab), r});
    }
  }
  // nuvem de bolhas da entrada na água (cai B)
  if (entrada >= 0 && f >= entrada) {
    const t = f - entrada;
    for (let i = 0; i < 60; i++) {
      const a = random(`ea${i}`) * Math.PI * 2, d = random(`ed${i}`) * 0.5, s0 = random(`es${i}`);
      const y = AGUA - 0.1 - s0 * 1.3 * Math.min(1, t / 8) + t * 0.025 * (0.5 + s0);
      if (y > AGUA - 0.02 || t > 50) continue;
      bolhas.push({p: V(Math.cos(a) * (d + t * 0.006), y, PZ - 0.9 + Math.sin(a) * (d + t * 0.006)), r: 0.015 + s0 * 0.05});
    }
  }
  const embaixo = cam.y < AGUA;
  mats.caustica.repeat.set(2.5, 5); mats.caustica.offset.set(f * 0.0021, f * 0.0013);
  mats.caustica2.repeat.set(2, 4); mats.caustica2.offset.set(-f * 0.0017, f * 0.0011);
  {
    const pos = bandeira.geometry.getAttribute('position') as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) { const x = (i % 13) / 12; pos.setZ(i, Math.sin(f * 0.25 + x * 5) * 0.08 * x); }
    pos.needsUpdate = true;
  }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 400);
    c.position.copy(cam); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!inst && !!extras;
  const fundoDiv = embaixo ? 'linear-gradient(180deg,#5fc3ea 0%,#1f7fb3 45%,#0d4a75 100%)' : 'linear-gradient(180deg,#4fb0ff 0%,#bfe6ff 62%,#ffe2b0 100%)';

  return (
    <div style={{position: 'absolute', inset: 0, background: fundoDiv}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: [4, 1, 6], near: 0.03, far: 400}}>
        <Cam pos={cam} alvo={alvo} fov={fov} roll={roll} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={!embaixo} forca={0.6} />
        {embaixo ? <fog attach="fog" args={['#1e7fb0', 0.6, 9.5]} /> : <fog attach="fog" args={['#cfe6ff', 30, 120]} />}
        <hemisphereLight args={['#ffffff', embaixo ? '#2a7fb0' : '#b9b2a0', embaixo ? 1.7 : 1.4]} />
        <directionalLight position={[5, 10, 7]} intensity={embaixo ? 1.6 : 2.4} color="#fff3dc" />
        {/* deck de concreto em volta (4 retângulos, deixa o buraco da piscina) */}
        {[[0, PZ + 10.45, 60, 20], [0, -PZ - 10.45, 60, 20], [PX + 10.45, 0, 20, PZ * 2 + 0.9], [-PX - 10.45, 0, 20, PZ * 2 + 0.9]].map(([x, z, w, d], i) => (
          <mesh key={i} position={[x, -0.02, z]} rotation={[-Math.PI / 2, 0, 0]}>
            <planeGeometry args={[w, d]} />
            <meshStandardMaterial map={rep(tex.concrete_floor_02_diff, 7, 7)} roughness={0.95} />
          </mesh>
        ))}
        <primitive object={cenario} />
        {/* luz dançando no fundo (cáustica) */}
        <mesh position={[0, FUNDO + 0.012, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[PX * 2, PZ * 2]} />
          <meshBasicMaterial map={mats.caustica} transparent opacity={0.32} blending={THREE.AdditiveBlending} depthWrite={false} />
        </mesh>
        {/* superfície da água: de cima (translúcida) e de baixo (espelho claro) */}
        <mesh position={[0, AGUA, 0]} rotation={[-Math.PI / 2, 0, 0]}>
          <planeGeometry args={[PX * 2, PZ * 2]} />
          <meshStandardMaterial color="#29a3dc" transparent opacity={0.5} roughness={0.08} metalness={0.15} depthWrite={false} />
        </mesh>
        <mesh position={[0, AGUA - 0.002, 0]} rotation={[Math.PI / 2, 0, 0]}>
          <planeGeometry args={[PX * 2, PZ * 2]} />
          <meshBasicMaterial color="#8fdcf5" transparent opacity={0.9} depthWrite={false} />
        </mesh>
        <mesh position={[0, AGUA - 0.004, 0]} rotation={[Math.PI / 2, 0, 0]}>
          <planeGeometry args={[PX * 2, PZ * 2]} />
          <meshBasicMaterial map={mats.caustica2} transparent opacity={0.18} blending={THREE.AdditiveBlending} depthWrite={false} />
        </mesh>
        {/* bandeira */}
        <primitive object={bandeira} position={[-PX - 2.6 + 0.95, 6.3, PZ - 1.5]} />
        {mostraPlaca && fase !== 'sobe' && <primitive object={placa} position={[0, 2.6, -PZ - 4.48]} />}
        {mostraPlaca && fase === 'sobe' && (
          <group position={[PX + 3.2, 0, PZ - 4.4 + 2.3]} rotation={[0, -Math.PI / 2, 0]} scale={0.75}>
            {[-1.9, 1.9].map((x, i) => <mesh key={i} position={[x, 2.75, 0]} material={mats.cromo}><cylinderGeometry args={[0.05, 0.05, 5.5, 8]} /></mesh>)}
            <primitive object={placa} position={[0, 4.75, 0.03]} />
          </group>
        )}
        {/* personagem amarrado e instrutor */}
        {extras && <primitive object={extras.corpo} />}
        {corpoInst && iPos && <primitive object={corpoInst} />}
        {/* máscara no chão */}
        {mascNoChao && <primitive object={mascChao} position={[0, FUNDO + 0.05, PZ - 4.2]} rotation={[-0.15, 0.5, 0]} scale={1.8} />}
        {/* bolhas */}
        {bolhas.map((b, i) => (
          <mesh key={i} position={b.p} material={mats.bolha}><sphereGeometry args={[b.r, 10, 8]} /></mesh>
        ))}
        {/* seta do empuxo (pra cima) */}
        {seta && f >= seta.f0 && (() => {
          const sc = interpolate(f - seta.f0, [0, 6], [0, 1], cl);
          return (
            <group position={seta.p} scale={sc}>
              <mesh position={[0, 0.35, 0]} material={mats.amarelo}><cylinderGeometry args={[0.07, 0.07, 0.7, 12]} /></mesh>
              <mesh position={[0, 0.85, 0]} material={mats.amarelo}><coneGeometry args={[0.17, 0.32, 14]} /></mesh>
            </group>
          );
        })()}
        {/* bolhas que saem do azulejo no chute (respira B) */}
        {pe >= 0 && Array.from({length: 18}, (_, i) => {
          const t = (f - pe) / 30, a = random(`pe${i}`) * Math.PI * 2, d = 0.15 + random(`pd${i}`) * 0.35;
          return <mesh key={i} position={[0.1 + Math.cos(a) * d * (0.5 + t), FUNDO + 0.05 + t * (0.3 + random(`ph${i}`) * 0.6), PZ - 1.6 + Math.sin(a) * d * (0.5 + t)]} material={mats.bolha}><sphereGeometry args={[0.02 + random(`pr${i}`) * 0.03, 8, 6]} /></mesh>;
        })}
        {/* espuma e respingos onde ele sai da água (sobe A) */}
        {saida >= 0 && f >= saida && f < saida + 40 && Array.from({length: 26}, (_, i) => {
          const t = (f - saida) / 30, a = random(`sa${i}`) * Math.PI * 2, v = 0.6 + random(`sv${i}`) * 0.8;
          const y = AGUA + v * t * 1.6 - 2.4 * t * t; if (y < AGUA - 0.02) return null;
          return <mesh key={i} position={[0.1 + Math.cos(a) * v * t * 0.8, y, PZ - 4.4 + Math.sin(a) * v * t * 0.8]} material={mats.espuma}><sphereGeometry args={[0.035, 8, 6]} /></mesh>;
        })}
        {saida >= 0 && (
          <mesh position={[0.1, AGUA + 0.005, PZ - 4.4]} rotation={[-Math.PI / 2, 0, 0]}>
            <ringGeometry args={[0.35 + Math.min(1, f / 30) * 0.6, 0.45 + Math.min(1, f / 30) * 0.8, 32]} />
            <meshBasicMaterial color="#ffffff" transparent opacity={0.6 * (1 - Math.min(1, f / 45))} depthWrite={false} />
          </mesh>
        )}
        {/* partículas boiando (profundidade) quando embaixo d'água */}
        {embaixo && Array.from({length: 40}, (_, i) => (
          <mesh key={i} position={[(random(`px${i}`) - 0.5) * PX * 2, FUNDO + 0.2 + random(`py${i}`) * 2.2 + Math.sin(f * 0.03 + i) * 0.05, (random(`pz${i}`) - 0.5) * PZ * 2]}>
            <sphereGeometry args={[0.008, 6, 4]} /><meshBasicMaterial color="#e6fbff" transparent opacity={0.6} />
          </mesh>
        ))}
      </ThreeCanvas>
      {embaixo && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: 'linear-gradient(180deg, rgba(160,235,255,0.18) 0%, rgba(10,60,100,0) 40%, rgba(5,30,60,0.25) 100%)'}} />}
      {panico > 0 && <div style={{position: 'absolute', inset: 0, pointerEvents: 'none', background: `rgba(200,20,20,${0.16 * panico})`, mixBlendMode: 'multiply'}} />}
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

// máscara de mergulho de brinquedo: armação preta, vidro azulado e alça
function mascara(m: {preto: THREE.Material; vidroMasc: THREE.Material; amarelo: THREE.Material}) {
  const g = new THREE.Group();
  const arm = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.09, 0.05), m.amarelo); g.add(arm);
  const vid = new THREE.Mesh(new THREE.BoxGeometry(0.17, 0.065, 0.02), m.vidroMasc); vid.position.z = 0.03; g.add(vid);
  const nariz = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.04, 0.04), m.preto); nariz.position.set(0, -0.055, 0.01); g.add(nariz);
  const alca = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.008, 6, 20, Math.PI), m.preto); alca.rotation.set(Math.PI / 2, 0, 0); alca.position.z = -0.02; alca.scale.set(1, 1.2, 1); g.add(alca);
  return g;
}
