import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Baloes, Balao} from './Baloes';

// vd038 (MODO AUTOMÁTICO) — por que o eletricista não leva choque no fio. 3 fases seguidas, câmera independente SEMPRE em movimento:
//  chega  (b0 «sorte», b1 «física»): o cesto isolado no braço do caminhão, o personagem do canal (traje de metal) na altura da rede.
//          Câmera sobe do chão, pelo braço, até o cesto.
//  traje  (b0 «traje», b1 «cinta»): close no traje de malha de metal; a cinta (cabo) liga o traje ao fio — anel vermelho no grampo.
//  corrente (b0 «mesma», b1 «traje»): o corpo e o fio na MESMA voltagem; a corrente (faíscas azuis) passa pelo traje e volta ao fio.
// 1 unidade = 1 m. Fio em y = WY, poste em x = 0, fios correm ao longo de z.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const ALT = 1.3;                                   // altura do personagem
const WY = 6.15;                                   // altura dos fios
const FIOX = 1.1;                                  // fio do lado do cesto
const BX = 2.35, BZ = 0.9;                          // cesto (x, z)
const BYF = 5.5;                                   // centro do cesto
const TX = BX + 3.1, TZ = BZ + 1.4;                // caminhão
const PIV = new THREE.Vector3(TX, 2.0, TZ - 0.3);   // pé do braço

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// traje de malha de metal: cilindros prateados entre os ossos + capuz e luvas
const vestirTraje = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.replace(/_/g, ' ').startsWith(n));
  const W = (n: string) => osso(n)!.getWorldPosition(new THREE.Vector3());
  const prata = new THREE.MeshStandardMaterial({color: '#c4cbd3', metalness: 0.9, roughness: 0.3});
  const liga = (de: string, ate: string, r: number, extra = 0) => {
    const a = W(de), b = W(ate);
    const len = a.distanceTo(b) * (1 + extra);
    const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r * 0.92, len, 14), prata);
    m.position.copy(a.clone().add(b).multiplyScalar(0.5));
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
    prender(osso(de)!, m);
  };
  const r = pers.alt / 1.6;
  liga('Hips', 'Spine1', 0.24 * r, 0.25);
  liga('Spine1', 'Neck', 0.22 * r, 0.1);
  (['Left', 'Right'] as const).forEach((l) => {
    liga(`${l}Arm`, `${l}ForeArm`, 0.085 * r);
    liga(`${l}ForeArm`, `${l}Hand`, 0.075 * r);
    liga(`${l}UpLeg`, `${l}Leg `, 0.115 * r);
    liga(`${l}Leg `, `${l}Foot`, 0.09 * r);
    const luva = new THREE.Mesh(new THREE.SphereGeometry(0.1 * r, 14, 10), prata);
    luva.position.copy(W(`${l}Hand`)); prender(osso(`${l}Hand`)!, luva);
  });
};

const Cesto: React.FC<{x: number; y: number; z: number}> = ({x, y, z}) => {
  const lar = '#ff7a1a';
  const m = <meshStandardMaterial color={lar} roughness={0.55} />;
  return (
    <group position={[x, y, z]}>
      <mesh position={[0, -0.55, 0]}><boxGeometry args={[1.6, 0.1, 1.6]} />{m}</mesh>
      <mesh position={[0, -0.2, 0.8]}><boxGeometry args={[1.6, 0.55, 0.06]} />{m}</mesh>
      <mesh position={[0, -0.2, -0.8]}><boxGeometry args={[1.6, 0.55, 0.06]} />{m}</mesh>
      <mesh position={[0.8, -0.2, 0]}><boxGeometry args={[0.06, 0.55, 1.6]} />{m}</mesh>
      <mesh position={[-0.8, -0.2, 0]}><boxGeometry args={[0.06, 0.55, 1.6]} />{m}</mesh>
    </group>
  );
};

const Caminhao: React.FC<{x: number; z: number}> = ({x, z}) => (
  <group position={[x, 0, z]}>
    <mesh position={[0, 0.95, 0]}><boxGeometry args={[2.4, 0.5, 6.6]} /><meshStandardMaterial color="#f2f2f0" roughness={0.5} /></mesh>
    <mesh position={[0, 1.55, 0.2]}><boxGeometry args={[2.2, 0.9, 4.2]} /><meshStandardMaterial color="#ff7a1a" roughness={0.55} /></mesh>
    <mesh position={[0, 1.65, 3.0]}><boxGeometry args={[2.3, 1.5, 1.6]} /><meshStandardMaterial color="#f2f2f0" roughness={0.5} /></mesh>
    <mesh position={[0, 2.1, 3.45]}><boxGeometry args={[2.0, 0.55, 0.7]} /><meshStandardMaterial color="#6d8aa3" roughness={0.2} metalness={0.4} /></mesh>
    <mesh position={[0, 2.1, -0.3]}><cylinderGeometry args={[0.55, 0.65, 0.35, 16]} /><meshStandardMaterial color="#333" roughness={0.6} /></mesh>
    {[[-1.2, -2.3], [1.2, -2.3], [-1.2, 2.2], [1.2, 2.2]].map(([wx, wz], i) => (
      <mesh key={i} position={[wx, 0.55, wz]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.55, 0.55, 0.38, 20]} /><meshStandardMaterial color="#222" roughness={0.9} /></mesh>
    ))}
  </group>
);

const Fio: React.FC<{x: number; y: number; z0: number; z1: number; r?: number}> = ({x, y, z0, z1, r = 0.035}) => (
  <mesh position={[x, y, (z0 + z1) / 2]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[r, r, Math.abs(z1 - z0), 8]} /><meshStandardMaterial color="#2b2d30" metalness={0.6} roughness={0.4} /></mesh>
);

const Poste: React.FC<{z: number}> = ({z}) => (
  <group position={[0, 0, z]}>
    <mesh position={[0, 5.6, 0]}><cylinderGeometry args={[0.16, 0.22, 11.2, 10]} /><meshStandardMaterial color="#5e4a37" roughness={0.9} /></mesh>
    <mesh position={[0, WY - 0.45, 0]}><boxGeometry args={[3.4, 0.14, 0.14]} /><meshStandardMaterial color="#6b5744" roughness={0.9} /></mesh>
    {[-FIOX, 0, FIOX].map((x, i) => (
      <mesh key={i} position={[x, WY - 0.25, 0]}><cylinderGeometry args={[0.07, 0.1, 0.4, 10]} /><meshStandardMaterial color="#9fb5c4" roughness={0.3} metalness={0.2} /></mesh>
    ))}
  </group>
);

export const Linha3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff']);
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const traje = useMemo(() => { if (pers) { vestirTraje(pers); return true; } return false; }, [pers]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number) => interpolate(f, [a, b], [0, 1], suave);
  const kl = interpolate(f, [0, dur], [0, 1], cl);
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
  const mix = (a: THREE.Vector3, b: THREE.Vector3, t: number) => a.clone().lerp(b, t);
  const ts = f / fps;
  const baloes: Balao[] = [];
  let cam = V(4, 3, 8), alvo = V(1, 8, 0);
  let yb = BYF;                                    // altura do cesto agora
  let pose: Record<string, [number, number, number]> = {};
  let extra: React.ReactNode = null;
  const maoY = () => yb + 0.55;
  const peito = () => V(BX, yb + 0.35, BZ);

  if (fase === 'modelo') {
    cam = V(eventos.cx ?? 14, eventos.cy ?? 6, eventos.cz ?? 14); alvo = V(eventos.ax ?? 5, eventos.ay ?? 3, eventos.az ?? 2);
  }

  if (fase === 'chega') {
    const b0 = e('b0', 10), b1 = e('b1', 56);
    cam = mix(mix(V(TX + 4.5, 1.0, TZ + 5.5), V(TX + 2.5, 3.6, TZ + 3.4), T(0, dur * 0.5)), V(BX + 2.2, BYF + 1.0, BZ + 3.6), T(dur * 0.4, dur));
    alvo = mix(V(TX - 0.6, 2.0, TZ - 0.8), V(BX - 0.4, BYF + 0.6, BZ), T(0, dur * 0.9));
    pose = {'LeftArm': [-0.5, 0, 0.5], 'RightArm': [-0.5, 0, -0.5], 'LeftForeArm': [-0.5, 0, 0], 'RightForeArm': [-0.5, 0, 0]};
    baloes.push({txt: 'NEM SORTE, NEM CORAGEM', f0: b0, f1: b1 - 2, w: V(BX, yb + 1.9, BZ), cor: 'a', tam: 0.8});
    baloes.push({txt: 'É FÍSICA', f0: b1, w: V(BX, yb + 1.9, BZ), cor: 'v'});
  }

  if (fase === 'traje') {
    const b0 = e('b0', 12), b1 = e('b1', 52);
    cam = mix(mix(V(BX + 2.8, BYF + 1.5, BZ + 3.4), V(BX + 0.6, BYF + 1.2, BZ + 2.8), T(0, dur * 0.55)), V(BX - 0.9, BYF + 1.3, BZ + 2.4), T(dur * 0.4, dur));
    alvo = mix(V(BX, BYF + 0.45, BZ), V(FIOX + 0.4, BYF + 0.8, BZ), T(0, dur));
    pose = {'LeftArm': [-1.15, 0, 0.1], 'RightArm': [-1.25, 0, -0.1], 'LeftForeArm': [-0.4, 0, 0], 'RightForeArm': [-0.4, 0, 0]};
    const an = interpolate(f, [b1, b1 + 10], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    baloes.push({txt: 'TRAJE DE METAL', f0: b0, f1: b1 - 2, w: V(BX, BYF + 1.7, BZ), cor: 'a'});
    baloes.push({txt: 'CINTA LIGA AO FIO', f0: b1, w: V(FIOX + 0.2, WY + 0.5, BZ), cor: 'v', tam: 0.8});
    extra = <>
      <CaboLigado de={V(BX - 0.2, BYF + 0.5, BZ + 0.1)} ate={V(FIOX, WY, BZ + 0.1)} />
      {an > 0.01 && <mesh position={[FIOX, WY, BZ + 0.1]} rotation={[0, 0, Math.PI / 2]} scale={an}><torusGeometry args={[0.16, 0.03, 10, 28]} /><meshBasicMaterial color={VERM} /></mesh>}
    </>;
  }

  if (fase === 'corrente') {
    const b0 = e('b0', 12), b1 = e('b1', 50);
    cam = mix(mix(V(BX + 3.6, BYF + 2.0, BZ + 4.4), V(BX + 1.2, BYF + 1.4, BZ + 2.9), T(0, dur * 0.6)), V(BX - 0.6, BYF + 1.6, BZ + 3.0), T(dur * 0.5, dur));
    alvo = mix(V(BX - 0.3, BYF + 0.55, BZ), V(FIOX + 0.5, BYF + 0.8, BZ), T(0, dur));
    pose = {'LeftArm': [-1.15, 0, 0.1], 'RightArm': [-1.25, 0, -0.1], 'LeftForeArm': [-0.4, 0, 0], 'RightForeArm': [-0.4, 0, 0]};
    baloes.push({txt: 'MESMA VOLTAGEM', f0: b0, f1: b1 - 2, w: V(BX, BYF + 1.8, BZ), cor: 'a'});
    baloes.push({txt: 'CORRENTE PELO TRAJE', f0: b1, w: V(BX - 0.4, BYF + 1.2, BZ), cor: 'v', tam: 0.8});
    const caminho = [V(FIOX, WY, BZ - 2.4), V(FIOX, WY, BZ + 0.1), V(BX - 0.2, BYF + 0.5, BZ + 0.1), V(BX - 0.35, BYF + 1.0, BZ + 0.25), V(BX - 0.55, BYF + 1.15, BZ - 0.15), V(FIOX, WY - 0.05, BZ - 0.1), V(FIOX, WY, BZ - 2.4)];
    extra = <>
      <CaboLigado de={V(BX - 0.2, BYF + 0.5, BZ + 0.1)} ate={V(FIOX, WY, BZ + 0.1)} />
      <Faiscas caminho={caminho} t={ts} />
    </>;
  }

  if (fase === 'cta') {
    cam = V(0.55 + T(0, dur) * 0.2, BYF - 0.3 + T(0, dur) * 0.2, BZ + 6.0 - T(0, dur) * 2.0);
    alvo = V(BX - 0.2, BYF + 0.35, BZ);
    const ac = Math.sin(ts * 7) * 0.25;
    pose = {'LeftArm': [-0.5, 0, 0.5], 'RightArm': [-2.7 + ac, 0, -0.3], 'LeftForeArm': [-0.5, 0, 0], 'RightForeArm': [-0.3, 0, 0]};
  }

  if (pers) posar(pers, pose);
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
  const pronta = pronto && !!pers && traje;
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];
  const g = tex.grass_path_2_diff; if (g) g.repeat.set(70, 70);
  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.05, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo />
        <hemisphereLight args={['#eaf2fb', '#6c7a55', 0.7]} />
        <directionalLight position={[30, 60, 20]} intensity={2.4} color="#fff4e2" />
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[1200, 1200]} /><meshStandardMaterial map={g} color="#8fa070" roughness={1} /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[3.5, 0.02, 0]}><planeGeometry args={[9, 400]} /><meshStandardMaterial color="#6f6a63" roughness={1} /></mesh>
        <Poste z={-16} /><Poste z={18} /><Poste z={-46} /><Poste z={50} />
        {[-FIOX, 0, FIOX].map((x, i) => <Fio key={i} x={x} y={WY} z0={-60} z1={60} />)}
        <Caminhao x={TX} z={TZ} />
        {(() => {
          const A = PIV, B = V(BX + 0.45, BYF - 0.62, BZ);
          const mid = A.clone().add(B).multiplyScalar(0.5), len = A.distanceTo(B);
          const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize());
          return <>
            <mesh position={mid} quaternion={q}><cylinderGeometry args={[0.16, 0.16, len, 14]} /><meshStandardMaterial color="#f2f2f0" roughness={0.45} /></mesh>
            <mesh position={mid} quaternion={q}><cylinderGeometry args={[0.175, 0.175, len * 0.12, 14]} /><meshStandardMaterial color="#ff7a1a" roughness={0.5} /></mesh>
            <Cesto x={BX} y={BYF} z={BZ} />
          </>;
        })()}
        {pers && <group position={[BX, BYF - 0.35 + ALT / 2, BZ]} rotation={[0, -Math.PI / 2, 0]}><primitive object={pers.cena} /></group>}
        {extra}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};

const CaboLigado: React.FC<{de: THREE.Vector3; ate: THREE.Vector3}> = ({de, ate}) => {
  const geo = useMemo(() => {
    const mid = de.clone().add(ate).multiplyScalar(0.5).add(new THREE.Vector3(0.1, -0.25, 0.35));
    return new THREE.TubeGeometry(new THREE.CatmullRomCurve3([de, mid, ate]), 24, 0.03, 8);
  }, [de.x, de.y, de.z, ate.x, ate.y, ate.z]);
  return <mesh geometry={geo}><meshStandardMaterial color="#ffb21f" roughness={0.5} /></mesh>;
};

const Faiscas: React.FC<{caminho: THREE.Vector3[]; t: number}> = ({caminho, t}) => {
  const curva = useMemo(() => new THREE.CatmullRomCurve3(caminho, false, 'catmullrom', 0.3), [caminho.map((p) => p.toArray().join()).join('|')]);
  return (
    <>
      {Array.from({length: 14}).map((_, i) => {
        const u = (t * 0.45 + i / 14) % 1;
        const p = curva.getPoint(u);
        return <mesh key={i} position={p}><sphereGeometry args={[0.045, 10, 8]} /><meshBasicMaterial color="#5ec8ff" /></mesh>;
      })}
    </>
  );
};
