import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd033 — Como funciona a marcha do carro. Estilo BRINQUEDO + BALÕES (padrão vd027/vd032), personagem do canal reagindo.
// Fases (cada uma é uma cena 3D, a câmera continua de uma para a outra):
//   primeira  · engrenagem PEQUENA (motor, rápida) gira a GRANDE (roda, lenta): "1ª = FORÇA"
//   forca     · a engrenagem grande levanta um peso (tambor + corda + caixa): força ↑, velocidade ↓
//   terceira  · as duas engrenagens do mesmo tamanho: o peso não sobe ("SEM FORÇA EXTRA")
//   morreu    · carrinho de brinquedo (Cartoon Low Poly Car, antonmoek, CC BY) na ladeira: sobe, engasga, para e fumaça
// As engrenagens são desenhadas em código (dentes reais, malha encaixada); o carro é modelo pronto. Eventos em quadros (30 fps).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const DEPTH = 0.5;

const gearGeo = (R: number, N: number) => {
  const sh = new THREE.Shape();
  const p = (Math.PI * 2) / N, out = R + 0.1, root = R - 0.14;
  const pts: [number, number][] = [];
  for (let j = 0; j < N; j++) {
    const a = j * p;
    [[a - 0.32 * p, root], [a - 0.16 * p, out], [a + 0.16 * p, out], [a + 0.32 * p, root]].forEach(([ang, r]) => pts.push([Math.cos(ang) * r, Math.sin(ang) * r]));
  }
  sh.moveTo(pts[0][0], pts[0][1]);
  pts.slice(1).forEach(([x, y]) => sh.lineTo(x, y));
  sh.closePath();
  const hole = new THREE.Path(); hole.absarc(0, 0, R * 0.2, 0, Math.PI * 2, true); sh.holes.push(hole);
  const g = new THREE.ExtrudeGeometry(sh, {depth: DEPTH, bevelEnabled: false, steps: 1});
  g.translate(0, 0, -DEPTH / 2);
  return g;
};

const Engrenagem: React.FC<{R: number; N: number; cor: string; rot: number; pos: [number, number, number]}> = ({R, N, cor, rot, pos}) => {
  const g = useMemo(() => gearGeo(R, N), [R, N]);
  return (
    <group position={pos}>
      <mesh geometry={g} rotation={[0, 0, rot]}><meshStandardMaterial color={cor} roughness={0.5} metalness={0.05} /></mesh>
      <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[R * 0.16, R * 0.16, DEPTH + 0.35, 20]} /><meshStandardMaterial color="#8a8f99" roughness={0.4} metalness={0.4} /></mesh>
      <mesh position={[R * 0.55 * Math.cos(rot), R * 0.55 * Math.sin(rot), DEPTH / 2 + 0.01]}><boxGeometry args={[0.16, 0.16, 0.04]} /><meshStandardMaterial color="#fff" /></mesh>
    </group>
  );
};

const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; emis?: number; r?: [number, number, number]}> = ({p, s, c, emis = 0, r}) => (
  <mesh position={p} rotation={r}><boxGeometry args={s} /><meshStandardMaterial color={c} roughness={0.85} emissive={c} emissiveIntensity={emis} /></mesh>
);

export const MarchaToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const mCar = useModelo(fase === 'morreu' ? 'toy_car.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', 1.0, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const sh = Math.sin(f * 0.25);

  const carro = useMemo(() => {
    if (!mCar) return null;
    const c = mCar.clone(true) as THREE.Group;
    const lixo: THREE.Object3D[] = [];
    c.traverse((o) => { const me = o as THREE.Mesh; if (me.isMesh && (me.material as THREE.Material).name === 'Floor') lixo.push(me); });
    lixo.forEach((o) => o.parent?.remove(o));
    c.traverse((o) => {
      const me = o as THREE.Mesh; if (!me.isMesh) return;
      const mat = (me.material as THREE.MeshStandardMaterial).clone();
      if (mat.name === 'Mat.1_3') { mat.color = new THREE.Color('#ff5a4d'); mat.roughness = 0.45; }
      me.material = mat;
    });
    const caixa = new THREE.Box3().setFromObject(c);
    const tam = caixa.getSize(new THREE.Vector3());
    const esc = 1.7 / Math.max(tam.x, tam.z);
    const ctr = caixa.getCenter(new THREE.Vector3());
    const pivo = new THREE.Group(); c.position.set(-ctr.x, -caixa.min.y, -ctr.z); pivo.add(c); pivo.scale.setScalar(esc);
    return pivo;
  }, [mCar]);

  // ---- estado por fase -------------------------------------------------
  let cam: [number, number, number] = [0, 0.6, 10.5], alvo: [number, number, number] = [0, 0.5, 0];
  let persPos: [number, number, number] = [1.1, -2.0, 1.6];
  let pose: Record<string, [number, number, number]> = {'RightArm': [-2.4 + sh * 0.1, 0, -0.45], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
  const baloes: Balao[] = [];
  const gears = fase !== 'morreu';

  // engrenagens: pequena em cima, grande embaixo (retrato). Para fase 'terceira' as duas têm o mesmo tamanho.
  const igual = fase === 'terceira';
  const Rb = igual ? 1.0 : 1.5, Nb = igual ? 16 : 24, Rs = igual ? 1.0 : 0.5, Ns = igual ? 16 : 8;
  const d = Rs + Rb;                                   // distância entre centros
  const phi = Math.PI / 2;                             // direção do centro grande → pequeno (para cima)
  let aS = 0;                                          // ângulo da engrenagem pequena
  let stall = 0;                                       // 0 = girando, 1 = parada (terceira)
  if (fase === 'primeira') {
    aS = f * 0.2;
    cam = [interpolate(k, [0, 1], [-0.5, 0.5]), 0.8, interpolate(k, [0, 1], [11.5, 10])]; alvo = [0, 0.5, 0];
    persPos = [1.05, -2.0, 1.6];
    baloes.push({txt: 'MOTOR', f0: e('b0', 6), w: new THREE.Vector3(0, d + Rs + 0.2, 0.3), cor: 'a', tam: 1.0});
    baloes.push({txt: '1ª = FORÇA', f0: e('b1', Math.round(dur * 0.45)), w: new THREE.Vector3(0, 0.6, 0.6), cor: 'g', tam: 1.1});
  } else if (fase === 'forca') {
    aS = f * 0.2;
    cam = [interpolate(k, [0, 1], [0.3, -0.2]), -0.6, interpolate(k, [0, 1], [10.5, 9.2])]; alvo = [0, -0.7, 0];
    persPos = [-1.15, -2.2, 1.6];
    pose = {'RightArm': [-2.4 + sh * 0.1, 0, 0.45], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, -0.1]};
    baloes.push({txt: 'FORÇA ↑', f0: e('b1', 6), w: new THREE.Vector3(0.1, 1.5, 0.8), cor: 'g', tam: 1.15});
    baloes.push({txt: 'VELOCIDADE ↓', f0: e('b2', Math.round(dur * 0.55)), w: new THREE.Vector3(0.1, -1.5, 0.8), cor: 'v', tam: 1.0});
  } else if (fase === 'terceira') {
    stall = interpolate(f, [e('b2', Math.round(dur * 0.55)) - 4, e('b2', Math.round(dur * 0.55)) + 22], [0, 1], suave);
    aS = (f * 0.2) * (1 - stall) + (e('b2', Math.round(dur * 0.55)) * 0.2) * stall * 0 + (stall > 0 ? 0 : 0);
    cam = [interpolate(k, [0, 1], [0.4, -0.3]), 0.8, interpolate(k, [0, 1], [10.4, 9.4])]; alvo = [0, 0.9, 0];
    persPos = [-1.15, -1.55, 1.6];
    baloes.push({txt: '3ª: IGUAIS', f0: e('b1', 6), w: new THREE.Vector3(0, 0.9, 0.8), cor: 'a', tam: 1.1});
    baloes.push({txt: 'SEM MULTIPLICAR', f0: e('b2', Math.round(dur * 0.55)), w: new THREE.Vector3(0, 2.6, 0.8), cor: 'v', tam: 0.95});
  }
  // a velocidade do motor parado (terceira): integra o ângulo até travar
  if (fase === 'terceira') {
    const bt = e('b2', Math.round(dur * 0.55));
    const run = Math.min(f, bt);
    aS = run * 0.2 + (stall > 0 ? Math.max(0, f - bt) * 0.2 * (1 - stall) * 0.4 : 0);
  }
  const rotS = phi + Math.PI + aS;
  const rotB = phi - Math.PI / Nb - aS * (Ns / Nb);
  const bigAng = Math.abs(aS) * (Ns / Nb);
  const drumR = 0.5;
  const btT = e('b2', Math.round(dur * 0.55));
  const crateTopo = igual
    ? -1.7 + interpolate(f, [0, btT], [0, 0.22], cl)                 // 3ª: tenta e quase não sobe
    : -3.3 + interpolate(f, [0, dur], [0, 1.35], suave);             // 1ª: o peso sobe devagar e firme
  const treme = igual && stall > 0.3 ? Math.sin(f * 1.6) * 0.04 * stall : 0;

  // ---- morreu: carro na ladeira ----------------------------------------
  const ALFA = 0.27;
  const tSob = e('b0', 6), tPara = e('b1', Math.round(dur * 0.5));
  const xCar = interpolate(f, [tSob, tPara], [-1.25, -0.1], {...cl, easing: Easing.out(Easing.quad)}) + (f > tPara ? -interpolate(f, [tPara, tPara + 30], [0, 0.22], cl) : 0);
  const yCar = Math.tan(ALFA) * xCar;
  const tremor = f > tPara - 14 ? Math.sin(f * 1.9) * 0.025 * Math.max(0, 1 - (f - tPara) / 24) : 0;
  if (fase === 'morreu') {
    cam = [interpolate(k, [0, 1], [-0.1, 0.25]), 0.45, interpolate(k, [0, 1], [10.6, 9.4])]; alvo = [-0.05, 0.3, 0];
    persPos = [1.15, 0.0, 1.4];
    pose = {'RightArm': [-2.5 + sh * 0.08, 0, -0.5], 'RightForeArm': [-0.9, 0, 0], 'LeftArm': [-2.5 + sh * 0.08, 0, 0.5], 'LeftForeArm': [-0.9, 0, 0]};
    baloes.push({txt: 'SEM FORÇA EXTRA', f0: e('b0', 6), w: new THREE.Vector3(-0.1, 1.9, 0.6), cor: 'a', tam: 0.95});
    baloes.push({txt: 'MOTOR APAGOU', f0: e('b1', tPara), w: new THREE.Vector3(-0.1, 1.5, 0.6), cor: 'v', tam: 1.0});
  }
  if (pers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (fase !== 'morreu' || !!carro);

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#f2e3c8 0%,#e8d2ab 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.55} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.6]} />
        <directionalLight position={[3, 8, 12]} intensity={2.2} color="#ffffff" />
        {gears && (
          <group>
            {/* painel de fundo + bancada */}
            <Caixa p={[0, 0.5, -0.8]} s={[9, 10, 0.2]} c="#efe0bf" />
            <Caixa p={[0, -3.55, 0.3]} s={[9, 0.3, 3]} c="#c79a62" />
            <Engrenagem R={Rs} N={Ns} cor="#ffcc33" rot={rotS} pos={[0, d, 0]} />
            <Engrenagem R={Rb} N={Nb} cor="#3d8bff" rot={rotB} pos={[0, 0, 0]} />
            {(fase === 'forca' || fase === 'terceira') && (
              <group>
                {/* tambor no eixo da engrenagem grande + corda + peso */}
                <mesh position={[0, 0, DEPTH / 2 + 0.25]} rotation={[Math.PI / 2 + 0, 0, 0]}><cylinderGeometry args={[drumR, drumR, 0.4, 24]} /><meshStandardMaterial color="#d9534f" roughness={0.6} /></mesh>
                <Caixa p={[drumR * Math.cos(-bigAng * 0 + 0) + 0.0, 0, DEPTH / 2 + 0.25]} s={[0.03, 0.03, 0.5]} c="#fff" />
                <Caixa p={[drumR + 0.02 + treme, crateTopo / 2, DEPTH / 2 + 0.25]} s={[0.05, Math.abs(crateTopo), 0.05]} c="#3a2a1a" />
                <group position={[drumR + 0.02 + treme, crateTopo, DEPTH / 2 + 0.25]}>
                  <Caixa p={[0, -0.45, 0]} s={[0.9, 0.9, 0.9]} c="#8a5a2b" />
                  <Caixa p={[0, -0.45, 0.455]} s={[0.92, 0.12, 0.02]} c="#3a2a1a" />
                  <Caixa p={[0, -0.45, 0.455]} s={[0.12, 0.92, 0.02]} c="#3a2a1a" />
                </group>
              </group>
            )}
            {pers && (
              <group position={persPos} rotation={[0, persPos[0] > 0 ? -0.35 : 0.35, 0]}>
                <primitive object={pers.cena} />
              </group>
            )}
          </group>
        )}
        {!gears && (
          <group>
            {/* céu e ladeira */}
            <mesh position={[0.3, -0.6, -0.2]} rotation={[0, 0, ALFA]}><boxGeometry args={[7, 0.5, 2.6]} /><meshStandardMaterial color="#6fbf4a" roughness={0.9} /></mesh>
            <Caixa p={[0.3, -2.6, -0.2]} s={[7.4, 3.2, 2.6]} c="#9a6b3a" r={[0, 0, ALFA]} />
            <Caixa p={[-3.0, -3.1, 0.3]} s={[4, 0.3, 3]} c="#6fbf4a" />
            {carro && (
              <group position={[xCar + tremor, yCar - 0.45 + 0.14, 0.15]} rotation={[0, 0, ALFA]}>
                <group rotation={[0, -Math.PI / 2, 0]}><primitive object={carro} /></group>
              </group>
            )}
            {f > tPara - 2 && Array.from({length: 6}, (_, i) => {
              const t = (f - tPara - i * 5) / 40;
              if (t < 0 || t > 1) return null;
              const base = xCar - 0.9;
              return (
                <mesh key={i} position={[base - t * 0.5 - i * 0.05, yCar - 0.15 + t * 1.4, 0.6]}>
                  <sphereGeometry args={[0.15 + t * 0.3, 14, 14]} />
                  <meshStandardMaterial color="#555" transparent opacity={0.6 * (1 - t)} roughness={1} />
                </mesh>
              );
            })}
            {pers && (
              <group position={persPos} rotation={[0, -0.5, 0]}>
                <primitive object={pers.cena} />
              </group>
            )}
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
