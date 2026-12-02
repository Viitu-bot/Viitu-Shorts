import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';

// vd027 (versão BRINQUEDO — dono 02/12: "estilo de animação que combinasse mais com o personagem, cenário com mais detalhes e motions
// na tela para exemplificar"). Carros de brinquedo (Cartoon Low Poly Car, antonmoek, CC BY), casas/prédios de desenho, árvores, nuvens
// e sol feitos no mesmo estilo; BALÕES e ETIQUETAS na tela explicam cada passo. Mesmas fases/eventos da versão realista.
// Carros andam para −z; a traseira (luz de freio) fica em +z. Eventos em quadros (30 fps).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const COMP = 4.3, SP = 6.6, V0 = 0.26;
const CORES = ['#ff5a4d', '#4da3ff', '#ffd23f', '#5ed38a', '#b57bff', '#ff9a3c', '#3fd6d0', '#ff7eb6', '#9be15d', '#e9ecef'];

type Carro = {g: THREE.Group; corpo: THREE.Group; luzes: THREE.Mesh[]; glow: THREE.Sprite[]};

const glowTex = (() => {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const x = c.getContext('2d')!; const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.3, 'rgba(255,255,255,0.5)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 64);
  return new THREE.CanvasTexture(c);
})();

const montarCarro = (m: THREE.Group, cor: string, escala = 1): Carro => {
  const c = m.clone(true);
  const luzes: THREE.Mesh[] = [];
  const lixo: THREE.Object3D[] = [];
  c.traverse((o) => { const me = o as THREE.Mesh; if (me.isMesh && ((me.material as THREE.Material).name === 'Floor')) lixo.push(me); });   // o modelo traz um "chão" transparente: sai
  lixo.forEach((o) => o.parent?.remove(o));
  c.traverse((o) => {
    const me = o as THREE.Mesh; if (!me.isMesh) return;
    me.castShadow = true; me.receiveShadow = true;
    const mat = (me.material as THREE.MeshStandardMaterial).clone();
    const nome = mat.name || '';
    if (nome === 'Mat.1_3') { mat.color = new THREE.Color(cor); mat.roughness = 0.45; mat.metalness = 0.1; }          // carroceria
    if (nome === 'Mat.1_0') { mat.emissive = new THREE.Color('#ff1a0a'); mat.emissiveIntensity = 0.15; mat.toneMapped = false; luzes.push(me); }   // lanterna
    me.material = mat;
  });
  c.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(c);
  const t = box.getSize(new THREE.Vector3());
  const ax: 'x' | 'z' = t.x > t.z ? 'x' : 'z';
  const comprimento = ax === 'x' ? t.x : t.z;
  let rear = 1;
  if (luzes.length) { const cb = new THREE.Box3(); luzes.forEach((l) => cb.expandByObject(l)); rear = cb.getCenter(new THREE.Vector3())[ax] >= 0 ? 1 : -1; }
  const orient = new THREE.Group(); orient.add(c);
  orient.rotation.y = ax === 'z' ? (rear > 0 ? 0 : Math.PI) : (rear > 0 ? -Math.PI / 2 : Math.PI / 2);
  const s = (COMP / comprimento) * escala;
  orient.scale.setScalar(s);
  orient.position.y = (t.y * s) / 2 - box.getCenter(new THREE.Vector3()).y * s;
  const corpo = new THREE.Group(); corpo.add(orient);
  const g = new THREE.Group(); g.add(corpo);
  const glow: THREE.Sprite[] = [];
  [-0.62, 0.62].forEach((x) => {
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: glowTex ?? undefined, color: '#ff2a10', blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, opacity: 0}));
    sp.position.set(x, 0.7, (COMP * escala) / 2 + 0.1); sp.scale.set(1.7, 1.3, 1); sp.renderOrder = 5; corpo.add(sp); glow.push(sp);
  });
  return {g, corpo, luzes, glow};
};

type Par = {tb: number; k: number; db?: number; v0?: number; acelera?: number};
const estado = (f: number, z0: number, p: Par) => {
  const db = p.db ?? 14, v0 = p.v0 ?? V0;
  let z = z0;
  for (let q = 0; q < Math.floor(f); q++) {
    let v = v0;
    if (q >= p.tb) { const r = Math.min(1, (q - p.tb) / db); v = v0 * (1 - p.k * (r * r * (3 - 2 * r))); }
    if (p.acelera !== undefined && q >= p.acelera) { const r = Math.min(1, (q - p.acelera) / 12); v = v + 0.55 * (r * r); }
    z -= v;
  }
  const dt = f - p.tb;
  const freio = f >= p.tb ? Math.min(1, (f - p.tb) / 3) * (p.acelera !== undefined && f >= p.acelera ? 0 : 1) : 0;
  const osc = dt >= 0 ? Math.exp(-dt / 8) * Math.sin(dt * 0.4) : 0;                 // mergulho → quique → assenta
  const A = 0.05 * (0.4 + p.k);                                                       // brinquedo: pulinho um pouco mais vivo
  return {z, freio, pitch: -osc * A * (1 + 0.5 * p.k), y: Math.abs(osc) * 0.16 * (0.3 + p.k)};
};
const aplicar = (c: Carro, x: number, f: number, z0: number, p: Par, rotY = 0) => {
  const e = estado(f, z0, p);
  c.g.position.set(x, 0, e.z); c.g.rotation.y = rotY;
  c.corpo.rotation.x = e.pitch; c.corpo.position.y = e.y;
  c.luzes.forEach((l) => { (l.material as THREE.MeshStandardMaterial).emissiveIntensity = 0.15 + 3.2 * e.freio; });
  c.glow.forEach((g) => { (g.material as THREE.SpriteMaterial).opacity = 0.9 * e.freio; });
  return e;
};

// ---- cenário de brinquedo (formas simples e cores vivas; os de fundo ficam em neblina) ----
const Arvore: React.FC<{x: number; z: number; s?: number; c?: string}> = ({x, z, s = 1, c = '#2fb25a'}) => (
  <group position={[x, 0, z]} scale={s}>
    <mesh position={[0, 0.9, 0]} castShadow><cylinderGeometry args={[0.28, 0.4, 1.8, 8]} /><meshStandardMaterial color="#8b5a2b" flatShading /></mesh>
    <mesh position={[0, 3.0, 0]} castShadow><coneGeometry args={[1.9, 3.0, 8]} /><meshStandardMaterial color={c} flatShading /></mesh>
    <mesh position={[0, 4.4, 0]} castShadow><coneGeometry args={[1.4, 2.4, 8]} /><meshStandardMaterial color={c} flatShading /></mesh>
  </group>
);
const ArvoreRedonda: React.FC<{x: number; z: number; s?: number}> = ({x, z, s = 1}) => (
  <group position={[x, 0, z]} scale={s}>
    <mesh position={[0, 1.1, 0]} castShadow><cylinderGeometry args={[0.3, 0.42, 2.2, 8]} /><meshStandardMaterial color="#9a6a3a" flatShading /></mesh>
    <mesh position={[0, 3.3, 0]} castShadow><icosahedronGeometry args={[2.0, 1]} /><meshStandardMaterial color="#58c95a" flatShading /></mesh>
  </group>
);
const Nuvem: React.FC<{x: number; y: number; z: number; s?: number}> = ({x, y, z, s = 1}) => (
  <group position={[x, y, z]} scale={s}>
    {[[0, 0, 0, 5], [5, -0.6, 0.5, 4], [-5, -0.8, 0, 3.6], [2.4, 1.8, 0, 3.4], [-2.4, 1.5, 0.4, 3.2]].map(([a, b, c, r], i) => (
      <mesh key={i} position={[a, b, c]}><icosahedronGeometry args={[r, 1]} /><meshBasicMaterial color="#fff6ea" /></mesh>
    ))}
  </group>
);
const Poste: React.FC<{z: number; x: number}> = ({z, x}) => (
  <group position={[x, 0, z]}>
    <mesh position={[0, 3.2, 0]} castShadow><cylinderGeometry args={[0.12, 0.16, 6.4, 8]} /><meshStandardMaterial color="#6c5ce7" /></mesh>
    <mesh position={[x > 0 ? -1.1 : 1.1, 6.35, 0]}><boxGeometry args={[2.2, 0.16, 0.16]} /><meshStandardMaterial color="#6c5ce7" /></mesh>
    <mesh position={[x > 0 ? -2.1 : 2.1, 6.1, 0]}><sphereGeometry args={[0.38, 12, 10]} /><meshBasicMaterial color="#ffe08a" toneMapped={false} /></mesh>
  </group>
);

type Balao = {txt: string; f0: number; f1?: number; w?: THREE.Vector3; s?: [number, number]; cor?: 'v' | 'b' | 'g'; tam?: number};

export const TransitoToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri']);
  const mCar = useModelo('toy_car.glb');
  const mCasa = useModelo('toy_house.glb');
  const mPred = useModelo('toy_building.glb');
  const mCone = useModelo('toy_cone.glb');
  const usaPers = fase === 'motorista' || fase === 'mas';
  const pers = usePersonagem(usaPers ? 'pers_chibi.glb' : '', 0.62, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);

  const frota = useMemo(() => {
    if (!mCar) return null;
    const principal = Array.from({length: fase === 'anel' ? 14 : 10}, (_, i) => montarCarro(mCar, CORES[i % CORES.length], 0.96 + (i % 3) * 0.04));
    const lado = Array.from({length: fase === 'anel' ? 0 : 6}, (_, i) => montarCarro(mCar, CORES[(i * 3 + 2) % CORES.length]));
    return {principal, lado};
  }, [mCar, fase]);
  const prop = (m: THREE.Group | null, alvo: number) => {
    if (!m) return null;
    const c = m.clone(true); const t = m.userData.tamanho as THREE.Vector3;
    c.scale.setScalar(alvo / Math.max(t.x, t.y, t.z)); c.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(c); c.position.y -= b.min.y;
    c.traverse((o) => { const me = o as THREE.Mesh; if (me.isMesh) { me.castShadow = true; me.receiveShadow = true; } });
    const g = new THREE.Group(); g.add(c); return g;
  };
  const casas = useMemo(() => (mCasa ? Array.from({length: 7}, () => prop(mCasa, 7.5)!) : []), [mCasa]);
  const preds = useMemo(() => (mPred ? Array.from({length: 4}, () => prop(mPred, 14)!) : []), [mPred]);
  const cones = useMemo(() => (mCone ? Array.from({length: 6}, () => prop(mCone, 0.9)!) : []), [mCone]);

  let cam: [number, number, number] = [0, 3, 8], alvo: [number, number, number] = [0, 0.8, 0];
  let persEl: React.ReactNode = null;
  let ringEl: React.ReactNode = null;
  const baloes: Balao[] = [];
  const mao = (a: number) => Math.sin(f * 1.7) * a;
  const WP = (c: Carro, dy = 2.4) => new THREE.Vector3(c.g.position.x, dy, c.g.position.z);

  if (frota) {
    const fila = frota.principal, lado = frota.lado;
    const ladoPar = (j: number, base: number): Par => ({tb: base + j * 3, k: 0.9, v0: V0 * 0.9});
    const moveLado = (base: number) => lado.forEach((c, j) => aplicar(c, 3.7, f, 4 + j * 8.5, ladoPar(j, base)));
    const moveFila = (tb0: number, lag: number, kk: (i: number) => number, n = 10) =>
      fila.slice(0, n).forEach((c, i) => aplicar(c, 0, f, i * SP, {tb: tb0 + i * lag, k: kk(i)}));

    if (fase === 'motorista') {
      aplicar(fila[0], 0, f, 0, {tb: 9999, k: 0, v0: 0});
      fila.slice(1, 4).forEach((c, i) => aplicar(c, 0, f, (i + 1) * SP, {tb: 9999, k: 0, v0: 0}));
      lado.forEach((c, j) => aplicar(c, 3.7, f, 2 + j * 8, {tb: 9999, k: 0, v0: 0}));
      fila.slice(4).forEach((c) => { c.g.visible = false; });
      if (pers) {
        const respira = Math.sin(f * 0.18) * 0.02;
        posar(pers, {'RightArm': [-1.15, 0, -0.25], 'RightForeArm': [-0.3, 0, 0], 'LeftArm': [-1.1, 0, 0.25], 'LeftForeArm': [-0.3, 0, 0], 'Head': [respira, Math.sin(f * 0.1) * 0.1, 0.06]});
        persEl = <group position={[-0.42, pers.alt / 2 + 0.9, -0.35]} rotation={[0, Math.PI, 0]}><primitive object={pers.cena} /></group>;
      }
      const d = interpolate(f, [0, dur], [5.2, 3.9], suave);
      cam = [-0.42 + mao(0.004), 1.5 + k * 0.02, -0.35 - d];
      alvo = [-0.42, 1.2, -0.4];
      baloes.push({txt: 'SEM BATIDA', f0: e('batida', 11), f1: e('obra', 35) + 6, s: [0.3, 0.2], cor: 'b'}, {txt: 'SEM OBRA', f0: e('obra', 35), s: [0.7, 0.2], cor: 'b'}, {txt: '?!', f0: Math.max(e('obra', 35) + 4, 40), s: [0.5, 0.34], cor: 'v', tam: 1.5});
    } else if (fase === 'parou') {
      moveFila(e('p0', 6), 5, () => 0.95);
      moveLado(14);
      cam = [interpolate(k, [0, 1], [-3.6, -1.4]) + mao(0.01), interpolate(k, [0, 1], [9.5, 6.8]), interpolate(k, [0, 1], [48, 33])];
      alvo = [0.8, 0.6, -20];
      baloes.push({txt: 'PISTA LIVRE', f0: 4, w: new THREE.Vector3(0.5, 3.2, -26), cor: 'g', tam: 1.1}, {txt: 'PAROU TUDO', f0: 30, w: WP(fila[6], 3.0), cor: 'v'});
    } else if (fase === 'freou') {
      const tb = e('freia', 9);
      aplicar(fila[0], 0, f, 0, {tb, k: 0.45});
      lado.forEach((c) => { c.g.visible = false; });
      fila.slice(1).forEach((c) => { c.g.visible = false; });
      const z0 = fila[0].g.position.z;
      const ang = interpolate(k, [0, 1], [0.5, -0.3]);
      const dist = interpolate(k, [0, 1], [5.6, 4.2], suave);
      cam = [Math.sin(ang) * 1.6 + mao(0.003), 0.7 + k * 0.1, z0 + COMP / 2 + dist];
      alvo = [0, 0.85, z0 + COMP / 2];
      baloes.push({txt: 'FREOU DE LEVE', f0: tb, s: [0.5, 0.2], cor: 'v'});
    } else if (fase === 'mais') {
      const tb = e('freia', 8);
      aplicar(fila[0], 0, f, 0, {tb, k: 0.45});
      aplicar(fila[1], 0, f, SP, {tb: tb + 8, k: 1.0});
      aplicar(fila[2], 0, f, 2 * SP, {tb: tb + 13, k: 1.0});
      fila.slice(3).forEach((c) => { c.g.visible = false; });
      lado.forEach((c) => { c.g.visible = false; });
      const zc = (fila[0].g.position.z + fila[1].g.position.z) / 2;
      cam = [interpolate(k, [0, 1], [-4.6, -3.2]) + mao(0.004), 1.7 + k * 0.1, fila[1].g.position.z + interpolate(k, [0, 1], [9.5, 7.5])];
      alvo = [0.1, 0.65, zc - 0.5];
      baloes.push({txt: 'FREIA UM POUCO', f0: tb + 2, w: WP(fila[0], 2.6), cor: 'b', tam: 0.85}, {txt: 'FREIA MAIS!', f0: tb + 9, w: WP(fila[1], 2.9), cor: 'v', tam: 1.15});
    } else if (fase === 'cascata') {
      moveFila(e('p0', 2), 3, (i) => 0.9 + 0.01 * i);
      moveLado(8);
      cam = [interpolate(k, [0, 1], [-1.0, 0.6]) + mao(0.01), interpolate(k, [0, 1], [3.4, 4.6]), interpolate(k, [0, 1], [74, 61])];
      alvo = [0.4, 0.9, 5];
      baloes.push({txt: 'TODO MUNDO PAROU!', f0: 22, s: [0.5, 0.2], cor: 'v', tam: 1.15});
    } else if (fase === 'mas') {
      const ta = e('acelera', 6);
      aplicar(fila[0], 0, f, 0, {tb: -40, k: 1, acelera: ta});
      fila.slice(1, 4).forEach((c, i) => aplicar(c, 0, f, (i + 1) * SP - 2.2, {tb: -30, k: 1}));
      fila.slice(4).forEach((c) => { c.g.visible = false; });
      lado.forEach((c, j) => aplicar(c, 3.7, f, 6 + j * 8, {tb: -20, k: 1}));
      const zc = fila[0].g.position.z;
      if (pers) {
        const sh = interpolate(f, [10, 17, 29], [0, 1, 0.7], cl);
        posar(pers, {'RightArm': [-0.9 * sh - 0.3, 0, -0.8 * sh], 'RightForeArm': [-0.4 * sh, 0, -0.5 * sh], 'LeftArm': [-0.9 * sh - 0.3, 0, 0.8 * sh], 'LeftForeArm': [-0.4 * sh, 0, 0.5 * sh], 'Head': [0, 0.35 * sh, 0.18 * sh]});
        persEl = (
          <group position={[0, 0, zc]} rotation={[fila[0].corpo.rotation.x, 0, 0]}><group position={[0, fila[0].corpo.position.y, 0]}>
            <group position={[-0.42, pers.alt / 2 + 0.9, -0.35]} rotation={[0, Math.PI, 0]}><primitive object={pers.cena} /></group>
          </group></group>
        );
      }
      cam = [-0.42 + mao(0.004), 1.5, zc - 4.6 - interpolate(k, [0, 1], [0, 0.5])];
      alvo = [-0.42, 1.2, zc - 0.4];
      baloes.push({txt: 'EU?!', f0: 12, s: [0.5, 0.24], cor: 'v', tam: 1.5});
    } else if (fase === 'onda') {
      moveFila(e('p0', 4), 4, () => 0.9);
      moveLado(10);
      const zc = interpolate(k, [0, 1], [8, 52]);
      cam = [-6.0 + mao(0.01), interpolate(k, [0, 1], [3.2, 4.6]), zc + 8];
      alvo = [0, 0.8, zc - 1];
      baloes.push({txt: '⬅ A FREADA ANDA PRA TRÁS', f0: 4, s: [0.5, 0.16], cor: 'v', tam: 1.0});
    } else if (fase === 'anel') {
      const R = 17, tDes = e('desfaz', 8);
      const des = interpolate(f, [tDes, dur - 2], [0, 1], suave);
      const omega = 0.006;
      ringEl = (
        <group>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, 0]} receiveShadow><ringGeometry args={[R - 3.2, R + 3.2, 96]} /><meshStandardMaterial color="#5a5f72" flatShading /></mesh>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.03, 0]}><ringGeometry args={[R - 0.07, R + 0.07, 96, 1]} /><meshBasicMaterial color="#fff3b0" /></mesh>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, 0]}><circleGeometry args={[R - 3.3, 64]} /><meshStandardMaterial color="#8be07a" flatShading /></mesh>
        </group>
      );
      const th7 = (7 / 14) * Math.PI * 2 + omega * f;
      frota.principal.forEach((c, i) => {
        const base = (i / 14) * Math.PI * 2;
        const cluster = Math.sin((i / 14) * Math.PI * 2 * 2) * 0.17;
        const th = base + omega * f + cluster * (1 - des);
        c.g.position.set(R * Math.cos(th), 0, R * Math.sin(th)); c.g.rotation.y = Math.PI - th;
        const verde = i === 7;
        const grupo = Math.max(0, Math.cos((i / 14) * Math.PI * 2 * 2 - 0.4));
        const freio = verde ? 0 : grupo * (1 - des);
        c.luzes.forEach((l) => { (l.material as THREE.MeshStandardMaterial).emissiveIntensity = 0.15 + 3.2 * freio; });
        c.glow.forEach((g) => { (g.material as THREE.SpriteMaterial).opacity = 0.9 * freio; });
        const osc = freio > 0.2 ? Math.sin(f * 0.5 + i) * 0.02 * freio : 0;
        c.corpo.rotation.x = osc; c.corpo.position.y = Math.abs(osc) * 3;
        if (verde) c.corpo.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && (m.material as any).name === 'Mat.1_3') (m.material as THREE.MeshStandardMaterial).color = new THREE.Color('#1fd05a'); });
      });
      const ang = interpolate(k, [0, 1], [0.6, 2.2]);
      const alt = interpolate(k, [0, 1], [125, 82]);
      cam = [Math.cos(ang) * 18, alt, Math.sin(ang) * 18];
      alvo = [R * Math.cos(th7) * 0.2 * k, 0, R * Math.sin(th7) * 0.2 * k];
      baloes.push({txt: 'UM CARRO SUAVE', f0: 6, w: new THREE.Vector3(R * Math.cos(th7), 4, R * Math.sin(th7)), cor: 'g', tam: 1.1}, {txt: 'A ONDA SOME', f0: 24, s: [0.5, 0.88], cor: 'g', tam: 1.1});
    }
  }

  // projeção mundo → tela (para colar o balão em cima do carro)
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fase === 'motorista' ? 34 : 42, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [(p.x * 0.5 + 0.5), (-p.y * 0.5 + 0.5)];
  };
  const pronta = pronto && !!mCar && !!mCasa && !!mPred && !!mCone && !!frota && (!usaPers || !!pers);
  const emRodovia = fase !== 'anel';
  const fundo = 'linear-gradient(180deg,#6ec6ff 0%,#a8e0ff 38%,#ffe3a8 62%,#ffb878 100%)';
  return (
    <div style={{position: 'absolute', inset: 0, background: fundo}}>
      <ThreeCanvas width={width} height={height} shadows gl={{alpha: true}} camera={{fov: fase === 'motorista' ? 34 : 42, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo={false} forca={0.55} />
        <fog attach="fog" args={['#ffd9a6', 80, 300]} />
        <hemisphereLight args={['#fff1d6', '#9bd36b', 1.5]} />
        <directionalLight position={[-14, 12, -20]} intensity={2.4} color="#ffd9a0" castShadow shadow-mapSize-width={1024} shadow-mapSize-height={1024}
          shadow-camera-left={-14} shadow-camera-right={14} shadow-camera-top={32} shadow-camera-bottom={-32} shadow-camera-near={1} shadow-camera-far={90} shadow-bias={-0.0006} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]} receiveShadow><planeGeometry args={[500, 500]} /><meshStandardMaterial color="#8fd46a" flatShading /></mesh>
        {/* sol de brinquedo e nuvens fofas */}
        <mesh position={[-46, 22, -150]}><sphereGeometry args={[9, 20, 16]} /><meshBasicMaterial color="#fff2a0" toneMapped={false} fog={false} /></mesh>
        {[[-30, 34, -120, 1.2], [28, 42, -150, 1.5], [-70, 30, -90, 1], [60, 28, -80, 1.1], [0, 46, -180, 1.6], [40, 36, 30, 1.1], [-45, 40, 40, 1.3]].map(([x, y, z, s], i) => <Nuvem key={i} x={x} y={y} z={z} s={s} />)}
        {emRodovia && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[1.85, 0, 20]} receiveShadow><planeGeometry args={[11, 280]} /><meshStandardMaterial color="#58607a" flatShading /></mesh>
            {[-3.65, 7.35].map((x) => <mesh key={x} rotation={[-Math.PI / 2, 0, 0]} position={[x, 0.02, 20]}><planeGeometry args={[0.28, 280]} /><meshBasicMaterial color="#fffdf0" /></mesh>)}
            {[0.1, 3.6].map((x) => Array.from({length: 36}, (_, i) => <mesh key={x + '_' + i} rotation={[-Math.PI / 2, 0, 0]} position={[x + 0.75, 0.02, -100 + i * 7]}><planeGeometry args={[0.2, 3]} /><meshBasicMaterial color="#fffdf0" /></mesh>))}
            {/* calçada e meio-fio coloridos */}
            {[-5.2, 8.9].map((x) => <mesh key={x} position={[x, 0.12, 20]} receiveShadow><boxGeometry args={[1.6, 0.24, 280]} /><meshStandardMaterial color="#e9e2d0" flatShading /></mesh>)}
            {Array.from({length: 12}, (_, i) => <Poste key={i} z={-90 + i * 26} x={9.4} />)}
            {Array.from({length: 18}, (_, i) => (i % 2 ? <Arvore key={i} x={(i % 4 < 2 ? -12 : 15) - (i % 3) * 3} z={-120 + i * 14} s={0.9 + (i % 3) * 0.25} c={i % 3 ? '#2fb25a' : '#3cc47a'} /> : <ArvoreRedonda key={i} x={(i % 4 < 2 ? -11 : 14) - (i % 3) * 2.5} z={-120 + i * 14} s={0.9 + (i % 3) * 0.2} />))}
            {casas.map((c, i) => <primitive key={'c' + i} object={c} position={[i % 2 ? 22 : -20, 0, -90 + i * 30]} rotation={[0, i % 2 ? -Math.PI / 2 : Math.PI / 2, 0]} />)}
            {preds.map((c, i) => <primitive key={'b' + i} object={c} position={[i % 2 ? 36 : -34, 0, -110 + i * 55]} rotation={[0, i % 2 ? -Math.PI / 2 : Math.PI / 2, 0]} />)}
            {cones.map((c, i) => <primitive key={'k' + i} object={c} position={[-4.1, 0, -40 + i * 18]} />)}
            {[[-60, -70, 26], [-90, -130, 36], [70, -100, 30], [100, -150, 40]].map(([x, z, r], i) => (
              <mesh key={i} position={[x, -r * 0.5, z]} scale={[1.7, 0.7, 1]}><sphereGeometry args={[r, 18, 12]} /><meshStandardMaterial color={i % 2 ? '#6ccf6a' : '#7ad97a'} flatShading /></mesh>
            ))}
          </group>
        )}
        {ringEl}
        {fase === 'anel' && (
          <group>
            {Array.from({length: 16}, (_, i) => { const a = (i / 16) * Math.PI * 2; const r = 31 + (i % 3) * 5; return i % 2 ? <Arvore key={i} x={Math.cos(a) * r} z={Math.sin(a) * r} s={1 + (i % 3) * 0.2} /> : <ArvoreRedonda key={i} x={Math.cos(a) * r} z={Math.sin(a) * r} s={1 + (i % 3) * 0.15} />; })}
            {casas.slice(0, 5).map((c, i) => { const a = (i / 5) * Math.PI * 2 + 0.4; return <primitive key={'ac' + i} object={c} position={[Math.cos(a) * 44, 0, Math.sin(a) * 44]} rotation={[0, -a + Math.PI / 2, 0]} />; })}
            {[[-26, -18], [24, 22], [-20, 26], [27, -16]].map(([x, z], i) => <Poste key={'ap' + i} x={x} z={z} />)}
          </group>
        )}
        {frota && frota.principal.map((c, i) => <primitive key={'p' + i} object={c.g} />)}
        {frota && frota.lado.map((c, i) => <primitive key={'l' + i} object={c.g} />)}
        {persEl}
        {usaPers && <pointLight position={[-0.4, 1.3, -0.3]} intensity={6} distance={3} color="#fff1d6" />}
      </ThreeCanvas>
      {/* BALÕES e ETIQUETAS na tela: explicam o que está acontecendo (dono 02/12) */}
      {baloes.map((b, i) => {
        const t = f - b.f0;
        if (t < 0 || (b.f1 !== undefined && f > b.f1)) return null;
        const pop = spring({frame: t, fps, config: {damping: 9, stiffness: 160, mass: 0.7}});
        const sai = b.f1 !== undefined ? interpolate(f, [b.f1 - 4, b.f1], [1, 0], cl) : 1;
        const [px0, py] = b.w ? projeta(b.w) : b.s!;
        const px = Math.min(0.72, Math.max(0.28, px0));
        const cor = b.cor === 'v' ? {bg: '#ff3b30', fg: '#fff'} : b.cor === 'g' ? {bg: '#2fcf6a', fg: '#fff'} : {bg: '#fff', fg: '#111'};
        const tam = (b.tam ?? 1) * 64;
        return (
          <div key={i} style={{position: 'absolute', left: `${px * 100}%`, top: `${py * 100}%`, transform: `translate(-50%,-100%) scale(${pop * sai})`, transformOrigin: '50% 100%', pointerEvents: 'none'}}>
            <div style={{background: cor.bg, color: cor.fg, fontFamily: 'Anton, Impact, sans-serif', fontSize: tam, lineHeight: 1.05, padding: '10px 26px 8px', borderRadius: 28, border: '7px solid #111', boxShadow: '0 8px 0 rgba(0,0,0,0.35)', whiteSpace: 'nowrap', letterSpacing: 1}}>{b.txt}</div>
            <div style={{width: 0, height: 0, margin: '-3px auto 0', borderLeft: '16px solid transparent', borderRight: '16px solid transparent', borderTop: '26px solid #111'}} />
          </div>
        );
      })}
      <Cinema />
    </div>
  );
};
