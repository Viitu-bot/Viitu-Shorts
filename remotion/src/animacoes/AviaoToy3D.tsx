import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd049 — Piloto e copiloto nunca comem a mesma comida. Mapa: projetos/vd049_piloto_comida/direcao.md
// Avião de brinquedo feito em código. O personagem do canal é o COMANDANTE (roupa 'piloto'); o copiloto é um bonequinho.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   cabine  · a cabine de passageiros vista da frente: sorrindo, aí todo mundo fica verde e a sacolinha sobe (b0), balão (b1)
//   comando · A: os dois pilotos de frente, bandeja de omelete com X vermelho · B (c2): close no comandante; "hora da janta" (b0),
//             o bife entra na bandeja (b1)
//   pouso   · A (até c2): os dois de frente comem o MESMO omelete e ficam verdes (b0) · B (c2): visto de trás, os dois
//             desabados, horizonte girando, alarme piscando; balão QUEM POUSA? (b1)
//   pose    · teste de pose (eventos ax/ay/az em centésimos)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const XS = [-1.05, -0.45, 0.45, 1.05];      // poltronas da cabine (2 + 2)
const LINHAS = 6;
const PELE = new THREE.Color('#e7b48f'), VERDE = new THREE.Color('#7fd45a');

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number; roll?: number}> = ({pos, alvo, fov, roll = 0}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(Math.sin(roll), Math.cos(roll), 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

const caixa = (w: number, h: number, d: number, mat: THREE.Material, x: number, y: number, z: number) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); return m;
};

// passageiro de brinquedo sentado (de frente pra +z local; o grupo é girado pra olhar a câmera)
const fazPassageiro = (i: number, mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  const cor = ['#c0392b', '#2e86c1', '#d4ac0d', '#7d3c98', '#1e8449', '#e67e22'][i % 6];
  const mCorpo = new THREE.MeshStandardMaterial({color: cor, roughness: 0.8});
  const mCab = new THREE.MeshStandardMaterial({color: PELE.clone().multiplyScalar(0.8 + (i % 3) * 0.12), roughness: 0.7});
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.5, 14), mCorpo); corpo.position.y = 0.78; g.add(corpo);
  const cab = new THREE.Group(); cab.position.y = 1.2; g.add(cab);
  const esf = new THREE.Mesh(new THREE.SphereGeometry(0.25, 18, 14), mCab); cab.add(esf);
  const cabelo = new THREE.Mesh(new THREE.SphereGeometry(0.26, 16, 10, 0, Math.PI * 2, 0, Math.PI * 0.55), new THREE.MeshStandardMaterial({color: ['#1b1b1b', '#5a3a22', '#c9a227', '#6e6e6e'][i % 4], roughness: 0.9}));
  cabelo.position.y = 0.02; cab.add(cabelo);
  [-0.085, 0.085].forEach((x) => { const o = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), mats.olho); o.position.set(x, 0.03, 0.225); cab.add(o); });
  const boca = new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 8), mats.boca); boca.position.set(0, -0.09, 0.225); boca.scale.set(1.2, 0.35, 0.4); cab.add(boca);
  const sac = new THREE.Group(); sac.visible = false;
  const s1 = new THREE.Mesh(new THREE.BoxGeometry(0.17, 0.2, 0.09), mats.sacola); sac.add(s1);
  const s2 = new THREE.Mesh(new THREE.BoxGeometry(0.17, 0.05, 0.05), mats.sacola); s2.position.set(0, 0.12, 0); sac.add(s2);
  sac.position.set(0, 1.04, 0.3); g.add(sac);
  g.userData = {mCorpo, mCab, cab, boca, sac, cor0: new THREE.Color(cor), pele0: mCab.color.clone()};
  return g;
};

const fazCabine = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(3.1, 0.06, 14, mats.carpete, 0, -0.03, 2.8));
  g.add(caixa(3.1, 0.06, 14, mats.teto, 0, 2.43, 2.8));
  [-1, 1].forEach((sx) => {
    g.add(caixa(0.06, 2.4, 14, mats.parede, sx * 1.55, 1.2, 2.8));
    g.add(caixa(0.5, 0.3, 14, mats.bin, sx * 1.3, 2.05, 2.8));
    for (let k = 0; k < 8; k++) {
      const z = 0.4 + k * 1.5;
      const j = new THREE.Mesh(new THREE.CircleGeometry(0.19, 20), mats.janela); j.scale.set(0.8, 1.15, 1); j.rotation.y = -sx * Math.PI / 2; j.position.set(sx * 1.515, 1.3, z); g.add(j);
      const mo = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.025, 6, 20), mats.moldura); mo.scale.set(0.8, 1.15, 1); mo.rotation.y = -sx * Math.PI / 2; mo.position.set(sx * 1.51, 1.3, z); g.add(mo);
    }
  });
  const pass: THREE.Group[] = [];
  for (let r = 0; r < LINHAS; r++) {
    const z = 0.6 + r * 1.5;
    XS.forEach((x, c) => {
      g.add(caixa(0.5, 0.12, 0.5, mats.assento, x, 0.45, z));
      g.add(caixa(0.5, 0.85, 0.12, mats.assento, x, 0.9, z + 0.28));
      g.add(caixa(0.34, 0.2, 0.1, mats.encosto, x, 1.4, z + 0.28));
      const p = fazPassageiro(r * 4 + c, mats); p.position.set(x, 0, z); p.rotation.y = Math.PI; g.add(p); pass.push(p);
    });
  }
  g.userData.pass = pass;
  return g;
};

// bonequinho copiloto (cabeção + quepe)
const fazCopiloto = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  const mCorpo = new THREE.MeshStandardMaterial({color: '#f1f3f6', roughness: 0.8});
  const mCab = new THREE.MeshStandardMaterial({color: '#d9a07a', roughness: 0.7});
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.32, 0.7, 16), mCorpo); corpo.position.y = 0.55; g.add(corpo);
  [-1, 1].forEach((sx) => {
    const b = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.42, 10), mCorpo); b.position.set(sx * 0.33, 0.5, 0.05); b.rotation.x = -0.3; g.add(b);
    [0, 1, 2].forEach((k) => { const l = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.025, 0.12), mats.ouro); l.position.set(sx * 0.27, 0.9 - k * 0.05, 0); g.add(l); });
  });
  const cab = new THREE.Group(); cab.position.y = 1.2; g.add(cab);
  cab.add(new THREE.Mesh(new THREE.SphereGeometry(0.46, 22, 16), mCab));
  const cabelo = new THREE.Mesh(new THREE.SphereGeometry(0.475, 18, 10, 0, Math.PI * 2, 0, Math.PI * 0.42), mats.cabeloCop); cabelo.position.y = 0.02; cabelo.rotation.x = -0.25; cab.add(cabelo);
  const quepe = new THREE.Mesh(new THREE.SphereGeometry(0.5, 22, 10, 0, Math.PI * 2, 0, Math.PI * 0.4), mats.quepe); quepe.position.y = 0.1; quepe.scale.set(1.04, 1, 1.04); cab.add(quepe);
  const faixa = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.52, 0.07, 24, 1, true), mats.ouro); faixa.position.y = 0.2; cab.add(faixa);
  const aba = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.03, 20, 1, false, -Math.PI * 0.5, Math.PI), mats.aba); aba.position.set(0, 0.18, 0.4); aba.scale.set(1.3, 1, 0.8); cab.add(aba);
  [-0.16, 0.16].forEach((x) => { const o = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 10), mats.olho); o.position.set(x, 0.0, 0.42); cab.add(o); });
  const nariz = new THREE.Mesh(new THREE.SphereGeometry(0.05, 10, 8), mCab); nariz.position.set(0, -0.08, 0.46); cab.add(nariz);
  const boca = new THREE.Mesh(new THREE.SphereGeometry(0.07, 12, 8), mats.boca); boca.position.set(0, -0.22, 0.42); boca.scale.set(1.4, 0.35, 0.4); cab.add(boca);
  g.userData = {mCorpo, mCab, cab, boca, pele0: mCab.color.clone()};
  return g;
};

const fazBandeja = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(0.7, 0.04, 0.46, mats.bandeja, 0, 0, 0));
  const prato = new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.19, 0.03, 20), mats.prato); prato.position.y = 0.035; g.add(prato);
  const omelete = new THREE.Group(); omelete.position.y = 0.07;
  const om = new THREE.Mesh(new THREE.SphereGeometry(0.5, 16, 10), mats.omelete); om.scale.set(0.34, 0.12, 0.24); omelete.add(om);
  const pr = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.025, 0.05), mats.presunto); pr.position.set(0.03, 0.065, 0.03); pr.rotation.y = 0.5; omelete.add(pr);
  g.add(omelete);
  const bife = new THREE.Group(); bife.position.y = 0.07; bife.scale.setScalar(0.001);
  const bf = new THREE.Mesh(new THREE.SphereGeometry(0.5, 16, 10), mats.bife); bf.scale.set(0.36, 0.09, 0.25); bife.add(bf);
  [-0.12, -0.04, 0.04, 0.12].forEach((x) => { const t = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.012, 0.2), mats.grelha); t.position.set(x, 0.046, 0); t.rotation.y = 0.6; bife.add(t); });
  const osso = new THREE.Mesh(new THREE.SphereGeometry(0.035, 10, 8), mats.prato); osso.position.set(-0.1, 0.05, 0.08); bife.add(osso);
  g.add(bife);
  const xis = new THREE.Group(); xis.visible = false; xis.position.y = 0.13;
  [Math.PI / 4, -Math.PI / 4].forEach((a) => { const b = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.045, 0.04), mats.xis); b.rotation.z = a; b.rotation.x = 0; xis.add(b); });
  g.add(xis);
  g.userData = {omelete, bife, xis};
  return g;
};

const fazCockpit = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  g.add(caixa(3.0, 0.06, 5.6, mats.pisoCom, 0, -0.03, -0.1));
  g.add(caixa(3.0, 0.06, 5.6, mats.tetoCom, 0, 2.3, -0.1));
  [-1, 1].forEach((sx) => g.add(caixa(0.06, 2.3, 5.6, mats.paredeCom, sx * 1.5, 1.15, -0.1)));
  { const pf = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 2.3), mats.paredeCom); pf.rotation.y = Math.PI; pf.position.set(0, 1.15, 2.7); g.add(pf); }
  // para-brisa: viga de cima, viga de baixo e dois pilares nas pontas
  const frente = new THREE.Group(); g.add(frente); g.userData.frente = frente;   // só aparece quando a câmera olha de trás
  frente.add(caixa(3.0, 0.4, 0.14, mats.painel, 0, 2.1, -2.3));
  frente.add(caixa(3.0, 1.0, 0.14, mats.painel, 0, 0.5, -2.3));
  [-1, 1].forEach((sx) => frente.add(caixa(0.3, 1.0, 0.14, mats.painel, sx * 1.35, 1.6, -2.3)));
  // painel de cima com botõezinhos
  g.add(caixa(1.5, 0.1, 1.0, mats.painel, 0, 2.22, -1.5));
  for (let i = 0; i < 24; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.03, 0.06), [mats.botaoA, mats.botaoV, mats.botaoB][i % 3]); b.position.set(-0.65 + (i % 8) * 0.185, 2.15, -1.2 - Math.floor(i / 8) * 0.28); g.add(b); }
  // painel de instrumentos
  g.add(caixa(2.8, 0.55, 0.8, mats.painel, 0, 0.85, -1.85));
  g.add(caixa(2.8, 0.07, 0.55, mats.escuro, 0, 1.14, -1.95));
  [-0.95, -0.32, 0.32, 0.95].forEach((x, i) => { const t = new THREE.Mesh(new THREE.PlaneGeometry(0.46, 0.3), i % 2 ? mats.telaV : mats.telaA); t.position.set(x, 0.95, -1.44); g.add(t); });
  const alarmes = [-0.2, 0.2].map((x) => { const a = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.04, 14), mats.alarmeOff); a.position.set(x, 1.19, -1.9); g.add(a); return a; });
  g.userData.alarmes = alarmes;
  g.add(caixa(0.4, 0.55, 1.3, mats.painel, 0, 0.28, -0.7));
  // manches
  [-0.55, 0.55].forEach((sx) => {
    const col = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.5, 8), mats.escuro); col.position.set(sx, 0.78, -1.3); col.rotation.x = 0.7; g.add(col);
    const vol = new THREE.Mesh(new THREE.TorusGeometry(0.14, 0.025, 8, 18), mats.escuro); vol.position.set(sx, 1.0, -1.1); g.add(vol);
    g.add(caixa(0.6, 0.14, 0.6, mats.poltrona, sx, 0.45, 0.45));
    g.add(caixa(0.6, 0.6, 0.14, mats.poltrona, sx, 0.8, 0.85));
  });
  return g;
};

// o mundo lá fora (céu, chão, nuvens); gira inteiro pra inclinar o horizonte
const fazMundo = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group(); g.position.set(0, 1.6, -4.5);
  const ceu = new THREE.Mesh(new THREE.PlaneGeometry(40, 20), mats.ceu); ceu.position.y = 10; g.add(ceu);
  const terra = new THREE.Mesh(new THREE.PlaneGeometry(40, 20), mats.terra); terra.position.y = -10; g.add(terra);
  const nuvens: THREE.Mesh[] = [];
  for (let i = 0; i < 8; i++) {
    const n = new THREE.Mesh(new THREE.SphereGeometry(1, 12, 8), mats.nuvem); n.scale.set(1.8 + random(`nv${i}`) * 1.4, 0.6, 0.5);
    n.position.set(-9 + i * 2.6, 1.2 + random(`ny${i}`) * 4, 0.1); g.add(n); nuvens.push(n);
  }
  g.userData.nuvens = nuvens;
  return g;
};

const tingir = (raiz: THREE.Object3D, k: number) => {
  const cor = new THREE.Color(1, 1, 1).lerp(VERDE, k);
  raiz.traverse((o) => { const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined; if (m && (o as THREE.Mesh).isMesh && m.color && (m as any).vertexColors) m.color.copy(cor); });
};

export const AviaoToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.5));
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'piloto');

  const mats = useMemo(() => ({
    carpete: new THREE.MeshStandardMaterial({color: '#35507f', roughness: 1}),
    teto: new THREE.MeshStandardMaterial({color: '#eef1f5', roughness: 0.8}),
    parede: new THREE.MeshStandardMaterial({color: '#dfe5ec', roughness: 0.8}),
    bin: new THREE.MeshStandardMaterial({color: '#e8ecf1', roughness: 0.6}),
    janela: new THREE.MeshBasicMaterial({color: '#9fd4ff'}),
    moldura: new THREE.MeshStandardMaterial({color: '#c4ccd6', roughness: 0.5}),
    assento: new THREE.MeshStandardMaterial({color: '#2c5aa0', roughness: 0.9}),
    encosto: new THREE.MeshStandardMaterial({color: '#f0f3f8', roughness: 0.9}),
    olho: new THREE.MeshStandardMaterial({color: '#111111', roughness: 0.4}),
    boca: new THREE.MeshStandardMaterial({color: '#5a1a1a', roughness: 0.6}),
    sacola: new THREE.MeshStandardMaterial({color: '#f7f7f2', roughness: 0.9}),
    pisoCom: new THREE.MeshStandardMaterial({color: '#4a4f58', roughness: 1}),
    tetoCom: new THREE.MeshStandardMaterial({color: '#b8bec8', roughness: 0.9}),
    paredeCom: new THREE.MeshStandardMaterial({color: '#c9ced6', roughness: 0.9}),
    painel: new THREE.MeshStandardMaterial({color: '#2b3038', roughness: 0.6}),
    escuro: new THREE.MeshStandardMaterial({color: '#16191e', roughness: 0.5}),
    telaA: new THREE.MeshBasicMaterial({color: '#25b8ff'}),
    telaV: new THREE.MeshBasicMaterial({color: '#2fe08a'}),
    botaoA: new THREE.MeshStandardMaterial({color: '#ffb02e', emissive: '#ffb02e', emissiveIntensity: 0.8}),
    botaoV: new THREE.MeshStandardMaterial({color: '#2fe08a', emissive: '#2fe08a', emissiveIntensity: 0.8}),
    botaoB: new THREE.MeshStandardMaterial({color: '#e8ecf1', roughness: 0.5}),
    alarmeOff: new THREE.MeshStandardMaterial({color: '#5a1212', roughness: 0.5}),
    alarmeOn: new THREE.MeshStandardMaterial({color: '#ff2020', emissive: '#ff1010', emissiveIntensity: 2.4}),
    poltrona: new THREE.MeshStandardMaterial({color: '#2f353d', roughness: 0.9}),
    ouro: new THREE.MeshStandardMaterial({color: '#e8c24a', roughness: 0.35, metalness: 0.7}),
    quepe: new THREE.MeshStandardMaterial({color: '#14213f', roughness: 0.7}),
    aba: new THREE.MeshStandardMaterial({color: '#0b0b0e', roughness: 0.3}),
    cabeloCop: new THREE.MeshStandardMaterial({color: '#4a2f1b', roughness: 0.9}),
    bandeja: new THREE.MeshStandardMaterial({color: '#8d939c', roughness: 0.5, metalness: 0.3}),
    prato: new THREE.MeshStandardMaterial({color: '#f4f4f0', roughness: 0.4}),
    omelete: new THREE.MeshStandardMaterial({color: '#f7d84a', roughness: 0.6}),
    presunto: new THREE.MeshStandardMaterial({color: '#f08a8a', roughness: 0.6}),
    bife: new THREE.MeshStandardMaterial({color: '#a4502a', roughness: 0.65}),
    grelha: new THREE.MeshStandardMaterial({color: '#3a1a0c', roughness: 0.8}),
    xis: new THREE.MeshStandardMaterial({color: '#ff2d2d', emissive: '#ff2d2d', emissiveIntensity: 0.7}),
    ceu: new THREE.MeshBasicMaterial({color: '#74bfff'}),
    terra: new THREE.MeshBasicMaterial({color: '#5f9e55'}),
    nuvem: new THREE.MeshBasicMaterial({color: '#ffffff'}),
  }), []);
  const cabine = useMemo(() => fazCabine(mats), [mats]);
  const cockpit = useMemo(() => fazCockpit(mats), [mats]);
  const mundo = useMemo(() => fazMundo(mats), [mats]);
  const copiloto = useMemo(() => fazCopiloto(mats), [mats]);
  const bandejas = useMemo(() => [fazBandeja(mats), fazBandeja(mats)], [mats]);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);

  // ---- estado do quadro -----------------------------------------------------------------------------------------------
  let cam = V(0, 1.6, -3.4), alvo = V(0, 1.05, 5), fov = 52, roll = 0;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
  let doente = 0, desaba = 0, alarme = 0, horizonte = 0, mostraCab = false, mostraCom = false, mostraMundo = false;
  let xis = 0, bife = 0;
  const baloes: Balao[] = [];

  if (fase === 'cabine') {
    mostraCab = true;
    const tv = e('b0', Math.round(dur * 0.45)), tb = e('b1', Math.round(dur * 0.7));
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(0.12 - k * 0.24, 1.62, -3.4 + k * 0.9); alvo = V(0, 1.0, 5); fov = 52;
    cabine.userData.pass.forEach((p: THREE.Group, i: number) => {
      const t0 = tv + (i * 7) % 12;
      const kk = interpolate(f, [t0, t0 + 6], [0, 1], cl);
      const u = p.userData;
      u.mCab.color.copy(u.pele0).lerp(VERDE, kk); u.mCorpo.color.copy(u.cor0).lerp(VERDE, kk * 0.35);
      u.boca.scale.set(1.2, 0.35 + kk * 1.1, 0.4); u.boca.position.y = -0.09 - kk * 0.02;
      u.sac.visible = kk > 0.6; u.sac.position.y = 0.9 + Math.min(1, (f - t0 - 4) / 6) * 0.16;
      u.cab.position.x = kk > 0 ? Math.sin(f * 1.3 + i) * 0.014 * kk : 0;
      u.cab.position.y = 1.2 + (kk > 0 ? Math.abs(Math.sin(f * 0.8 + i * 2)) * 0.015 : Math.sin(f * 0.15 + i) * 0.005);
    });
    if (f >= tb) baloes.push({txt: 'BLÉÉÉ!', f0: tb, s: [0.5, 0.58], cor: 'g', tam: 1.35});
  } else if (fase === 'comando') {
    mostraCom = true;
    const tj = e('b0', Math.round(dur * 0.6)), tb = e('b1', Math.round(dur * 0.85));
    xis = interpolate(f, [14, 22], [0, 1], cl);
    bife = interpolate(f, [tb, tb + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.8))});
    pose = {'Head': [0.04, Math.sin(f * 0.13) * 0.3, 0], 'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
    if (f < c2) {
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(0.05, 2.35 - k * 0.1, -4.6 + k * 0.4); alvo = V(0, 1.1, 0.3); fov = 48;
    } else {
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(-0.55 + k * 0.05, 1.9, -3.6 + k * 0.5); alvo = V(-0.55, 1.1, -0.2); fov = 46;
    }
    if (f >= tj) baloes.push({txt: 'HORA DA JANTA', f0: tj, s: [0.5, 0.43], cor: 'a', tam: 1.05});
  } else if (fase === 'pouso') {
    mostraCom = true;
    const tp = e('b0', Math.round(dur * 0.55)), tq = e('b1', Math.round(dur * 0.78));
    doente = interpolate(f, [tp, tp + 8], [0, 1], cl);
    desaba = interpolate(f, [tp + 4, tp + 18], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    horizonte = interpolate(f, [c2, dur], [0, 0.55], cl);
    alarme = f >= c2 ? 1 : 0;
    pose = {'Head': [0.04 + desaba * 1.0, Math.sin(f * 0.13) * 0.25 * (1 - desaba), 0], 'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
    if (f < c2) {
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(0.05, 2.35, -4.6 + k * 0.4); alvo = V(0, 1.1 - desaba * 0.1, 0.3); fov = 48;
    } else {
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(0.25 - k * 0.2, 2.3, 3.9 - k * 0.3); alvo = V(0, 1.35, -2.6); fov = 55; roll = horizonte * 0.25;
    }
    if (f >= tq) baloes.push({txt: 'QUEM POUSA?', f0: tq, s: [0.5, 0.44], cor: 'v', tam: 1.3});
  } else if (fase === 'pose') {
    mostraCom = true;
    const g = (k: string) => (eventos[k] ?? 0) / 100;
    pose = {'RightArm': [g('ax'), g('ay'), g('az')], 'LeftArm': [g('ax'), -g('ay'), -g('az')]};
    cam = V(0, 1.4, -3.5); alvo = V(0, 1.0, 0.3); fov = 46;
  }

  // ---- aplica -------------------------------------------------------------------------------------------------------
  const lado = (sx: number) => V(sx * 0.55, 0.0, 0.45);
  if (pers) {
    posar(pers, pose);
    if (fase === 'pouso' || fase === 'comando') tingir(pers.cena, doente);
  }
  if (corpo && mostraCom) {
    corpo.position.set(-0.55, 0.95 - desaba * 0.32, 0.45); corpo.rotation.set(0, Math.PI, 0); corpo.updateMatrixWorld(true);
  }
  copiloto.scale.setScalar(1.25); copiloto.position.set(0.55, -0.3 - desaba * 0.32, lado(1).z); copiloto.rotation.set(0, Math.PI, 0);
  {
    const u = copiloto.userData;
    u.mCab.color.copy(u.pele0).lerp(VERDE, doente); u.mCorpo.color.set('#f1f3f6').lerp(VERDE, doente * 0.35);
    u.cab.rotation.set(0.05 + desaba * 1.0, Math.sin(f * 0.13 + 1) * 0.3 * (1 - desaba), 0);
    u.boca.scale.set(1.4, 0.35 + doente * 0.9, 0.4);
  }
  // bandejas: omelete com X (comando) | omelete igual nos dois (pouso, sem X)
  bandejas.forEach((b, i) => {
    b.position.set(-0.55 + i * 1.1, 1.2, -1.85); b.rotation.set(0.1, 0, 0);
    const u = b.userData;
    u.xis.visible = fase === 'comando' && xis > 0 && !(i === 0 && bife > 0.05); u.xis.scale.setScalar(Math.max(0.01, xis));
    const trocaBife = i === 0 && fase === 'comando';
    u.omelete.scale.setScalar(trocaBife ? Math.max(0.001, 1 - bife) : 1);
    u.bife.scale.setScalar(trocaBife ? Math.max(0.001, bife) : 0.001);
  });
  if (mostraCom) {
    const al = cockpit.userData.alarmes as THREE.Mesh[];
    al.forEach((a, i) => { a.material = alarme && Math.floor(f / 4 + i) % 2 === 0 ? mats.alarmeOn : mats.alarmeOff; });
    mostraMundo = (fase === 'pouso' && f >= c2) || fase === 'pose';
    cockpit.userData.frente.visible = fase === 'pouso' && f >= c2;
    mundo.rotation.z = horizonte;
    (mundo.userData.nuvens as THREE.Mesh[]).forEach((n, i) => { n.position.x = -9 + i * 2.6 - ((f * 0.05) % 2.6); });
  }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 400);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#8fd0ff 0%,#cfeaff 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 50, position: [0, 1.6, -3], near: 0.05, far: 400}}>
        <Cam pos={cam} alvo={alvo} fov={fov} roll={roll} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.9} />
        <hemisphereLight args={['#ffffff', '#8a93a3', 1.6]} />
        <directionalLight position={[2, 6, -3]} intensity={1.8} color="#ffffff" />
        <pointLight position={[0, 2.0, fase === 'cabine' ? 3 : 0]} intensity={fase === 'cabine' ? 6 : 3} distance={12} color="#fff4dc" />
        {alarme > 0 && <pointLight position={[0, 1.4, -1.6]} intensity={Math.floor(f / 4) % 2 === 0 ? 5 : 0.5} distance={5} color="#ff3030" />}
        {mostraCab && <primitive object={cabine} />}
        {mostraCom && <primitive object={cockpit} />}
        {mostraMundo && <primitive object={mundo} />}
        {mostraCom && corpo && <primitive object={corpo} />}
        {mostraCom && <primitive object={copiloto} />}
        {mostraCom && bandejas.map((b, i) => <primitive key={`b${i}`} object={b} />)}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
