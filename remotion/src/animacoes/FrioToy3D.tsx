import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';
import {vestirFrio, criarGota, rosto} from './RoupaFrio';

// vd029 v2 (dono 02/12: "muito representativo e não demonstrativo": vestir as camadas NO personagem, dar zoom na roupa e explicar como funciona,
// personagem com os pés no chão, mais dinamismo, balões que ficam e entram com som). Estilo BRINQUEDO + BALÕES.
// Fases: vestido · globo · zoom1 · macro_ar · vestir · gota · macro_suor · macro_seca.  Eventos (palavras): b1, b2, b3 = quando entra cada balão/camada
// (o som de cada entrada é amarrado ao mesmo evento no cenas.json).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const rapido = {...cl, easing: Easing.out(Easing.cubic)};
const VERM = '#ff3b30';
const CORES = ['#eef4ff', '#ff9a3d', '#2f7de1'];

const Seta: React.FC<{p: [number, number, number]; rot: [number, number, number]; esc: number; op: number; cor?: string}> = ({p, rot, esc, op, cor = VERM}) => (
  <group position={p} rotation={rot} scale={esc}>
    <mesh position={[0, 0.25, 0]}><cylinderGeometry args={[0.07, 0.07, 0.5, 8]} /><meshStandardMaterial color={cor} transparent opacity={op} emissive={cor} emissiveIntensity={0.5} /></mesh>
    <mesh position={[0, 0.65, 0]}><coneGeometry args={[0.2, 0.34, 8]} /><meshStandardMaterial color={cor} transparent opacity={op} emissive={cor} emissiveIntensity={0.5} /></mesh>
  </group>
);
const Bolinha: React.FC<{p: [number, number, number]; s: number; cor: string; op?: number}> = ({p, s, cor, op = 0.95}) => (
  <mesh position={p}><sphereGeometry args={[s, 14, 12]} /><meshStandardMaterial color={cor} transparent opacity={op} roughness={0.2} /></mesh>
);
// tecido ampliado: 3 camadas de fios tecidos (branca, laranja, azul) com o corpo (pele) atrás
const Fios: React.FC<{z: number; cor: string; fio: number; n?: number; esp?: number}> = ({z, cor, fio, n = 9, esp = 0.52}) => (
  <group position={[0, 0, z]}>
    {Array.from({length: n}, (_, i) => <mesh key={'h' + i} position={[0, (i - (n - 1) / 2) * esp, 0]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[fio, fio, n * esp, 8]} /><meshStandardMaterial color={cor} roughness={0.9} /></mesh>)}
    {Array.from({length: n}, (_, i) => <mesh key={'v' + i} position={[(i - (n - 1) / 2) * esp, 0, fio * 1.3]}><cylinderGeometry args={[fio, fio, n * esp, 8]} /><meshStandardMaterial color={cor} roughness={0.9} /></mesh>)}
  </group>
);


// corte lateral do tecido: pele | base | fleece | casca | frio. modo: ar (calor preso) · suor (molha, perde ar) · seca (puxa o suor, ar volta)
const Corte: React.FC<{f: number; modo: string; prog: number; bolhas: [number, number, number, number, number][]}> = ({f, modo, prog, bolhas}) => {
  const molhado = modo === 'suor' ? prog : modo === 'seca' ? 1 - prog : 0;
  const baseCor = new THREE.Color('#eef4ff').lerp(new THREE.Color('#3f9bff'), molhado).getStyle();
  const slabs: [number, number, string][] = [[-2.3, 0.5, '#e2a070'], [-1.5, 0.6, baseCor], [-0.4, 1.2, '#ff9a3d'], [0.9, 0.7, '#2f7de1']];
  const nBase = modo === 'suor' ? Math.round(10 * (1 - prog)) : modo === 'seca' ? Math.round(10 * prog) : 10;
  const nFle = modo === 'suor' ? Math.round(16 * (1 - prog * 0.7)) : 16;
  const bx = (i: number, a: number, b: number) => a + ((i * 0.618) % 1) * (b - a);
  return (
    <group>
      {slabs.map(([x, w, c], i) => (
        <group key={i} position={[x, 0, 0]}>
          <mesh><boxGeometry args={[w, 10.4, 1.2]} /><meshStandardMaterial color={c} roughness={0.9} transparent opacity={i === 0 ? 1 : 0.82} /></mesh>
          {i > 0 && Array.from({length: 14}, (_, j) => <mesh key={j} position={[0, -4.8 + j * 0.74, 0.62]}><boxGeometry args={[w * 0.96, 0.1, 0.05]} /><meshStandardMaterial color="#ffffff" transparent opacity={0.35} /></mesh>)}
        </group>
      ))}
      {bolhas.slice(0, nBase).map(([a, y, , r, ph], i) => <Bolinha key={'b' + i} p={[bx(i, -1.75, -1.25), y * 0.85 + Math.sin(f * 0.09 + ph) * 0.05, 0.75]} s={r * 0.8} cor="#d8f1ff" />)}
      {bolhas.slice(0, nFle).map(([a, y, , r, ph], i) => <Bolinha key={'f' + i} p={[bx(i + 3, -0.85, 0.05), y * 0.85 + Math.cos(f * 0.08 + ph) * 0.05, 0.75]} s={r * 0.85} cor="#d8f1ff" />)}
      {/* calor: sai da pele (esq.) pra direita */}
      {Array.from({length: 7}, (_, i) => {
        const ci = (f * 0.035 + i * 0.19) % 1, y = (i - 3) * 1.35;
        const vaza = modo === 'suor' ? 0.9 : modo === 'seca' ? 0.2 + 0.1 * prog : 0.5;      // até onde a seta chega (fração do caminho)
        const x = -2.0 + ci * (modo === 'suor' ? 4.5 : 3.0);
        const op = x > (modo === 'suor' ? 3.0 : 0.65) ? 0 : 1;
        return <Seta key={i} p={[x, y, 0.8]} rot={[0, 0, -Math.PI / 2]} esc={0.55} op={op * vaza + 0.1} />;
      })}
      {/* gotas de suor: saem da pele e entram na base | seca: vão da base pra casca e somem */}
      {Array.from({length: 8}, (_, i) => {
        if (modo === 'ar') return null;
        const ci = (f * 0.04 + i * 0.23) % 1, y = (i - 3.5) * 1.2;
        const x = modo === 'suor' ? -2.1 + ci * 0.9 : -1.4 + ci * 2.5;
        const op = modo === 'suor' ? Math.min(1, prog * 2.5) : (1 - prog * 0.8);
        return <Bolinha key={'g' + i} p={[x, y, 0.85]} s={0.17} cor="#1f7fff" op={op} />;
      })}
    </group>
  );
};

export const FrioToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_entardecer_hdri']);
  const pers = usePersonagem('pers_chibi.glb', 1.7, true, 'padrao');
  const roupa = useMemo(() => (pers ? vestirFrio(pers) : null), [pers]);
  const gotaSuor = useMemo(() => (pers ? criarGota(pers) : null), [pers]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const neve = useMemo(() => Array.from({length: 90}, (_, i) => [(random('nx' + i) - 0.5) * 16, random('ny' + i) * 14, -3 + random('nz' + i) * 6, 0.04 + random('nr' + i) * 0.07, 0.04 + random('ns' + i) * 0.06] as [number, number, number, number, number]), []);
  const bolhas = useMemo(() => Array.from({length: 24}, (_, i) => [(random('bx' + i) - 0.5) * 4.2, (random('by' + i) - 0.5) * 5.4, i % 2 ? 1.72 : 0.57, 0.13 + random('br' + i) * 0.08, random('bp' + i) * 6] as [number, number, number, number, number]), []);

  const PY = pers ? pers.alt / 2 : 0.85;                       // pés no chão (y = 0)
  let cam: [number, number, number] = [0, 1.2, 9], alvo: [number, number, number] = [0, 1.0, 0];
  const baloes: Balao[] = [];
  let cena: React.ReactNode = null;
  let pose: Record<string, [number, number, number]> = {'RightArm': [0, 0, -0.35], 'LeftArm': [0, 0, 0.35]};
  let px = 0, rotY = 0, treme = 0, mostraPers = true, macro = false;
  let c1 = 0, c2 = 0, c3 = 0;                                   // progresso de cada camada (0 = sem roupa, 1 = vestida)
  const mao = (a: number) => Math.sin(f * 1.5) * a;
  let dy = 0, vapor = true;
  // VIDA do personagem (dono 02/12: "sempre estático… não parece vivo"): respira, treme de frio, bate os pés, esfrega as mãos, olha em volta.
  const vida = (modo: string): Record<string, [number, number, number]> => {
    const sh = (a: number) => Math.sin(f * 2.9) * a, rsp = Math.sin(f * 0.18) * 0.03;
    const L = Math.max(0, Math.sin(f * 0.42)), R = Math.max(0, -Math.sin(f * 0.42));
    dy = Math.abs(Math.sin(f * 0.42)) * 0.035;
    const rub = Math.sin(f * 0.9) * 0.2;
    if (modo === 'tada') {
      const pops = [e('b1', 4), e('b2', 20), e('b3', 36)].map((t) => { const u = f - t; return u > 0 && u < 12 ? Math.sin((u / 12) * Math.PI) * 0.12 : 0; });
      dy = pops[0] + pops[1] + pops[2];
      return {'LeftArm': [-0.2, 0, 0.65 + dy * 2], 'RightArm': [-0.2, 0, -0.65 - dy * 2], 'LeftForeArm': [-0.5, 0, 0], 'RightForeArm': [-0.5, 0, 0], 'Spine1': [rsp, Math.sin(f * 0.12) * 0.12, 0], 'Head 05': [0.05, Math.sin(f * 0.15) * 0.3, Math.sin(f * 0.11) * 0.08], 'LeftUpLeg': [-0.5 * L, 0, 0], 'LeftLeg ': [0.7 * L, 0, 0], 'RightUpLeg': [-0.5 * R, 0, 0], 'RightLeg ': [0.7 * R, 0, 0]};
    }
    if (modo === 'gota') {
      dy = 0;
      return {'LeftArm': [-0.9 + sh(0.03), 0, -0.3], 'RightArm': [-0.9 + sh(0.03), 0, 0.3], 'LeftForeArm': [-1.7, 0, 0], 'RightForeArm': [-1.7, 0, 0], 'Spine1': [0.06 + rsp, 0, sh(0.02)], 'Head 05': [0.12 + Math.min(1, f / 18) * 0.12, 0, Math.sin(f * 0.2) * 0.05]};
    }
    return {'LeftArm': [-0.85, 0, -0.35], 'RightArm': [-0.85, 0, 0.35], 'LeftForeArm': [-1.6 + rub, 0, 0], 'RightForeArm': [-1.6 - rub, 0, 0], 'Spine1': [0.05 + rsp, 0, sh(0.03)], 'Head 05': [0.06, Math.sin(f * 0.1) * 0.35, sh(0.04)], 'LeftUpLeg': [-0.5 * L, 0, 0], 'LeftLeg ': [0.7 * L, 0, 0], 'RightUpLeg': [-0.5 * R, 0, 0], 'RightLeg ': [0.7 * R, 0, 0]};
  };
  const bob = Math.abs(Math.sin(f * 0.25)) * 0.02;

  if (fase === 'vestido') {
    c1 = c2 = c3 = 1; px = 0.75; treme = Math.sin(f * 2.4) * 0.025;
    const temp = Math.round(interpolate(f, [e('b1', 4), dur - 8], [0, -50], {...cl, easing: Easing.in(Easing.quad)}));
    const frac = interpolate(f, [e('b1', 4), dur - 8], [0.62, 0.05], {...cl, easing: Easing.in(Easing.quad)});
    pose = vida('treme');
    cam = [interpolate(k, [0, 1], [-0.1, 0.1]) + mao(0.015), interpolate(k, [0, 1], [0.8, 1.35]), interpolate(k, [0, 1], [5.6, 9.0])]; alvo = [0.1, interpolate(k, [0, 1], [0.8, 1.0]), 0];
    cena = (
      <group position={[-1.5, 0, 0]} scale={0.62}>
        <mesh position={[0, 2.8, 0]}><cylinderGeometry args={[0.45, 0.45, 5.6, 20]} /><meshStandardMaterial color="#ffffff" transparent opacity={0.28} depthWrite={false} /></mesh>
        <mesh position={[0, 0.0, 0]}><sphereGeometry args={[0.95, 22, 18]} /><meshStandardMaterial color={VERM} emissive="#ff2a20" emissiveIntensity={0.35} /></mesh>
        <mesh position={[0, 0.1 + frac * 5.6 / 2, 0.05]} scale={[1, frac, 1]}><cylinderGeometry args={[0.28, 0.28, 5.6, 16]} /><meshStandardMaterial color={VERM} emissive="#ff2a20" emissiveIntensity={0.35} /></mesh>
        {Array.from({length: 11}, (_, i) => <mesh key={i} position={[0.55, 0.3 + i * 0.5, 0]}><boxGeometry args={[i % 5 === 0 ? 0.45 : 0.25, 0.06, 0.06]} /><meshStandardMaterial color="#334" /></mesh>)}
      </group>
    );
    baloes.push({txt: `${temp} °C`, f0: e('b1', 4), s: [0.5, 0.2], cor: 'b', tam: 1.5 + (Math.abs(temp) / 50) * 0.6});
  } else if (fase === 'teste') {
    c1 = eventos.c >= 1 ? 1 : 0; c2 = eventos.c >= 2 ? 1 : 0; c3 = eventos.c >= 3 ? 1 : 0; rotY = (eventos.ry ?? 0) / 100;
    const PP: Record<number, any> = {1: {'LeftArm': [-1.2, 0, 0.3]}, 2: {'LeftForeArm': [-1.5, 0, 0]}, 3: {'LeftUpLeg': [-0.6, 0, 0]}, 4: {'Head': [0.3, 0, 0], 'Spine': [0.25, 0, 0]}, 5: {'LeftArm': [0, 0, 1.0]}, 6: {'LeftArm': [0, 1.0, 0]}, 7: {'Head': [0, 0.5, 0]}, 8: {'Head': [0, 0, 0.3]}};
    pose = PP[eventos.p ?? 0] ?? {};
    if (gotaSuor && eventos.g !== undefined) { const t = eventos.g / 100, y = 0.96 - t * 0.38, x = 0.17; gotaSuor.pos(x, y, rosto(x, y) + 0.005, 0.02, 1.4); }
    cam = [0, PY + (eventos.y ?? 0) / 100, (eventos.z ?? 450) / 100]; alvo = [0, PY + (eventos.y ?? 0) / 100, 0];
  } else if (fase === 'globo') {
    mostraPers = false;
    const rot = interpolate(f, [0, dur - 8], [Math.PI * 3.2, 0.9], {...cl, easing: Easing.out(Easing.cubic)});
    cam = [mao(0.02), 1.2, interpolate(k, [0, 1], [15, 12.5])]; alvo = [0, 1.2, 0];
    cena = (
      <group scale={0.62} position={[0, 2.4, 0]}>
        <group rotation={[0.35, rot, 0]}>
          <mesh><icosahedronGeometry args={[3.2, 2]} /><meshStandardMaterial color="#3fa3ff" flatShading /></mesh>
          {[[0.9, 0.4, 0.5, 1.5], [-1.4, 0.8, 1.2, 1.25], [0.4, -1.1, 1.8, 1.0], [-0.6, 1.7, -1.8, 1.1], [1.7, -0.5, -1.9, 0.9]].map(([x, y, z, r], i) => (
            <mesh key={i} position={[x * 0.9, y * 0.9, z * 0.9]}><icosahedronGeometry args={[r, 1]} /><meshStandardMaterial color="#6fd36a" flatShading /></mesh>
          ))}
          <group position={[0.2, 2.6, 1.7]} rotation={[-0.5, 0, 0]}>
            <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.05, 0.05, 1, 8]} /><meshStandardMaterial color="#444" /></mesh>
            <mesh position={[0.35, 0.85, 0]}><boxGeometry args={[0.7, 0.4, 0.05]} /><meshStandardMaterial color={VERM} /></mesh>
          </group>
        </group>
        {pers && f > dur * 0.5 && <group position={[0.35, 4.3, 1.6]} scale={0.8}><primitive object={pers.cena} /></group>}
      </group>
    );
    baloes.push({txt: 'ONDE MORA GENTE', f0: e('b1', Math.round(dur * 0.45)), s: [0.5, 0.18], cor: 'a', tam: 0.95});
  } else if (fase === 'zoom1') {
    c1 = c2 = c3 = 1; vapor = false; treme = Math.sin(f * 2.0) * 0.02; pose = vida('treme');
    const t = interpolate(f, [0, dur - 4], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
    cam = [interpolate(t, [0, 1], [1.6, 0.1]) + mao(0.01), interpolate(t, [0, 1], [1.6, PY + 0.35]), interpolate(t, [0, 1], [6.5, 2.6])]; alvo = [0, interpolate(t, [0, 1], [1.2, PY + 0.3]), 0];
    cena = (
      <group>
        {Array.from({length: 10}, (_, i) => {
          const a = (i / 10) * Math.PI * 2, ciclo = (f * 0.04 + i * 0.31) % 1, rr = 0.15 + ciclo * 0.5;
          return <Seta key={i} p={[Math.cos(a) * rr, PY + 0.05 + Math.sin(a) * rr * 1.1, 0.5]} rot={[0, 0, a - Math.PI / 2]} esc={0.5} op={1 - ciclo * 0.4} />;
        })}
      </group>
    );
    baloes.push({txt: 'O SEGREDO', f0: e('b1', 4), s: [0.5, 0.18], cor: 'v', tam: 1.3});
  } else if (fase === 'macro_ar') {
    macro = true; mostraPers = false;
    const t = interpolate(f, [0, dur - 6], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    cam = [interpolate(t, [0, 1], [-1.5, 0]) + mao(0.02), interpolate(t, [0, 1], [3, 0.4]), interpolate(t, [0, 1], [20, 13.2])]; alvo = [0, 0, 0];
    cena = <Corte f={f} modo="ar" prog={0} bolhas={bolhas} />;
    baloes.push({txt: 'AR PARADO = ISOLANTE', f0: e('b1', 6), s: [0.5, 0.15], cor: 'b', tam: 0.95}, {txt: 'O CALOR FICA PRESO', f0: e('b2', 26), s: [0.5, 0.86], cor: 'v', tam: 0.85});
  } else if (fase === 'vestir') {
    const a = (n: string, d: number) => interpolate(f, [e(n, d), e(n, d) + 11], [0, 1], {...cl, easing: Easing.out(Easing.back(1.8))});
    c1 = a('b1', 4); c2 = a('b2', 20); c3 = a('b3', 36);
    treme = c3 > 0.9 ? 0 : Math.sin(f * 2.6) * 0.03;
    pose = vida('tada');
    rotY = interpolate(k, [0, 1], [-0.7, 0.5]);
    cam = [mao(0.02), interpolate(k, [0, 1], [1.2, 1.0]), interpolate(k, [0, 1], [8.2, 6.6])]; alvo = [0, 0.4, 0];
    baloes.push({txt: '1ª BASE', f0: e('b1', 4), s: [0.5, 0.7], cor: 'b', tam: 0.85}, {txt: '2ª ISOLANTE', f0: e('b2', 20), s: [0.5, 0.78], cor: 'a', tam: 0.85}, {txt: '3ª CASCA', f0: e('b3', 36), s: [0.5, 0.86], cor: 'g', tam: 0.85});
  } else if (fase === 'gota') {
    c1 = c2 = c3 = 1; vapor = false;
    pose = vida('gota');
    const t = interpolate(f, [3, dur - 2], [0, 1], cl);
    cam = [interpolate(k, [0, 1], [0.5, -0.1]), PY + interpolate(k, [0, 1], [0.7, 0.62]), interpolate(k, [0, 1], [4.4, 2.9])]; alvo = [0, PY + interpolate(k, [0, 1], [0.66, 0.4]), 0];
    if (gotaSuor) {
      const nasce = interpolate(t, [0, 0.22], [0, 1], cl);                             // cresce na testa
      const desce = interpolate(t, [0.22, 0.85], [0, 1], {...cl, easing: Easing.in(Easing.quad)});    // escorre pela bochecha
      const y = 0.93 - desce * 0.33, x = 0.17 - desce * 0.03, cai = interpolate(t, [0.85, 1], [0, 1], cl);
      gotaSuor.pos(x, y - cai * cai * 0.5, rosto(x, Math.max(y, 0.62)) + 0.006 + cai * 0.03, 0.024 * (0.25 + 0.75 * nasce), 1 + desce * 0.9, t > 0);
    }
    baloes.push({txt: '?!', f0: e('b1', 3), s: [0.5, 0.17], cor: 'v', tam: 2.0});
  } else if (fase === 'macro_suor' || fase === 'macro_seca') {
    macro = true; mostraPers = false;
    const suor = fase === 'macro_suor';
    const t = interpolate(f, [0, dur - 6], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    cam = [interpolate(t, [0, 1], [1.5, 0]) + mao(0.02), interpolate(t, [0, 1], [-2.5, -0.2]), interpolate(t, [0, 1], [20, 13.2])]; alvo = [0, 0, 0];
    const prog = interpolate(f, [e('b1', 8), dur - 10], [0, 1], cl);
    cena = <Corte f={f} modo={suor ? 'suor' : 'seca'} prog={prog} bolhas={bolhas} />;
    if (suor) baloes.push({txt: 'SUOR = INIMIGO', f0: e('b1', 8), s: [0.5, 0.15], cor: 'v', tam: 1.05}, {txt: 'SEM AR, NÃO ISOLA', f0: e('b2', 34), s: [0.5, 0.86], cor: 'b', tam: 0.9});
    else baloes.push({txt: 'TIRA O SUOR', f0: e('b1', 8), s: [0.5, 0.15], cor: 'g', tam: 1.1}, {txt: 'O AR VOLTA', f0: e('b2', 34), s: [0.5, 0.86], cor: 'g', tam: 0.95});
  }
  if (pers) posar(pers, pose);
  if (roupa) { roupa.camada(0, c1); roupa.camada(1, c2); roupa.camada(2, c3); }
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!roupa;
  const fundo = macro ? 'linear-gradient(180deg,#bfe6ff 0%,#e7f6ff 100%)' : 'linear-gradient(180deg,#9fdcff 0%,#cdeeff 45%,#f1fbff 100%)';
  return (
    <div style={{position: 'absolute', inset: 0, background: fundo}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_entardecer_hdri} fundo={false} forca={0.45} />
        <hemisphereLight args={['#ffffff', '#b6d8ff', 1.7]} />
        <directionalLight position={[6, 10, 14]} intensity={2.0} color="#ffffff" />
        {!macro && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -2]}><planeGeometry args={[80, 40]} /><meshStandardMaterial color="#ffffff" flatShading /></mesh>
            {Array.from({length: 14}, (_, i) => <mesh key={'pg' + i} rotation={[-Math.PI / 2, 0, 0]} position={[(random('fx' + i) - 0.5) * 4, 0.01, (random('fz' + i) - 0.3) * 2.5]}><circleGeometry args={[0.16, 10]} /><meshStandardMaterial color="#c9dff2" /></mesh>)}
            {[[-7, 2.2, -9, 4.2], [6.5, 2.6, -11, 5.2], [-1.5, 2.3, -13, 4.6]].map(([x, y, z, s], i) => <mesh key={i} position={[x, y, z]}><coneGeometry args={[s, s * 1.6, 5]} /><meshStandardMaterial color={i % 2 ? '#bcd9f5' : '#d3e6fa'} flatShading /></mesh>)}
            {[[-4.6, 0, -4], [4.8, 0, -5], [-5.8, 0, -7], [6.2, 0, -8]].map(([x, y, z], i) => (
              <group key={i} position={[x, y, z]}><mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.15, 0.2, 1, 8]} /><meshStandardMaterial color="#8b5a2b" flatShading /></mesh><mesh position={[0, 1.7, 0]}><coneGeometry args={[0.9, 2.2, 8]} /><meshStandardMaterial color="#2fa66a" flatShading /></mesh><mesh position={[0, 2.1, 0]}><coneGeometry args={[0.55, 1.2, 8]} /><meshStandardMaterial color="#e8f6ff" flatShading /></mesh></group>
            ))}
            {neve.map(([x, y, z, r, v], i) => <mesh key={i} position={[x + Math.sin(f * 0.05 + i) * 0.3, ((y - f * v * 1.6) % 14 + 14) % 14 - 3, z]}><sphereGeometry args={[r, 6, 6]} /><meshBasicMaterial color="#ffffff" /></mesh>)}
          </group>
        )}
        {cena}
        {!macro && vapor && mostraPers && Array.from({length: 6}, (_, i) => { const c = ((f * 0.03) + i / 6) % 1; return <mesh key={'v' + i} position={[px + 0.02 + c * 0.1, 0.97 + c * 0.12, 0.72 + c * 0.55]}><sphereGeometry args={[0.03 + c * 0.07, 8, 8]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.8 * (1 - c)} /></mesh>; })}
        {mostraPers && pers && <group position={[px + treme, PY + dy, 0.2]} rotation={[0, rotY, 0]}><primitive object={pers.cena} /></group>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      {fase === 'teste' && pers && <div style={{position:'absolute',left:10,top:10,color:'#000',fontSize:22,background:'#fff'}}>{(()=>{const b=pers.ossos.find(o=>o.name.startsWith('Spine1_'))!;const o=b.children[b.children.length-1];const w=new THREE.Vector3(),sc=new THREE.Vector3();o.getWorldPosition(w);o.getWorldScale(sc);const h=pers.ossos.find(o=>o.name.startsWith('Head_05'))!.getWorldPosition(new THREE.Vector3());return `n=${b.children.length} vis=${o.visible} pos=${w.toArray().map(v=>v.toFixed(2))} sc=${sc.toArray().map(v=>v.toFixed(2))} head=${h.y.toFixed(2)}`;})()}</div>}
      <Cinema />
    </div>
  );
};
