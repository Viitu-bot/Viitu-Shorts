import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';

// vd027 — engarrafamento fantasma · segue edicao/manual_3d.md (antecipação, peso real, câmera com intenção, AMBIENTAÇÃO do lugar real).
// Modelos (Sketchfab, CC BY 4.0): "Ace '11" e "Urban '10" (DanielZhabotinsky) + personagem do canal (joaobaltieri). Céu: Poly Haven (CC0).
// Cena: RODOVIA AO ENTARDECER (asfalto com faixas, guard-rail, postes, morros). Carros andam para −z; a traseira (luz de freio) fica em +z.
// Fases (uma por cena): motorista · parou · freou · mais · cascata · mas · onda · anel. Eventos em quadros (30 fps).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const COMP = 4.3;                 // comprimento do carro em metros
const SP = 6.6;                   // distância entre carros (centro a centro)
const V0 = 0.26;                  // m/quadro (~28 km/h)

type Carro = {g: THREE.Group; corpo: THREE.Group; luzes: THREE.Mesh[]; glow: THREE.Sprite[]; alt: number};

const glowTex = (() => {
  if (typeof document === 'undefined') return null;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const x = c.getContext('2d')!; const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.25, 'rgba(255,255,255,0.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 64);
  return new THREE.CanvasTexture(c);
})();

const montarCarro = (m: THREE.Group, cor: string, tint = true): Carro => {
  const c = m.clone(true);
  const luzes: THREE.Mesh[] = [];
  c.traverse((o) => {
    const me = o as THREE.Mesh; if (!me.isMesh) return;
    me.castShadow = true; me.receiveShadow = true;
    if (/badges/i.test(me.name)) { me.visible = false; return; }
    let anc: THREE.Object3D | null = me, freio = false;
    while (anc) { if (anc.name.includes('Brakelights')) freio = true; anc = anc.parent; }
    const mat = (me.material as THREE.MeshStandardMaterial).clone();
    if (freio) { mat.color = new THREE.Color('#5a0000'); mat.emissive = new THREE.Color('#ff1200'); mat.emissiveIntensity = 0.1; mat.toneMapped = false; luzes.push(me); }
    else if (tint && (mat.name || '').toLowerCase().includes('bodymat')) { mat.map = null; mat.color = new THREE.Color(cor); mat.roughness = 0.35; mat.metalness = 0.45; }
    else if (/transperent|glass|windshield|window/i.test(mat.name + ' ' + me.name) && !/brake/i.test(me.name)) { mat.transparent = true; mat.opacity = 0.22; mat.depthWrite = false; }
    me.material = mat;
  });
  c.updateMatrixWorld(true);
  const box = new THREE.Box3().setFromObject(c);
  const t = box.getSize(new THREE.Vector3());
  const ax: 'x' | 'z' = t.x > t.z ? 'x' : 'z';
  const comprimento = ax === 'x' ? t.x : t.z;
  let rear = 1;
  if (luzes.length) {
    const cb = new THREE.Box3(); luzes.forEach((l) => cb.expandByObject(l));
    rear = cb.getCenter(new THREE.Vector3())[ax] >= 0 ? 1 : -1;
  }
  const orient = new THREE.Group(); orient.add(c);
  orient.rotation.y = ax === 'z' ? (rear > 0 ? 0 : Math.PI) : (rear > 0 ? -Math.PI / 2 : Math.PI / 2);
  const s = COMP / comprimento;
  orient.scale.setScalar(s);
  orient.position.y = (t.y * s) / 2 - box.getCenter(new THREE.Vector3()).y * s;
  const corpo = new THREE.Group(); corpo.add(orient);
  const g = new THREE.Group(); g.add(corpo);
  const glow: THREE.Sprite[] = [];
  [-0.62, 0.62].forEach((x) => {
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: glowTex ?? undefined, color: '#ff2a10', blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, opacity: 0}));
    sp.position.set(x, 0.72, COMP / 2 + 0.08); sp.scale.set(1.5, 1.1, 1); sp.renderOrder = 5; corpo.add(sp); glow.push(sp);
  });
  return {g, corpo, luzes, glow, alt: t.y * s};
};

// freio de um carro numa fila: tb = quadro em que começa a frear, k = força (0..1: quanto da velocidade perde), lag entre carros
type Par = {tb: number; k: number; db?: number; v0?: number; acelera?: number};
const estado = (f: number, z0: number, p: Par) => {
  const db = p.db ?? 14, v0 = p.v0 ?? V0;
  let z = z0;
  for (let q = 0; q < Math.floor(f); q++) {
    let v = v0;
    if (q >= p.tb) { const r = Math.min(1, (q - p.tb) / db); v = v0 * (1 - p.k * (r * r * (3 - 2 * r))); }
    if (p.acelera !== undefined && q >= p.acelera) { const r = Math.min(1, (q - p.acelera) / 12); v = (v) + 0.55 * (r * r); }
    z -= v;
  }
  const dt = f - p.tb;
  const freio = f >= p.tb ? Math.min(1, (f - p.tb) / 3) * (p.acelera !== undefined && f >= p.acelera ? 0 : 1) : 0;
  const osc = dt >= 0 ? Math.exp(-dt / 8) * Math.sin(dt * 0.4) : 0;          // mergulho → quique → assenta (peso real)
  const A = 0.035 * (0.4 + p.k);
  return {z, freio, pitch: -osc * A * (1 + 0.5 * p.k), y: Math.abs(osc) * 0.11 * (0.3 + p.k)};
};

const aplicar = (c: Carro, x: number, f: number, z0: number, p: Par, rotY = 0) => {
  const e = estado(f, z0, p);
  c.g.position.set(x, 0, e.z); c.g.rotation.y = rotY;
  c.corpo.rotation.x = e.pitch; c.corpo.position.y = e.y;
  c.luzes.forEach((l) => { const m = l.material as THREE.MeshStandardMaterial; m.emissiveIntensity = 0.1 + 3.2 * e.freio; });
  c.glow.forEach((g) => { (g.material as THREE.SpriteMaterial).opacity = 0.85 * e.freio; });
  return e;
};

const Poste: React.FC<{z: number; x: number}> = ({z, x}) => (
  <group position={[x, 0, z]}>
    <mesh position={[0, 3.6, 0]} castShadow><cylinderGeometry args={[0.07, 0.1, 7.2, 8]} /><meshStandardMaterial color="#3a3f45" roughness={0.6} metalness={0.5} /></mesh>
    <mesh position={[x > 0 ? -1.2 : 1.2, 7.1, 0]}><boxGeometry args={[2.4, 0.08, 0.1]} /><meshStandardMaterial color="#3a3f45" /></mesh>
    <mesh position={[x > 0 ? -2.3 : 2.3, 7.0, 0]}><sphereGeometry args={[0.22, 10, 8]} /><meshBasicMaterial color="#ffd9a0" toneMapped={false} /></mesh>
  </group>
);

export const Transito3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri', 'asphalt_02_diff', 'grass_path_2_diff']);
  const mA = useModelo('carro_a.glb');
  const mB = useModelo('carro_b.glb');
  const usaPers = fase === 'motorista' || fase === 'mas';
  const pers = usePersonagem(usaPers ? 'pers_chibi.glb' : '', 0.62, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);

  const cores = ['#c0392b', '#d9dde0', '#33383d', '#e8c547', '#2b4f8a', '#b8bcc2', '#8e1b1b', '#e9e9e9', '#244b3a', '#cfd3d6'];
  const frota = useMemo(() => {
    if (!mA || !mB) return null;
    const principal = Array.from({length: fase === 'anel' ? 14 : 10}, (_, i) => montarCarro(i % 3 === 1 ? mB : mA, cores[i % cores.length]));
    const lado = Array.from({length: fase === 'anel' ? 0 : 6}, (_, i) => montarCarro(i % 2 ? mA : mB, cores[(i + 4) % cores.length]));
    return {principal, lado};
  }, [mA, mB, fase]);

  // texturas da rodovia: faixas pintadas num canvas (asfalto real por baixo)
  const faixas = useMemo(() => {
    if (typeof document === 'undefined') return null;
    const c = document.createElement('canvas'); c.width = 256; c.height = 512;
    const x = c.getContext('2d')!; x.clearRect(0, 0, 256, 512);
    x.fillStyle = '#f2f0e6';
    [[8, 0, 6, 512], [242, 0, 6, 512]].forEach(([a, b, w, hh]) => x.fillRect(a, b, w, hh));
    [86, 170].forEach((px) => { for (let y = 0; y < 512; y += 128) x.fillRect(px - 3, y + 8, 6, 70); });
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t;
  }, []);

  let cam: [number, number, number] = [0, 3, 8], alvo: [number, number, number] = [0, 0.8, 0];
  let persEl: React.ReactNode = null;
  let ringEl: React.ReactNode = null;
  const mao = (a: number) => Math.sin(f * 1.7) * a;

  if (frota && pers !== undefined) {
    const fila = frota.principal, lado = frota.lado;
    // carro dos fundos (faixa vizinha): pura ambientação, parando em momentos diferentes
    const ladoZ = (j: number) => 4 + j * 8.5;
    const ladoPar = (j: number, base: number): Par => ({tb: base + j * 3, k: 0.9, v0: V0 * 0.9});
    const moveLado = (base: number) => lado.forEach((c, j) => aplicar(c, 3.7, f, ladoZ(j), ladoPar(j, base)));
    const moveFila = (tb0: number, lag: number, kk: (i: number) => number, n = 10) =>
      fila.slice(0, n).forEach((c, i) => aplicar(c, 0, f, i * SP, {tb: tb0 + i * lag, k: kk(i)}));

    if (fase === 'motorista') {
      // carro parado, personagem do canal no volante olhando pra frente sem entender; câmera empurra devagar (dolly in) na altura do rosto
      aplicar(fila[0], 0, f, 0, {tb: 9999, k: 0, v0: 0});
      fila.slice(1, 4).forEach((c, i) => aplicar(c, 0, f, (i + 1) * SP, {tb: 9999, k: 0, v0: 0}));
      lado.forEach((c, j) => aplicar(c, 3.7, f, 2 + j * 8, {tb: 9999, k: 0, v0: 0}));
      fila.slice(4).forEach((c) => { c.g.visible = false; });
      if (pers) {
        const respira = Math.sin(f * 0.18) * 0.02;
        posar(pers, {'RightArm': [-1.15, 0, -0.25], 'RightForeArm': [-0.3, 0, 0], 'LeftArm': [-1.1, 0, 0.25], 'LeftForeArm': [-0.3, 0, 0],
          'Head': [respira + (f > 18 ? 0.0 : 0.02), Math.sin(f * 0.1) * 0.1, 0.06]});
        persEl = <group position={[-0.42, pers.alt / 2 + 0.9, -0.35]} rotation={[0, Math.PI, 0]}><primitive object={pers.cena} /></group>;
      }
      const d = interpolate(f, [0, dur], [3.6, 2.5], suave);
      cam = [-0.42 - d * 0.12 + mao(0.004), 1.46 + k * 0.02, -0.35 - d];
      alvo = [-0.42, 1.2, -0.4];
      if (e('dbg', 0)) { cam = [0, 13, -0.35]; alvo = [0, 0, -0.35]; }
    } else if (fase === 'parou') {
      // câmera ALTA atrás da fila, avançando: a fila vai parando um a um e a pista à frente está livre
      moveFila(e('p0', 6), 5, () => 0.95);
      moveLado(14);
      cam = [interpolate(k, [0, 1], [-3.6, -1.4]) + mao(0.01), interpolate(k, [0, 1], [9.5, 6.8]), interpolate(k, [0, 1], [48, 33])];
      alvo = [0.8, 0.6, -20];
    } else if (fase === 'freou') {
      // câmera BAIXA colada na lanterna: luz acende e o carro dá o PULINHO (frente mergulha, traseira sobe, quica 2x e assenta)
      const tb = e('freia', 9);
      aplicar(fila[0], 0, f, 0, {tb, k: 0.45});
      lado.forEach((c) => { c.g.visible = false; });
      fila.slice(1).forEach((c) => { c.g.visible = false; });
      const z0 = fila[0].g.position.z;
      const ang = interpolate(k, [0, 1], [0.5, -0.3]);
      const dist = interpolate(k, [0, 1], [5.6, 4.2], suave);
      cam = [Math.sin(ang) * 1.6 + mao(0.003), 0.55 + k * 0.1, z0 + COMP / 2 + dist];
      alvo = [0, 0.75, z0 + COMP / 2];
    } else if (fase === 'mais') {
      // LATERAL em travelling: o carro de trás freia MAIS forte (mergulho e quique maiores)
      const tb = e('freia', 8);
      aplicar(fila[0], 0, f, 0, {tb, k: 0.45});
      aplicar(fila[1], 0, f, SP, {tb: tb + 8, k: 1.0});
      aplicar(fila[2], 0, f, 2 * SP, {tb: tb + 13, k: 1.0});     // o terceiro também freia (com atraso), senão atravessa o carro da frente
      fila.slice(3).forEach((c) => { c.g.visible = false; });
      lado.forEach((c) => { c.g.visible = false; });
      const zc = (fila[0].g.position.z + fila[1].g.position.z) / 2;
      cam = [interpolate(k, [0, 1], [-4.6, -3.2]) + mao(0.004), 1.5 + k * 0.1, fila[1].g.position.z + interpolate(k, [0, 1], [9.5, 7.5])];
      alvo = [0.1, 0.65, zc - 0.5];
    } else if (fase === 'cascata') {
      // a onda de freadas CHEGA na câmera: luzes vermelhas acendem uma a uma, da frente pra trás, cada carro pula
      moveFila(e('p0', 2), 3, (i) => 0.9 + 0.01 * i);
      moveLado(8);
      cam = [interpolate(k, [0, 1], [-1.0, 0.6]) + mao(0.01), interpolate(k, [0, 1], [3.4, 4.6]), interpolate(k, [0, 1], [74, 61])];
      alvo = [0.4, 0.9, 5];
    } else if (fase === 'mas') {
      // o primeiro carro ACELERA e sai livre; o personagem do canal dá de ombros ("quem, eu?")
      const ta = e('acelera', 6);
      aplicar(fila[0], 0, f, 0, {tb: -40, k: 1, acelera: ta});
      fila.slice(1, 4).forEach((c, i) => aplicar(c, 0, f, (i + 1) * SP - 2.2, {tb: -30, k: 1}));
      fila.slice(4).forEach((c) => { c.g.visible = false; });
      lado.forEach((c, j) => aplicar(c, 3.7, f, 6 + j * 8, {tb: -20, k: 1}));
      const zc = fila[0].g.position.z;
      if (pers) {
        const sh = interpolate(f, [10, 17, 29], [0, 1, 0.7], cl);
        posar(pers, {'RightArm': [-0.9 * sh - 0.3, 0, -0.8 * sh], 'RightForeArm': [-0.4 * sh, 0, -0.5 * sh], 'LeftArm': [-0.9 * sh - 0.3, 0, 0.8 * sh], 'LeftForeArm': [-0.4 * sh, 0, 0.5 * sh],
          'Head': [0, 0.35 * sh, 0.18 * sh]});
        persEl = <group position={[-0.42, pers.alt / 2 + 0.9, -0.35]} rotation={[0, Math.PI, 0]}><primitive object={pers.cena} /></group>;
      }
      const grp = persEl;
      persEl = grp ? <group position={[0, 0, zc]} rotation={[fila[0].corpo.rotation.x, 0, 0]}><group position={[0, fila[0].corpo.position.y, 0]}>{grp}</group></group> : null;
      cam = [-0.55 + mao(0.004), 1.46, zc - 3.0 - interpolate(k, [0, 1], [0, 0.4])];
      alvo = [-0.42, 1.2, zc - 0.4];
    } else if (fase === 'onda') {
      // câmera VOA PARA TRÁS junto com a onda vermelha que anda contra o fluxo: cada carro freia e pula em sequência
      moveFila(e('p0', 4), 4, () => 0.9);
      moveLado(10);
      const zc = interpolate(k, [0, 1], [8, 52]);
      cam = [-6.0 + mao(0.01), interpolate(k, [0, 1], [3.2, 4.6]), zc + 8];
      alvo = [0, 0.8, zc - 1];
    } else if (fase === 'anel') {
      // visto de cima: 14 carros em pista circular, onda agrupada; um carro VERDE anda suave e a onda se desmancha; órbita descendo
      const R = 17;
      const tDes = e('desfaz', 8);
      const des = interpolate(f, [tDes, dur - 2], [0, 1], suave);
      const omega = 0.006;
      ringEl = (
        <group>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.02, 0]} receiveShadow><ringGeometry args={[R - 3.2, R + 3.2, 96]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 12, 2)} roughness={0.95} /></mesh>
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.03, 0]}><ringGeometry args={[R - 0.05, R + 0.05, 96, 1]} /><meshBasicMaterial color="#e8e3c8" /></mesh>
        </group>
      );
      frota.principal.forEach((c, i) => {
        const base = (i / 14) * Math.PI * 2;
        const cluster = Math.sin((i / 14) * Math.PI * 2 * 2) * 0.17;                    // agrupamento (onda de densidade)
        const th = base + omega * f + cluster * (1 - des);
        c.g.position.set(R * Math.cos(th), 0, R * Math.sin(th)); c.g.rotation.y = Math.PI - th;
        const verde = i === 7;
        const grupo = Math.max(0, Math.cos((i / 14) * Math.PI * 2 * 2 - 0.4));
        const freio = verde ? 0 : grupo * (1 - des);
        c.luzes.forEach((l) => { (l.material as THREE.MeshStandardMaterial).emissiveIntensity = 0.1 + 3.2 * freio; });
        c.glow.forEach((g) => { (g.material as THREE.SpriteMaterial).opacity = 0.85 * freio; });
        const osc = freio > 0.2 ? Math.sin(f * 0.5 + i) * 0.015 * freio : 0;
        c.corpo.rotation.x = osc; c.corpo.position.y = Math.abs(osc) * 3;
        if (verde) {
          c.corpo.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh && ((m.material as any).name || '').toLowerCase().includes('bodymat')) (m.material as THREE.MeshStandardMaterial).color = new THREE.Color('#1fbf5a'); });
        }
      });
      const th7 = (7 / 14) * Math.PI * 2 + omega * f;
      const ang = interpolate(k, [0, 1], [0.6, 2.2]);
      const alt = interpolate(k, [0, 1], [96, 52]);
      cam = [Math.cos(ang) * 18, alt, Math.sin(ang) * 18];
      alvo = [R * Math.cos(th7) * 0.45 * k, 0, R * Math.sin(th7) * 0.45 * k];
    }
  }

  const pronta = pronto && !!mA && !!mB && !!frota && (!usaPers || !!pers) && pers !== undefined;
  const emRodovia = fase !== 'anel';
  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} shadows camera={{fov: fase === 'motorista' ? 34 : 42, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo forca={0.9} />
        <fog attach="fog" args={['#d9b48f', 70, 280]} />
        <directionalLight position={[-14, 10, -22]} intensity={2.6} color="#ffb067" castShadow shadow-mapSize-width={1024} shadow-mapSize-height={1024}
          shadow-camera-left={-12} shadow-camera-right={12} shadow-camera-top={30} shadow-camera-bottom={-30} shadow-camera-near={1} shadow-camera-far={80} shadow-bias={-0.0006} />
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]} receiveShadow><planeGeometry args={[400, 400]} /><meshStandardMaterial map={rep(tex.grass_path_2_diff, 60, 60)} color={fase === 'anel' ? '#8fa466' : '#5f6e45'} roughness={1} /></mesh>
        {emRodovia && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[1.85, 0, 20]} receiveShadow><planeGeometry args={[11, 260]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 3, 60)} roughness={0.95} /></mesh>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[1.85, 0.01, 20]}><planeGeometry args={[11, 260]} /><meshBasicMaterial map={faixas ?? undefined} transparent toneMapped={false} /></mesh>
            {Array.from({length: 14}, (_, i) => <Poste key={i} z={-90 + i * 24} x={8.3} />)}
            {[-4.4, 8.1].map((x) => (
              <group key={x}>
                <mesh position={[x, 0.62, 20]} castShadow><boxGeometry args={[0.12, 0.28, 260]} /><meshStandardMaterial color="#9aa1a8" metalness={0.7} roughness={0.35} /></mesh>
                {Array.from({length: 64}, (_, i) => <mesh key={i} position={[x, 0.32, -108 + i * 4]}><boxGeometry args={[0.1, 0.64, 0.1]} /><meshStandardMaterial color="#6d7378" /></mesh>)}
              </group>
            ))}
            {[[-40, -70, 26], [-60, -120, 34], [46, -90, 30], [70, -140, 40]].map(([x, z, r], i) => (
              <mesh key={i} position={[x, -r * 0.55, z]} scale={[1.6, 0.6, 1]}><sphereGeometry args={[r, 20, 14]} /><meshStandardMaterial color={i % 2 ? '#4a5a3a' : '#56653f'} roughness={1} /></mesh>
            ))}
          </group>
        )}
        {ringEl}
        {frota && frota.principal.map((c, i) => <primitive key={'p' + i} object={c.g} />)}
        {frota && frota.lado.map((c, i) => <primitive key={'l' + i} object={c.g} />)}
        {persEl}
        {usaPers && <pointLight position={[-0.4, 1.3, fase === 'mas' && frota ? frota.principal[0].g.position.z - 0.3 : -0.3]} intensity={6} distance={3} color="#ffd9a8" />}
      </ThreeCanvas>
      <Cinema />
    </div>
  );
};
