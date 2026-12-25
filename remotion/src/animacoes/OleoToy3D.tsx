import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Baloes, Balao} from './Baloes';
import {caixaRedonda, Chama, tela} from './TravesseiroToy3D';

// vd070 — por que a água vira bola de fogo no óleo (dono 25/12, #55: nada de clipe genérico). Panela de VIDRO: dá para ver o
// que ninguém vê, a água indo para o fundo e virando vapor. Um bloco só, 4 fases:
//   corre  · panela pegando fogo no fogão, ele corre desesperado e enche o copo na torneira (b0: a água cai)
//   afunda · a água cai no óleo e desce até o fundo, como pedra (b0: balão AFUNDA)
//   vapor  · no fundo quente ela ferve e vira bolha de vapor (b0)
//   estufa · o vapor cresce mil vezes e joga o óleo para fora (b0: balão 1.000× MAIOR)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const PB = 0.92, PR = 0.46, PH = 0.44, OLEO = 0.3;         // panela: base, raio, altura; altura do óleo

const Panela: React.FC<{f: number; fogo: number; nivel?: number; children?: React.ReactNode}> = ({f, fogo, nivel = OLEO, children}) => (
  <group>
    {children}
    <mesh position={[0, nivel / 2 + 0.02, 0]} renderOrder={2}><cylinderGeometry args={[PR - 0.02, PR - 0.02, nivel, 48]} /><meshStandardMaterial color="#ffb21a" emissive="#ff9a00" emissiveIntensity={0.35} transparent opacity={0.36} roughness={0.2} depthWrite={false} /></mesh>
    <mesh position={[0, nivel + 0.021, 0]} rotation={[-Math.PI / 2, 0, 0]} renderOrder={3}><circleGeometry args={[PR - 0.02, 48]} /><meshStandardMaterial color="#ffc94a" emissive="#ff8a00" emissiveIntensity={0.5} transparent opacity={0.75} side={THREE.DoubleSide} depthWrite={false} /></mesh>
    <mesh position={[0, PH / 2, 0]} renderOrder={4}><cylinderGeometry args={[PR, PR, PH, 48, 1, true]} /><meshStandardMaterial color="#d8f1ff" transparent opacity={0.16} roughness={0.05} metalness={0.2} side={THREE.DoubleSide} depthWrite={false} /></mesh>
    {[0.0, PH].map((y) => <mesh key={y} position={[0, y, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[PR, 0.016, 12, 60]} /><meshStandardMaterial color="#c9d3da" metalness={0.85} roughness={0.25} /></mesh>)}
    <mesh position={[0, -0.005, 0]}><cylinderGeometry args={[PR, PR, 0.02, 48]} /><meshStandardMaterial color="#8b959d" metalness={0.8} roughness={0.3} /></mesh>
    <mesh position={[PR + 0.26, PH * 0.78, 0]} rotation={[0, 0, Math.PI / 2 + 0.12]}><cylinderGeometry args={[0.032, 0.04, 0.5, 18]} /><meshStandardMaterial color="#24272c" roughness={0.5} /></mesh>
    {fogo > 0 && [[-0.3, -0.12], [-0.1, -0.28], [0.14, -0.26], [0.31, -0.08], [-0.18, 0.12], [0.18, 0.1], [0, -0.05]].map(([x, z], i) => <Chama key={i} p={[x, nivel + 0.02, z]} s={(0.36 + (i % 3) * 0.09) * fogo} f={f + i * 7} semente={`ol${i}`} />)}
  </group>
);

export const OleoToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const e = (n: string, d: number) => eventos[n] ?? d;
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const eu = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const m = useMemo(() => ({
    azulejo: tela(512, 512, (x) => { x.fillStyle = '#bfe3f7'; x.fillRect(0, 0, 512, 512); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { x.fillStyle = (i + j) % 2 ? '#e9f7ff' : '#d3eefb'; x.fillRect(i * 128 + 5, j * 128 + 5, 118, 118); } }),
    piso: tela(512, 512, (x) => { for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { x.fillStyle = (i + j) % 2 ? '#f6e2c0' : '#e8b978'; x.fillRect(i * 128, j * 128, 128, 128); } }),
  }), []);
  m.azulejo.repeat.set(7, 4); m.piso.repeat.set(5, 3);
  const geos = useMemo(() => ({
    movel: caixaRedonda(1.15, 0.86, 0.9, 0.04), tampo: caixaRedonda(1.22, 0.06, 0.96, 0.02), tampao: caixaRedonda(4.4, 0.08, 1.5, 0.03),
    bica: new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0.34, 0, 0), V(0.34, 0.42, 0), V(0.2, 0.58, 0), V(0.03, 0.52, 0), V(0, 0.4, 0)]), 40, 0.035, 12, false),
  }), []);

  const b0 = e('b0', Math.round(dur * 0.5));
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 1.5, 3.4], alvo: [number, number, number] = [0, 1.3, 0];
  let pose: Pose = {}, px = 0, py = 0, pz = 0, ry = 0;
  const treme = (a: number) => [Math.sin(f * 2.3) * a, Math.cos(f * 2.9) * a];
  const corre = fase === 'corre';
  const chega = Math.min(b0, dur * 0.62);
  let susto = 0;
  if (corre) {
    const c = interpolate(f, [0, chega - 4], [0, 1], cl), anda = f < chega - 4 ? 1 : 0;
    const p = Math.sin(f * 0.95), L = Math.max(0, p), R = Math.max(0, -p);
    px = -0.72 + c * 1.42; py = ALT / 2 + 0.02 + Math.abs(p) * 0.07 * anda; pz = 0.75; ry = 0.72 - (1 - anda) * 0.2;
    pose = anda
      ? {'LeftArm': [-2.5 + p * 0.5, 0, 0.3], 'RightArm': [-2.5 - p * 0.5, 0, -0.3], 'LeftForeArm': [-0.4, 0, 0], 'RightForeArm': [-0.4, 0, 0], 'LeftUpLeg': [-1.1 * L + 0.55 * R, 0, 0], 'LeftLeg ': [0.9 * L + 0.7 * R, 0, 0], 'RightUpLeg': [-1.1 * R + 0.55 * L, 0, 0], 'RightLeg ': [0.9 * R + 0.7 * L, 0, 0], 'Head': [0, Math.sin(f * 0.3) * 0.25, 0], 'Spine1': [0.18, 0, 0]}
      : {'LeftArm': [-1.35 + Math.sin(f * 1.6) * 0.05, 0, 0.75], 'RightArm': [-1.2, 0, -0.5], 'LeftForeArm': [-0.25, 0, 0], 'RightForeArm': [-0.5, 0, 0], 'Head': [0, -0.35 + Math.sin(f * 0.5) * 0.25, 0]};
    const cx = interpolate(f, [0, chega + 6], [-0.9, 1.02], suave);
    cam = [cx + 0.1, 1.35, 5.4 - k * 0.7]; alvo = [cx, 0.98, 0.4];
  } else {
    // panela de vidro no meio, ele atrás do fogão olhando (a cabeça aparece por cima)
    pz = -0.55; py = ALT / 2 + 0.36;
    susto = fase === 'estufa' ? interpolate(f, [2, 8], [0, 1], cl) : fase === 'vapor' ? interpolate(f, [b0, b0 + 10], [0, 0.35], cl) : 0;
    py += susto * 0.05; pz -= susto * 0.18;
    if (fase === 'estufa') { px = -0.34 * susto; py += 0.26 * susto; ry = 0.2 * susto; }
    pose = {'LeftArm': [-1.0 - susto * 1.7, 0, 0.55 - susto * 0.1], 'RightArm': [-1.0 - susto * 1.7, 0, -0.55 + susto * 0.1], 'LeftForeArm': [-0.6, 0, 0], 'RightForeArm': [-0.6, 0, 0], 'Head': [0.22 - susto * 0.4, Math.sin(f * 0.22) * 0.08, 0]};
    if (fase === 'afunda') { cam = [0.25 - k * 0.2, 1.5 - k * 0.18, 3.9 - k * 0.75]; alvo = [0.03, 1.42 - k * 0.14, 0]; if (f >= b0) baloes.push({txt: 'AFUNDA', f0: b0, w: V(0, 1.62, 0.5), cor: 'b', tam: 1.25}); }
    else if (fase === 'vapor') { cam = [0.05, 1.32 - k * 0.04, 3.0 - k * 0.35]; alvo = [0.03, 1.26, 0]; }
    else { const [a, b] = treme(0.012 + k * 0.03); cam = [0.05 + a, 1.32 + k * 0.28 + b, 2.9 + k * 1.5]; alvo = [0.03, 1.26 + k * 0.3, 0]; if (f >= b0) baloes.push({txt: '1.000× MAIOR', f0: b0, w: V(0, 2.12, 0.5), cor: 'v', tam: 1.25}); }
  }
  if (eu) posar(eu, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 100); c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c); return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };

  // ---- água, vapor e óleo voando -----------------------------------------------------------------------------------
  const FUNDO = 0.075, cai = b0 * 0.55;
  const yAgua = fase !== 'afunda' ? FUNDO : f < cai ? 1.05 - Math.pow(f / cai, 2) * (1.05 - OLEO) : interpolate(f, [cai, b0 + 14], [OLEO, FUNDO], {...cl, easing: Easing.out(Easing.quad)});
  const chapa = fase === 'afunda' ? interpolate(f, [b0 + 8, b0 + 16], [0, 1], cl) : 1;            // no fundo ela esparrama
  const some = fase === 'vapor' ? interpolate(f, [b0, dur], [1, 0.35], cl) : fase === 'estufa' ? 0 : 1;
  const cresce = fase === 'estufa' ? interpolate(f, [0, dur * 0.8], [0.12, 1], {...cl, easing: Easing.in(Easing.quad)}) : 0;
  const fogoP = fase === 'estufa' ? 1 + cresce * 0.9 : 0.8;
  const nivel = OLEO + cresce * 0.12;

  return (
    <div style={{position: 'absolute', inset: 0, background: '#cdeafb'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 100}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronto && !!eu} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#e0c9a8', 1.1]} />
        <directionalLight position={[2.5, 5, 4]} intensity={1.4} color="#fff2dc" />
        <mesh position={[0, 2, -1.3]}><planeGeometry args={[14, 8]} /><meshBasicMaterial map={m.azulejo} toneMapped={false} /></mesh>
        <mesh position={[0, 0, 1]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[14, 8]} /><meshStandardMaterial map={m.piso} roughness={0.8} /></mesh>

        {corre ? (
          <group>
            {/* fogão com a panela pegando fogo */}
            <group position={[-1.35, 0, -0.35]}>
              <mesh geometry={geos.movel} position={[0, 0.45, 0]}><meshStandardMaterial color="#ffffff" roughness={0.4} /></mesh>
              <mesh geometry={geos.tampo} position={[0, 0.9, 0]}><meshStandardMaterial color="#3a4047" metalness={0.6} roughness={0.35} /></mesh>
              <mesh position={[0, 0.42, 0.48]} geometry={useMemo(() => caixaRedonda(0.8, 0.42, 0.03, 0.03), [])}><meshStandardMaterial color="#2a2f36" metalness={0.4} roughness={0.3} /></mesh>
              {[-0.36, -0.12, 0.12, 0.36].map((x) => <mesh key={x} position={[x, 0.76, 0.49]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.045, 0.045, 0.05, 20]} /><meshStandardMaterial color="#ff5a3c" roughness={0.4} /></mesh>)}
              <group position={[0, 0.95, 0.05]}><Panela f={f} fogo={1.35} /></group>
              <pointLight position={[0, 1.8, 0.6]} intensity={3 + random(`l${Math.floor(f / 2)}`)} distance={3.5} color="#ff8a30" />
            </group>
            {/* pia e torneira */}
            <group position={[1.75, 0, 0.5]}>
              <mesh geometry={geos.movel} position={[0, 0.4, 0]}><meshStandardMaterial color="#4fb3e8" roughness={0.5} /></mesh>
              <mesh geometry={geos.tampo} position={[0, 0.86, 0]}><meshStandardMaterial color="#f3f6f8" metalness={0.5} roughness={0.25} /></mesh>
              <group position={[-0.3, 0.88, 0.3]}>
                <mesh geometry={geos.bica}><meshStandardMaterial color="#dfe6ea" metalness={0.95} roughness={0.15} /></mesh>
                <mesh position={[0.34, 0.5, 0]}><sphereGeometry args={[0.06, 20, 16]} /><meshStandardMaterial color="#ff5a3c" roughness={0.4} /></mesh>
                {f >= b0 - 6 && <mesh position={[0, 0.24, 0]}><cylinderGeometry args={[0.028 + Math.sin(f * 1.7) * 0.004, 0.034, 0.34, 14]} /><meshStandardMaterial color="#4aa8ff" emissive="#2a80ff" emissiveIntensity={0.4} transparent opacity={0.85} /></mesh>}
                {f >= chega - 5 && (
                  <group position={[0, 0.02, 0]}>
                    <mesh position={[0, 0.13, 0]} renderOrder={4}><cylinderGeometry args={[0.105, 0.085, 0.26, 28, 1, true]} /><meshStandardMaterial color="#e4f6ff" transparent opacity={0.35} side={THREE.DoubleSide} depthWrite={false} roughness={0.05} /></mesh>
                    {(() => { const n = interpolate(f, [b0, dur - 4], [0.02, 0.24], cl); return <mesh position={[0, n / 2, 0]}><cylinderGeometry args={[0.095, 0.082, n, 28]} /><meshStandardMaterial color="#3f9dff" emissive="#2a80ff" emissiveIntensity={0.35} /></mesh>; })()}
                  </group>
                )}
              </group>
            </group>
          </group>
        ) : (
          <group>
            <mesh geometry={geos.tampao} position={[0, PB - 0.12, 0]}><meshStandardMaterial color="#444b54" metalness={0.6} roughness={0.35} /></mesh>
            <mesh position={[0, 0.42, 0.4]}><boxGeometry args={[4.4, 0.8, 0.6]} /><meshStandardMaterial color="#ffffff" emissive="#ffffff" emissiveIntensity={0.22} roughness={0.4} /></mesh>
            {[-0.5, -0.17, 0.17, 0.5].map((x) => <mesh key={x} position={[x, 0.66, 0.72]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.065, 0.065, 0.07, 24]} /><meshStandardMaterial color="#ff5a3c" roughness={0.4} /></mesh>)}
            {Array.from({length: 14}, (_, i) => { const a = i / 14 * Math.PI * 2; return <mesh key={i} position={[Math.cos(a) * 0.32, PB - 0.05, Math.sin(a) * 0.32]} scale={[0.03, 0.07 + random(`g${i}-${Math.floor(f / 2)}`) * 0.03, 0.03]}><sphereGeometry args={[1, 10, 8]} /><meshBasicMaterial color="#3aa0ff" toneMapped={false} /></mesh>; })}
            <group position={[0, PB + 0.02, 0]}>
              <Panela f={f} fogo={fogoP} nivel={nivel}>
                {/* a água: gota grande, pesada */}
                {some > 0 && (
                  <mesh position={[0, yAgua + 0.02, 0.08]} scale={[0.13 * (1 + chapa * 0.9) * some, (0.13 - chapa * 0.075) * some + 0.004, 0.13 * (1 + chapa * 0.7) * some]} renderOrder={6}><sphereGeometry args={[1, 36, 24]} /><meshStandardMaterial color="#1f7dff" emissive="#0f5cff" emissiveIntensity={0.9} roughness={0.15} transparent opacity={0.97} /></mesh>
                )}
                {/* bolhas de vapor nascendo no fundo */}
                {fase === 'vapor' && Array.from({length: 16}, (_, i) => { const n = Math.max(0, f - b0 - i * 1.4); if (n <= 0) return null; const s = Math.min(1, n / 9), a = random(`ba${i}`) * 6.28, r = random(`br${i}`) * 0.26; return <mesh key={i} position={[Math.cos(a) * r, FUNDO + Math.min(0.14, n * 0.006) + Math.sin(f * 1.4 + i) * 0.004, 0.08 + Math.sin(a) * r * 0.7]} scale={s * (0.035 + random(`bs${i}`) * 0.04)}><sphereGeometry args={[1, 20, 14]} /><meshStandardMaterial color="#ffffff" emissive="#ffffff" emissiveIntensity={0.5} roughness={0.3} /></mesh>; })}
                {/* mil vezes maior: a nuvem estoura para fora da panela */}
                {fase === 'estufa' && Array.from({length: 22}, (_, i) => { const a = i * 2.4, r = Math.sqrt(i / 22) * 0.36 * (0.5 + cresce * 0.75), y = FUNDO + cresce * (0.2 + random(`ny${i}`) * 0.62); return <mesh key={i} position={[Math.cos(a) * r, y, Math.sin(a) * r * 0.8]} scale={(0.07 + cresce * (0.13 + random(`ns${i}`) * 0.1)) * (1 + Math.sin(f * 1.1 + i) * 0.03)}><sphereGeometry args={[1, 24, 18]} /><meshStandardMaterial color="#ffffff" emissive="#ffffff" emissiveIntensity={0.35} roughness={0.6} /></mesh>; })}
              </Panela>
              {/* óleo em chamas voando */}
              {fase === 'estufa' && cresce > 0.25 && Array.from({length: 26}, (_, i) => { const t0 = dur * 0.35 + random(`ot${i}`) * dur * 0.35, t = (f - t0) / 15; if (t < 0 || t > 1.4) return null; const a = random(`oa${i}`) * 6.28, v = 0.5 + random(`ov${i}`) * 0.6; const p: [number, number, number] = [Math.cos(a) * (0.25 + v * t * 0.8), 0.45 + (1.5 + random(`oh${i}`) * 0.7) * t - 1.3 * t * t, Math.sin(a) * v * t * 0.6 + 0.15]; return i % 3 === 0 ? <Chama key={i} p={p} s={0.2} f={f + i * 3} semente={`of${i}`} /> : <mesh key={i} position={p} scale={0.028 + random(`os${i}`) * 0.025}><sphereGeometry args={[1, 14, 10]} /><meshStandardMaterial color="#ffb21a" emissive="#ff8a00" emissiveIntensity={0.7} /></mesh>; })}
            </group>
            <pointLight position={[0, 1.7, 0.7]} intensity={2 + cresce * 3} distance={3} color="#ff9a40" />
          </group>
        )}

        {eu && <group position={[px, py, pz]} rotation={[0, ry, 0]}><primitive object={eu.cena} /></group>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
