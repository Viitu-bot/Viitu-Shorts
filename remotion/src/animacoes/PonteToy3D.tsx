import React, {useMemo} from 'react';
import * as THREE from 'three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Baloes, Balao} from './Baloes';
import {caixaRedonda} from './TravesseiroToy3D';

// vd066 — a ponte que caiu com o passo dos soldados (Broughton, 12/04/1831: 74 homens do 60º de Fuzileiros, casaca verde; não existe
// filme de 1831, então quem faz o papel é o personagem do canal). UM bloco contínuo, 12 fases:
//   marcha · tropa · cruza · vibra · graca · ritmo · pino · cai · nome · balanco · alto · empurra
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.25, XT = 8, RIO = -3.4, LARG = 1.05;            // altura do soldado, torres, nível do rio, meia largura da pista
const PASSO = 0.3;                                            // compasso da marcha (rad por quadro)

type Boneco = NonNullable<ReturnType<typeof usePersonagem>>;
const copiar = (p: Boneco): Boneco => {
  const c = cloneEsqueleto(p.cena) as THREE.Group; const ossos: THREE.Bone[] = [];
  c.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
  return {cena: c, ossos, base: new Map(ossos.map((b, i) => [b, p.base.get(p.ossos[i])!.clone()])), alt: p.alt};
};

export const PonteToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const parque = fase === 'balanco' || fase === 'alto';
  const eu = usePersonagem('pers_chibi.glb', ALT, true, parque ? 'padrao' : 'fuzileiro');
  const N = parque ? 2 : fase === 'pino' ? 4 : fase === 'graca' ? 6 : 12;
  const tropa = useMemo(() => (eu ? [eu, ...Array.from({length: N - 1}, () => copiar(eu))] : []), [eu, N]);
  const b0 = eventos.b0 ?? Math.round(dur * 0.5);
  const k = interpolate(f, [0, dur], [0, 1], suave), kl = f / dur;
  const baloes: Balao[] = [];
  const t = f * PASSO, p = Math.sin(t), bate = Math.abs(Math.cos(t));      // bate = 1 quando a bota toca a tábua

  // ---- a pista: onda que cresce ------------------------------------------------------------------------------------
  const quebra = fase === 'cai' ? interpolate(f, [b0 - 3, b0 + 15], [0, 1], {...cl, easing: Easing.in(Easing.quad)}) : fase === 'nome' ? 1 : 0;
  const amp = ({cruza: 0.04 + k * 0.16, vibra: 0.26, graca: 0.2, ritmo: 0.2 + kl * 0.32, pino: 0.4, cai: 0.5 * (1 - quebra), empurra: 0.14 + kl * 0.4} as Record<string, number>)[fase] ?? 0;
  const pistaY = (x: number) => amp * Math.sin(((x + XT) / (2 * XT)) * Math.PI * 3) * Math.sin(t) - quebra * Math.max(0, x + XT) * 0.27;
  const pistaR = (x: number) => Math.atan2(pistaY(x + 0.1) - pistaY(x - 0.1), 0.2);

  const geos = useMemo(() => ({
    tabua: caixaRedonda(0.27, 0.09, LARG * 2 + 0.24, 0.02), pedra: caixaRedonda(1.1, 9, 0.62, 0.05), arco: caixaRedonda(1.3, 0.7, 3.4, 0.05), chapa: caixaRedonda(0.9, 0.62, 0.1, 0.05),
    banco: caixaRedonda(0.34, 0.06, 0.72, 0.025),
  }), []);
  const cabo = (z: number) => {
    const pts = Array.from({length: 25}, (_, i) => { const x = -XT + (i / 24) * 2 * XT; const s = (x / XT) ** 2; return V(x, 0.95 + s * 2.35 + pistaY(x) * (1 - s) * 0.9 - quebra * Math.max(0, x + XT) * 0.05, z); });
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 60, 0.055, 8, false);
  };

  // ---- câmera e tropa por fase -------------------------------------------------------------------------------------
  let cam: [number, number, number] = [6, 1.6, 6], alvo: [number, number, number] = [0, 0.6, 0];
  let x0 = 2.2;                                                              // x do primeiro da fila
  let pose = (i: number): Pose => marcha(p);
  const baixo = 1.15;                                                        // braço para baixo
  const marcha = (q: number): Pose => { const L = Math.max(0, q), R = Math.max(0, -q); return {'LeftUpLeg': [-1.15 * L + 0.3 * R, 0, 0], 'LeftLeg ': [0.95 * L, 0, 0], 'RightUpLeg': [-1.15 * R + 0.3 * L, 0, 0], 'RightLeg ': [0.95 * R, 0, 0], 'LeftArm': [q * 0.75, 0, -baixo * 0 + 0.12], 'RightArm': [-q * 0.75, 0, -0.12], 'Head': [0, 0, Math.sin(t) * 0.04]}; };
  let extra = (i: number): {dx: number; dy: number; dz: number; rx: number; rz: number; ry?: number} => ({dx: 0, dy: 0, dz: 0, rx: 0, rz: 0});
  if (fase === 'marcha') { x0 = 1.2 + kl * 1.5; cam = [x0 + 4.4 - k * 0.7, 0.6 + k * 0.35, 0.35]; alvo = [x0 - 1.0, 0.82, 0]; if (f >= b0) baloes.push({txt: '1831', f0: b0, s: [0.5, 0.2], cor: 'a', tam: 1.5}); }
  if (fase === 'tropa') { x0 = 2.4 + kl * 1.3; cam = [x0 + 3.6, 2.7 + k * 0.5, 3.0 - k * 0.3]; alvo = [x0 - 1.7, 0.45, 0]; if (f >= b0) baloes.push({txt: '74 SOLDADOS', f0: b0, s: [0.5, 0.2], cor: 'b', tam: 1.3}); }
  if (fase === 'cruza') { x0 = 1.8 + kl * 2.2; cam = [10.6 - k * 0.8, 2.5 + k * 0.9, 9.6 - k * 1.2]; alvo = [0.8, 0.1, 0]; }
  if (fase === 'vibra') { x0 = 1.6; cam = [x0 + 4.5, 0.95 + Math.sin(t) * 0.06, -0.5]; alvo = [x0 - 1.2, 0.78, 0.05]; pose = (i) => ({'LeftArm': [-0.5, 0, 1.0 + Math.sin(t + i) * 0.35], 'RightArm': [-0.5, 0, -1.0 + Math.sin(t + i) * 0.35], 'LeftUpLeg': [-0.15, 0, 0.18], 'RightUpLeg': [-0.15, 0, -0.18], 'Head': [0.25, Math.sin(f * 0.3 + i * 2) * 0.4, 0]}); extra = (i) => ({dx: 0, dy: 0, dz: Math.sin(t + i) * 0.05, rx: 0, rz: Math.sin(t) * 0.12}); if (f >= b0) baloes.push({txt: 'EITA!', f0: b0, s: [0.5, 0.2], cor: 'v', tam: 1.3}); }
  if (fase === 'graca') { x0 = 1.2; cam = [x0 + 3.9, 0.95, 0.5]; alvo = [x0, 1.0, 0]; const q = f * 0.75; pose = (i) => ({'LeftArm': [-0.9, 0, 0.35], 'RightArm': [-0.9, 0, -0.35], 'LeftForeArm': [-0.9, 0, 0], 'RightForeArm': [-0.9, 0, 0], 'Spine': [Math.sin(q + i) * 0.14, 0, 0], 'Head': [-0.32 + Math.sin(q + i) * 0.16, 0, (i % 2 ? -1 : 1) * 0.12]}); extra = (i) => ({dx: 0, dy: Math.abs(Math.sin(q + i)) * 0.05, dz: 0, rx: 0, rz: 0}); if (f >= b0) baloes.push({txt: 'KKKKK', f0: b0, s: [0.5, 0.19], cor: 'a', tam: 1.4}); }
  if (fase === 'ritmo') { x0 = 2.4; cam = [7.6 - k * 0.4, 1.3, 4.6 - k * 0.3]; alvo = [0.9, 0.85, 0]; const pulo = Math.max(0, Math.sin(t)); pose = () => ({'LeftArm': [-2.4 * pulo - 0.2, 0, 0.35], 'RightArm': [-2.4 * pulo - 0.2, 0, -0.35], 'LeftUpLeg': [-0.55 * pulo, 0, 0.1], 'RightUpLeg': [-0.55 * pulo, 0, -0.1], 'LeftLeg ': [0.8 * pulo, 0, 0], 'RightLeg ': [0.8 * pulo, 0, 0], 'Head': [-0.15 * pulo, 0, Math.sin(t) * 0.12]}); extra = () => ({dx: 0, dy: pulo * 0.32, dz: 0, rx: 0, rz: 0}); }
  if (fase === 'pino') { x0 = 5.9; const tr = f < b0 ? 0.012 + (f / b0) * 0.03 : 0.05 * Math.exp(-(f - b0) / 8); cam = [XT + 0.35 + Math.sin(f * 2.3) * tr, 1.05 + Math.cos(f * 2.9) * tr, 6.4 - k * 1.2]; alvo = [XT - 0.35, 1.02, 1.2]; if (f >= b0) baloes.push({txt: 'CRAC!', f0: b0, s: [0.5, 0.2], cor: 'v', tam: 1.5}); }
  if (fase === 'cai') { x0 = 3.0; cam = [10.8, 0.4 - k * 0.6, 11.0 - k * 1.0]; alvo = [3.5, -0.9 - k * 1.0, 0]; const g = quebra; pose = (i) => ({'LeftArm': [-2.6 + Math.sin(f * 0.8 + i) * 0.3, 0, 0.5], 'RightArm': [-2.6 - Math.sin(f * 0.8 + i) * 0.3, 0, -0.5], 'LeftUpLeg': [-0.8 + Math.sin(f * 0.7 + i) * 0.5, 0, 0.2], 'RightUpLeg': [-0.8 - Math.sin(f * 0.7 + i) * 0.5, 0, -0.2]}); extra = (i) => ({dx: g * g * (1.6 + Math.max(0, 6 - Math.floor(i / 2)) * 0.42), dy: g * 0.15, dz: (i % 2 ? -1 : 1) * g * 0.25, rx: 0, rz: g * (0.12 + (i % 3) * 0.12) * (i % 2 ? 1 : -1)}); }
  if (fase === 'nome') { cam = [2.7, RIO + 1.5, 7.2 - k * 0.7]; alvo = [2.2, RIO + 0.72, 0]; pose = (i) => ({'LeftArm': [-2.7, 0, 0.4 + Math.sin(f * 0.35 + i) * 0.25], 'RightArm': [-2.7, 0, -0.4 + Math.sin(f * 0.35 + i) * 0.25], 'Head': [-0.2, (i % 2 ? -0.35 : 0.35), 0]}); if (f >= b0) baloes.push({txt: 'RESSONÂNCIA', f0: b0, s: [0.5, 0.22], cor: 'v', tam: 1.35}); }
  if (fase === 'empurra') { x0 = 2.9; cam = [5.6 + k * 2.2, 0.55 + k * 0.9, 3.4 + k * 3.8]; alvo = [1.5 - k * 0.5, 0.45, 0]; if (f >= b0) baloes.push({txt: '70 EMPURRÕES', f0: b0, s: [0.5, 0.2], cor: 'v', tam: 1.3}); }

  // ---- balanço: cada empurrão na hora certa, mais alto --------------------------------------------------------------
  const PER = 26, fas = ((f - b0) / PER) * Math.PI * 2, sobe = fase === 'alto' ? interpolate(f, [0, dur - 8], [0.55, 1.0], cl) : interpolate(f, [0, dur], [0.25, 0.5], cl);
  const cs = Math.cos(fas), ang = -sobe * cs * (cs < 0 ? 1.4 : 1);                  // para a frente vai mais alto (exagero)
  const empurrao = Math.max(0, Math.cos(fas - 0.35)) ** 3;
  if (parque) {
    cam = fase === 'alto' ? [4.6, 1.9, 10.6 - k * 0.7] : [3.4, 1.4, 8.2 - k * 0.5]; alvo = fase === 'alto' ? [-0.1, 1.75, 0] : [-0.55, 1.35, 0];
    if (fase === 'alto') [[b0, 'HORA CERTA', 'g'], [eventos.b1 ?? dur - 20, 'MAIS ALTO!', 'v']].forEach(([q, txt, cor], i) => { if (f >= (q as number)) baloes.push({txt: txt as string, f0: q as number, f1: i === 0 ? (eventos.b1 ?? dur - 20) - 1 : undefined, s: [0.5, 0.2], cor: cor as any, tam: 1.25}); });
  }

  const homens = tropa.map((s, i) => {
    if (parque) {
      if (i === 0) { posar(s, {'LeftArm': [-1.5 - sobe * 0.5, 0, 0.15], 'RightArm': [-1.5 - sobe * 0.5, 0, -0.15], 'LeftForeArm': [-0.5 * (1 - empurrao), 0, 0], 'RightForeArm': [-0.5 * (1 - empurrao), 0, 0], 'Spine': [0.1 + empurrao * 0.2, 0, 0], 'LeftUpLeg': [-0.35 * empurrao, 0, 0], 'RightUpLeg': [0.3 * empurrao, 0, 0]}); return {pos: V(-2.24 * Math.sin(sobe) - 0.92 + empurrao * 0.26, ALT * 0.56, 0), rot: [0, Math.PI / 2, 0], esc: 1.12}; }
      posar(s, {'LeftUpLeg': [-1.5, 0, 0.1], 'RightUpLeg': [-1.5, 0, -0.1], 'LeftLeg ': [0.9 - ang * 0.6, 0, 0], 'RightLeg ': [0.9 - ang * 0.6, 0, 0], 'LeftArm': [-1.9, 0, 0.5], 'RightArm': [-1.9, 0, -0.5], 'Head': [-0.15, 0, 0]});
      return {pos: V(0, 0, 0), rot: [0, Math.PI / 2, 0], esc: 0.62};
    }
    const lin = Math.floor(i / 2), lado = i % 2 ? -1 : 1;
    if (fase === 'nome') { const px = [2.2, 1.35, 3.1, 0.5, 3.9, 1.8, 2.8, -0.4, 4.6, 0.9, 3.5, 2.3][i], pz = [1.2, 0.5, 0.35, -0.5, -0.6, -1.0, -1.3, -1.8, -2.0, -2.2, -2.4, -2.9][i]; posar(s, pose(i)); return {pos: V(px, RIO + 0.12 + Math.sin(f * 0.22 + i * 1.7) * 0.06, pz), rot: [Math.sin(f * 0.15 + i) * 0.08, 0.15 * Math.sin(i * 3), Math.sin(f * 0.18 + i) * 0.1], esc: 1}; }
    const ex = extra(i), x = x0 - lin * 0.98 + ex.dx, z = lado * (fase === 'graca' ? 0.43 : 0.52) + ex.dz;
    posar(s, pose(i));
    const anda = ['marcha', 'tropa', 'cruza', 'empurra', 'pino'].includes(fase) ? Math.abs(p) * 0.06 : 0;
    const y = Math.max(RIO - 1.4, pistaY(Math.min(x, XT)) + ALT / 2 + 0.05 + ex.dy + anda);
    return {pos: V(x, y, z), rot: [0, Math.PI / 2 + (ex.ry ?? 0), 0], esc: 1, rz: ex.rz + pistaR(Math.min(x, XT)) * 0.6};
  });

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(42, width / height, 0.05, 200); c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const q = v.clone().project(c); return [q.x * 0.5 + 0.5, -q.y * 0.5 + 0.5];
  };
  const cabos = useMemo(() => (parque ? [] : [cabo(LARG + 0.12), cabo(-LARG - 0.12)]), [f, fase]);
  const splash = fase === 'cai' ? Math.max(0, f - b0 - 9) : 0;
  const solta = fase === 'pino' ? Math.max(0, f - b0) : 0;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(#2fa4ff 0%, #7fcbff 38%, #d6f1ff 62%, #d6f1ff 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 42, position: cam, near: 0.05, far: 200}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronto && !!eu} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.75} />
        <hemisphereLight args={['#ffffff', '#c9e2b0', 1.0]} />
        <directionalLight position={[6, 9, 8]} intensity={1.9} color="#fff1d6" />

        {[[-9, 9, -34, 1.5], [8, 13, -40, 2], [1, 17, -46, 2.2], [-15, 15, -44, 1.8], [16, 8, -36, 1.3]].map(([x, y, z, s], i) => <group key={i} position={[x + f * 0.006, y, z]} scale={s}>{[[0, 0, 1.4], [1.5, -0.2, 1.05], [-1.5, -0.25, 1.1], [0.7, 0.7, 1.0], [-0.6, 0.6, 0.9], [2.6, -0.5, 0.7]].map(([a, b, r], j) => <mesh key={j} position={[a, b, 0]}><sphereGeometry args={[r, 20, 14]} /><meshBasicMaterial color={j > 2 ? '#ffffff' : '#eef8ff'} toneMapped={false} /></mesh>)}</group>)}
        {parque ? (
          <group>
            <mesh position={[0, 0, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[60, 48]} /><meshStandardMaterial color="#6fcf4a" roughness={0.95} /></mesh>
            {[[-7, -16, 5], [6, -18, 6], [0, -24, 8]].map(([x, z, r], i) => <mesh key={i} position={[x, -r * 0.45, z]}><sphereGeometry args={[r, 32, 20]} /><meshStandardMaterial color={['#58b93c', '#63c645', '#4aa834'][i]} roughness={0.95} /></mesh>)}
            {/* armação vermelha do balanço */}
            {[-1.15, 1.15].map((z) => [-1, 1].map((l) => { const a = V(0, 3.05, z), b = V(l * 1.0, 0, z * 1.12), d = b.clone().sub(a); return <mesh key={`${z}${l}`} position={a.clone().add(b).multiplyScalar(0.5)} quaternion={new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize())}><cylinderGeometry args={[0.07, 0.07, d.length(), 16]} /><meshStandardMaterial color="#ff4a3a" roughness={0.4} /></mesh>; }))}
            <mesh position={[0, 3.05, 0]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.08, 0.08, 2.7, 16]} /><meshStandardMaterial color="#ff4a3a" roughness={0.4} /></mesh>
            <group position={[0, 3.05, 0]} rotation={[0, 0, ang]}>
              {[-0.36, 0.36].map((z) => <mesh key={z} position={[0, -1.12, z]}><cylinderGeometry args={[0.022, 0.022, 2.24, 8]} /><meshStandardMaterial color="#f4f6f8" roughness={0.5} /></mesh>)}
              <mesh geometry={geos.banco} position={[0, -2.24, 0]}><meshStandardMaterial color="#ffd23f" roughness={0.5} /></mesh>
              {homens[1] && <group position={[0.02, -2.24 + 0.46, 0]} rotation={[0, Math.PI / 2, 0]} scale={0.8}><primitive object={tropa[1].cena} /></group>}
            </group>
            {homens[0] && <group position={homens[0].pos} rotation={homens[0].rot as any} scale={homens[0].esc}><primitive object={tropa[0].cena} /></group>}
          </group>
        ) : (
          <group>
            {/* rio, margens e pinheiros */}
            <mesh position={[0, RIO, 0]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[90, 90]} /><meshStandardMaterial color="#2f9be0" emissive="#1f7fd0" emissiveIntensity={0.25} roughness={0.12} metalness={0.15} /></mesh>
            {Array.from({length: 26}, (_, i) => { const x = random(`rx${i}`) * 26 - 13, z = 6 - random(`rz${i}`) * 26; return <mesh key={i} position={[x + Math.sin(f * 0.03 + i) * 0.4, RIO + 0.015, z]} rotation={[-Math.PI / 2, 0, 0]} scale={[1, 0.16, 1]}><circleGeometry args={[0.35 + random(`rr${i}`) * 0.5, 20]} /><meshBasicMaterial color="#d8f1ff" transparent opacity={0.55} /></mesh>; })}
            {[[-16, -2, 9, '#5cbf3e'], [17, -3, 9.6, '#52b336'], [-9, -30, 13, '#6bcb4d'], [12, -32, 14, '#5fc043'], [0, -42, 15, '#7bd45c']].map(([x, z, r, c], i) => <mesh key={i} position={[x as number, RIO - 3.2, z as number]} scale={[1, 0.72, 1]}><sphereGeometry args={[r as number, 40, 26]} /><meshStandardMaterial color={c as string} roughness={0.95} /></mesh>)}
            {Array.from({length: 16}, (_, i) => { const l = i % 2 ? 1 : -1, x = l * (10.5 + random(`px${i}`) * 5), z = -3 - random(`pz${i}`) * 9, s = 0.8 + random(`ps${i}`) * 0.7; return <group key={i} position={[x, -0.6 + random(`py${i}`) * 0.5, z]} scale={s}><mesh position={[0, 0.4, 0]}><cylinderGeometry args={[0.12, 0.16, 0.8, 10]} /><meshStandardMaterial color="#8a5a34" /></mesh>{[0, 1, 2].map((j) => <mesh key={j} position={[0, 1.2 + j * 0.65, 0]}><coneGeometry args={[0.95 - j * 0.24, 1.1, 14]} /><meshStandardMaterial color={['#2f8f3c', '#37a146', '#41b351'][j]} roughness={0.9} /></mesh>)}</group>; })}
            {/* torres de pedra */}
            {[-XT, XT].map((x) => <group key={x}>{[-1, 1].map((z) => <mesh key={z} geometry={geos.pedra} position={[x + (x > 0 ? 0.3 : -0.3), -0.9, z * (LARG + 0.5)]}><meshStandardMaterial color="#d9b48a" roughness={0.85} /></mesh>)}<mesh geometry={geos.arco} position={[x + (x > 0 ? 0.3 : -0.3), 3.55, 0]}><meshStandardMaterial color="#c79c70" roughness={0.85} /></mesh></group>)}
            {/* pista de tábuas + pendurais + cabos */}
            {Array.from({length: 54}, (_, i) => { const x = -XT + 0.15 + i * 0.296; const s = quebra > 0 && x > 5 ? quebra * (x - 5) * 0.25 : 0; if (fase === 'nome' && x > -2.6) return null; return <mesh key={i} geometry={geos.tabua} position={[x, pistaY(x) - s, 0]} rotation={[0, 0, pistaR(x)]}><meshStandardMaterial color={['#c98a4b', '#b97a3e', '#d59a5c'][i % 3]} roughness={0.8} /></mesh>; })}
            {[LARG + 0.12, -LARG - 0.12].map((z) => Array.from({length: 17}, (_, i) => { const x = -XT + 0.6 + i * 0.925; if ((quebra > 0.2 && x > 3) || fase === 'nome') return null; const s = (x / XT) ** 2, y1 = 0.95 + s * 2.35 + pistaY(x) * (1 - s) * 0.9, y0 = pistaY(x); return <mesh key={`${z}${i}`} position={[x, (y0 + y1) / 2, z]}><cylinderGeometry args={[0.024, 0.024, Math.max(0.05, y1 - y0), 8]} /><meshStandardMaterial color="#5b636b" metalness={0.6} roughness={0.4} /></mesh>; }))}
            {fase !== 'nome' && cabos.map((g, i) => <mesh key={i} geometry={g}><meshStandardMaterial color="#454c54" metalness={0.65} roughness={0.35} /></mesh>)}
            {/* o parafuso */}
            {(fase === 'pino') && (
              <group position={[XT - 0.35, 0.95, LARG + 0.86]}>
                <mesh geometry={geos.chapa} rotation={[0, 0, solta ? -0.5 * Math.min(1, solta / 6) : Math.sin(f * 1.9) * 0.02]} scale={1.25}><meshStandardMaterial color="#69727b" metalness={0.8} roughness={0.35} /></mesh>
                <mesh position={[0, 0, 0.07]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.15, 0.15, 0.05, 24]} /><meshStandardMaterial color="#1c1e22" roughness={0.8} /></mesh>
                <group position={[solta * 0.03, solta * 0.05 - solta * solta * 0.004, 0.12 + solta * 0.11]} rotation={[solta * 0.35, solta * 0.2, Math.sin(f * 2.1) * 0.06 * (f / b0)]}>
                  <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.24, 0.24, 0.17, 6]} /><meshStandardMaterial color="#e8833a" emissive="#c84a10" emissiveIntensity={0.25} metalness={0.7} roughness={0.35} /></mesh>
                  <mesh position={[0, 0, -0.22]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.1, 0.1, 0.35, 18]} /><meshStandardMaterial color="#c9b9a4" metalness={0.8} roughness={0.3} /></mesh>
                </group>
                {/* rachaduras que crescem e faíscas */}
                {[0.6, 2.1, 3.9, 5.2].map((a, i) => { const L = interpolate(f, [6 + i * 5, b0], [0, 0.34], cl); return <mesh key={i} position={[Math.cos(a) * (0.26 + L / 2), Math.sin(a) * (0.26 + L / 2), 0.07]} rotation={[0, 0, a + Math.sin(i * 5) * 0.3]} scale={[L, 0.022, 0.02]}><boxGeometry /><meshBasicMaterial color="#101114" /></mesh>; })}
                {solta > 0 && Array.from({length: 34}, (_, i) => { const a = random(`fa${i}`) * 6.28, v = 0.05 + random(`fv${i}`) * 0.07; return <mesh key={i} position={[Math.cos(a) * v * solta, Math.sin(a) * v * solta - solta * solta * 0.003, 0.2 + solta * 0.03]} scale={Math.max(0.001, 0.034 * (1 - solta / 20))}><sphereGeometry args={[1, 8, 6]} /><meshBasicMaterial color={i % 2 ? '#ffd23f' : '#ff8a30'} toneMapped={false} /></mesh>; })}
              </group>
            )}
            {/* força de cada passo: seta vermelha empurrando a pista para baixo */}
            {fase === 'empurra' && homens.map((q, i) => (i % 2 === 0 ? <group key={i} position={[q.pos.x, pistaY(q.pos.x) - 0.34 - bate * 0.22, LARG + 0.2]} scale={0.75 + bate * 0.5}><mesh rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.17, 0.26, 18]} /><meshStandardMaterial color="#ff2f24" emissive="#ff2f24" emissiveIntensity={0.5} /></mesh><mesh position={[0, 0.25, 0]}><cylinderGeometry args={[0.07, 0.07, 0.28, 14]} /><meshStandardMaterial color="#ff2f24" emissive="#ff2f24" emissiveIntensity={0.5} /></mesh></group> : null))}
            {/* água espirrando */}
            {splash > 0 && Array.from({length: 46}, (_, i) => { const a = random(`sa${i}`) * 6.28, v = 0.05 + random(`sv${i}`) * 0.11, vy = 0.16 + random(`sy${i}`) * 0.2, y = vy * splash - splash * splash * 0.0075; return y < -0.2 ? null : <mesh key={i} position={[5.9 + Math.cos(a) * v * splash, RIO + y, Math.sin(a) * v * splash]} scale={0.14 + random(`sr${i}`) * 0.26}><sphereGeometry args={[1, 12, 10]} /><meshStandardMaterial color={i % 3 ? '#eaf8ff' : '#7cc8f5'} roughness={0.25} /></mesh>; })}
            {fase === 'nome' && homens.map((q, i) => <mesh key={i} position={[q.pos.x, RIO + 0.02, q.pos.z]} rotation={[-Math.PI / 2, 0, 0]}><ringGeometry args={[0.42 + (f * 0.012 + i * 0.13) % 0.4, 0.47 + (f * 0.012 + i * 0.13) % 0.4, 32]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.7} /></mesh>)}
            {homens.map((q, i) => <group key={i} position={q.pos} rotation={[0, 0, (q as any).rz ?? 0]}><group rotation={q.rot as any}><primitive object={tropa[i].cena} /></group></group>)}
          </group>
        )}
      </ThreeCanvas>
      {/* assobio: notas subindo da tropa */}
      {fase === 'ritmo' && f >= b0 - 6 && Array.from({length: 9}, (_, i) => { const n = f - (b0 - 6) - i * 3.2; if (n < 0) return null; const s = Math.min(1, n / 5), x = 14 + (i * 37) % 70, y = 40 - n * 0.75 - (i % 3) * 5; return <div key={i} style={{position: 'absolute', left: `${x + Math.sin(n * 0.25 + i) * 2}%`, top: `${y}%`, fontSize: 130, fontWeight: 900, color: i % 2 ? '#ffd23f' : '#ffffff', WebkitTextStroke: '7px #111', transform: `scale(${s}) rotate(${Math.sin(n * 0.3 + i) * 14}deg)`, fontFamily: 'DejaVu Sans, sans-serif'}}>{i % 3 ? '♪' : '♫'}</div>; })}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
