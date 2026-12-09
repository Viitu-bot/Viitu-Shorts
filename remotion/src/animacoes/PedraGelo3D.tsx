import React, {useMemo} from 'react';
import * as THREE from 'three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd040 — a pedra de mais de 100 toneladas arrastada 70 km (Pequim, 1557). 3 fases SEGUIDAS no mesmo mundo, câmera independente:
//  chao      (b0 «chão», b1 «quinhentos»): estrada de terra seca; a pedra enorme no trenó e a multidão do canal (28 caras) esticando
//            as cordas; a câmera RECUA do rosto dos caras até mostrar a fila inteira e a pedra lá atrás (escala).
//  gelo      (b0 «gelo», b1 «molhar»): a estrada vira GELO (cresce da pedra pra frente); câmera passa pelo poço e MERGULHA no detalhe:
//            o cara joga água no gelo, na frente do trenó (círculo vermelho na água).
//  cinquenta (b0 «escorrega», b1 «cinquenta»): gelo molhado; só 12 caras puxando e a pedra DESLIZANDO; a câmera acompanha de frente
//            e o cara do canal faz joinha («moleza»).
// 1 unidade = 1 m. O comboio anda para +z (para a câmera). Pedra em z=0; os caras ficam à frente (z = 3,9 …), de frente para +z.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const ALT = 1.3;
const S = 1.35;                                   // escala da pedra + trenó (mais imponente que o cara)
const COLUNAS = [-1.8, -0.6, 0.6, 1.8];      // x das 4 colunas de puxadores
const CORDAS = [-1.2, 0, 1.2];                    // x das 3 cordas
const Z0 = 5.3, DZ = 1.5;                        // primeira fileira e espaçamento
const NMAX = 28;

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// roupa de inverno do personagem do canal: gorro azul-marinho com borda de pelo e a ASSINATURA, cachecol vermelho
const vestirInverno = (pers: Pers, ass: THREE.Texture) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (cor: string, rug = 0.7) => new THREE.MeshStandardMaterial({color: cor, roughness: rug});
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), mat('#223555', 0.8));
  cup.scale.set(0.47 * f, 0.33 * f, 0.49 * f); cup.position.copy(P(0, 1.06, -0.03)); prender(osso('Head_05'), cup);
  const pelo = new THREE.Mesh(new THREE.TorusGeometry(0.45 * f, 0.045 * f, 10, 36), mat('#ece7dc', 0.95));
  pelo.rotation.set(Math.PI / 2, 0, 0); pelo.position.copy(P(0, 1.06, -0.03)); pelo.scale.set(1.02, 1.1, 1); prender(osso('Head_05'), pelo);
  const fx = faixaCapacete(ass, cup.scale.clone(), new THREE.Vector3());
  cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);
  const cach = new THREE.Mesh(new THREE.TorusGeometry(0.2 * f, 0.045 * f, 10, 26), mat('#c8322a', 0.85));
  cach.rotation.set(Math.PI / 2, 0, 0); cach.position.copy(P(0, 0.4, 0.0)); prender(osso('Head_05'), cach);
};

// 28 caras = o original + clones (esqueleto próprio, mesma roupa e assinatura)
const useMultidao = (pers: Pers | null, ass: THREE.Texture | null) => useMemo(() => {
  if (!pers || !ass) return null;
  vestirInverno(pers, ass);
  pers.ossos.forEach((b) => b.quaternion.copy(pers.base.get(b)!));
  pers.cena.updateMatrixWorld(true);
  return Array.from({length: NMAX}, () => {
    const cena = cloneEsqueleto(pers.cena) as THREE.Group;
    const ossos: THREE.Bone[] = [];
    cena.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
    return {cena, ossos, base: new Map(ossos.map((b) => [b, b.quaternion.clone()])), alt: pers.alt} as Pers;
  });
}, [pers, ass]);

// pose de puxar a corda (força) ou de andar à vontade
const puxar = (f: number, i: number, forca: number, vel: number): Pose => {
  const s = Math.sin(f * vel + i * 1.9);
  return {
    'Spine1': [0.12 + 0.32 * forca, 0, 0],
    'LeftUpLeg': [s * (0.55 - 0.3 * forca), 0, 0], 'RightUpLeg': [-s * (0.55 - 0.3 * forca), 0, 0],
    'LeftLeg': [Math.max(0, -s) * 0.5, 0, 0], 'RightLeg': [Math.max(0, s) * 0.5, 0, 0],
    'LeftArm': [-0.5 - 0.35 * forca, 0, 0.18], 'RightArm': [-0.5 - 0.35 * forca, 0, -0.18],
    'LeftForeArm': [-0.45, 0, 0], 'RightForeArm': [-0.45, 0, 0],
  };
};

const Homem: React.FC<{p: Pers; x: number; z: number; ry?: number; y?: number}> = ({p, x, z, ry = 0, y = 0}) => (
  <group position={[x, ALT / 2 + y, z]} rotation={[0, ry, 0]}><primitive object={p.cena} /></group>
);

// pedra enorme: caixa com vértices deslocados (irregular, de pedreira)
const Pedra: React.FC = () => {
  const geo = useMemo(() => {
    const g = new THREE.BoxGeometry(2.7, 2.3, 5.2, 8, 6, 14);
    const pos = g.getAttribute('position') as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
      const n = Math.sin(x * 3.1 + y * 2.3) * Math.cos(z * 1.9 + x * 1.3) * 0.1 + Math.sin(y * 5.1 + z * 2.2) * 0.04;
      const bx = Math.abs(x) / 1.35, by = Math.abs(y) / 1.15, bz = Math.abs(z) / 2.6;
      const canto = Math.max(0, bx * by * bz - 0.55) * 0.5;                 // arredonda os cantos
      pos.setXYZ(i, x * (1 - canto * 0.5) + n, y * (1 - canto * 0.5) + n * 0.8, z * (1 - canto * 0.5) + n);
    }
    g.computeVertexNormals();
    return g;
  }, []);
  return (
    <group>
      <mesh geometry={geo}><meshStandardMaterial color="#b8b09f" roughness={0.95} flatShading /></mesh>
      <mesh position={[0, 1.08, 0]} scale={[0.86, 0.1, 0.9]}><boxGeometry args={[2.7, 0.3, 5.2]} /><meshStandardMaterial color="#a39b89" roughness={1} flatShading /></mesh>
    </group>
  );
};

// trenó de madeira (2 patins + tábuas) e as 3 cordas até a última fileira
const Treno: React.FC<{linhas: number; zm: number}> = ({linhas, zm}) => {
  const mad = <meshStandardMaterial color="#6b4a2b" roughness={0.9} />;
  const zf = zm + Z0 + (linhas - 1) * DZ + 0.4;
  return (
    <group>
      <group scale={S}>
        <mesh position={[0, 0.13, 0]}><boxGeometry args={[3.0, 0.16, 5.8]} />{mad}</mesh>
        {[-1.2, 1.2].map((x) => <mesh key={x} position={[x, 0.05, 0.1]}><boxGeometry args={[0.24, 0.1, 6.4]} />{mad}</mesh>)}
        {[-2.2, -0.7, 0.8, 2.3].map((z) => <mesh key={z} position={[0, 0.25, z]}><boxGeometry args={[3.1, 0.07, 0.22]} />{mad}</mesh>)}
        <mesh position={[0, 1.36, 0]}><Pedra /></mesh>
      </group>
      {CORDAS.map((x) => {
        const z0 = 2.9 * S, z1 = zf;
        return <mesh key={x} position={[x, 0.62, (z0 + z1) / 2]}><boxGeometry args={[0.06, 0.06, z1 - z0]} /><meshStandardMaterial color="#8a6a3d" roughness={1} /></mesh>;
      })}
    </group>
  );
};

const Arvore: React.FC<{x: number; z: number; s?: number}> = ({x, z, s = 1}) => (
  <group position={[x, 0, z]} scale={s}>
    <mesh position={[0, 0.8, 0]}><cylinderGeometry args={[0.14, 0.2, 1.6, 8]} /><meshStandardMaterial color="#4e3b28" roughness={0.95} /></mesh>
    {[[2.1, 1.35], [3.2, 1.0], [4.2, 0.7]].map(([y, r], i) => (
      <group key={i} position={[0, y, 0]}>
        <mesh><coneGeometry args={[r, 1.6, 9]} /><meshStandardMaterial color="#2c4d37" roughness={0.9} /></mesh>
        <mesh position={[0, 0.18, 0]}><coneGeometry args={[r * 0.8, 1.25, 9]} /><meshStandardMaterial color="#f1f6fb" roughness={0.95} /></mesh>
      </group>
    ))}
  </group>
);

const Montanha: React.FC<{x: number; z: number; h: number; r: number}> = ({x, z, h, r}) => (
  <group position={[x, 0, z]}>
    <mesh position={[0, h / 2, 0]}><coneGeometry args={[r, h, 7]} /><meshStandardMaterial color="#8c9bb0" roughness={1} flatShading /></mesh>
    <mesh position={[0, h * 0.78, 0]}><coneGeometry args={[r * 0.42, h * 0.45, 7]} /><meshStandardMaterial color="#f4f8fc" roughness={1} flatShading /></mesh>
  </group>
);

// poço de pedra com telhadinho de madeira, balde e água escura
const Poco: React.FC<{x: number; z: number; ry?: number}> = ({x, z, ry = 0}) => (
  <group position={[x, 0, z]} rotation={[0, ry, 0]}>
    <mesh position={[0, 0.45, 0]}><cylinderGeometry args={[0.8, 0.88, 0.9, 16]} /><meshStandardMaterial color="#9a9486" roughness={0.95} /></mesh>
    <mesh position={[0, 0.91, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[0.62, 18]} /><meshStandardMaterial color="#1c3a52" roughness={0.1} metalness={0.2} /></mesh>
    {[-0.75, 0.75].map((dx) => <mesh key={dx} position={[dx, 1.35, 0]}><boxGeometry args={[0.1, 1.0, 0.1]} /><meshStandardMaterial color="#6b4a2b" roughness={0.9} /></mesh>)}
    <mesh position={[0, 1.88, 0]} rotation={[0, 0, 0]}><boxGeometry args={[1.9, 0.09, 0.14]} /><meshStandardMaterial color="#6b4a2b" roughness={0.9} /></mesh>
    <mesh position={[0, 1.55, 0]}><boxGeometry args={[0.025, 0.65, 0.025]} /><meshStandardMaterial color="#8a6a3d" roughness={1} /></mesh>
    <mesh position={[0, 1.2, 0]}><cylinderGeometry args={[0.17, 0.14, 0.24, 12]} /><meshStandardMaterial color="#7a5a35" roughness={0.9} /></mesh>
  </group>
);

// balde de madeira (inclina ao despejar)
const Balde: React.FC<{inclina: number}> = ({inclina}) => (
  <group rotation={[0, 0, inclina]}>
    <mesh><cylinderGeometry args={[0.2, 0.15, 0.3, 14]} /><meshStandardMaterial color="#7a5a35" roughness={0.9} /></mesh>
    <mesh position={[0, 0.14, 0]} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.2, 0.015, 8, 20]} /><meshStandardMaterial color="#3a3a3a" roughness={0.6} /></mesh>
  </group>
);

const Aro: React.FC<{pos: THREE.Vector3; cam: THREE.Vector3; r: number}> = ({pos, cam, r}) => {
  const q = useMemo(() => new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(pos, cam, new THREE.Vector3(0, 1, 0))), [pos.x, pos.y, pos.z, cam.x, cam.y, cam.z]);
  return <mesh position={pos} quaternion={q}><torusGeometry args={[r, r * 0.07, 10, 48]} /><meshBasicMaterial color={VERM} /></mesh>;
};

export const PedraGelo3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'brown_mud_02_diff']);
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const ass = useAssinatura();
  const gente = useMultidao(pers, ass);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number) => interpolate(f, [a, b], [0, 1], suave);
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
  const mix = (a: THREE.Vector3, b: THREE.Vector3, t: number) => a.clone().lerp(b, t);
  const baloes: Balao[] = [];

  let cam = V(3, 2, 12), alvo = V(0, 1, 3);
  let oz = 0;                                  // deslocamento do comboio (para +z)
  let linhas = 7, forca = 1, vel = 0.22, tremor = 0;
  let gelo = 0, molhado = 0, estradaMolhada = 0;   // comprimento do gelo (0..1), poça (m), gelo todo molhado (0/1)
  let heroi: {x: number; z: number; ry: number; pose: Pose; y: number} | null = null;
  let balde: {pos: THREE.Vector3; inclina: number} | null = null;
  let gotas: THREE.Vector3[] = [];
  let aro: {pos: THREE.Vector3; r: number} | null = null;
  const sx = 1;
  const zm = fase === 'gelo' ? 4.5 : 0;               // no gelo os caras ficam mais longe (o cara da água fica na frente do trenó)

  if (fase === 'chao') {
    const b0 = e('b0', 4), b1 = e('b1', 43);
    linhas = 7; forca = 1; vel = 0.16;
    oz = 0.5 * T(0, dur);
    tremor = Math.sin(f * 1.9) * 0.025;
    cam = mix(V(1.1, 1.2, Z0 + 7 * DZ + 3.4), V(4.2, 2.6, 27.5), T(0, dur - 2));
    alvo = mix(V(0.0, 1.05, Z0 + 7 * DZ), V(0.0, 1.9, 5.5), T(0, dur - 2));
    heroi = {x: 0, z: Z0 + 7 * DZ, ry: 0, pose: puxar(f, 99, 1, vel), y: 0};
    baloes.push({txt: 'CHÃO SECO', f0: b0, f1: b1 - 2, s: [0.5, 0.17], cor: 'a', tam: 1});
    baloes.push({txt: 'MUITO ATRITO', f0: b1, s: [0.5, 0.17], cor: 'v', tam: 1});
  }

  if (fase === 'gelo') {
    const b0 = e('b0', 38), b1 = e('b1', 70);
    linhas = 3; forca = 0.2; vel = 0.05;
    gelo = interpolate(f, [b0 - 2, b0 + 22], [0, 1], cl);
    molhado = interpolate(f, [b1 + 8, b1 + 46], [0, 1.4], cl);
    // 0–b0: geral alto olhando a estrada de terra; depois passa pelo poço; no fim mergulha na água
    const A = mix(V(5.6, 3.8, 22.0), V(4.4, 1.8, 8.2), T(0, b0 + 14));
    const Aa = mix(V(0, 0.6, 6.5), V(1.2, 0.9, 6.5), T(0, b0 + 14));
    const B = mix(A, V(-3.2, 1.0, 8.2), T(b0 + 14, dur - 6));
    const Bb = mix(Aa, V(1.4, 0.6, 5.9), T(b0 + 14, dur - 6));
    cam = B; alvo = Bb;
    // o cara joga água: de pé à frente do trenó, de frente para o trenó (olhando −x)
    const inc = interpolate(f, [b1 - 8, b1 + 6], [0, 1.9], cl);
    heroi = {x: 2.3, z: 6.0, ry: -Math.PI / 2, y: 0, pose: {
      'Spine1': [0.18, 0, 0], 'LeftArm': [-0.9, 0, 0.35], 'RightArm': [-1.0, 0, -0.1], 'LeftForeArm': [-0.9, 0, 0], 'RightForeArm': [-0.9, 0, 0]}};
    balde = {pos: V(1.55, 0.6 + 0.04 * Math.sin(f * 0.4), 5.8), inclina: inc};
    const t0 = b1 + 4;
    for (let k = 0; k < 16; k++) {
      const t = (f - (t0 + k * 2)) / 14;
      if (t > 0 && t < 1) gotas.push(V(1.35 - 1.0 * t, 0.7 * (1 - t * t) + 0.03, 5.8 + 0.03 * Math.sin(k)));
    }
    if (f > b1 + 6) aro = {pos: V(0.35, 0.2, 5.7), r: 0.6};
    baloes.push({txt: 'ESTRADA DE GELO', f0: b0, f1: b0 + 30, s: [0.5, 0.17], cor: 'a', tam: 0.85});
    baloes.push({txt: 'POÇO', f0: 54, f1: 84, w: V(-4.8, 2.3, 4.5), cor: 'a', tam: 0.9});
    baloes.push({txt: 'ÁGUA!', f0: b1, w: V(0.35, 0.9, 5.7), cor: 'v', tam: 1});
  }

  if (fase === 'cinquenta') {
    const b0 = e('b0', 28), b1 = e('b1', 60);
    linhas = 3; forca = 0.1;
    estradaMolhada = 1; gelo = 1;
    oz = interpolate(f, [0, b0, dur], [0, 1.0, 17], {...cl, easing: Easing.inOut(Easing.quad)});
    vel = 0.12 + 0.012 * (oz - interpolate(f - 1, [0, b0, dur], [0, 1.0, 17], cl)) * 12;
    cam = V(4.8 - 9.6 * T(0, dur), 2.0 + 1.0 * T(0, dur), oz + 19.5 - 2.0 * T(0, dur));
    alvo = V(0.0, 1.2, oz + 7.0);
    const joinha = interpolate(f, [b1, b1 + 12], [0, 1], cl);
    heroi = {x: 0, z: Z0 + 3 * DZ, ry: 0, y: 0, pose: {
      ...puxar(f, 7, 0.05, 0.3),
      'RightArm': [-0.5 - 1.5 * joinha, 0, -0.18 - 0.35 * joinha], 'RightForeArm': [-0.45 - 0.9 * joinha, 0, 0],
    }};
    baloes.push({txt: 'ESCORREGA!', f0: b0, f1: b1 - 2, s: [0.5, 0.17], cor: 'g', tam: 1});
    baloes.push({txt: 'MOLEZA', f0: b1, w: V(0.1, 2.2, oz + Z0 + 3 * DZ), cor: 'a', tam: 1});
  }

  // poses de todos os caras desta cena
  const n = linhas * 4;
  if (gente) {
    for (let i = 0; i < n; i++) {
      const forcaI = fase === 'cinquenta' ? 0.1 : fase === 'chao' ? forca : 0.15;
      posar(gente[i], puxar(f, i, forcaI, vel));
    }
  }
  if (pers && heroi) posar(pers, heroi.pose);

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 6000);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const pp = v.clone().project(c);
    return [pp.x * 0.5 + 0.5, -pp.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && !!gente;
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];
  const terra = tex.brown_mud_02_diff; if (terra) terra.repeat.set(2, 30);
  const L = 90;                                        // comprimento da estrada (z de −40 a +50)
  const zIni = 2.6, zGelo = zIni + gelo * (50 - zIni);  // o gelo cresce da pedra para a frente
  // flocos de neve em volta da câmera (determinísticos)
  const flocos = Array.from({length: 46}, (_, i) => {
    const a = ((i * 37) % 100) / 100, b = ((i * 61) % 100) / 100, c = ((i * 83) % 100) / 100;
    return V(cam.x + (a - 0.5) * 12, cam.y + 5 - ((f * 0.045 + b * 1.0) % 1) * 10, cam.z - 2 - c * 14);
  });
  const corGelo = estradaMolhada ? '#5db8ec' : '#93cdee';
  const rugGelo = estradaMolhada ? 0.04 : 0.16;

  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.05, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1.05} />
        <hemisphereLight args={['#e9f2ff', '#a9bccf', 0.9]} />
        <directionalLight position={[18, 30, 22]} intensity={2.1} color="#fff6e8" />
        {/* neve */}
        <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[600, 600]} /><meshStandardMaterial color="#f0f5fb" roughness={1} /></mesh>
        {/* estrada: terra seca (sempre por baixo) e gelo que cresce por cima */}
        <mesh position={[0, 0.012, 5]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[4.4, L]} /><meshStandardMaterial map={terra} color="#b79f82" roughness={1} /></mesh>
        {gelo > 0 && <mesh position={[0, 0.025, (zIni + zGelo) / 2 - 20 + 20]} rotation={[-Math.PI / 2, 0, 0]} scale={[1, Math.max(0.0001, 1), 1]}>
          <planeGeometry args={[4.4, Math.max(0.01, zGelo - (-40))]} />
          <meshStandardMaterial color={corGelo} roughness={rugGelo} metalness={0.1} />
        </mesh>}
        {/* cenário: montanhas ao fundo, pinheiros com neve, poços ao lado da estrada */}
        {[[-90, -130, 30, 40], [-25, -150, 36, 46], [55, -140, 32, 42], [130, -60, 26, 36], [-130, -20, 24, 34], [130, 30, 22, 34], [-80, 110, 26, 36], [40, 140, 28, 38]].map(([x, z, hh, r], i) => <Montanha key={i} x={x} z={z} h={hh} r={r} />)}
        {[[-7.5, -20, 1.1], [8.5, -12, 1.2], [-9, -4, 1], [9.5, 2, 1.1], [-9, 12, 1.2], [10.5, 16, 1], [-10, 24, 1.3], [11, 30, 1.1], [-9.5, 38, 1.2], [12, 42, 1.3], [-9, -34, 1.2], [9, -28, 1.1], [-15, 6, 1.4], [16, -6, 1.3]].map(([x, z, s], i) => <Arvore key={i} x={x} z={z} s={s} />)}
        {fase === 'gelo' && <><Poco x={-4.8} z={4.5} ry={0.5} /><Poco x={5.0} z={16} ry={-0.4} /><Poco x={-5.0} z={26} ry={0.4} /></>}
        {fase === 'cinquenta' && [[-5.5, 12], [5.8, 20], [-6, 28], [5.5, 36], [-5.8, 44], [6, 6]].map(([x, z], i) => <Arvore key={'p' + i} x={x} z={z} s={0.9} />)}
        {/* comboio */}
        <group position={[tremor * sx, 0, oz]}>
          <Treno linhas={linhas + (fase === 'gelo' ? 0 : 1)} zm={zm} />
          {gente && Array.from({length: n}).map((_, i) => {
            const r = Math.floor(i / 4), c = i % 4;
            const bob = Math.abs(Math.sin(f * vel + i * 1.9)) * 0.03;
            return <Homem key={i} p={gente[i]} x={COLUNAS[c]} z={zm + Z0 + r * DZ} y={bob} />;
          })}
          {pers && heroi && <Homem p={pers} x={heroi.x} z={heroi.z} ry={heroi.ry} y={heroi.y} />}
          {balde && <group position={balde.pos.toArray() as [number, number, number]}><Balde inclina={balde.inclina} /></group>}
        </group>
        {/* água jogada: gotas, poça molhada e círculo vermelho */}
        {gotas.map((g, i) => <mesh key={i} position={g.toArray() as [number, number, number]}><sphereGeometry args={[0.05, 8, 6]} /><meshStandardMaterial color="#9bd8ff" roughness={0.1} /></mesh>)}
        {molhado > 0.01 && <mesh position={[0.35, 0.035, 5.7]} rotation={[-Math.PI / 2, 0, 0]} scale={[molhado, molhado, 1]}><circleGeometry args={[1, 40]} /><meshStandardMaterial color="#4fb2ea" roughness={0.03} metalness={0.15} /></mesh>}
        {aro && <Aro pos={aro.pos} cam={cam} r={aro.r} />}
        {/* neve caindo */}
        {flocos.map((p, i) => <mesh key={i} position={p.toArray() as [number, number, number]}><sphereGeometry args={[0.03, 5, 4]} /><meshBasicMaterial color="#ffffff" /></mesh>)}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
