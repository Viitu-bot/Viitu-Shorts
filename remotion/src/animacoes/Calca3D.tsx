import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Baloes, Balao} from './Baloes';

// vd039 (MODO AUTOMÁTICO) — por que a motosserra para na calça de proteção. 2 fases SEGUIDAS no mesmo mundo, câmera independente:
//  forro (b0 «forro», b1 «pinhão»): o lenhador (personagem do canal) com a motosserra real junto da perna; a câmera voa até a LUPA
//          (corte da calça ampliado): a corrente morde o tecido de fora, puxa as fibras do forro, elas enrolam no pinhão e a corrente PARA.
//  suja  (b0 «óleo», b1 «grudam»): a mesma lupa com óleo; as fibras escurecem e GRUDAM no forro, a corrente passa direto; a câmera recua
//          até o lenhador, que reage (mãos na cabeça).
// 1 unidade = 1 m. Lenhador na origem, de frente para +z. Lupa em LX (ampliada, só para ver o mecanismo).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const ALT = 1.3;
const LX = 1.5, LY = 1.1, LZ = 0.2;                 // centro da lupa
const SPX = -0.95;                                   // pinhão (local da lupa)
const LARANJA = '#e8742a';

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// calça de proteção (laranja, 2 pernas) + capacete e luvas; o personagem do canal
const vestirCalca = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.replace(/_/g, ' ').startsWith(n));
  const W = (n: string) => osso(n)!.getWorldPosition(new THREE.Vector3());
  const lar = new THREE.MeshStandardMaterial({color: LARANJA, roughness: 0.7});
  const liga = (de: string, ate: string, r: number, extra = 0) => {
    const a = W(de), b = W(ate);
    const len = a.distanceTo(b) * (1 + extra);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.95, len, 14), lar);
    m.position.copy(a.clone().add(b).multiplyScalar(0.5));
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
    prender(osso(de)!, m);
  };
  const r = pers.alt / 1.6;
  (['Left', 'Right'] as const).forEach((l) => {
    liga(`${l}UpLeg`, `${l}Leg `, 0.125 * r);
    liga(`${l}Leg `, `${l}Foot`, 0.1 * r);
  });
  const cap = new THREE.Mesh(new THREE.SphereGeometry(0.2 * r, 16, 12, 0, Math.PI * 2, 0, Math.PI * 0.55), new THREE.MeshStandardMaterial({color: '#ff8a1f', roughness: 0.5}));
  const cab = W('Head'); cap.position.copy(cab).add(new THREE.Vector3(0, 0.05 * r, 0));
  prender(osso('Head')!, cap);
};

const Arvore: React.FC<{x: number; z: number; s?: number}> = ({x, z, s = 1}) => (
  <group position={[x, 0, z]} scale={s}>
    <mesh position={[0, 1.6, 0]}><cylinderGeometry args={[0.16, 0.24, 3.2, 8]} /><meshStandardMaterial color="#5a4630" roughness={0.95} /></mesh>
    <mesh position={[0, 3.9, 0]}><coneGeometry args={[1.2, 3.2, 9]} /><meshStandardMaterial color="#2f5a34" roughness={0.9} /></mesh>
    <mesh position={[0, 5.4, 0]}><coneGeometry args={[0.9, 2.4, 9]} /><meshStandardMaterial color="#38683b" roughness={0.9} /></mesh>
  </group>
);

const Tronco: React.FC = () => (
  <group position={[-1.3, 0.24, 0.9]} rotation={[0, 0.5, Math.PI / 2]}>
    <mesh><cylinderGeometry args={[0.24, 0.24, 2.4, 14]} /><meshStandardMaterial color="#6b5238" roughness={0.95} /></mesh>
    <mesh position={[0, 1.205, 0]}><circleGeometry args={[0.24, 14]} /><meshStandardMaterial color="#d8b88a" roughness={0.9} /></mesh>
  </group>
);

// fibra: pontos ao longo do caminho (lupa, coordenadas locais). Cada fibra sai do forro, corre junto da barra até o pinhão e enrola nele.
const caminhoFibra = (i: number, n: number) => {
  const dy = (i / (n - 1) - 0.5) * 0.5, dz = ((i * 7) % n / n - 0.5) * 0.3;
  const pts: THREE.Vector3[] = [new THREE.Vector3(0.62, dy * 1.3, dz), new THREE.Vector3(0.1, dy * 0.45 + 0.07, dz * 0.6 + 0.08)];
  pts.push(new THREE.Vector3(SPX + 0.55, 0.06 + (i % 3) * 0.02, 0.1));
  for (let k = 0; k < 14; k++) {                         // voltas no pinhão
    const th = Math.PI * 0.8 + k * 0.55, rr = 0.3 + (i % 4) * 0.012 + k * 0.004;
    pts.push(new THREE.Vector3(SPX + Math.cos(th) * rr, Math.sin(th) * rr, 0.08 + (k % 5) * 0.03));
  }
  return new THREE.CatmullRomCurve3(pts);
};

const Fibras: React.FC<{p: number; cor: string; grudada: boolean}> = ({p, cor, grudada}) => {
  const N = 14;
  const curvas = useMemo(() => Array.from({length: N}, (_, i) => caminhoFibra(i, N)), []);
  const mat = useMemo(() => new THREE.MeshStandardMaterial({color: cor, roughness: 0.9}), [cor]);
  return (
    <>
      {curvas.map((c, i) => {
        // fibra grudada: só estica um pouco e volta (não sai do forro)
        const q = grudada ? 0.1 + 0.05 * Math.sin(p * 20 + i) : Math.min(1, Math.max(0, p * 1.15 - (i % 5) * 0.03));
        const seg = 22;
        const meshes: React.ReactNode[] = [];
        let ant = c.getPoint(0);
        for (let k = 1; k <= seg; k++) {
          const u = (k / seg) * q;
          const pt = c.getPoint(u);
          const d = pt.distanceTo(ant);
          if (d > 1e-4) {
            const m = new THREE.Matrix4().lookAt(pt, ant, new THREE.Vector3(0, 1, 0));
            const qq = new THREE.Quaternion().setFromRotationMatrix(m).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, 0)));
            meshes.push(
              <mesh key={k} position={pt.clone().add(ant).multiplyScalar(0.5)} quaternion={qq}><cylinderGeometry args={[0.012, 0.012, d * 1.15, 5]} /><primitive object={mat} attach="material" /></mesh>
            );
          }
          ant = pt;
        }
        return <group key={i}>{meshes}</group>;
      })}
    </>
  );
};

// a lupa: corte da calça (casca laranja + forro de fibras brancas), barra com corrente e pinhão
const Lupa: React.FC<{u: number; p: number; fibraCor: string; grudada: boolean; trava: number; tremor: number; oleo: number; f: number}> = ({u, p, fibraCor, grudada, trava, tremor, oleo, f}) => {
  const dentes = 26;
  const aco = <meshStandardMaterial color="#c9d0d6" metalness={0.85} roughness={0.28} />;
  const tx = Math.sin(f * 2.3) * tremor, ty = Math.cos(f * 2.9) * tremor;
  return (
    <group position={[LX + tx, LY + ty, LZ]} rotation={[0, 0, Math.PI / 2]}>
      {/* calça em corte: casca laranja por cima, forro, camada de dentro */}
      <mesh position={[0.62, 0, 0.0]}><boxGeometry args={[0.12, 0.8, 0.5]} /><meshStandardMaterial color="#8a919a" roughness={0.9} /></mesh>
      <mesh position={[0.72, 0, 0.0]}><boxGeometry args={[0.06, 0.8, 0.5]} /><meshStandardMaterial color={LARANJA} roughness={0.7} /></mesh>
      <mesh position={[0.66, 0, 0.26]}><boxGeometry args={[0.2, 0.8, 0.02]} /><meshStandardMaterial color={oleo > 0.3 ? '#3a2b1a' : '#f4f1ea'} roughness={1} /></mesh>
      {/* barra */}
      <mesh position={[-0.15, 0, 0]}><boxGeometry args={[1.35, 0.1, 0.09]} />{aco}</mesh>
      {/* corrente: dentes percorrendo a barra */}
      {Array.from({length: dentes}).map((_, i) => {
        const t = ((i / dentes + u) % 1);
        const topo = t < 0.5;
        const x = topo ? -0.82 + t * 2 * 1.4 : 0.58 - (t - 0.5) * 2 * 1.4;
        return <mesh key={i} position={[x, topo ? 0.062 : -0.062, 0]}><boxGeometry args={[0.035, 0.03, 0.12]} /><meshStandardMaterial color="#3a3f45" metalness={0.8} roughness={0.4} /></mesh>;
      })}
      {/* pinhão */}
      <group position={[SPX, 0, 0]} rotation={[0, 0, -u * 20 * (1 - trava)]}>
        <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.2, 0.2, 0.14, 20]} />{aco}</mesh>
        {Array.from({length: 8}).map((_, i) => (
          <mesh key={i} position={[Math.cos(i * Math.PI / 4) * 0.22, Math.sin(i * Math.PI / 4) * 0.22, 0]}><boxGeometry args={[0.07, 0.07, 0.14]} />{aco}</mesh>
        ))}
      </group>
      {/* caixa da serra */}
      <mesh position={[SPX - 0.35, 0, 0]}><boxGeometry args={[0.7, 0.62, 0.34]} /><meshStandardMaterial color="#e87a1e" roughness={0.5} /></mesh>
      <Fibras p={p} cor={fibraCor} grudada={grudada} />
      {oleo > 0.01 && Array.from({length: 7}).map((_, i) => {
        const x = 1.0 - ((oleo * 2.4 + i * 0.37) % 1) * 0.55;
        return <mesh key={i} position={[x, (i % 4 - 1.5) * 0.12, 0.3]} scale={[1.6, 1, 1]}><sphereGeometry args={[0.035, 10, 8]} /><meshStandardMaterial color="#17120d" roughness={0.2} metalness={0.3} /></mesh>;
      })}
    </group>
  );
};

export const Calca3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff']);
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const serra = useModelo('serra.glb');
  const calca = useMemo(() => { if (pers) { vestirCalca(pers); return true; } return false; }, [pers]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number) => interpolate(f, [a, b], [0, 1], suave);
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
  const mix = (a: THREE.Vector3, b: THREE.Vector3, t: number) => a.clone().lerp(b, t);
  const baloes: Balao[] = [];
  const P0 = V(0, 0.55, 0.15);                       // perna do lenhador
  const L0 = V(LX, LY, LZ);                          // lupa
  let cam = V(3, 2, 5), alvo = V(0, 0.6, 0);
  let pose: Record<string, [number, number, number]> = {'LeftArm': [-0.4, 0, 0.3], 'RightArm': [-0.4, 0, -0.3]};
  let hop = 0, u = 0, p = 0, trava = 0, tremor = 0, oleo = 0, grudada = false, fibraCor = '#f4f1ea';

  if (fase === 'modelo') {
    cam = V(eventos.cx ?? 3, eventos.cy ?? 1.2, eventos.cz ?? 4); alvo = V(eventos.ax ?? 1.3, eventos.ay ?? 0.8, eventos.az ?? 0);
    p = (eventos.p ?? 50) / 100; trava = (eventos.trava ?? 0) / 100; u = f * 0.02; oleo = (eventos.oleo ?? 0) / 100; grudada = !!eventos.grudada;
    if (grudada) fibraCor = '#2a1f14';
  }

  if (fase === 'forro') {
    const b0 = e('b0', 25), b1 = e('b1', 85);
    cam = mix(mix(V(0.9, 1.0, 5.6), V(1.2, 1.05, 4.2), T(0, dur * 0.35)), mix(V(LX - 0.45, LY + 0.45, LZ + 3.1), V(LX + 0.3, LY - 0.35, LZ + 2.1), T(dur * 0.5, dur)), T(dur * 0.3, dur * 0.6));
    alvo = mix(mix(V(0.9, 0.8, 0.2), V(1.3, 0.9, 0.2), T(0, dur * 0.4)), mix(V(LX, LY + 0.35, LZ), V(LX, LY - 0.6, LZ), T(dur * 0.55, dur)), T(dur * 0.3, dur * 0.65));
    const ini = e('i0', 8);
    p = interpolate(f, [ini + 6, b1 + 6], [0, 1], cl);
    const parada = b1 + 10;
    u = Math.min(f, parada) * 0.05;
    trava = interpolate(f, [parada - 2, parada + 5], [0, 1], cl);
    tremor = f >= parada - 4 && f < parada + 10 ? 0.02 * Math.max(0, 1 - (f - parada) / 10) : 0;
    baloes.push({txt: 'FORRO DE FIBRAS', f0: b0, f1: b1 - 2, s: [0.5, 0.2], cor: 'a', tam: 0.8});
    baloes.push({txt: 'ENROLA NO PINHÃO', f0: b1, w: V(LX, LY - 0.45, LZ), cor: 'v', tam: 0.8});
    pose = {'LeftArm': [-0.9, 0, 0.2], 'RightArm': [-0.9, 0, -0.2], 'LeftForeArm': [-0.5, 0, 0], 'RightForeArm': [-0.5, 0, 0]};
  }

  if (fase === 'suja') {
    const b0 = e('b0', 15), b1 = e('b1', 70);
    grudada = true; fibraCor = '#2a1f14';
    oleo = interpolate(f, [b0, b1 + 20], [0.15, 0.9], cl);
    p = 0.3 + 0.1 * Math.sin(f * 0.3);
    u = f * 0.05;                                    // a corrente NÃO para
    cam = mix(mix(V(LX - 0.3, LY + 0.5, LZ + 2.0), V(LX + 0.2, LY + 0.2, LZ + 3.0), T(0, dur * 0.4)), V(0.85, 1.0, 4.8), T(dur * 0.4, dur));
    alvo = mix(V(LX, LY + 0.45, LZ), V(0.8, 0.75, 0.2), T(dur * 0.4, dur));
    baloes.push({txt: 'ÓLEO', f0: b0, f1: b1 - 2, w: V(LX, LY + 1.0, LZ), cor: 'a', tam: 0.9});
    baloes.push({txt: 'FIBRA GRUDA', f0: b1, w: V(LX, LY - 0.3, LZ), cor: 'v', tam: 0.8});
    baloes.push({txt: 'EITA!', f0: b1 + 14, f1: b1 + 50, s: [0.3, 0.42], cor: 'a', tam: 0.9});
    const reage = interpolate(f, [b1 + 10, b1 + 22], [0, 1], cl);
    hop = reage > 0.9 ? Math.abs(Math.sin((f - b1 - 22) * 0.4)) * 0.22 : 0;
    pose = {'LeftArm': [-0.9 - 1.8 * reage, 0, 0.4], 'RightArm': [-0.9 - 1.8 * reage, 0, -0.4], 'LeftForeArm': [-0.5 + 0.2 * reage, 0, 0], 'RightForeArm': [-0.5 + 0.2 * reage, 0, 0]};
  }

  if (pers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 6000);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const pp = v.clone().project(c);
    return [pp.x * 0.5 + 0.5, -pp.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && calca && !!serra;
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];
  const g = tex.grass_path_2_diff; if (g) g.repeat.set(60, 60);
  // a motosserra real: maior eixo = comprimento, na altura da coxa, de frente para a perna
  const serraObj = useMemo(() => {
    if (!serra) return null;
    const c = serra.clone(true);
    const t = serra.userData.tamanho as THREE.Vector3;
    const L = Math.max(t.x, t.y, t.z);
    c.scale.setScalar(0.75 / L);
    return c;
  }, [serra]);
  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.05, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo />
        <hemisphereLight args={['#eaf2fb', '#6c7a55', 0.8]} />
        <directionalLight position={[20, 40, 25]} intensity={2.4} color="#fff4e2" />
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[800, 800]} /><meshStandardMaterial map={g} color="#8fa070" roughness={1} /></mesh>
        {[[-6, -4, 1.1], [-3, -9, 1.3], [5, -8, 1.2], [8, -3, 1], [-8, 2, 1.1], [10, 4, 1.3], [0, -12, 1.4], [-11, -8, 1.2]].map(([x, z, s], i) => <Arvore key={i} x={x} z={z} s={s} />)}
        <Tronco />
        {pers && <group position={[0, ALT / 2 + hop, 0]} rotation={[0, 0.1, 0]}><primitive object={pers.cena} /></group>}
        {serraObj && <group position={[0.5, 0.42 + Math.sin(f * 0.8) * 0.004 * (1 - trava), 0.3]} rotation={[0, Math.PI / 2 + 0.15, 0]}><primitive object={serraObj} /></group>}
        <Lupa u={u} p={p} fibraCor={fibraCor} grudada={grudada} trava={trava} tremor={tremor} oleo={oleo} f={f} />
        {(fase === 'forro' && f > e('b1', 85) + 8) && <mesh position={[LX, LY + SPX, LZ + 0.2]}><torusGeometry args={[0.3, 0.02, 10, 40]} /><meshBasicMaterial color={VERM} /></mesh>}
        {(fase === 'suja' && f > e('b0', 15) + 4) && <mesh position={[LX, LY + 0.66, LZ + 0.3]}><torusGeometry args={[0.2, 0.025, 10, 40]} /><meshBasicMaterial color={VERM} /></mesh>}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
