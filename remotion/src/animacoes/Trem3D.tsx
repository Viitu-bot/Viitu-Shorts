import React, {useMemo} from 'react';
import * as THREE from 'three';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {Baloes, Balao} from './Baloes';

// vd037 (MODO AUTOMÁTICO) — por que o trem não sai do trilho na curva. 3 fases seguidas, câmera independente SEMPRE em movimento:
//  curva  (b0 «giram», b1 «maior»): truque real (Sketchfab, CC BY) na curva; os dois trilhos medidos: o de fora é MAIOR.
//  cone   (b0 «cone»): o rodeiro (2 rodas + eixo) em escala exagerada: a roda é um CONE (borda larga junto do flange).
//  desliza(b0 «sobe», b1 «anda»): na curva o rodeiro escorrega pra fora, a roda de fora sobe na parte larga e anda mais.
// Rodeiro em código (LatheGeometry: perfil cônico + flange, aço PBR) porque os modelos do Sketchfab vêm com malha fundida.
// 1 unidade = 1 m. Curva de raio RC (apertada de propósito para a câmera ver o arco).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const RC = 26;
const XR = 0.785;                           // centro do trilho (cada lado)
const KONE = 0.46;                          // conicidade exagerada (real: 0,05)

// ponto da linha a distância s (m) do começo, deslocado `off` m para FORA da curva (+)
const pos = (s: number, off = 0): THREE.Vector3 => {
  const p = s / RC;
  return new THREE.Vector3(-RC + (RC + off) * Math.cos(p), 0, -(RC + off) * Math.sin(p));
};

// funde várias caixas (centro, tamanho, giro em y) numa malha só
const fundir = (itens: {c: [number, number, number]; t: [number, number, number]; ry: number}[]) => {
  const gs = itens.map((it) => {
    const g = new THREE.BoxGeometry(...it.t);
    g.applyMatrix4(new THREE.Matrix4().compose(new THREE.Vector3(...it.c), new THREE.Quaternion().setFromEuler(new THREE.Euler(0, it.ry, 0)), new THREE.Vector3(1, 1, 1)));
    return g;
  });
  return mergeGeometries(gs)!;
};

const Linha: React.FC<{s0: number; s1: number; tex?: THREE.Texture}> = ({s0, s1, tex}) => {
  const {trilhos, dormentes, lastro} = useMemo(() => {
    const tr: any[] = [], dor: any[] = [], las: any[] = [];
    const ds = 0.5;
    for (let s = s0; s < s1; s += ds) {
      const m = s + ds / 2, ry = m / RC;
      [-XR, XR].forEach((o) => { const p = pos(m, o); tr.push({c: [p.x, -0.08, p.z], t: [0.07, 0.16, ds * 1.08], ry}); });
      const c = pos(m, 0);
      las.push({c: [c.x, -0.3, c.z], t: [3.6, 0.22, ds * 1.08], ry});
    }
    for (let s = Math.ceil(s0 / 0.62) * 0.62; s < s1; s += 0.62) {
      const p = pos(s, 0);
      dor.push({c: [p.x, -0.23, p.z], t: [2.5, 0.14, 0.24], ry: s / RC});
    }
    return {trilhos: fundir(tr), dormentes: fundir(dor), lastro: fundir(las)};
  }, [s0, s1]);
  return (
    <>
      <mesh geometry={trilhos}><meshStandardMaterial color="#8d8a85" metalness={0.55} roughness={0.5} /></mesh>
      <mesh geometry={dormentes}><meshStandardMaterial color="#6b5a4a" roughness={0.9} /></mesh>
      <mesh geometry={lastro}><meshStandardMaterial color="#8a857d" roughness={1} /></mesh>
    </>
  );
};

// roda cônica: perfil (raio, posição no eixo). y=0 = face de dentro (flange). Raio na banda de rodagem: 0,46 → 0,40
const perfilRoda = () => {
  const P: THREE.Vector2[] = [];
  const add = (r: number, y: number) => P.push(new THREE.Vector2(r, y));
  add(0.1, 0); add(0.53, 0); add(0.53, 0.028); add(0.47, 0.04);
  for (let y = 0.04; y <= 0.17001; y += 0.026) add(0.46 - KONE * (y - 0.04), y);
  add(0.37, 0.17); add(0.37, 0.15); add(0.1, 0.15);
  return P;
};
const raioEm = (y: number) => 0.46 - KONE * (Math.min(0.17, Math.max(0.04, y)) - 0.04);

// faixa colorida sobre o trilho (até `prog` do comprimento) — mostra o caminho de cada lado
const Faixa: React.FC<{off: number; s0: number; s1: number; prog: number; cor: string; larg?: number}> = ({off, s0, s1, prog, cor, larg = 0.2}) => {
  const geo = useMemo(() => {
    const it: any[] = [], ds = 0.4;
    for (let s = s0; s < s0 + (s1 - s0) * prog; s += ds) { const m = s + ds / 2, p = pos(m, off); it.push({c: [p.x, 0.035, p.z], t: [larg, 0.03, ds * 1.1], ry: m / RC}); }
    return it.length ? fundir(it) : null;
  }, [off, s0, s1, prog, larg]);
  return geo ? <mesh geometry={geo}><meshBasicMaterial color={cor} /></mesh> : null;
};

const Rodeiro: React.FC<{d: number; spin: number; faixa?: number; mostraAneis?: number}> = ({d, spin, faixa = 0, mostraAneis = 0}) => {
  const lat = useMemo(() => new THREE.LatheGeometry(perfilRoda(), 56), []);
  const aço = useMemo(() => new THREE.MeshStandardMaterial({color: '#aeb4ba', metalness: 0.92, roughness: 0.25}), []);
  const yR = XR - 0.68 - d, yL = d + XR - 0.68;       // posição do contato (a partir da face de dentro)
  const rR = raioEm(yR), rL = raioEm(yL);
  const rol = (rR - rL) / (2 * XR);
  const hc = (rR + rL) / 2;
  return (
    <group position={[0, hc, 0]} rotation={[0, 0, rol]}>
      <group position={[d, 0, 0]}>
        <mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.085, 0.085, 2.3, 20]} /><meshStandardMaterial color="#6d7378" metalness={0.8} roughness={0.35} /></mesh>
        <group position={[0.68, 0, 0]} rotation={[0, 0, -Math.PI / 2]}><group rotation={[0, spin, 0]}><mesh geometry={lat} material={aço} />
          {mostraAneis > 0.01 && <mesh position={[0, 0.045, 0]} rotation={[Math.PI / 2, 0, 0]} scale={mostraAneis}><torusGeometry args={[0.462, 0.012, 8, 56]} /><meshBasicMaterial color={VERM} /></mesh>}
          {mostraAneis > 0.01 && <mesh position={[0, 0.165, 0]} rotation={[Math.PI / 2, 0, 0]} scale={mostraAneis}><torusGeometry args={[0.402, 0.012, 8, 56]} /><meshBasicMaterial color="#ffd23f" /></mesh>}
        </group></group>
        <group position={[-0.68, 0, 0]} rotation={[0, 0, Math.PI / 2]}><group rotation={[0, -spin, 0]}><mesh geometry={lat} material={aço} /></group></group>
      </group>
    </group>
  );
};

export const Trem3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff']);
  const truque = useModelo(fase === 'modelo' || fase === 'curva' ? 'truque_vintage.glb' : '');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number, ease = true) => interpolate(f, [a, b], [0, 1], ease ? suave : cl);
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const kl = interpolate(f, [0, dur], [0, 1], cl);
  const baloes: Balao[] = [];
  let cam = new THREE.Vector3(0, 2, 6), alvo = new THREE.Vector3(0, 0.5, 0);
  let corpo: React.ReactNode = null;
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
  // ponto no referencial do rodeiro/truque que está em `s` (x = para fora da curva, z = para trás)
  const loc = (s: number, v: THREE.Vector3) => pos(s, 0).add(v.clone().applyAxisAngle(V(0, 1, 0), s / RC));
  const mix = (a: THREE.Vector3, b: THREE.Vector3, t: number) => a.clone().lerp(b, t);

  if (fase === 'modelo') {
    cam.set(eventos.cx ?? 0.01, eventos.cy ?? 9, eventos.cz ?? 0.01); alvo.set(0, 0, 0);
    if (truque) corpo = <primitive object={truque.clone()} />;
  }

  if (fase === 'curva') {
    const b0 = e('b0', 8), b1 = e('b1', 38);
    const sB = 3 + 9 * kl;
    cam = mix(mix(pos(1.0, 3.6).add(V(0, 0.9, 0)), pos(8, -3.0).add(V(0, 5.5, 0)), T(0, dur * 0.55)), pos(10, -10).add(V(0, 10.5, 0)), T(dur * 0.4, dur));
    alvo = mix(loc(sB, V(0, 0.5, 0)), pos(14, 0), T(dur * 0.35, dur) * 0.55);
    if (truque) {
      const alt = truque.userData.tamanho.y;
      corpo = <group position={pos(sB, 0).add(V(0, alt / 2, 0))} rotation={[0, sB / RC, 0]}><primitive object={truque.clone()} /></group>;
    }
    const pr = T(b1, b1 + 26);
    baloes.push({txt: 'MESMO EIXO', f0: b0, f1: b1 - 2, w: loc(sB, V(0.2, 0.9, 0)), cor: 'a'});
    baloes.push({txt: 'FORA: CAMINHO MAIOR', f0: b1, w: pos(8, 0.785).add(V(0, 0.4, 0)), cor: 'v', tam: 0.85});
    corpo = <>{corpo}<Faixa off={XR} s0={2} s1={17} prog={pr} cor={VERM} /><Faixa off={-XR} s0={2} s1={17} prog={pr} cor="#ffd23f" /></>;
  }

  if (fase === 'cone') {
    const b0 = e('b0', 14);
    const s = 3 + 3 * kl;
    const spin = -s / 0.43;
    const an = interpolate(f, [b0, b0 + 12], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    cam = mix(loc(s, V(2.0, 0.55, -1.9)), mix(loc(s, V(2.7, 1.2, 1.9)), loc(s, V(0.9, 2.2, 1.6)), T(dur * 0.55, dur)), k);
    alvo = loc(s, V(0.78, 0.42, 0));
    corpo = <group position={pos(s, 0)} rotation={[0, s / RC, 0]}><Rodeiro d={0} spin={spin} mostraAneis={an} /></group>;
    baloes.push({txt: 'A RODA É UM CONE', f0: b0, f1: b0 + 40, w: loc(s, V(0.8, 1.0, 0)), cor: 'v'});
    baloes.push({txt: 'LARGO', f0: b0 + 20, f1: dur, w: loc(s, V(0.69, 0.55, -0.05)), cor: 'v', tam: 0.7});
    baloes.push({txt: 'FINO', f0: b0 + 26, f1: dur, w: loc(s, V(0.85, 0.5, 0.15)), cor: 'a', tam: 0.7});
  }

  if (fase === 'desliza') {
    const b0 = e('b0', 12), b1 = e('b1', 44);
    const s = 2 + 9 * kl;
    const d = 0.052 * T(b0 - 4, b0 + 14);
    const spin = -s / 0.43;
    const an = interpolate(f, [b0, b0 + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    cam = mix(mix(loc(s, V(3.4, 0.9, 2.6)), loc(s, V(1.9, 1.5, -3.0)), T(0, dur * 0.6)), loc(s, V(-3.4, 3.0, -4.2)), T(dur * 0.45, dur));
    alvo = loc(s, V(0.8, 0.35, 0));
    corpo = <>
      <group position={pos(s, 0)} rotation={[0, s / RC, 0]}><Rodeiro d={d} spin={spin} mostraAneis={0} />
      </group>
      <Faixa off={XR + d} s0={-30} s1={s} prog={1} cor={VERM} />
      <Faixa off={-XR + d} s0={-30} s1={s} prog={1} cor="#ffd23f" />
    </>;
    baloes.push({txt: 'SOBE NA PARTE LARGA', f0: b0, f1: b1 - 2, w: loc(s, V(XR + d, 0.35, 0)), cor: 'v', tam: 0.85});
    baloes.push({txt: 'ANDA MAIS', f0: b1, w: loc(s, V(XR + d, 0.15, 0)), cor: 'v'});
  }

  const g = tex.grass_path_2_diff; if (g) { g.repeat.set(60, 60); }
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 6000);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  if (eventos.cx !== undefined && fase !== 'modelo') {
    cam = V(eventos.cx / 100, (eventos.cy ?? 0) / 100, (eventos.cz ?? 0) / 100);
    alvo = V((eventos.ax ?? 0) / 100, (eventos.ay ?? 0) / 100, (eventos.az ?? 0) / 100);
  }
  const pronta = pronto && (fase === 'modelo' || fase === 'curva' ? !!truque : true);
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];
  const postes = [-18, -6, 6, 18, 30, 42, 54];
  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.05, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo />
        <hemisphereLight args={['#eaf2fb', '#6c7a55', 0.7]} />
        <directionalLight position={[30, 60, 20]} intensity={2.4} color="#fff4e2" />
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.42, 0]}><planeGeometry args={[1200, 1200]} /><meshStandardMaterial map={g} color="#8fa070" roughness={1} /></mesh>
        <Linha s0={-30} s1={90} />
        {postes.map((ps, i) => { const p = pos(ps, 4.2); return (
          <group key={i} position={[p.x, 0, p.z]} rotation={[0, ps / RC, 0]}>
            <mesh position={[0, 3.2, 0]}><cylinderGeometry args={[0.1, 0.13, 6.8, 8]} /><meshStandardMaterial color="#5a4632" roughness={0.9} /></mesh>
            <mesh position={[0, 6.0, 0]}><boxGeometry args={[1.6, 0.1, 0.1]} /><meshStandardMaterial color="#5a4632" roughness={0.9} /></mesh>
          </group>); })}
        {[[-60, -30, 9], [-95, -70, 14], [70, -70, 12], [40, -140, 18], [-40, -150, 16]].map(([x, z, r], i) => (
          <mesh key={i} position={[x, -1, z]} scale={[r * 2.2, r, r * 1.6]}><sphereGeometry args={[1, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2]} /><meshStandardMaterial color={i % 2 ? '#4f6b45' : '#5d7550'} roughness={1} /></mesh>
        ))}
        {corpo}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
