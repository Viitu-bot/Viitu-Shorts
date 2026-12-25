import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd065 — Botijão pegando fogo quase nunca explode. Mapa: projetos/vd065_botijao/direcao.md
// O botijão é o personagem principal (de brinquedo, sem marca). Sem gente machucada: o perigo é o gás solto na cozinha.
// Fases:
//   gancho   · botijão cuspindo fogo na válvula, o cara do canal pula pra trás (balão NÃO EXPLODE! no b1)
//   panico   · a chama de perto; corte no c2: a janela da vizinha grita (SOCORRO! no b1) e imaginam o botijão voando feito foguete (VAI VOAR?! no b2)
//   dentro   · botijão aberto: gás líquido e vapor, sem ar (SEM AR no b1) e o fogo só do lado de fora (FOGO SÓ FORA no b2)
//   plugue   · o botijão esquenta, o plugue (b1) derrete (b2) e o gás sai (b3)
//   cozinha  · a cozinha enche de gás e é ELA que explode (b1), balão É A COZINHA! (b2)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;

const canvasTex = (w: number, h: number, desenha: (x: CanvasRenderingContext2D) => void) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  desenha(c.getContext('2d')!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

// perfil do botijão P13 (raio, altura) — corpo torneado; "corte" abre a frente pra ver dentro
const PERFIL = [[0, 0.07], [0.27, 0.075], [0.39, 0.13], [0.425, 0.24], [0.425, 0.72], [0.4, 0.83], [0.31, 0.92], [0.16, 0.975], [0, 0.985]].map(([x, y]) => new THREE.Vector2(x, y));

const Botijao: React.FC<{p?: [number, number, number]; s?: number; r?: number; corte?: boolean; T: number; quente?: number; derretido?: number; rotulo?: THREE.Texture}> = ({p = [0, 0, 0], s = 1, r = 0, corte, T, quente = 0, derretido = 0, rotulo}) => {
  const abre = 1.05;
  const geo = useMemo(() => new THREE.LatheGeometry(PERFIL, 64, corte ? abre : 0, corte ? Math.PI * 2 - abre * 2 : Math.PI * 2), [corte]);
  const cor = new THREE.Color('#8d9db0').lerp(new THREE.Color('#e2562c'), quente * 0.75);
  return (
    <group position={p} scale={s} rotation={[0, r, 0]}>
      <mesh geometry={geo}><meshStandardMaterial color={cor} metalness={0.45} roughness={0.38} side={THREE.DoubleSide} emissive="#ff4a10" emissiveIntensity={quente * 0.35} /></mesh>
      {/* aro da base */}
      <mesh position={[0, 0.055, 0]}><cylinderGeometry args={[0.3, 0.31, 0.11, 40, 1, true]} /><meshStandardMaterial color="#5f6e80" metalness={0.5} roughness={0.4} side={THREE.DoubleSide} /></mesh>
      {/* alça (aro de cima com duas aberturas) */}
      {[Math.PI * 0.28, Math.PI * 1.28].map((a) => (
        <mesh key={a} position={[0, 1.055, 0]}><cylinderGeometry args={[0.235, 0.245, 0.17, 30, 1, true, a, Math.PI * 0.44]} /><meshStandardMaterial color="#6d7c8f" metalness={0.5} roughness={0.4} side={THREE.DoubleSide} /></mesh>
      ))}
      {/* válvula */}
      <mesh position={[0, 1.02, 0]}><cylinderGeometry args={[0.06, 0.075, 0.1, 18]} /><meshStandardMaterial color="#c99b3c" metalness={0.8} roughness={0.3} /></mesh>
      <mesh position={[0, 1.09, 0]}><cylinderGeometry args={[0.035, 0.035, 0.06, 14]} /><meshStandardMaterial color="#c99b3c" metalness={0.8} roughness={0.3} /></mesh>
      {/* plugue fusível (no ombro, de frente pra câmera à direita) */}
      <group position={[0.205, 0.955, 0.205]} rotation={[0.45, 0, -0.45]}>
        <mesh scale={[1, 1 - derretido * 0.85, 1]} position={[0, -derretido * 0.02, 0]}><cylinderGeometry args={[0.052, 0.058, 0.07, 6]} /><meshStandardMaterial color={derretido > 0.3 ? '#ffb020' : '#e0b84a'} metalness={0.7} roughness={0.3} emissive="#ff8a00" emissiveIntensity={quente * 0.8} /></mesh>
      </group>
      {/* rótulo */}
      {rotulo && !corte && (
        <mesh position={[0, 0.5, 0]}><cylinderGeometry args={[0.429, 0.429, 0.24, 48, 1, true, -0.55, 1.1]} /><meshStandardMaterial map={rotulo} roughness={0.6} /></mesh>
      )}
      {corte && (
        <group>
          {/* parede de dentro escura, gás líquido embaixo e vapor em cima — nada de ar */}
          <mesh position={[0, 0.31, 0]}><cylinderGeometry args={[0.395, 0.34, 0.4, 48]} /><meshStandardMaterial color="#38b6ff" emissive="#1d7fd1" emissiveIntensity={0.45} transparent opacity={0.82} roughness={0.15} /></mesh>
          {Array.from({length: 46}, (_, i) => {
            const a = random(`bg${i}a`) * Math.PI * 2, rr = Math.sqrt(random(`bg${i}r`)) * 0.32;
            const y = 0.55 + ((random(`bg${i}y`) * 0.36 + T * 0.09 * (0.5 + random(`bg${i}v`))) % 0.36);
            return <mesh key={i} position={[Math.cos(a) * rr, y, Math.sin(a) * rr]}><sphereGeometry args={[0.022 + random(`bg${i}s`) * 0.024, 10, 8]} /><meshStandardMaterial color="#bfe8ff" emissive="#6cc6ff" emissiveIntensity={0.55} transparent opacity={0.75} /></mesh>;
          })}
        </group>
      )}
    </group>
  );
};

// chama de brinquedo: três gotas que tremem e balançam, com línguas soltas em volta
const GOTA = new THREE.LatheGeometry([[0, 0], [0.11, 0.025], [0.185, 0.11], [0.2, 0.22], [0.165, 0.36], [0.1, 0.52], [0.045, 0.66], [0, 0.8]].map(([x, y]) => new THREE.Vector2(x, y)), 24);
const Chama: React.FC<{p: [number, number, number]; s?: number; f: number; rz?: number; semente?: string}> = ({p, s = 1, f, rz = 0, semente = 'c'}) => {
  if (s <= 0) return null;
  const q = Math.floor(f / 2);
  const t = (k: number) => 0.84 + random(`${semente}${k}-${q}`) * 0.32;
  const vai = (k: number) => (random(`${semente}v${k}-${q}`) - 0.5) * 0.2;
  return (
    <group position={p} rotation={[0, 0, rz]} scale={s}>
      {([['#ff4d00', 1.12, 1.18, 0.82], ['#ffa000', 0.78, 0.86, 0.95], ['#ffe98a', 0.44, 0.5, 1]] as [string, number, number, number][]).map(([cor, lx, ly, op], i) => (
        <mesh key={i} geometry={GOTA} position={[0, 0.005 * i, 0.012 * i]} rotation={[0, 0, vai(i)]} scale={[lx * t(i), ly * t(i + 3) * 1.05, lx * t(i + 6)]}>
          <meshBasicMaterial color={cor} transparent opacity={op} toneMapped={false} depthWrite={false} />
        </mesh>
      ))}
      {[0, 1, 2].map((i) => {
        const sobe = ((f / 14 + i / 3) % 1);
        return <mesh key={`l${i}`} geometry={GOTA} position={[(random(`${semente}lx${i}`) - 0.5) * 0.28, 0.28 + sobe * 0.72, 0.03]} rotation={[0, 0, vai(i + 9)]} scale={0.3 * (1 - sobe)}><meshBasicMaterial color="#ff8a10" transparent opacity={0.85 * (1 - sobe)} toneMapped={false} depthWrite={false} /></mesh>;
      })}
      <pointLight position={[0, 0.3, 0.25]} intensity={5} color="#ff8a20" distance={4} />
    </group>
  );
};

// mancha de fogo/fumaça: borda irregular e macia, desenhada uma vez
const MANCHA = (() => {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d')!;
  const bola = (x: number, y: number, r: number, a: number) => { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(255,255,255,${a})`); q.addColorStop(0.55, `rgba(255,255,255,${a * 0.7})`); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  bola(64, 64, 46, 1);
  for (let i = 0; i < 11; i++) { const a = (i / 11) * Math.PI * 2; bola(64 + Math.cos(a) * (28 + (i % 3) * 6), 64 + Math.sin(a) * (28 + ((i + 1) % 3) * 6), 17 + (i % 4) * 3, 0.85); }
  return new THREE.CanvasTexture(c);
})();

export const BotijaoToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const T = f / fps;
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const balanco = Math.sin(T * 1.7) * 0.012;
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'brown_mud_02_diff', 'grass_path_2_diff']);
  const comGente = fase === 'gancho' || fase === 'panico';
  const eu = usePersonagem(comGente ? 'pers_chibi.glb' : '', ALT, true, 'padrao');
  const rotulo = useMemo(() => canvasTex(512, 160, (x) => {
    x.fillStyle = '#f4f1e8'; x.fillRect(0, 0, 512, 160);
    x.fillStyle = '#c8231c'; x.textAlign = 'center'; x.textBaseline = 'middle';
    x.font = 'bold 118px Anton, Impact, sans-serif'; x.fillText('GÁS', 256, 86);
  }), []);
  const piso = useMemo(() => canvasTex(256, 256, (x) => {
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { x.fillStyle = (i + j) % 2 ? '#d9cbb4' : '#c9b89c'; x.fillRect(i * 64, j * 64, 64, 64); }
  }), []);
  const mangueira = useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0.62, 1.02, 0.1), V(0.62, 1.3, 0.05), V(0.2, 1.25, -0.15), V(-0.15, 0.95, -0.35)]), 40, 0.028, 10, false), []);

  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 1.4, 5], alvo: [number, number, number] = [0, 0.9, 0];
  const fov = 40;
  let flash = 0, ceu = 'linear-gradient(180deg,#7fbdee 0%,#d8ecf8 70%)', nevoa = '#d8ecf8', sol = 2.3, amb = 1.35;
  let pos: [number, number, number] = [0, 0, 0], rot = 0, pose: Pose = {};
  const susto = (q: number): Pose => ({'LeftArm': [-1.45 * q, -0.15 * q, 1.1 - 0.95 * q], 'LeftForeArm': [0, 0.7 * q, 0], 'RightArm': [-1.45 * q, 0.15 * q, -1.1 + 0.95 * q], 'RightForeArm': [0, -0.7 * q, 0], 'Head': [-0.16 * q, 0, 0]});

  if (fase === 'gancho') {
    const b = e('b1', 14);
    pos = [-0.6, 0, -0.9]; rot = 0.4; pose = susto(interpolate(f, [0, 6], [0.6, 1], cl));
    cam = [balanco * 6, 1.35, 6.4 - k * 1.3]; alvo = [-0.05, 1.05, 0];
    baloes.push({txt: 'NÃO EXPLODE!', f0: b, w: V(0, 2.55, 0), cor: 'g', tam: 1.45});
  } else if (fase === 'panico') {
    const g = e('b1', 24), v = e('b2', 66);
    cam = [balanco * 6, 1.4, 6.6 - k * 0.7]; alvo = [0, 1.15, 0];
    pos = [-0.66, 0, -0.7]; rot = 0.35;
    pose = susto(interpolate(f, [g - 4, g + 4], [0.25, 1], cl));
    if (f < e('c2', 0)) { cam = [0.3 + balanco * 4, 1.25, 4.3 - f * 0.012]; alvo = [0.35, 1.05, 0.2]; }   // a chama ruge de perto
    baloes.push({txt: 'SOCORRO!', f0: g, f1: v - 2, w: V(-0.55, 2.55, -1.2), cor: 'v', tam: 1.35});
    baloes.push({txt: 'VAI VOAR?!', f0: v - 4, w: V(0.2, 3.05, 0), cor: 'a', tam: 1.5});
  } else if (fase === 'dentro') {
    ceu = 'linear-gradient(180deg,#1d2740 0%,#3b4a70 100%)'; nevoa = '#2b3655'; sol = 2.0;
    const a = e('b1', 30), o = e('b2', 76);
    const abre = interpolate(f, [o - 8, o + 14], [0, 1], suave);
    cam = [balanco * 4, 0.95 + abre * 0.35, 3.0 + abre * 1.2]; alvo = [0, 0.62 + abre * 0.4, 0];
    baloes.push({txt: 'SEM AR!', f0: a, f1: o - 4, w: V(0, 1.42, 0.2), cor: 'b', tam: 1.5});
    baloes.push({txt: 'FOGO SÓ FORA', f0: o, w: V(0, 2.1, 0), cor: 'a', tam: 1.25});
  } else if (fase === 'plugue') {
    ceu = 'linear-gradient(180deg,#3a1d18 0%,#8a3d22 100%)'; nevoa = '#5a2a1c';
    const p = e('b1', 36), d = e('b2', 46);
    const zoom = interpolate(f, [p - 14, p + 4], [0, 1], suave), sai = interpolate(f, [d + 10, d + 30], [0, 1], suave);
    cam = [0.1 + zoom * 0.35 - sai * 0.2 + balanco * 3, 1.15 + zoom * 0.25, 3.4 - zoom * 1.55 + sai * 1.2]; alvo = [zoom * 0.17 - sai * 0.05, 0.62 + zoom * 0.36, 0];
    baloes.push({txt: 'PLUGUE', f0: p, f1: e('b3', 80) - 4, w: V(0.23, 1.14, 0.22), cor: 'a', tam: 1.45});
    baloes.push({txt: 'SOLTA O GÁS', f0: e('b3', 80), s: [0.5, 0.2], cor: 'g', tam: 1.3});
  } else if (fase === 'cozinha') {
    ceu = '#4a3a2a'; nevoa = '#4a3a2a'; sol = 1.6; amb = 1.2;
    const x = e('b1', 90);
    flash = interpolate(f, [x, x + 2, x + 16], [0, 0.95, 0], cl);
    const treme = f > x && f < x + 16 ? Math.sin(f * 3.1) * 0.05 * (1 - (f - x) / 16) : 0;
    cam = [balanco * 4 + treme, 1.55 + treme, 6.3 - k * 0.8]; alvo = [0, 1.05, 0];
    if (f < e('c2', 0)) { cam = [0.55 + balanco * 4, 1.45, 3.6 - f * 0.01]; alvo = [0.3, 0.95, 0]; }   // o gás saindo, de perto
    baloes.push({txt: 'É A COZINHA!', f0: e('b2', 120), w: V(0, 2.55, 0), cor: 'v', tam: 1.45});
  }

  if (eu) posar(eu, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && (!comGente || !!eu);
  const chao = rep(tex.grass_path_2_diff, 22, 22);
  const externo = fase === 'gancho' || fase === 'panico';

  // cerca de ripas e casinha, no quintal
  const quintal = (
    <group>
      {Array.from({length: 26}, (_, i) => <mesh key={i} position={[-5 + i * 0.4, 0.5, -2.4]}><boxGeometry args={[0.28, 1.0 + (i % 2) * 0.05, 0.06]} /><meshStandardMaterial color="#c4956a" roughness={0.9} /></mesh>)}
      <mesh position={[0, 0.7, -2.45]}><boxGeometry args={[10.4, 0.08, 0.04]} /><meshStandardMaterial color="#a87a52" /></mesh>
      {[[-3.6, -5.5, '#f2c57c'], [3.4, -6.2, '#9fc6d9']].map(([x, z, c], i) => (
        <group key={i} position={[x as number, 0, z as number]}>
          <mesh position={[0, 1.2, 0]}><boxGeometry args={[2.6, 2.4, 2]} /><meshStandardMaterial color={c as string} roughness={0.9} /></mesh>
          <mesh position={[0, 2.9, 0]} rotation={[0, Math.PI / 4, 0]}><coneGeometry args={[2.1, 1.1, 4]} /><meshStandardMaterial color="#b4523a" roughness={0.8} /></mesh>
          <mesh position={[0, 1.2, 1.01]}><planeGeometry args={[0.7, 0.7]} /><meshStandardMaterial color="#5a7890" /></mesh>
        </group>
      ))}
    </group>
  );

  return (
    <div style={{position: 'absolute', inset: 0, background: ceu}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={externo ? 0.75 : 0.5} />
        {externo && <fog attach="fog" args={[nevoa, 16, 46]} />}
        <hemisphereLight args={['#fff8e6', '#5a5040', amb]} />
        <directionalLight position={[4, 9, 6]} intensity={sol} color="#fff4d6" />
        {externo && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[200, 200]} /><meshStandardMaterial map={chao} color="#b9d48a" roughness={1} /></mesh>
            {quintal}
          </group>
        )}

        {fase === 'gancho' && (
          <group>
            <Botijao p={[0.36, 0, 0.35]} s={1.05} T={T} rotulo={rotulo} />
            <Chama p={[0.36, 1.17, 0.35]} s={1.05 + Math.sin(T * 17) * 0.06} f={f} />
          </group>
        )}
        {fase === 'panico' && (() => {
          const g = e('b1', 24), v = e('b2', 66);
          const sobe = interpolate(f, [v - 4, v + 16], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
          return (
            <group>
              {/* a casa da vizinha, com a janela acesa piscando de susto */}
              <group position={[-0.95, 0, -3.1]}>
                <mesh position={[0, 1.5, 0]}><boxGeometry args={[2.1, 3.0, 0.4]} /><meshStandardMaterial color="#f2c57c" roughness={0.9} /></mesh>
                <mesh position={[0, 3.3, 0]} rotation={[0, Math.PI / 4, 0]} scale={[1, 1, 0.35]}><coneGeometry args={[1.75, 0.8, 4]} /><meshStandardMaterial color="#b4523a" /></mesh>
                <mesh position={[0.15, 2.05, 0.21]}><planeGeometry args={[0.8, 0.7]} /><meshBasicMaterial color={f > g && Math.floor(f / 4) % 2 ? '#fff3b0' : '#ffd45a'} toneMapped={false} /></mesh>
                <mesh position={[0.15, 2.05, 0.23]}><boxGeometry args={[0.04, 0.72, 0.02]} /><meshStandardMaterial color="#6b4a2c" /></mesh>
                <mesh position={[0.15, 1.68, 0.3]}><boxGeometry args={[0.95, 0.07, 0.18]} /><meshStandardMaterial color="#8a5c36" /></mesh>
              </group>
              <Botijao p={[0.42, sobe * 1.35, 0.4]} s={1.05} r={sobe * 0.6} T={T} rotulo={rotulo} />
              <Chama p={[0.42, 1.16 + sobe * 1.35, 0.4]} s={1 - sobe * 0.35} f={f} />
              {sobe > 0 && <Chama p={[0.42, sobe * 1.35, 0.4]} s={sobe} rz={Math.PI} f={f} semente="foguete" />}
            </group>
          );
        })()}

        {fase === 'dentro' && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.001, 0]}><circleGeometry args={[1.4, 48]} /><meshStandardMaterial color="#4a5880" roughness={0.9} /></mesh>
            <Botijao corte T={T} />
            <Chama p={[0, 1.13, 0]} s={interpolate(f, [e('b2', 76) - 18, e('b2', 76) + 4], [0.28, 0.95], cl)} f={f} />
          </group>
        )}

        {fase === 'plugue' && (() => {
          const d = e('b2', 46);
          const quente = interpolate(f, [0, d], [0.15, 1], cl);
          const derrete = interpolate(f, [d, d + 16], [0, 1], cl);
          return (
            <group>
              <mesh rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[1.6, 48]} /><meshStandardMaterial color="#5a2a1c" roughness={1} /></mesh>
              <Botijao T={T} quente={quente * (1 - derrete * 0.45)} derretido={derrete} rotulo={rotulo} />
              {/* fogo embaixo esquentando */}
              {[-0.62, 0.62, -0.3].map((x, i) => <Chama key={i} p={[x, 0, i === 2 ? -0.55 : 0.15]} s={0.62} f={f} semente={`q${i}`} />)}
              {/* jato de gás saindo pelo plugue */}
              {derrete > 0.2 && Array.from({length: 34}, (_, i) => {
                const t = ((T * 1.6 + random(`j${i}`)) % 1);
                return <mesh key={i} position={[0.22 + t * 0.7 + (random(`jx${i}`) - 0.5) * t * 0.35, 0.99 + t * 0.62 + (random(`jy${i}`) - 0.5) * t * 0.25, 0.22 + t * 0.25]}><sphereGeometry args={[0.02 + t * 0.085, 12, 9]} /><meshStandardMaterial color="#e9fbff" emissive="#bfefff" emissiveIntensity={0.5} transparent opacity={0.65 * (1 - t) * derrete} depthWrite={false} /></mesh>;
              })}
            </group>
          );
        })()}

        {fase === 'cozinha' && (() => {
          const x = e('b1', 90);
          const enche = interpolate(f, [0, x], [0.25, 1], cl);
          const boom = interpolate(f, [x, x + 12], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
          return (
            <group>
              <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[12, 9]} /><meshStandardMaterial map={rep(piso, 6, 5)} roughness={0.8} /></mesh>
              <mesh position={[0, 2.4, -1.6]}><boxGeometry args={[9, 4.8, 0.1]} /><meshStandardMaterial color="#e8d9b8" roughness={0.95} /></mesh>
              <group position={[0.75, 2.45, -1.52]} rotation={[0, 0, boom * 0.5]}>
                <mesh><planeGeometry args={[1.1, 0.85]} /><meshBasicMaterial color="#a8d8f4" /></mesh>
                <mesh position={[0, 0, 0.02]}><boxGeometry args={[0.05, 0.9, 0.03]} /><meshStandardMaterial color="#6b4a2c" /></mesh>
                <mesh position={[0, 0, 0.02]}><boxGeometry args={[1.15, 0.05, 0.03]} /><meshStandardMaterial color="#6b4a2c" /></mesh>
              </group>
              {/* fogão */}
              <group position={[-0.4, 0, -0.6]}>
                <mesh position={[0, 0.48, 0]}><boxGeometry args={[0.95, 0.96, 0.7]} /><meshStandardMaterial color="#f1f1ee" metalness={0.25} roughness={0.35} /></mesh>
                <mesh position={[0, 0.45, 0.36]}><planeGeometry args={[0.7, 0.45]} /><meshStandardMaterial color="#2b2f36" metalness={0.5} roughness={0.2} /></mesh>
                {[-0.25, 0.25].map((x2) => <mesh key={x2} position={[x2, 0.975, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.13, 0.025, 10, 28]} /><meshStandardMaterial color="#222" /></mesh>)}
              </group>
              <Botijao p={[0.62, 0, 0.1]} s={0.95} T={T} rotulo={rotulo} />
              <mesh geometry={mangueira}><meshStandardMaterial color="#e8c130" roughness={0.6} /></mesh>
              {/* a nuvem de gás enchendo a cozinha */}
              {boom < 0.6 && Array.from({length: Math.round(110 * enche)}, (_, i) => {
                const px = (random(`gx${i}`) - 0.5) * 3.0, pz = -1.1 + random(`gz${i}`) * 2.0;
                const py = random(`gy${i}`) * 2.1 * enche + 0.08;
                return <mesh key={i} position={[px + Math.sin(T * 1.3 + i) * 0.09, py, pz]}><sphereGeometry args={[0.12 + random(`gs${i}`) * 0.13, 12, 9]} /><meshStandardMaterial color="#cfe86a" emissive="#9fc420" emissiveIntensity={0.35} transparent opacity={0.17} depthWrite={false} /></mesh>;
              })}
              {boom > 0 && Array.from({length: 70}, (_, i) => {
                const a = random(`ex${i}`) * Math.PI * 2, b = (random(`ey${i}`) - 0.35) * 2.0, r = boom * (0.15 + random(`er${i}`) * 1.2);
                const fora = random(`er${i}`);
                const fumaca = fora > 0.74;
                const cor = fumaca ? '#3a2a26' : fora > 0.45 ? '#ff5200' : fora > 0.2 ? '#ff9400' : '#ffd040';
                const tam = (0.45 + random(`es${i}`) * 0.6) * (0.4 + boom * 0.8);
                return (
                  <sprite key={i} position={[Math.cos(a) * r, 0.95 + b * boom * (1 - fora * 0.2) + Math.sin(T * 6 + i) * 0.04, Math.sin(a) * r * 0.55]} scale={[tam, tam, 1]} renderOrder={fumaca ? 2 : 3}>
                    <spriteMaterial map={MANCHA} color={cor} transparent opacity={fumaca ? 0.8 : 0.95} rotation={random(`eg${i}`) * 6.28} depthWrite={false} toneMapped={false} />
                  </sprite>
                );
              })}
              {boom > 0 && <sprite position={[0, 1.0, 0.5]} scale={[1.9 * boom, 1.9 * boom, 1]} renderOrder={4}><spriteMaterial map={MANCHA} color="#fff1b0" transparent opacity={0.85 * Math.max(0.25, 1 - (f - x) / 40)} blending={THREE.AdditiveBlending} depthWrite={false} toneMapped={false} /></sprite>}
            </group>
          );
        })()}

        {eu && comGente && (
          <group position={pos} rotation={[0, rot, 0]}>
            <group position={[0, eu.alt / 2, 0]}><primitive object={eu.cena} /></group>
          </group>
        )}
      </ThreeCanvas>
      {flash > 0 && <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: flash}} />}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
