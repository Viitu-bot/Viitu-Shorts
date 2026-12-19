import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose, Roupa} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd054 — "Se o cabo do elevador arrebentar, pular não te salva". Mapa: projetos/vd054_elevador/direcao.md
// O poço é um corte (sem a parede da frente): parede de concreto, trilhos-guia de aço, portas de cada andar e o número
// pintado; a cabine aberta na frente mostra o personagem do canal lá dentro (teto bem acima da cabeça — reclamação #45).
// Fases (uma por cena 3D; eventos em quadros a partir do início da cena):
//   pulo     · o cabo já arrebentou, a cabine despenca e ele pula lá dentro (b1: pulo; b2: balão NÃO SALVA)
//   queda    · 10 andares de queda vistos de fora; c2: câmera no fundo do poço olhando pra cima; imp: a batida
//   pulo2    · ele pula dentro da cabine caindo (b1); balões 90 KM/H e −10 (b2)
//   carro    · carrinho de brinquedo contra um muro de tijolo; b1: ele pula lá dentro; b2: a batida
//   cabos    · a cabine parada, pendurada; a câmera sobe pelos 6 cabos até a polia (b1: balão 6 CABOS)
//   cada     · 5 cabos arrebentam um a um e a cabine nem balança; o último brilha (b1: balão 1 SEGURA TUDO)
//   freio    · a: o último cabo arrebenta e a cabine cai; c2: o regulador gira e trava (b1); c3: as garras mordem o trilho com faísca
//   otis     · Nova York, 1854: o Otis (roupa 'otis') na plataforma de madeira diante do público (b1: balão O DONO)
//   subiu    · a plataforma sobe pela torre (b1: balão NOVA YORK 1854)
//   corta    · c: o ajudante ergue o machado; ch: corta a corda; c2: close na mola e na catraca; q: cai uns cm; t: travou
//   estrago  · casa de máquinas do Empire State em chamas: faíscas e cabos estourando (b1)
//   entra    · a ascensorista ferida (roupa 'ascensorista') entra mancando na cabine no 75º andar; b1: as portas fecham
//   despenca · a queda de 75 andares (contador de andar no balão)
//   fundo    · s: ela levanta o punho (SOBREVIVEU); c2: o ar espremido embaixo da cabine; c3: o cabo amontoado; c4: a cabine pousa no monte
//   sai      · CTA: ela sai da cabine no térreo, bate a poeira; b1: aponta pra você; b2: joinha
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
type P3 = [number, number, number];
const ALT = 1.6;
const AND = 3.0;                     // altura de um andar (m)
const PX = 1.25, PZ = 1.15;          // meia largura e meia profundidade do poço
const CW = 0.95, CD = 0.85, CH = 2.55;   // cabine: meia largura, meia profundidade, altura
const G = 9.8;
const AÇO = '#8f969e';

// ---- texturas desenhadas ---------------------------------------------------------------------------------------------
const cacheTex = new Map<string, THREE.CanvasTexture>();
const numTex = (txt: string, cor = '#ffd23f') => {
  const k = `n${txt}${cor}`; if (cacheTex.has(k)) return cacheTex.get(k)!;
  const c = document.createElement('canvas'); c.width = 256; c.height = 256;
  const x = c.getContext('2d')!;
  x.font = 'bold 200px Anton, Impact, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.fillStyle = cor; x.fillText(txt, 128, 138);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; cacheTex.set(k, t); return t;
};
const tijoloTex = () => {
  if (cacheTex.has('tij')) return cacheTex.get('tij')!;
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const x = c.getContext('2d')!;
  x.fillStyle = '#cdc3b2'; x.fillRect(0, 0, 512, 512);
  for (let l = 0; l < 8; l++) for (let i = -1; i < 5; i++) {
    const v = random(`tj${l}${i}`);
    x.fillStyle = `rgb(${150 + v * 40},${58 + v * 22},${40 + v * 14})`;
    x.fillRect(i * 128 + (l % 2) * 64 + 5, l * 64 + 5, 118, 54);
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; cacheTex.set('tij', t); return t;
};

// ---- peças -----------------------------------------------------------------------------------------------------------
const Barra: React.FC<{a: P3; b: P3; r: number; cor?: string; met?: number; em?: string; emi?: number}> = ({a, b, r, cor = '#2e3236', met = 0.8, em, emi = 0}) => {
  const va = V(...a), vb = V(...b);
  const len = Math.max(0.001, va.distanceTo(vb));
  const mid = va.clone().add(vb).multiplyScalar(0.5);
  const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), vb.clone().sub(va).normalize());
  return <mesh position={mid} quaternion={q}><cylinderGeometry args={[r, r, len, 8]} /><meshStandardMaterial color={cor} metalness={met} roughness={0.35} emissive={em ?? '#000000'} emissiveIntensity={emi} /></mesh>;
};
const Caixa: React.FC<{p: P3; s: P3; cor: string; r?: number; m?: number; rot?: P3; em?: string; emi?: number; map?: THREE.Texture}> = ({p, s, cor, r = 0.6, m = 0, rot, em, emi = 0, map}) => (
  <mesh position={p} rotation={rot}><boxGeometry args={s} /><meshStandardMaterial color={cor} roughness={r} metalness={m} emissive={em ?? '#000000'} emissiveIntensity={emi} map={map} /></mesh>
);

// cabo de aço: inteiro (da cabine até lá em cima) ou arrebentado há "s" quadros (o toco balança, a ponta de cima chicoteia e sobe)
const Cabo: React.FC<{base: P3; topo: number; s?: number; r?: number; brilho?: number; seed: number}> = ({base, topo, s, r = 0.024, brilho = 0, seed}) => {
  if (s === undefined || s < 0) return <Barra a={base} b={[base[0], topo, base[2]]} r={r} cor="#3a3f45" em="#ffd23f" emi={brilho} />;
  const amort = Math.exp(-s / 9);
  const lado = Math.sin(seed * 3.1) > 0 ? 1 : -1;
  const meio: P3 = [base[0] + lado * 0.03, base[1] + 0.16, base[2] + 0.02];
  const toco: P3 = [base[0] + lado * (0.14 + Math.sin(s * 0.9 + seed) * 0.12 * amort), base[1] + 0.1 + 0.12 * amort, base[2] + 0.16];   // o toco cai por cima da travessa
  const y0 = base[1] + 0.9 + s * 0.12 + s * s * 0.012;           // a parte de cima sobe puxada pelo contrapeso
  const pts: P3[] = Array.from({length: 7}, (_, i) => {
    const u = i / 6, y = y0 + (topo - y0) * u;
    const onda = Math.sin(u * 7 + s * 0.8 + seed) * 0.45 * amort * (1 - u);
    return [base[0] + onda, y, base[2] + Math.cos(u * 5 + s * 0.6) * 0.25 * amort * (1 - u)];
  });
  return (
    <group>
      <Barra a={base} b={meio} r={r} cor="#3a3f45" />
      <Barra a={meio} b={toco} r={r} cor="#3a3f45" />
      {[-1, 0, 1].map((j) => <Barra key={j} a={toco} b={[toco[0] + lado * 0.05 + j * 0.02, toco[1] - 0.04 + j * 0.02, toco[2] + 0.04]} r={r * 0.3} cor="#8a9098" />)}
      {y0 < topo && pts.slice(1).map((p, i) => <Barra key={i} a={pts[i]} b={p} r={r} cor="#3a3f45" />)}
    </group>
  );
};

// faíscas: rajadas de pontinhos quentes saindo de "o", espalhadas numa janela de "jan" segundos a partir de t = 0
const Faiscas: React.FC<{o: P3; t: number; jan?: number; n?: number; seed: string; esp?: number}> = ({o, t, jan = 0.3, n = 34, seed, esp = 3}) => {
  if (t < 0 || t > jan + 0.7) return null;
  return (
    <>
      {Array.from({length: n}, (_, i) => {
        const t0 = random(`${seed}t${i}`) * jan, tt = t - t0;
        if (tt < 0 || tt > 0.55) return null;
        const vx = (random(`${seed}x${i}`) - 0.5) * esp, vy = random(`${seed}y${i}`) * 2.6 + 0.4, vz = (random(`${seed}z${i}`) - 0.2) * esp;
        return <mesh key={i} position={[o[0] + vx * tt, o[1] + vy * tt - 4.9 * tt * tt, o[2] + vz * tt]}><sphereGeometry args={[0.022, 6, 4]} /><meshBasicMaterial color={i % 3 ? '#ffd257' : '#ff7a1a'} toneMapped={false} /></mesh>;
      })}
    </>
  );
};

// poeira: bolas cinzas que crescem e somem
const Poeira: React.FC<{o: P3; t: number; n?: number; seed: string; raio?: number; cor?: string}> = ({o, t, n = 14, seed, raio = 1.4, cor = '#b9b1a4'}) => {
  if (t < 0 || t > 1.6) return null;
  return (
    <>
      {Array.from({length: n}, (_, i) => {
        const a = random(`${seed}a${i}`) * Math.PI * 2, d = (0.3 + random(`${seed}d${i}`)) * raio * (1 - Math.exp(-t * 3));
        const sz = 0.18 + t * 0.35 + random(`${seed}s${i}`) * 0.2;
        return <mesh key={i} position={[o[0] + Math.cos(a) * d, o[1] + 0.1 + t * 0.35 * random(`${seed}h${i}`), o[2] + Math.sin(a) * d * 0.6]}><sphereGeometry args={[sz, 10, 8]} /><meshStandardMaterial color={cor} transparent opacity={Math.max(0, 0.55 - t * 0.34)} depthWrite={false} roughness={1} /></mesh>;
      })}
    </>
  );
};

// o poço (corte): paredes de concreto, trilhos, faixa de laje, porta e número de cada andar perto da câmera
const Poco: React.FC<{tex: THREE.Texture | undefined; altura: number; yCam: number; nTopo?: number; numeros?: boolean; luzes?: boolean; fundo?: boolean; semEsq?: boolean}> = ({tex, altura, yCam, nTopo, numeros = true, luzes = true, fundo = true, semEsq = false}) => {
  const n0 = Math.max(0, Math.floor((yCam - 22) / AND)), n1 = Math.min(Math.floor(altura / AND), Math.ceil((yCam + 22) / AND));
  const andares = [];
  for (let n = n0; n <= n1; n++) andares.push(n);
  const H = altura + 4;
  return (
    <group>
      <mesh position={[0, H / 2 - 1, -PZ]}><planeGeometry args={[PX * 2, H]} /><meshStandardMaterial map={tex} color="#d2cec6" roughness={0.95} /></mesh>
      {[-1, 1].filter((sx) => !(semEsq && sx < 0)).map((sx) => <mesh key={sx} position={[sx * PX, H / 2 - 1, 0]} rotation={[0, -sx * Math.PI / 2, 0]}><planeGeometry args={[PZ * 2, H]} /><meshStandardMaterial map={tex} color="#c4c0b8" roughness={0.95} /></mesh>)}
      {/* trilhos-guia (perfil T) */}
      {[-1, 1].map((sx) => (
        <group key={`t${sx}`}>
          <Caixa p={[sx * (PX - 0.015), H / 2 - 1, 0]} s={[0.03, H, 0.16]} cor={AÇO} m={0.85} r={0.3} />
          <Caixa p={[sx * (PX - 0.08), H / 2 - 1, 0]} s={[0.12, H, 0.035]} cor="#b8bec4" m={0.9} r={0.22} />
        </group>
      ))}
      {fundo && <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[PX * 2, PZ * 2]} /><meshStandardMaterial map={tex} color="#6f6b64" roughness={1} /></mesh>}
      {andares.map((n) => {
        const y = n * AND;
        const num = nTopo !== undefined ? nTopo - (Math.floor(altura / AND) - n) : n;
        return (
          <group key={n}>
            {/* faixa da laje nas 3 paredes */}
            <Caixa p={[0, y - 0.18, -PZ + 0.04]} s={[PX * 2, 0.36, 0.08]} cor="#6d6a64" r={1} />
            {[-1, 1].filter((sx) => !(semEsq && sx < 0)).map((sx) => <Caixa key={sx} p={[sx * (PX - 0.04), y - 0.18, 0]} s={[0.08, 0.36, PZ * 2]} cor="#6d6a64" r={1} />)}
            {/* porta do andar (fechada) na parede do fundo */}
            {n > 0 && (
              <group position={[-0.25, y, -PZ + 0.05]}>
                <Caixa p={[0, 1.15, 0]} s={[1.3, 2.3, 0.04]} cor="#c9ccd0" m={0.7} r={0.35} />
                <Caixa p={[0, 1.15, 0.015]} s={[0.025, 2.3, 0.04]} cor="#55595e" />
                <Caixa p={[0, 2.38, 0.01]} s={[1.5, 0.16, 0.06]} cor="#7d8287" m={0.6} />
              </group>
            )}
            {numeros && n > 0 && num >= 0 && <mesh position={[0.82, y + 1.5, -PZ + 0.06]}><planeGeometry args={[0.62, 0.62]} /><meshBasicMaterial map={numTex(String(num))} transparent toneMapped={false} /></mesh>}
            {luzes && [-1, 1].filter((sx) => !(semEsq && sx < 0)).map((sx) => <Caixa key={`l${sx}`} p={[sx * (PX - 0.03), y + 2.35, -0.75]} s={[0.04, 0.12, 0.28]} cor="#fff3c8" em="#ffe7a0" emi={2.2} />)}
          </group>
        );
      })}
    </group>
  );
};

// a cabine: piso, teto, paredes (frente aberta), corrimão, luz no teto, armação (montantes + travessa), guias e freio de segurança
const Cabine: React.FC<{cy: number; garra?: number; amassa?: number; portas?: number; escura?: boolean}> = ({cy, garra = 0, amassa = 0, portas = 0, escura}) => {
  const inox = escura ? '#7c7f83' : '#c7cbcf';
  return (
    <group position={[0, cy, 0]}>
      <Caixa p={[0, 0.06, 0]} s={[CW * 2, 0.12, CD * 2]} cor="#5b5048" r={0.8} />
      <Caixa p={[0, CH - 0.05 - amassa * 0.25, 0]} s={[CW * 2, 0.1, CD * 2]} cor="#9aa0a6" m={0.6} r={0.4} />
      <Caixa p={[0, CH / 2, -CD + 0.03]} s={[CW * 2, CH, 0.06]} cor={inox} m={0.75} r={0.28} />
      {[-1, 1].map((sx) => <Caixa key={sx} p={[sx * (CW - 0.03), CH / 2, 0]} s={[0.06, CH, CD * 2]} cor={inox} m={0.75} r={0.28} />)}
      {/* corrimão dourado no fundo e luz do teto */}
      <Caixa p={[0, 0.95, -CD + 0.1]} s={[CW * 1.6, 0.05, 0.05]} cor="#d8b14a" m={0.9} r={0.25} />
      <Caixa p={[0, CH - 0.12, 0]} s={[CW * 1.1, 0.03, CD * 1.1]} cor="#fffbe8" em="#fff6d8" emi={1.6} />
      <pointLight position={[0, CH - 0.4, 0.2]} intensity={escura ? 1.2 : 3.2} distance={5} color="#fff1d0" />
      {/* batentes da frente e portas da cabine (abertas para os lados) */}
      {[-1, 1].map((sx) => <Caixa key={`b${sx}`} p={[sx * (CW - 0.06), CH / 2, CD - 0.03]} s={[0.12, CH, 0.06]} cor="#8d9298" m={0.8} r={0.3} />)}
      {portas > 0 && [-1, 1].map((sx) => <Caixa key={`p${sx}`} p={[sx * (CW - 0.06 - portas * (CW / 2 - 0.03)), CH / 2 - 0.05, CD + 0.02]} s={[CW - 0.08, CH - 0.2, 0.03]} cor="#b9bec3" m={0.8} r={0.3} />)}
      {/* armação: montantes nos lados, travessa em cima com o engate dos cabos, travessa embaixo */}
      {[-1, 1].map((sx) => <Caixa key={`m${sx}`} p={[sx * (CW + 0.06), CH / 2 + 0.1, 0]} s={[0.07, CH + 0.75, 0.14]} cor="#33373c" m={0.7} r={0.4} />)}
      <Caixa p={[0, CH + 0.42, 0]} s={[CW * 2 + 0.2, 0.16, 0.2]} cor="#33373c" m={0.7} r={0.4} />
      <Caixa p={[0, -0.1, 0]} s={[CW * 2 + 0.2, 0.16, 0.2]} cor="#33373c" m={0.7} r={0.4} />
      <Caixa p={[0, CH + 0.56, 0]} s={[0.6, 0.12, 0.14]} cor="#25282c" m={0.7} />
      {/* guias (sapatas) e freio de segurança nos trilhos: as cunhas amarelas sobem e mordem o trilho (garra 0→1) */}
      {[-1, 1].map((sx) => (
        <group key={`g${sx}`} position={[sx * (PX - 0.12), 0, 0]}>
          <Caixa p={[0, CH + 0.42, 0]} s={[0.14, 0.18, 0.22]} cor="#2a2d31" m={0.5} />
          <Caixa p={[sx * -0.02, -0.14, 0.13]} s={[0.2, 0.38, 0.06]} cor="#59616b" m={0.6} r={0.35} />
          <Caixa p={[sx * -0.02, -0.14, -0.13]} s={[0.2, 0.38, 0.06]} cor="#59616b" m={0.6} r={0.35} />
          <Caixa p={[sx * -0.06, -0.14, 0]} s={[0.08, 0.38, 0.32]} cor="#59616b" m={0.6} r={0.35} />
          {[-1, 1].map((sz) => <Caixa key={sz} p={[sx * 0.02, -0.2 + garra * 0.12, sz * (0.07 - garra * 0.035)]} s={[0.1, 0.26, 0.05]} cor="#ffcc1a" m={0.4} r={0.4} />)}
        </group>
      ))}
      {/* GARRAS (pinças amarelas) presas embaixo da armação: abertas para baixo; no freio giram e mordem o trilho */}
      {[-1, 1].map((sx) => [0.2, -0.2].map((zz) => (
        <group key={`pz${sx}${zz}`} position={[sx * (CW + 0.02), -0.2, zz]} rotation={[0, 0, sx * (-1.0 + garra * 1.0)]}>
          <Caixa p={[sx * 0.1, 0, 0]} s={[0.2, 0.07, 0.07]} cor="#ffcc1a" m={0.4} r={0.4} />
          <Caixa p={[sx * 0.21, 0, 0]} s={[0.05, 0.2, 0.12]} cor="#2a2d31" m={0.6} />
        </group>
      )))}
    </group>
  );
};

// figurante de 1854 (silhueta simples, de costas, chapéu-coco): só plateia de fundo, nunca personagem
const Figura: React.FC<{p: P3; h: number; cor: string; braco?: number; seed: number}> = ({p, h, cor, braco = 0, seed}) => (
  <group position={p} scale={h / 1.75}>
    <mesh position={[0, 0.75, 0]}><cylinderGeometry args={[0.2, 0.26, 1.3, 10]} /><meshStandardMaterial color={cor} roughness={0.9} /></mesh>
    <mesh position={[0, 1.55, 0]}><sphereGeometry args={[0.15, 12, 10]} /><meshStandardMaterial color="#c99a78" roughness={0.8} /></mesh>
    <mesh position={[0, 1.67, 0]}><cylinderGeometry args={[0.13, 0.15, 0.08, 14]} /><meshStandardMaterial color="#161414" /></mesh>
    {seed % 2 === 0 ? <mesh position={[0, 1.8, 0]}><cylinderGeometry args={[0.11, 0.12, 0.22, 14]} /><meshStandardMaterial color="#161414" /></mesh>
      : <mesh position={[0, 1.7, 0]}><sphereGeometry args={[0.12, 14, 8, 0, Math.PI * 2, 0, Math.PI / 2]} /><meshStandardMaterial color="#241c16" /></mesh>}
    {[-1, 1].map((sx) => <mesh key={sx} position={[sx * 0.27, 1.05 + braco * 0.35, 0]} rotation={[0, 0, sx * (0.15 + braco * 2.4)]}><cylinderGeometry args={[0.05, 0.05, 0.62, 6]} /><meshStandardMaterial color={cor} roughness={0.9} /></mesh>)}
  </group>
);

// monte de cabo enrolado no fundo do poço (vira mola)
const useMonte = () => useMemo(() => {
  const pts: THREE.Vector3[] = [];
  for (let i = 0; i <= 900; i++) {
    const u = i / 900, a = u * Math.PI * 2 * 16;
    const r = 0.25 + 0.55 * Math.abs(Math.sin(u * 9.4)) + 0.08 * Math.sin(a * 0.37);
    pts.push(V(Math.cos(a) * r * 1.05, 0.04 + u * 0.55 + Math.sin(a * 0.5) * 0.04, Math.sin(a) * r * 0.85));
  }
  return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 1400, 0.03, 6, false);
}, []);

// dente da catraca (perfil de serra)
const useDente = () => useMemo(() => {
  const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(0, 0.16); s.lineTo(0.11, 0.16); s.lineTo(0, 0);
  return new THREE.ExtrudeGeometry(s, {depth: 0.1, bevelEnabled: false});
}, []);

export const ElevadorToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const T = f / fps;
  const naRua = fase === 'carro';
  const em1854 = ['otis', 'subiu', 'corta'].includes(fase);
  const temAsc = ['entra', 'despenca', 'fundo', 'sai'].includes(fase);
  const temPers = !['cabos', 'cada', 'estrago', 'freio'].includes(fase) || fase === 'cabos';
  const roupa: Roupa = em1854 ? 'otis' : temAsc ? 'ascensorista' : 'padrao';
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'concrete_floor_02_diff', 'asphalt_02_diff', 'dirt_floor_diff']);
  const pers = usePersonagem(temPers ? 'pers_chibi.glb' : '', naRua ? 1.0 : ALT, true, roupa);
  const mCar = useModelo(naRua ? 'toy_car.glb' : '');
  const monteGeo = useMonte();
  const denteGeo = useDente();
  const carro = useMemo(() => {
    if (!mCar) return null;
    const c = mCar.clone(true);
    const lixo: THREE.Object3D[] = [];
    c.traverse((o) => { const me = o as THREE.Mesh; if (me.isMesh && (me.material as THREE.Material).name === 'Floor') lixo.push(me); });
    lixo.forEach((o) => o.parent?.remove(o));
    c.traverse((o) => { const me = o as THREE.Mesh; if (!me.isMesh) return; const m = (me.material as THREE.MeshStandardMaterial).clone(); if (m.name === 'Mat.1_3') { m.color = new THREE.Color('#d8262a'); m.roughness = 0.4; } me.material = m; });
    c.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(c), t = b.getSize(V(0, 0, 0)), ce = b.getCenter(V(0, 0, 0));
    const comp = Math.max(t.x, t.z), s = 3.4 / comp;
    const g = new THREE.Group(), o = new THREE.Group(); o.add(c);
    c.position.set(-ce.x, -b.min.y, -ce.z);
    let tras = 0; const lb = new THREE.Box3();
    c.traverse((q) => { const me = q as THREE.Mesh; if (me.isMesh && (me.material as THREE.Material).name === 'Mat.1_0') lb.expandByObject(me); });
    if (!lb.isEmpty()) { const lc = lb.getCenter(V(0, 0, 0)); tras = t.z > t.x ? lc.z - ce.z : lc.x - ce.x; }
    // comprimento no eixo x, lanterna (traseira) virada pra −x: o carro anda para +x
    if (t.z > t.x) o.rotation.y = tras > 0 ? -Math.PI / 2 : Math.PI / 2; else o.rotation.y = tras > 0 ? Math.PI : 0;
    o.scale.setScalar(s); g.add(o);
    return {g, alt: t.y * s};
  }, [mCar]);

  const baloes: Balao[] = [];
  let cam: P3 = [0.6, 1.6, 5.2], alvo: P3 = [0, 1.2, 0];
  let fov = 40;
  let cy = 0;                                  // altura do piso da cabine
  let altura = 30, nTopo: number | undefined;  // altura do poço (m) e número do último andar
  let pPos: P3 = [0, 0, -0.2], pRot = 0, pPose: Pose = {}, pDentro = true;   // personagem (pDentro: posição relativa à cabine)
  let cabos: {base: P3; s?: number; brilho?: number}[] = [];
  let topo = 0;                                // onde os cabos terminam (polia)
  let garra = 0, amassa = 0, portasCab = 0;
  let treme = 0;
  let mostraPoco = !naRua && !em1854, mostraCabine = mostraPoco;
  let extra: React.ReactNode = null;
  let numerosPoco = true, semEsq = false;
  const engate = (cy0: number): P3[] => Array.from({length: 6}, (_, i) => [-0.25 + i * 0.1, cy0 + CH + 0.62, 0] as P3);
  const passo = (vel: number, amp = 0.45, manca = 0): Pose => {
    const s = Math.sin(T * vel);
    return {'LeftUpLeg': [s * amp, 0, 0], 'RightUpLeg': [-s * amp * (1 - manca * 0.6), 0, 0], 'LeftLeg ': [Math.max(0, -s) * amp * 0.9, 0, 0], 'RightLeg ': [Math.max(0, s) * amp * 0.5, 0, 0]};
  };
  // eixos do braço do chibi (teste 19/12): x negativo = abre de lado/levanta · z negativo = pra frente (aponta pra câmera) · {} = braços em A
  const BRACOS_BAIXO: Pose = {};
  const pulo = (f0: number, dJ = 16, hJ = 0.45) => {
    const u = (f - f0) / dJ;
    return u > 0 && u < 1 ? Math.sin(u * Math.PI) * hJ : 0;
  };
  const poseSusto = (a: number): Pose => ({'LeftArm': [-1.75 * a, 0, 0], 'RightArm': [-1.75 * a, 0, 0], 'Head': [-0.15 * a, 0, 0]});
  const agach = (a: number): Pose => ({'LeftUpLeg': [-1.0 * a, 0, 0.1], 'RightUpLeg': [-1.0 * a, 0, -0.1], 'LeftLeg ': [1.6 * a, 0, 0], 'RightLeg ': [1.6 * a, 0, 0], 'Spine': [0.25 * a, 0, 0]});

  if (fase === 'pulo') {
    // a cabine despenca (o cabo já arrebentou no gancho); ele pula lá dentro; câmera cai junto
    const tq = T + 0.35;
    cy = 30 - 0.5 * G * 0.55 * tq * tq;
    const fJ = e('b1', 3), hp = pulo(fJ + 3, 20, 0.5);
    pPos = [0, hp, -0.15];
    const aj = interpolate(f, [fJ, fJ + 3, fJ + 7], [0, 0.6, 0], cl);
    pPose = {...poseSusto(interpolate(f, [fJ + 2, fJ + 7], [0.2, 1], cl)), ...agach(aj)};
    cabos = engate(cy).map((b, i) => ({base: b, s: f + 10 + i * 2}));
    topo = cy + 40;
    treme = 0.03;
    cam = [0.75, cy + 1.7, 7.6]; alvo = [0, cy + 1.3, 0];
    baloes.push({txt: 'NÃO SALVA', f0: e('b2', 15), w: V(-0.45, cy + 3.0, 0.6), cor: 'v', tam: 1.3});
  } else if (fase === 'queda') {
    // 10 andares de queda, vistos de fora; no c2 a câmera vai pro fundo do poço e vê a cabine chegando
    altura = 30;
    const F = e('imp', dur - 8), fC = e('c2', 67);
    const u = Math.min(1, f / F);
    cy = 27 * (1 - u * u) + 0.6;
    const bate = f >= F;
    if (bate) { cy = 0.6 - Math.min(0.25, (f - F) * 0.06); amassa = Math.min(1, (f - F) / 4) * 0.5; }
    cabos = engate(cy).map((b, i) => ({base: b, s: f + 30 + i * 3}));
    topo = cy + 6;
    pPos = [0, 0, -0.15]; pPose = {...poseSusto(1), ...agach(0.35)};
    if (f < fC) { cam = [1.7, cy + 2.6, 8.2]; alvo = [0, cy + 0.9, 0]; }
    else { cam = [0.85, 0.3, 1.7]; alvo = [-0.05, 12, -0.7]; }
    treme = bate ? 0.12 * Math.exp(-(f - F) / 6) : 0.01;
    extra = (
      <group>
        {[-0.55, 0.55].map((x) => <group key={x}><Caixa p={[x, 0.3, 0]} s={[0.3, 0.6, 0.3]} cor="#ffcc1a" r={0.5} /><Caixa p={[x, 0.3, 0.151]} s={[0.3, 0.1, 0.005]} cor="#151515" /></group>)}
        {f >= fC && <pointLight position={[0.5, 0.6, 0.9]} intensity={10} distance={14} color="#ffe6b8" />}
        <Poeira o={[0, 0.2, 0.2]} t={(f - F) / fps} seed="qd" raio={1.3} />
        <Faiscas o={[0, 0.5, 0.5]} t={(f - F) / fps} jan={0.12} seed="qf" />
      </group>
    );
  } else if (fase === 'pulo2') {
    // ele pula dentro da cabine caindo: 90 KM/H e o pulo só tira uns 10
    altura = 90;
    cy = 70 - T * 9;
    const fJ = e('b1', 6), hp = pulo(fJ, 18, 0.55);
    pPos = [0.05, hp, -0.1]; pRot = 0.35;
    pPose = {...poseSusto(0.9), ...agach(hp > 0 ? 0 : interpolate(f, [fJ - 4, fJ], [0, 0.5], cl))};
    cabos = engate(cy).map((b, i) => ({base: b, s: 60 + f + i * 2}));
    topo = cy + 8;
    treme = 0.025;
    cam = [-2.4, cy + 0.9, 7.4]; alvo = [0.15, cy + 1.4, 0];
    baloes.push({txt: '90 KM/H', f0: 2, w: V(-0.55, cy + 3.05, 0.5), cor: 'a', tam: 1.25});
    baloes.push({txt: '−10', f0: e('b2', 28), w: V(0.75, cy + 2.15, 0.5), cor: 'v', tam: 1.55});
  } else if (naRua) {
    // carrinho de brinquedo contra o muro: ele pula lá dentro (b1) e a batida (b2)
    const fB = e('b2', 55), fJ = e('b1', 9);
    const xMuro = 3.2, xBate = xMuro - 0.3 - 1.7;
    const x = f < fB ? xBate - (fB - f) * 0.3 : xBate + Math.min(0.25, (f - fB) * 0.08);
    const pit = f >= fB ? Math.sin(Math.min(1, (f - fB) / 6) * Math.PI) * 0.12 : 0;
    const hp = pulo(fJ, 16, 0.22);
    const tranco = f >= fB ? interpolate(f, [fB, fB + 4], [0, 0.35], cl) : 0;
    treme = f >= fB ? 0.1 * Math.exp(-(f - fB) / 7) : 0.004;
    cam = [Math.min(x, xBate) + 0.2, 1.35, 8.6]; alvo = [Math.min(x, xBate) + 0.55, 0.95, 0];
    extra = (
      <group>
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[120, 60]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 30, 15)} color="#8a8a8a" roughness={0.95} /></mesh>
        {Array.from({length: 14}, (_, i) => <Caixa key={i} p={[-30 + i * 4, 0.005, 1.6]} s={[2, 0.01, 0.14]} cor="#f2f2f2" r={0.8} />)}
        {/* muro de tijolo; na batida alguns tijolos voam */}
        <mesh position={[xMuro + 0.3, 1.4, 0]}><boxGeometry args={[0.6, 2.8, 9]} /><meshStandardMaterial map={rep(tijoloTex(), 1, 2.5)} roughness={0.9} /></mesh>
        {f >= fB && Array.from({length: 14}, (_, i) => {
          const tt = (f - fB) / fps;
          const vx = -1 - random(`tb${i}`) * 2.5, vy = 1 + random(`tv${i}`) * 3, vz = (random(`tz${i}`) - 0.5) * 3;
          const y = Math.max(0.06, 0.4 + random(`ty${i}`) * 0.8 + vy * tt - 4.9 * tt * tt);
          return <Caixa key={i} p={[xMuro - 0.05 + vx * tt, y, (random(`tq${i}`) - 0.5) * 1.6 + vz * tt]} s={[0.22, 0.1, 0.11]} cor="#a24a32" rot={[tt * 6 + i, tt * 4, i]} r={0.9} />;
        })}
        <Poeira o={[xMuro - 0.3, 0.3, 0]} t={(f - fB) / fps} seed="cm" raio={1.6} cor="#c9b7a2" />
        {carro && (
          <group position={[x, 0, 0]} rotation={[0, 0, -pit]}>
            <group scale={[f >= fB ? 1 - Math.min(0.12, (f - fB) * 0.04) : 1, 1, 1]}><primitive object={carro.g} /></group>
          </group>
        )}
        {/* as letras de prédio ao fundo (rua) */}
        {Array.from({length: 6}, (_, i) => <Caixa key={`p${i}`} p={[-24 + i * 7, 4, -9]} s={[6, 8 + (i % 3) * 3, 3]} cor={['#c9b28a', '#9db0c0', '#c48e72'][i % 3]} r={0.9} />)}
      </group>
    );
    pPos = [x - 0.05 + tranco, 0.25 + hp, 0]; pRot = Math.PI / 2; pDentro = false;
    pPose = {'LeftArm': [-0.3, 0, -1.2], 'RightArm': [-0.3, 0, -1.2], 'Spine': [tranco, 0, 0], ...agach(0.75)};
    mostraPoco = false;
  } else if (fase === 'cabos') {
    // a cabine parada, pendurada; a câmera sobe pelos cabos até a polia
    altura = 40; cy = 10;
    topo = cy + CH + 5.2;
    const fB = e('b1', 41);
    cabos = engate(cy).map((b) => ({base: b, brilho: interpolate(f, [fB - 4, fB, fB + 20], [0, 0.55, 0.15], cl)}));
    pPos = [0.1, 0, -0.2]; pRot = 0.2; pPose = {'Head': [-0.3 * k, 0, 0]};
    cam = [interpolate(f, [0, dur], [1.5, 1.1], suave), interpolate(f, [0, dur], [cy + 1.4, cy + 3.4], suave), interpolate(f, [0, dur], [5.6, 4.4], suave)];
    alvo = [0, interpolate(f, [0, dur], [cy + 1.5, cy + 5.8], suave), -0.15];
    baloes.push({txt: '6 CABOS', f0: fB, w: V(0.85, cy + CH + 1.4, 0), cor: 'a', tam: 1.4});
  } else if (fase === 'cada') {
    // 5 cabos arrebentam um a um; a cabine nem balança; o último segura tudo
    altura = 40; topo = 10 + CH + 5.2;
    const ordem = [0, 5, 1, 4, 3];
    const fs = ordem.map((_, j) => e('s0', 4) + j * 5);
    const ultimo = fs[fs.length - 1];
    const tranco = fs.reduce((acc, fi) => acc + (f >= fi ? Math.sin((f - fi) * 0.9) * 0.02 * Math.exp(-(f - fi) / 5) : 0), 0);
    cy = 10 + tranco;
    const fB = e('b1', 33);
    cabos = engate(cy).map((b, i) => {
      const j = ordem.indexOf(i);
      return {base: b, s: j >= 0 ? f - fs[j] : undefined, brilho: j < 0 ? interpolate(f, [ultimo, ultimo + 6], [0, 0.7], cl) : 0};
    });
    cam = [0.95, cy + CH + 1.35, 2.7]; alvo = [0, cy + CH + 1.1, 0];
    baloes.push({txt: '1 SEGURA TUDO', f0: fB, w: V(0.05, cy + CH + 2.55, 0), cor: 'g', tam: 1.1});
  } else if (fase === 'freio') {
    // a: o último cabo arrebenta e a cabine cai; c2: o regulador lá em cima gira e dispara; c3: as garras mordem o trilho
    altura = 60;
    const fA = e('a', 17), fG = e('c2', 46), fV = e('b1', 72), fT = e('c3', 96);
    const yS = 13.45;
    const ta = Math.max(0, (f - fA) / fps);
    const yA = 34;
    if (f < fG) {
      cy = yA - 0.5 * G * ta * ta;
      cabos = engate(cy).map((b, i) => ({base: b, s: i === 2 ? (f >= fA ? f - fA : undefined) : 40 + f + i * 3}));
      topo = yA + CH + 6;
      cam = [1.6, yA + 2.3, 5.2]; alvo = [0, yA + 1.7, 0];
      treme = f >= fA ? 0.02 : 0;
    } else if (f < fT) {
      // REGULADOR: a roda gira cada vez mais rápido, os pesinhos abrem e no b1 disparam a trava (a roda para)
      numerosPoco = false;
      cy = -50;
      const gy = 48, gx = -0.85, gz = 0.55;
      const vel = Math.min(1, (f - fG) / (fV - fG));
      const gira = f < fV ? 0.5 * 0.5 * Math.pow(f - fG, 2) / 6 : 0.5 * 0.5 * Math.pow(fV - fG, 2) / 6 + Math.min(0.4, (f - fV) * 0.08);
      const abre = interpolate(f, [fG, fV], [0.15, 1.05], {...cl, easing: Easing.in(Easing.quad)});
      const disparou = f >= fV;
      topo = gy;
      cam = [gx + 0.75, gy + 0.25, gz + 1.65]; alvo = [gx, gy - 0.05, gz];
      treme = disparou ? 0.03 * Math.exp(-(f - fV) / 5) : 0.004 + vel * 0.006;
      extra = (
        <group>
          {/* casa de máquinas: laje e motor ao fundo */}
          <Caixa p={[0, gy - 0.55, 0]} s={[4, 0.2, 3]} cor="#5d5a55" r={1} />
          <Caixa p={[0.6, gy + 0.1, -0.6]} s={[0.9, 0.9, 0.8]} cor="#2f4f6e" m={0.3} r={0.5} />
          <group position={[gx, gy, gz]}>
            <Caixa p={[0, -0.28, -0.1]} s={[0.12, 0.5, 0.1]} cor="#3b3f44" m={0.6} />
            <group rotation={[0, 0, -gira]}>
              <mesh><torusGeometry args={[0.3, 0.035, 10, 32]} /><meshStandardMaterial color="#c8ccd0" metalness={0.85} roughness={0.25} /></mesh>
              {Array.from({length: 4}, (_, i) => <Caixa key={i} p={[0, 0, 0]} s={[0.6, 0.035, 0.03]} rot={[0, 0, (i * Math.PI) / 4]} cor="#9aa0a6" m={0.8} />)}
              {/* pesinhos (abrem com a velocidade) */}
              {[-1, 1].map((sx) => (
                <group key={sx} rotation={[0, 0, sx > 0 ? 0 : Math.PI]}>
                  <group position={[0.06, 0, 0.05]} rotation={[0, 0, abre]}>
                    <Caixa p={[0.12, 0, 0]} s={[0.24, 0.035, 0.03]} cor="#55595e" m={0.6} />
                    <Caixa p={[0.24, 0, 0]} s={[0.09, 0.09, 0.06]} cor="#d8262a" m={0.3} r={0.4} />
                  </group>
                </group>
              ))}
              <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.05, 0.05, 0.14, 14]} /><meshStandardMaterial color="#26292d" metalness={0.7} /></mesh>
            </group>
            {/* trava (lingueta) que cai quando dispara */}
            <group position={[0.36, 0.3, 0.06]} rotation={[0, 0, disparou ? 0.95 : 0.3]}>
              <Caixa p={[-0.12, 0, 0]} s={[0.26, 0.05, 0.05]} cor="#ffcc1a" m={0.3} />
            </group>
            {/* cabo do regulador descendo pelo poço */}
            <Barra a={[0.3, 0, 0]} b={[0.3, -8, 0]} r={0.012} cor="#3a3f45" />
            <Barra a={[-0.3, 0, 0]} b={[-0.3, -8, 0]} r={0.012} cor="#3a3f45" />
            {disparou && <Faiscas o={[0.3, 0.05, 0.05]} t={(f - fV) / fps} jan={0.1} n={18} seed="rg" esp={1.6} />}
          </group>
        </group>
      );
      baloes.push({txt: 'REGULADOR', f0: fG + 2, w: V(gx - 0.1, gy + 0.62, gz), cor: 'a', tam: 1.25});
    } else {
      // GARRAS: a cabine entra de cima rápido e para mordendo o trilho, com faísca
      const fPara = fT + 9;
      cy = yS + Math.pow(Math.max(0, fPara - f), 2) * 0.028;
      garra = interpolate(f, [fT, fT + 4], [0, 1], cl);
      cabos = engate(cy).map((b, i) => ({base: b, s: 90 + f + i * 3}));
      topo = cy + 10;
      treme = f >= fPara ? 0.07 * Math.exp(-(f - fPara) / 5) : 0.02;
      cam = [0.05, yS - 0.6, 3.0]; alvo = [-0.85, yS - 0.1, 0];
      extra = (
        <group>
          <pointLight position={[-0.4, yS - 0.6, 1.8]} intensity={5} distance={5} color="#fff2dc" />
          <pointLight position={[-1.1, cy - 0.2, 0.3]} intensity={f >= fT && f < fPara + 4 ? 4 : 0} distance={1.5} color="#ff9a3a" />
          <Faiscas o={[-1.13, cy - 0.22, 0.2]} t={(f - fT) / fps} jan={(fPara - fT) / fps + 0.1} n={70} seed="gf" esp={1.8} />
          <Faiscas o={[1.13, cy - 0.22, 0.2]} t={(f - fT) / fps} jan={(fPara - fT) / fps + 0.1} n={40} seed="gg" esp={1.8} />
        </group>
      );
      baloes.push({txt: 'TRAVOU!', f0: e('b2', fPara + 2), w: V(-0.6, yS + 0.55, 0.2), cor: 'g', tam: 1.35});
    }
  } else if (em1854) {
    // NOVA YORK, 1854: torre de madeira, plataforma com mola e catraca, o público na frente
    const py = fase === 'otis' ? 0.6 : fase === 'subiu' ? interpolate(f, [0, dur * 0.85], [0.6, 5.45], suave) : 5.45;
    const fCut = e('ch', 52), fQ = e('q', 75), fTv = e('t', 108), fC = e('c', 10), fC2 = e('c2', 66);
    const cortou = fase === 'corta' && f >= fCut + 3;
    const desce = fase === 'corta' ? interpolate(f, [fQ, fTv], [0, 0.12], {...cl, easing: Easing.in(Easing.quad)}) : 0;
    const travou = fase === 'corta' && f >= fTv;
    const yP = py - desce + (travou ? Math.sin((f - fTv) * 1.3) * 0.012 * Math.exp(-(f - fTv) / 4) : 0);
    const mola = fase === 'corta' ? interpolate(f, [fCut + 3, fTv - 4], [0, 1], {...cl, easing: Easing.out(Easing.quad)}) : 0;   // a mola achata quando a corda solta
    const lingueta = travou ? 1 : mola * 0.92;
    const machado = fase === 'corta' ? (f < fC ? 0 : f < fCut ? interpolate(f, [fC, fC + 8], [0, 1], {...cl, easing: Easing.out(Easing.back(1.6))}) : interpolate(f, [fCut, fCut + 3], [1, -0.4], cl)) : 0;
    const espanto = fase === 'corta' ? interpolate(f, [fCut + 3, fCut + 9], [0, 1], cl) : 0;
    pDentro = false;
    pPos = [-0.2, yP + 0.1, 0.25]; pRot = 0.15;
    if (fase === 'otis') {
      const ap = interpolate(f, [4, 14], [0, 1], {...cl, easing: Easing.out(Easing.back(1.5))});
      pPose = {'RightArm': [-1.15 * ap, 0, -0.5 * ap], 'Head': [0.05, 0.1, 0]};
      cam = [0.4, 2.35, interpolate(f, [0, dur], [9.4, 7.8], suave)]; alvo = [0, 1.85, 0];
      baloes.push({txt: 'O DONO', f0: e('b1', 24), w: V(1.25, 1.35, 0.6), cor: 'a', tam: 1.35});
    } else if (fase === 'subiu') {
      const ac = Math.sin(T * 9) * 0.35;
      pPose = {'RightArm': [-1.55 + ac * 0.5, 0, 0], 'RightForeArm': [-0.6, 0, 0], 'Head': [-0.1, 0, 0]};
      cam = [0.7, interpolate(f, [0, dur], [1.6, 4.3], suave), 9.0]; alvo = [0, yP + 1.1, 0];
      baloes.push({txt: 'NOVA YORK 1854', f0: e('b1', 31), w: V(0, yP - 0.55, 0.9), cor: 'a', tam: 1.05});
    } else {
      // Otis abre os braços pro público (confiante); quando a corda é cortada ele nem se mexe
      const ab = interpolate(f, [0, 8], [0.4, 1], cl);
      pPose = {'LeftArm': [-1.25 * ab, 0, -0.35 * ab], 'RightArm': [-1.25 * ab, 0, -0.35 * ab], 'Head': [0.1, 0, 0]};
      if (f < fC2) { cam = [0.4, 7.0, 12.0]; alvo = [-0.2, 8.1, 0]; }   // ajudante + machado + corda + Otis no mesmo quadro (#43)
      else { cam = [0.25, py + 2.35, 3.6]; alvo = [0.85, py + 2.3, 0]; }
      treme = travou ? 0.04 * Math.exp(-(f - fTv) / 5) : 0;
      if (f >= fTv) baloes.push({txt: 'TRAVOU!', f0: fTv + 1, w: V(0.75, py + 3.05, 0.3), cor: 'g', tam: 1.35});
    }
    const dentes = [];
    for (let i = 0; i < 52; i++) dentes.push(i * 0.18);
    extra = (
      <group>
        {/* salão de exposição (Crystal Palace de Nova York): piso de tábua, arcos de vidro ao fundo */}
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={rep(tex.dirt_floor_diff, 12, 12)} color="#b08a62" roughness={0.9} /></mesh>
        <mesh position={[0, 7, -7]}><planeGeometry args={[40, 16]} /><meshStandardMaterial color="#d9e6ee" emissive="#cfe3f0" emissiveIntensity={0.45} /></mesh>
        {Array.from({length: 9}, (_, i) => <Caixa key={i} p={[-12 + i * 3, 7, -6.9]} s={[0.14, 16, 0.12]} cor="#4a4f55" m={0.6} />)}
        {Array.from({length: 5}, (_, i) => <Caixa key={`h${i}`} p={[0, 1.5 + i * 3, -6.9]} s={[40, 0.12, 0.12]} cor="#4a4f55" m={0.6} />)}
        {/* torre: dois montantes com dentes de catraca virados pra dentro, viga no topo com a roldana */}
        {[-1, 1].map((sx) => (
          <group key={sx} position={[sx * 1.38, 0, 0]}>
            <Caixa p={[0, 4.8, 0]} s={[0.22, 9.6, 0.26]} cor="#8a5a32" r={0.8} />
            {dentes.map((y, i) => <mesh key={i} geometry={denteGeo} position={[-sx * 0.11, 0.2 + y, -0.05]} rotation={[0, 0, sx > 0 ? 0 : 0]} scale={[-sx, 1, 1]}><meshStandardMaterial color="#3a3a3c" metalness={0.7} roughness={0.4} /></mesh>)}
          </group>
        ))}
        <Caixa p={[0, 9.65, 0]} s={[3.2, 0.24, 0.3]} cor="#7a4e2a" r={0.8} />
        <mesh position={[0, 9.95, 0.1]} rotation={[0, 0, 0]}><torusGeometry args={[0.22, 0.05, 10, 24]} /><meshStandardMaterial color="#4a4038" metalness={0.5} /></mesh>
        {/* ajudante lá no alto com o machado */}
        <Caixa p={[1.1, 10.0, 0]} s={[1.2, 0.08, 0.6]} cor="#7a4e2a" />
        <group position={[1.2, 10.04, 0.05]}>
          <Figura p={[0, 0, 0]} h={1.5} cor="#3b3530" seed={1} />
          <group position={[-0.2, 1.05, 0.12]} rotation={[0, 0, 0.6 + machado * 1.3]}>
            <Barra a={[0, 0, 0]} b={[-0.55, 0, 0]} r={0.025} cor="#6b4a2e" met={0} />
            <Caixa p={[-0.58, 0.06, 0]} s={[0.1, 0.2, 0.03]} cor="#b8bec4" m={0.9} r={0.25} />
          </group>
        </group>
        {/* corda: da mola até a roldana (cortada: as pontas voam) */}
        {!cortou && fase !== 'otis' && <Barra a={[0, yP + 2.62, 0.1]} b={[0, 9.75, 0.1]} r={0.03} cor="#c2a36d" met={0} />}
        {fase === 'otis' && <Barra a={[0, yP + 2.62, 0.1]} b={[0, 9.75, 0.1]} r={0.03} cor="#c2a36d" met={0} />}
        {cortou && <Barra a={[0, yP + 2.62, 0.1]} b={[Math.sin((f - fCut) * 0.5) * 0.3, yP + 2.62 + Math.max(0.3, 2.5 - (f - fCut) * 0.25), 0.1]} r={0.03} cor="#c2a36d" met={0} />}
        {cortou && <Barra a={[0, 9.75, 0.1]} b={[Math.sin((f - fCut) * 0.4) * 0.4, 9.75 - Math.max(0.4, 3 - (f - fCut) * 0.4), 0.1]} r={0.03} cor="#c2a36d" met={0} />}
        {/* plataforma */}
        <group position={[0, yP, 0]}>
          <Caixa p={[0, 0, 0]} s={[2.4, 0.14, 1.7]} cor="#a0703f" r={0.8} />
          {[-1, 1].map((sx) => <Caixa key={sx} p={[sx * 1.12, 1.3, 0]} s={[0.12, 2.6, 0.14]} cor="#7a4e2a" r={0.8} />)}
          <Caixa p={[0, 2.55, 0]} s={[2.36, 0.14, 0.18]} cor="#7a4e2a" r={0.8} />
          {/* grade */}
          <Caixa p={[0, 0.55, 0.8]} s={[2.3, 0.05, 0.05]} cor="#5a3a1e" />
          {[-0.9, -0.3, 0.3, 0.9].map((x) => <Caixa key={x} p={[x, 0.3, 0.8]} s={[0.04, 0.5, 0.04]} cor="#5a3a1e" />)}
          {/* caixas de carga */}
          <Caixa p={[0.75, 0.34, -0.35]} s={[0.5, 0.5, 0.5]} cor="#b9874c" r={0.9} />
          <Caixa p={[0.72, 0.79, -0.38]} s={[0.4, 0.4, 0.4]} cor="#a77a42" r={0.9} rot={[0, 0.3, 0]} />
          {/* MOLA de carroça: arco de lâminas em cima da travessa; achata quando a corda solta */}
          {[0, 1, 2].map((j) => {
            const curva = (0.32 - j * 0.05) * (1 - mola * 0.92);
            const pts = Array.from({length: 13}, (_, i) => { const u = i / 12 * 2 - 1; return V(u * (1.05 - j * 0.12), 2.64 + curva * (1 - u * u), 0); });
            return <mesh key={j}><tubeGeometry args={[new THREE.CatmullRomCurve3(pts), 24, 0.025, 6, false]} /><meshStandardMaterial color="#2c2c2e" metalness={0.7} roughness={0.35} /></mesh>;
          })}
          {/* linguetas nas pontas da mola: giram para fora e entram no dente */}
          {[-1, 1].map((sx) => (
            <group key={`lg${sx}`} position={[sx * 1.05, 2.62, 0.02]} rotation={[0, 0, sx * (-0.9 + lingueta * 0.9)]}>
              <Caixa p={[sx * 0.1, 0, 0]} s={[0.22, 0.06, 0.08]} cor="#ffcc1a" m={0.5} r={0.4} />
            </group>
          ))}
        </group>
        {travou && <Faiscas o={[1.2, yP + 2.62, 0.05]} t={(f - fTv) / fps} jan={0.06} n={16} seed="ot" esp={1.4} />}
        {/* público */}
        {Array.from({length: 11}, (_, i) => {
          const lado = i < 6 ? -1 : 1, j = i < 6 ? i : i - 6;
          const x = lado * (0.95 + j * 0.55) + (random(`fx${i}`) - 0.5) * 0.2, z = 3.2 + random(`fz${i}`) * 1.4;
          return <Figura key={i} p={[x, 0, z]} h={1.6 + random(`fh${i}`) * 0.25} cor={['#2b2724', '#3d342c', '#22262c', '#4a3c30'][i % 4]} braco={espanto * (i % 3 === 0 ? 1 : i % 3 === 1 ? 0.5 : 0)} seed={i} />;
        })}
        <pointLight position={[0, 8, 6]} intensity={30} distance={30} color="#ffe2b0" />
      </group>
    );
    mostraPoco = false; mostraCabine = false;
  } else if (fase === 'estrago') {
    // casa de máquinas do Empire State depois da batida: fogo, fumaça, faísca e cabos estourando
    const gy = 20, fB = e('b1', 5);
    topo = gy + 0.5; numerosPoco = false;
    cy = gy - 9;
    cabos = engate(cy).map((b, i) => ({base: b, s: i === 1 ? f - fB - 3 : i === 4 ? f - fB - 10 : undefined}));
    cam = [1.25, gy - 1.7, 3.3]; alvo = [0, gy + 0.1, -0.4];
    treme = 0.015 + (f >= fB ? 0.04 * Math.exp(-(f - fB) / 6) : 0);
    const fogo = 0.8 + Math.sin(T * 23) * 0.25 + Math.sin(T * 37) * 0.15;
    extra = (
      <group>
        <mesh position={[0, gy + 0.5, -0.5]} rotation={[0, Math.PI / 2, 0]}><cylinderGeometry args={[0.5, 0.5, 0.7, 28]} /><meshStandardMaterial color="#3a3d41" metalness={0.7} roughness={0.4} /></mesh>
        <Caixa p={[1.0, gy + 0.6, -0.6]} s={[0.9, 1.1, 0.9]} cor="#2a3a4a" m={0.3} />
        <Caixa p={[-0.85, gy - 0.05, -0.2]} s={[0.8, 0.05, 0.6]} cor="#6a6e72" m={0.6} rot={[0.4, 0.3, 0.6]} />
        <Caixa p={[0.75, gy - 0.1, -0.5]} s={[0.6, 0.05, 0.45]} cor="#55595e" m={0.6} rot={[-0.5, 0.8, 0.2]} />
        <pointLight position={[-0.6, gy + 0.3, 0.6]} intensity={14 * fogo} distance={8} color="#ff7a2a" />
        {Array.from({length: 110}, (_, i) => {
          const tt = (T * (0.9 + random(`fg${i}`) * 0.7) + random(`fo${i}`)) % 1;
          const fx = -1.0 + random(`fx${i}`) * 2.0, oz = Math.sin(T * 7 + i) * 0.04 * tt;
          return <mesh key={i} position={[fx + oz, gy - 0.3 + tt * (0.7 + random(`fh${i}`) * 0.6), -0.9 + random(`fz${i}`) * 0.9]}><sphereGeometry args={[0.012 + (1 - tt) * 0.03, 6, 5]} /><meshBasicMaterial color={tt < 0.4 ? '#ffc04a' : '#ff5a1a'} transparent opacity={0.7 * (1 - tt)} toneMapped={false} depthWrite={false} blending={THREE.AdditiveBlending} /></mesh>;
        })}
        {Array.from({length: 10}, (_, i) => {
          const tt = (T * 0.35 + random(`sm${i}`)) % 1;
          return <mesh key={`s${i}`} position={[-1 + random(`sx${i}`) * 2, gy + 0.3 + tt * 2.2, -0.8 + random(`sz${i}`)]}><sphereGeometry args={[0.35 + tt * 0.6, 10, 8]} /><meshStandardMaterial color="#3a3836" transparent opacity={0.5 * (1 - tt)} depthWrite={false} /></mesh>;
        })}
        <Faiscas o={[-0.15, gy - 1.2, 0]} t={(f - fB) / fps} jan={0.5} n={50} seed="es" esp={2.4} />
      </group>
    );
  } else if (fase === 'entra' || fase === 'sai') {
    // corredor do 75º andar com fumaça (entra) | saguão do térreo art déco (sai): a porta do andar na frente do poço
    const sai = fase === 'sai';
    altura = sai ? 30 : 230; cy = sai ? 0 : 75 * AND; numerosPoco = false;
    const piso = cy;
    if (!sai) {
      const fP = e('b1', 60);
      const anda = interpolate(f, [0, 44], [0, 1], cl), vira = interpolate(f, [44, 58], [0, 1], suave);
      pDentro = false;
      pPos = [1.0 - 1.0 * anda, piso, 1.9 - 2.05 * anda]; pRot = Math.PI + 0.45 * (1 - anda) + vira * Math.PI;
      pPose = {...(anda < 1 ? passo(8, 0.4, 1) : {}), 'LeftArm': [0, 0, -0.9], 'RightArm': [-0.2, 0, -0.7], 'Head': [0.15, 0, 0.1]};
      portasCab = 0;
      const fecha = interpolate(f, [fP, fP + 10], [0, 1], suave);
      cam = [interpolate(f, [0, dur], [-1.4, -0.6], suave), piso + 2.3, interpolate(f, [0, dur], [8.8, 7.6], suave)]; alvo = [0.1, piso + 1.3, 0.4];
      baloes.push({txt: '75º ANDAR', f0: 3, w: V(-0.2, piso + 3.85, 1.2), cor: 'a', tam: 1.3});
      extra = (
        <group>
          <Saguao y={piso} fecha={fecha} deco={false} />
        </group>
      );
    } else {
      // CTA: ela sai da cabine, bate a poeira, aponta pra você (b1) e faz joinha (b2)
      const fA = e('b1', 52), fJ = e('b2', 68);
      const anda = interpolate(f, [0, 32], [0, 1], cl);
      pDentro = false; portasCab = 0;
      const bate = f > 32 && f < fA ? Math.sin(T * 16) : 0;
      const ap = interpolate(f, [fA, fA + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
      const jo = interpolate(f, [fJ, fJ + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
      // gestos que a cabeça grande não esconde: aponta na diagonal (você) e pulinho de braços abertos (inscrito)
      const hop = f >= fJ ? Math.max(0, Math.sin(Math.min(1, (f - fJ) / 12) * Math.PI)) * 0.32 : 0;
      pPos = [0, piso + hop, -0.15 + 1.55 * anda]; pRot = 0;
      pPose = {
        ...(anda < 1 ? passo(9, 0.42) : {}),
        'LeftArm': [-1.05 * jo, 0, (-0.7 - bate * 0.35) * (1 - jo) - 0.3 * jo],
        'RightArm': [-1.12 * ap * (1 - jo) - 1.05 * jo, 0, (-0.7 + bate * 0.35) * (1 - ap) - 0.25 * ap * (1 - jo) - 0.3 * jo],
        'RightForeArm': [(-0.75 + 0.45 * Math.sin(T * 15)) * ap * (1 - jo), 0, 0],   // aceno pra você
        'Head': [0.05 - 0.15 * jo, -0.12 * ap * (1 - jo), 0],
      };
      cam = [0.4, piso + 1.5, interpolate(f, [0, dur], [8.4, 7.4], suave)]; alvo = [0, piso + 1.25, 0.8];
      extra = (
        <group>
          <Saguao y={piso} fecha={0} deco />
        </group>
      );
    }
  } else if (fase === 'despenca') {
    // 75 andares: a cabine despenca; o número do andar corre no balão
    altura = 120;
    cy = 100 - T * 14;
    const fC = e('c', 3);
    cabos = engate(cy).map((b, i) => ({base: b, s: f - fC + i * 2}));
    topo = cy + 20; numerosPoco = false;
    pPos = [0, 0, -0.25]; pPose = {...poseSusto(0.3), ...agach(0.75), 'LeftArm': [-1.0, 0, 0], 'RightArm': [-1.0, 0, 0]};
    treme = 0.035;
    cam = [1.55, cy + 0.35, 5.1]; alvo = [0, cy + 1.05, 0];
    const n = Math.max(1, Math.round(75 - 74 * Math.min(1, f / (dur - 6))));
    baloes.push({txt: `${n}º`, f0: 1, w: V(-0.35, cy + 3.25, 0.5), cor: 'v', tam: 1.6});
    extra = (
      <group>
        {Array.from({length: 18}, (_, i) => {
          const yy = cy + ((random(`rs${i}`) * 12 + T * 30) % 12) - 3;
          return <Caixa key={i} p={[(random(`rx${i}`) < 0.5 ? -1 : 1) * (0.75 + random(`rx${i}b`) * 0.45), yy, 1.0 + random(`rz${i}`) * 0.6]} s={[0.012, 1.2, 0.012]} cor="#ffffff" em="#ffffff" emi={0.6} />;
        })}
      </group>
    );
  } else if (fase === 'fundo') {
    // s: ela levanta o punho; c2: o ar espremido freia; c3: o monte de cabo; c4: a cabine pousa no monte e ele amortece
    altura = 30; numerosPoco = false;
    const fS = e('s', 7), fAr = e('c2', 34), fCb = e('c3', 75), fAm = e('c4', 116);
    const yMonte = 0.6;
    let achata = 0;
    if (f < fAr) {
      cy = yMonte + 0.02;
      const pu = interpolate(f, [fS, fS + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
      pPos = [0, 0, -0.1];
      pPose = {'LeftArm': [-1.05 * pu, 0, -0.3 * pu], 'RightArm': [-1.05 * pu, 0, -0.3 * pu], 'Head': [0.05 - 0.15 * pu, 0, 0]};
      cam = [0.75, 1.75, 5.6]; alvo = [0, 1.55, 0];
      baloes.push({txt: 'SOBREVIVEU', f0: fS + 1, w: V(0, 3.75, 0.4), cor: 'g', tam: 1.3});
      achata = 0.55;
    } else if (f < fAm) {
      // a cabine descendo em câmera lenta: o ar espremido (setas) e o monte de cabo esperando lá embaixo
      cy = interpolate(f, [fAr, fAm], [6.5, yMonte + 0.02], {...cl, easing: Easing.out(Easing.quad)});
      pPos = [0, 0, -0.2]; pPose = {...agach(0.7), 'LeftArm': [-1.0, 0, 0], 'RightArm': [-1.0, 0, 0]};
      if (f < fCb) { cam = [1.9, cy - 0.4, 6.4]; alvo = [0, cy - 0.9, 0]; baloes.push({txt: 'AR ESPREMIDO', f0: fAr + 3, w: V(0, Math.max(0.5, cy - 0.9), 0.6), cor: 'a', tam: 1.05}); }
      else { cam = [1.45, 0.85, 3.5]; alvo = [0, 0.75, 0]; baloes.push({txt: 'CABO = MOLA', f0: fCb + 3, w: V(0, 1.45, 0.5), cor: 'a', tam: 1.1}); }
      const forca = interpolate(cy, [yMonte, 6.5], [1, 0.3], cl);
      extra = (
        <group>
          {f < fCb && Array.from({length: 9}, (_, i) => {
            const gx = (i % 3 - 1) * 0.55, gz = (Math.floor(i / 3) - 1) * 0.45;
            const fase2 = ((T * 1.6 + i * 0.37) % 1);
            const yy = yMonte + 0.6 + (cy - 0.3 - yMonte - 0.6) * fase2;
            return (
              <group key={i} position={[gx, yy, gz]} scale={0.5 + forca * 0.7}>
                <mesh position={[0, -0.18, 0]}><cylinderGeometry args={[0.04, 0.04, 0.36, 8]} /><meshBasicMaterial color="#e8f6ff" transparent opacity={0.75 * Math.sin(fase2 * Math.PI)} depthWrite={false} /></mesh>
                <mesh position={[0, 0.06, 0]}><coneGeometry args={[0.1, 0.16, 10]} /><meshBasicMaterial color="#e8f6ff" transparent opacity={0.85 * Math.sin(fase2 * Math.PI)} depthWrite={false} /></mesh>
              </group>
            );
          })}
        </group>
      );
      achata = 0;
    } else {
      // pouso: o monte achata como mola e a cabine quica de leve
      const tt = (f - fAm) / fps;
      achata = Math.min(0.55, tt * 6) - Math.sin(Math.min(1, tt * 2.2) * Math.PI) * 0.12 * (tt > 0.09 ? 1 : 0);
      cy = yMonte * (1 - achata) + 0.02 + Math.max(0, Math.sin(tt * 9) * 0.05 * Math.exp(-tt * 3));
      pPos = [0, 0, -0.2]; pPose = {...agach(interpolate(f, [fAm, fAm + 18], [0.7, 0.2], cl)), 'LeftArm': [-0.9, 0, 0], 'RightArm': [-0.9, 0, 0]};
      cam = [1.2, 1.55, 5.7]; alvo = [0, 1.25, 0];
      treme = 0.05 * Math.exp(-tt * 6);
      extra = <Poeira o={[0, 0.2, 0.3]} t={tt} seed="fd" raio={1.2} />;
    }
    const brilho = f >= fCb && f < fAm ? 0.22 + 0.16 * Math.sin(T * 12) : 0;
    extra = (
      <group>
        {extra}
        <mesh geometry={monteGeo} scale={[1, 1 - achata * (f < fAr ? 1 : 1), 1]}><meshStandardMaterial color="#3a3f45" metalness={0.8} roughness={0.35} emissive="#ffd23f" emissiveIntensity={brilho} /></mesh>
      </group>
    );
  }

  if (fase === 'pose') {
    const q = (n: string) => (eventos[n] ?? 0) / 100;
    mostraPoco = false; mostraCabine = false; pDentro = false; pPos = [0, 0, 0];
    pPose = {'RightArm': [q('rx'), q('ry'), q('rz')], 'RightForeArm': [q('fx'), q('fy'), q('fz')], 'LeftArm': [q('lx'), q('ly'), q('lz')]};
    cam = [0, 1.0, 4.2]; alvo = [0, 0.9, 0];
  }
  if (eventos.kx !== undefined) { cam = [eventos.kx / 100, (eventos.ky ?? 150) / 100, (eventos.kz ?? 500) / 100]; alvo = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 100) / 100, (eventos.az ?? 0) / 100]; }
  // ---- personagem ----
  if (pers && temPers) posar(pers, pPose);
  const sh = treme ? [Math.sin(f * 2.7) * treme, Math.sin(f * 3.9 + 1) * treme * 0.7, 0] : [0, 0, 0];
  const camF: P3 = [cam[0] + sh[0], cam[1] + sh[1], cam[2]];
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 600);
    c.position.set(...camF); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && (!temPers || !!pers) && (!naRua || !!carro);
  const quente = em1854 || fase === 'sai';
  const fundoCor = naRua ? 'linear-gradient(180deg,#7fb7e6 0%,#d7e8f3 70%)' : em1854 ? '#e8dcc6' : '#14161a';

  return (
    <div style={{position: 'absolute', inset: 0, background: fundoCor}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov, position: camF, near: 0.05, far: 400}}>
        <Camera pos={camF} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={naRua || em1854 ? 0.9 : 0.35} />
        {mostraPoco && fase !== 'entra' && <fog attach="fog" args={['#14161a', 7, fase === 'queda' ? 40 : 24]} />}
        {fase === 'entra' && <fog attach="fog" args={['#6b625c', 3, 16]} />}
        <hemisphereLight args={[quente ? '#fff3dc' : '#dfe8ff', quente ? '#6a5236' : '#2a2a30', naRua || em1854 ? 1.4 : 0.9]} />
        <directionalLight position={[3, 9, 6]} intensity={naRua || em1854 ? 2.4 : 1.2} color={quente ? '#ffeccc' : '#eef3ff'} />
        {mostraPoco && <pointLight position={[0.4, cy + 1.8, 2.2]} intensity={6} distance={9} color="#e8eeff" />}
        {mostraPoco && <Poco tex={rep(tex.concrete_floor_02_diff, 1.2, (altura + 4) / 2.4)} altura={altura} yCam={camF[1]} nTopo={nTopo} numeros={numerosPoco} semEsq={semEsq} />}
        {mostraCabine && cy > -20 && <Cabine cy={cy} garra={garra} amassa={amassa} portas={portasCab} escura={fase === 'estrago'} />}
        {cabos.map((c, i) => <Cabo key={i} base={c.base} topo={topo} s={c.s} brilho={c.brilho} seed={i * 1.7} />)}
        {(fase === 'cabos' || fase === 'cada') && (
          <group position={[0, topo, -0.5]}>
            <mesh rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.5, 0.5, 0.7, 32]} /><meshStandardMaterial color="#4a4e53" metalness={0.8} roughness={0.3} /></mesh>
            <Caixa p={[0, 0.7, -0.2]} s={[2.4, 0.2, 1.6]} cor="#5d5a55" r={1} />
            <Caixa p={[0.9, 0.1, 0]} s={[0.7, 0.8, 0.7]} cor="#2f4f6e" m={0.3} />
          </group>
        )}
        {extra}
        {pers && temPers && (
          pDentro
            ? <group position={[pPos[0], cy + 0.12 + pPos[1], pPos[2]]} rotation={[0, pRot, 0]}><group position={[0, pers.alt / 2, 0]}><primitive object={pers.cena} /></group></group>
            : <group position={pPos} rotation={[0, pRot, 0]}><group position={[0, pers.alt / 2, 0]}><primitive object={pers.cena} /></group></group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};

// saguão/corredor na frente da porta do poço: parede com a abertura, batente, indicador de andar e as portas do andar
const Saguao: React.FC<{y: number; fecha: number; deco: boolean}> = ({y, fecha, deco}) => {
  const parede = deco ? '#e9dfc8' : '#bdb6a8', ouro = deco ? '#d4a93c' : '#8c8578';
  const ab = 0.72, hA = 2.35, zW = PZ + 0.05;
  return (
    <group position={[0, y, 0]}>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.005, 4]}><planeGeometry args={[12, 6]} /><meshStandardMaterial color={deco ? '#2e2a26' : '#4a4642'} roughness={deco ? 0.18 : 0.8} metalness={deco ? 0.2 : 0} /></mesh>
      {/* parede com a abertura da porta */}
      <Caixa p={[-(ab + 3) / 2 - 0.0, 2, zW]} s={[3, 4, 0.12]} cor={parede} r={0.8} />
      <Caixa p={[(ab + 3) / 2, 2, zW]} s={[3, 4, 0.12]} cor={parede} r={0.8} />
      <Caixa p={[0, hA + (4 - hA) / 2, zW]} s={[ab * 2, 4 - hA, 0.12]} cor={parede} r={0.8} />
      {/* batente e indicador */}
      {[-1, 1].map((sx) => <Caixa key={sx} p={[sx * (ab + 0.06), hA / 2, zW + 0.06]} s={[0.12, hA, 0.06]} cor={ouro} m={0.8} r={0.3} />)}
      <Caixa p={[0, hA + 0.06, zW + 0.06]} s={[ab * 2 + 0.24, 0.12, 0.06]} cor={ouro} m={0.8} r={0.3} />
      {deco && Array.from({length: 7}, (_, i) => <Caixa key={`r${i}`} p={[-0.6 + i * 0.2, hA + 0.32, zW + 0.07]} s={[0.05, 0.3 + (3 - Math.abs(i - 3)) * 0.1, 0.03]} cor={ouro} m={0.8} r={0.3} />)}
      <mesh position={[0, hA + 0.85, zW + 0.08]}><planeGeometry args={[0.45, 0.45]} /><meshBasicMaterial map={numTex(deco ? 'T' : '75', '#ff9a3a')} transparent toneMapped={false} /></mesh>
      {/* portas do andar: fecham do lado para o meio */}
      {[-1, 1].map((sx) => <Caixa key={`p${sx}`} p={[sx * (ab / 2 + ab * (1 - fecha)), hA / 2, zW + 0.1]} s={[ab, hA, 0.04]} cor={deco ? '#c9a24a' : '#9aa0a6'} m={0.85} r={0.25} />)}
      {deco && <pointLight position={[0, 3, 3]} intensity={8} distance={10} color="#ffdca0" />}
      {!deco && <pointLight position={[-1.5, 2.6, 3]} intensity={5} distance={9} color="#ff9a5a" />}
    </group>
  );
};
