import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd035 (MODO AUTOMÁTICO) — o caça que bebe combustível em pleno voo. Bloco 3D contínuo de 3 fases:
//  encaixe   (b0 «encaixou», b1 «segundo»): a lança do KC-135 desce e encaixa no bocal das costas do F-16; o PILOTO é o
//            personagem do canal (capacete branco com VIITU SHORTS); o combustível passa; balão "TANQUE DE CARRO EM 1 s".
//  vacilo    (b0 «vacilar», b1 «batem»): o caça avança demais, a ponta da lança raspa e bate no canopi — faísca e tremida.
//  palomares (b0 «batida», b1 «bombas», b2 «Espanha»): 1966 — o B-52 sobe por trás, bate no tanque, bola de fogo; 4 bombas
//            caem (2 de paraquedas) e a câmera desce com elas até a costa da Espanha.
// Modelos REAIS (Sketchfab, CC BY 4.0): KC-135R (MirzaArrafiERV_45), B-52 (bohmerang), F-16 (iedalton). 1 unidade = 1 m.
// Voo para −z (nariz em −z). Eventos = quadro DENTRO da cena.

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// capacete de piloto branco com viseira escura; a assinatura entra na frente da cúpula
const vestirPiloto = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const branco = new THREE.MeshStandardMaterial({color: '#f2f3f5', roughness: 0.3, metalness: 0.1});
  const visor = new THREE.MeshStandardMaterial({color: '#1d2430', roughness: 0.15, metalness: 0.6});
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, 1.38), branco);
  cup.scale.set(0.54 * f, 0.44 * f, 0.56 * f); cup.position.copy(P(0, 0.98, -0.03)); prender(osso('Head_05'), cup);
  const vis = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 10, Math.PI / 2 - 0.9, 1.8, 1.08, 0.3), visor);
  vis.scale.set(0.55 * f, 0.45 * f, 0.57 * f); vis.position.copy(P(0, 0.98, -0.03)); prender(osso('Head_05'), vis);
  const assinar = (tex: THREE.Texture) => {
    const fx = faixaCapacete(tex, cup.scale.clone(), new THREE.Vector3(), 0.55, 1.02, 2.0);
    cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);
    return fx;
  };
  return {assinar};
};

// modelo normalizado: comprimento (eixo z depois de girar) em metros, nariz para −z
const usarAviao = (cena: THREE.Group | null, comp: number, ry: number, rx = 0) => useMemo(() => {
  if (!cena) return null;
  const c = cena.clone(true);
  c.traverse((o) => {
    const m = o as THREE.Mesh;
    if (m.isMesh) {
      const mat = (m.material as THREE.MeshStandardMaterial).clone();
      m.material = mat; m.frustumCulled = false;
      const c = mat.color;                     // canopi laranja/bege do modelo vira VIDRO (o piloto aparece dentro)
      if (c && c.r > 0.55 && c.g > 0.35 && c.g < 0.8 && c.b < 0.6 && c.r - c.b > 0.2) {
        mat.color = new THREE.Color('#9fc4e6'); mat.transparent = true; mat.opacity = 0.32; mat.metalness = 0.3; mat.roughness = 0.05; mat.depthWrite = false; mat.map = null;
      }
    }
  });
  const g = new THREE.Group();
  const giro = new THREE.Group(); giro.rotation.set(rx, ry, 0); giro.add(c); g.add(giro);
  g.updateMatrixWorld(true);
  const caixa = new THREE.Box3().setFromObject(g);
  const t = caixa.getSize(new THREE.Vector3());
  const esc = comp / t.z;
  g.scale.setScalar(esc);
  g.updateMatrixWorld(true);
  const cx = new THREE.Box3().setFromObject(g);
  const pai = new THREE.Group(); pai.add(g);
  g.position.sub(cx.getCenter(new THREE.Vector3()));
  return {obj: pai, tam: cx.getSize(new THREE.Vector3())};
}, [cena]);

// ponto da superfície de cima do modelo (raio de cima para baixo) — para achar bocal/cabine
const topoEm = (obj: THREE.Object3D | null, x: number, z: number, def: number) => {
  if (!obj) return def;
  obj.updateMatrixWorld(true);
  const h = new THREE.Raycaster(new THREE.Vector3(x, 200, z), new THREE.Vector3(0, -1, 0)).intersectObject(obj, true)[0];
  return h ? h.point.y : def;
};
const baixoEm = (obj: THREE.Object3D | null, x: number, z: number, def: number) => {
  if (!obj) return def;
  obj.updateMatrixWorld(true);
  const h = new THREE.Raycaster(new THREE.Vector3(x, -200, z), new THREE.Vector3(0, 1, 0)).intersectObject(obj, true)[0];
  return h ? h.point.y : def;
};

const Lanca: React.FC<{raiz: THREE.Vector3; ponta: THREE.Vector3; fluxo: number; f: number}> = ({raiz, ponta, fluxo, f}) => {
  const v = ponta.clone().sub(raiz), L = v.length();
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.clone().normalize());
  const meio = raiz.clone().add(v.clone().multiplyScalar(0.5));
  const asa = raiz.clone().add(v.clone().multiplyScalar(0.72));
  return (
    <group>
      <mesh position={meio} quaternion={q}><cylinderGeometry args={[0.28, 0.42, L, 16]} /><meshStandardMaterial color="#a9b0b7" metalness={0.75} roughness={0.3} /></mesh>
      {/* asinhas (ruddervators) em V */}
      <group position={asa} quaternion={q}>
        {[1, -1].map((s) => (
          <mesh key={s} position={[s * 1.25, 0, 0]} rotation={[0, 0, s * 0.55]}><boxGeometry args={[2.6, 0.9, 0.08]} /><meshStandardMaterial color="#8e959c" metalness={0.6} roughness={0.35} /></mesh>
        ))}
      </group>
      {/* bico telescópico */}
      <mesh position={ponta.clone().add(v.clone().normalize().multiplyScalar(-0.6))} quaternion={q}><cylinderGeometry args={[0.13, 0.18, 1.3, 12]} /><meshStandardMaterial color="#4f565d" metalness={0.85} roughness={0.25} /></mesh>
      {fluxo > 0.01 && Array.from({length: 12}, (_, i) => {
        const t = (f * 0.07 + i / 12) % 1;
        return (
          <mesh key={i} position={raiz.clone().add(v.clone().multiplyScalar(t))} quaternion={q}>
            <cylinderGeometry args={[0.47, 0.47, 0.22, 14]} />
            <meshBasicMaterial color="#ffb547" transparent opacity={0.7 * fluxo} blending={THREE.AdditiveBlending} depthWrite={false} />
          </mesh>
        );
      })}
    </group>
  );
};

const Bomba: React.FC<{p: THREE.Vector3; rot: number; para: number}> = ({p, rot, para}) => (
  <group position={p}>
    <group rotation={[rot, 0, 0]}>
      <mesh rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.32, 0.32, 3.6, 14]} /><meshStandardMaterial color="#5b6168" metalness={0.5} roughness={0.45} /></mesh>
      <mesh position={[0, 0, -1.9]}><sphereGeometry args={[0.32, 14, 10]} /><meshStandardMaterial color="#5b6168" metalness={0.5} roughness={0.45} /></mesh>
      {[0, 1, 2, 3].map((i) => (
        <mesh key={i} position={[0, 0, 1.75]} rotation={[0, 0, (i * Math.PI) / 2]}><boxGeometry args={[1.1, 0.05, 0.6]} /><meshStandardMaterial color="#3f444a" /></mesh>
      ))}
    </group>
    {para > 0.01 && (
      <group position={[0, 2.2 + 4 * para, 0]} scale={para}>
        <mesh><sphereGeometry args={[3.2, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2.3]} /><meshStandardMaterial color="#f2f2ee" side={THREE.DoubleSide} roughness={0.9} /></mesh>
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const a = (i / 6) * Math.PI * 2, b = new THREE.Vector3(Math.cos(a) * 2.6, 0.9, Math.sin(a) * 2.6), c = new THREE.Vector3(0, -4.2, 0);
          const v = c.clone().sub(b);
          return <mesh key={i} position={b.clone().add(v.clone().multiplyScalar(0.5))} quaternion={new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), v.clone().normalize())}><cylinderGeometry args={[0.02, 0.02, v.length(), 4]} /><meshBasicMaterial color="#cfcfcf" /></mesh>;
        })}
      </group>
    )}
  </group>
);

export const CacaTanque3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'coast_sand_01_diff']);
  const pal = fase === 'palomares';
  const kcM = useModelo('kc135.glb');
  const f16M = useModelo(pal ? '' : 'f16.glb');
  const b52M = useModelo(pal ? 'b52.glb' : '');
  const pers = usePersonagem(pal ? '' : 'pers_chibi.glb', 1.0, true, 'padrao');
  const roupa = useMemo(() => (pers ? vestirPiloto(pers) : null), [pers]);
  const ass = useAssinatura();
  useMemo(() => (roupa && ass ? roupa.assinar(ass) : null), [roupa, ass]);

  // orientação dos modelos (conferida em stills — fase 'teste')
  const kc = usarAviao(kcM, 41.5, Math.PI);
  const f16 = usarAviao(f16M, 15.0, eventos.f16ry !== undefined ? eventos.f16ry / 100 : Math.PI / 2);
  const b52 = usarAviao(b52M, 48.5, (eventos.b52ry ?? 0) / 100);

  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number, ease = true) => (b <= a ? (f >= a ? 1 : 0) : interpolate(f, [a, b], [0, 1], ease ? suave : cl));
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const baloes: Balao[] = [];
  const bal = Math.sin(f * 0.09) * 0.18;

  // TANQUE na origem; raiz da lança embaixo da cauda; lança aponta para trás e para baixo (~30°)
  const zCauda = kc ? kc.tam.z / 2 - 4.5 : 16;
  const yBarr = kc ? baixoEm(kc.obj, 0, zCauda, -2) : -2;
  const raiz = new THREE.Vector3(0, yBarr + 0.3 + bal, zCauda);
  const LL = 13.5;

  // CAÇA: bocal ~4 m atrás do nariz, em cima; o piloto fica na cabine ~2,6 m atrás do nariz
  const zBoc = f16 ? -f16.tam.z / 2 + 7.0 : -0.5;
  const yBoc = f16 ? topoEm(f16.obj, 0, zBoc, 1) : 1;
  const zCab = f16 ? -f16.tam.z / 2 + 5.0 : -2.5;
  const yCab = f16 ? topoEm(f16.obj, 0, zCab, 0.27) - 0.6 : -0.3;

  let pF = new THREE.Vector3(0, -9, 26);           // centro do caça no mundo
  let ponta = raiz.clone().add(new THREE.Vector3(0, -Math.sin(0.52) * LL, Math.cos(0.52) * LL));
  let fluxo = 0, faisca = 0, treme = 0, rotF = 0;
  let cam = new THREE.Vector3(14, -6, 40), alvo = new THREE.Vector3(0, -6, 20);
  let pose: Record<string, [number, number, number]> = {'RightArm': [-0.9, 0, 0.5], 'LeftArm': [-0.9, 0, -0.5], 'RightForeArm': [-0.6, 0, 0], 'LeftForeArm': [-0.6, 0, 0]};
  let cabRy = 0, cabRx = 0;

  // ponta da lança "presa" no bocal do caça
  const noBocal = (p: THREE.Vector3) => p.clone().add(new THREE.Vector3(0, yBoc + 0.15, zBoc));

  if (fase === 'encaixe' || fase === 'teste') {
    // o caça já está na posição; a lança desce e encaixa (b0); combustível passa; câmera abre do close do piloto
    const b0 = e('b0', 10), b1 = e('b1', 58);
    pF = new THREE.Vector3(0, raiz.y - Math.sin(0.52) * LL - yBoc - 0.15 + bal * 0.5, raiz.z + Math.cos(0.52) * LL - zBoc);
    const alvoP = noBocal(pF);
    const solto = alvoP.clone().add(new THREE.Vector3(0, 2.4, 1.2));
    const d = T(0, b0);
    ponta = solto.clone().lerp(alvoP, d);
    fluxo = T(b0 + 4, b0 + 14, false);
    // piloto olha pra cima quando a lança chega e depois faz joinha
    cabRx = -0.35 * T(0, b0) + 0.3 * T(b0 + 6, b0 + 18);
    const joia = T(b1 - 10, b1 + 4);
    pose = {'RightArm': [-0.9 - 1.5 * joia, 0, 0.5 + 0.2 * joia], 'RightForeArm': [-0.6 - 0.8 * joia, 0, 0], 'LeftArm': [-0.9, 0, -0.5], 'LeftForeArm': [-0.6, 0, 0]};
    const pc = new THREE.Vector3(0, pF.y + yCab + 0.9, pF.z + zCab);
    const pb = alvoP;
    // de perto do capacete (3/4 da frente) até um plano que mostra a lança e a barriga do tanque
    cam = new THREE.Vector3(interpolate(k, [0, 1], [3.2, 9.5]), interpolate(k, [0, 1], [pc.y + 1.2, pc.y + 3.2]), interpolate(k, [0, 1], [pc.z - 4.0, pc.z - 10]));
    alvo = new THREE.Vector3(0, interpolate(k, [0, 1], [pc.y + 0.3, pb.y + 2.6]), interpolate(k, [0, 1], [pc.z + 0.8, pb.z - 1]));
    baloes.push({txt: 'ENCAIXOU', f0: b0 + 2, f1: b1 - 6, w: alvoP.clone().add(new THREE.Vector3(1.4, 0.8, 0)), cor: 'g', tam: 1.1});
    baloes.push({txt: 'TANQUE DE CARRO EM 1 s', f0: b1 - 4, s: [0.5, 0.2], cor: 'a', tam: 1.0});
    if (fase === 'teste') {
      cam = new THREE.Vector3((eventos.cx ?? 3000) / 100, (eventos.cy ?? 0) / 100, (eventos.cz ?? 3000) / 100);
      alvo = new THREE.Vector3(0, (eventos.ay ?? -500) / 100, (eventos.az ?? 1500) / 100);
    }
  } else if (fase === 'vacilo') {
    // plano 3/4 de baixo: o caça avança demais (b0) e o nariz/canopi sobe na lança (b1): faísca, tremida, solta
    const b0 = e('b0', 47), b1 = e('b1', 75);
    const base = new THREE.Vector3(0, raiz.y - Math.sin(0.52) * LL - yBoc - 0.15, raiz.z + Math.cos(0.52) * LL - zBoc);
    const av = T(b0 - 6, b1 + 2);
    pF = base.clone().add(new THREE.Vector3(0, 1.9 * av + bal * 0.5, -5.2 * av));
    rotF = 0.08 * av;
    // a ponta escorrega do bocal e bate em cima do canopi
    const fixo = noBocal(base);
    const naCab = new THREE.Vector3(0, pF.y + yCab + 1.25, pF.z + zCab + 0.4);
    ponta = fixo.clone().lerp(naCab, T(b0, b1, false));
    fluxo = 1 - T(b0 - 4, b0 + 4, false);
    faisca = T(b1 - 1, b1 + 1, false) * (1 - T(b1 + 6, b1 + 16, false));
    treme = faisca;
    pose = {'RightArm': [-2.6, 0, 0.6], 'LeftArm': [-2.6, 0, -0.6], 'RightForeArm': [-1.4, 0, 0], 'LeftForeArm': [-1.4, 0, 0]};
    pose = Object.fromEntries(Object.entries(pose).map(([n, v]) => [n, v.map((x) => x * T(b1 - 6, b1)) as [number, number, number]])) as typeof pose;
    cabRx = -0.4 * T(b0, b1);
    cam = new THREE.Vector3(interpolate(k, [0, 1], [-16, -12]), interpolate(k, [0, 1], [-14, -10]), interpolate(k, [0, 1], [14, 10]));
    alvo = new THREE.Vector3(0, raiz.y - 7, raiz.z + 9);
    baloes.push({txt: 'PERTO DEMAIS!', f0: b0, f1: b1 + 4, w: pF.clone().add(new THREE.Vector3(0, 3, -6)), cor: 'v', tam: 1.1});
  }

  // ---- PALOMARES 1966
  let pB = new THREE.Vector3(0, -30, 70), rotB = 0, rolB = 0, fogo = 0, kcVis = true, bombas: {p: THREE.Vector3; rot: number; para: number}[] = [];
  let costa = 0;
  if (pal) {
    const b0 = e('b0', 37), b1 = e('b1', 80), b2 = e('b2', 108);
    const ch = T(0, b0, false);
    // o B-52 sobe por trás e por baixo até a cauda bater na barriga do tanque
    pB = new THREE.Vector3(0, interpolate(ch, [0, 1], [-34, -8.5]), interpolate(ch, [0, 1], [72, 18]));
    const dep = T(b0, dur, false);
    pB = pB.add(new THREE.Vector3(0, -dep * dep * 160, dep * 10));
    rotB = -0.55 * T(b0, b0 + 40); rolB = 0.5 * T(b0, b0 + 50);
    fogo = f >= b0 ? T(b0, b0 + 10, false) : 0;
    kcVis = f < b0 + 4;
    // 4 bombas soltam do B-52 e caem; 2 abrem paraquedas
    const solta = b1 + 2;
    if (f >= solta) {
      const t = (f - solta) / fps;
      const p0 = new THREE.Vector3(0, interpolate(1, [0, 1], [-8.5, -8.5]) - 160 * ((solta - b0) / (dur - b0)) ** 2 - 4, 18 + 10 * ((solta - b0) / (dur - b0)));
      bombas = [0, 1, 2, 3].map((i) => {
        const comPara = i % 2 === 0;
        const g = comPara ? 25 : 27;
        return {p: p0.clone().add(new THREE.Vector3((i - 1.5) * 4.5 + Math.sin(t * 2 + i) * 0.5, -0.5 * g * t * t * 6, i * 3)), rot: comPara ? 0.4 + (Math.PI / 2 - 0.4) * T(solta + 8, solta + 24) : 0.4 + t * 0.6, para: comPara ? T(solta + 8, solta + 20) : 0};
      });
    }
    costa = T(b1 - 4, b2 + 4);
    // câmera: plano lateral largo → acompanha as bombas descendo até ver a costa
    const yb = bombas.length ? (bombas[0].p.y + bombas[2].p.y) / 2 - 2 : pB.y;     // segue as de paraquedas (mais lentas); as outras passam por baixo
    cam = new THREE.Vector3(interpolate(costa, [0, 1], [-120, -58]), interpolate(costa, [0, 1], [-6, yb + 10]), interpolate(costa, [0, 1], [10, 30]));
    alvo = new THREE.Vector3(0, interpolate(costa, [0, 1], [-10, yb - 9]), interpolate(costa, [0, 1], [20, 26]));
    treme = T(b0, b0 + 2, false) * (1 - T(b0 + 8, b0 + 22, false));
    baloes.push({txt: '1966', f0: 2, f1: b0 + 6, s: [0.5, 0.17], cor: 'a', tam: 1.3});
    baloes.push({txt: '4 BOMBAS ATÔMICAS', f0: b1 + 4, f1: b2, s: [0.5, 0.18], cor: 'v', tam: 1.0});
    baloes.push({txt: 'ESPANHA', f0: b2, s: [0.5, 0.18], cor: 'a', tam: 1.3});
  }

  if (treme > 0) { cam = cam.clone().add(new THREE.Vector3(Math.sin(f * 2.3) * 0.9 * treme, Math.cos(f * 3.1) * 0.7 * treme, 0)); }
  if (pers) posar(pers, {...pose, 'Head 05': [cabRx, cabRy, 0]});

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.1, 6000);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!kc && (pal ? !!b52 : !!f16 && !!pers && !!ass);
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];

  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.1, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo />
        <hemisphereLight args={['#eaf2fb', '#8f9aa5', 0.8]} />
        <directionalLight position={[60, 120, -40]} intensity={2.6} color="#fff6e8" />
        <fog attach="fog" args={['#c9dcec', 400, 4200]} />
        {kc && kcVis && <group position={[0, bal, 0]}><primitive object={kc.obj} /></group>}
        {!pal && <Lanca raiz={raiz} ponta={ponta} fluxo={fluxo} f={f} />}
        {!pal && f16 && (
          <group position={pF} rotation={[rotF, 0, 0]}>
            <primitive object={f16.obj} />
            {pers && (
              <group position={[0, yCab, zCab]} rotation={[0, Math.PI, 0]}>
                <primitive object={pers.cena} />
              </group>
            )}
            {/* anel vermelho no bocal (o detalhe que a voz cita) */}
            {fase === 'encaixe' && (
              <mesh position={[0, yBoc + 0.08, zBoc]} rotation={[Math.PI / 2, 0, 0]}>
                <torusGeometry args={[0.75, 0.09, 10, 32]} /><meshBasicMaterial color={VERM} />
              </mesh>
            )}
          </group>
        )}
        {faisca > 0.01 && Array.from({length: 22}, (_, i) => {
          const a = random(`fa${i}`) * Math.PI * 2, r = (0.5 + random(`fr${i}`) * 2.5) * faisca;
          return <mesh key={i} position={ponta.clone().add(new THREE.Vector3(Math.cos(a) * r, Math.abs(Math.sin(a)) * r * 0.6, Math.sin(a) * r))}><sphereGeometry args={[0.09, 6, 6]} /><meshBasicMaterial color="#ffd36b" /></mesh>;
        })}
        {pal && b52 && (
          <group position={pB} rotation={[rotB, 0, rolB]}><primitive object={b52.obj} /></group>
        )}
        {/* fumaça saindo do B-52 depois da batida */}
        {pal && fogo > 0 && Array.from({length: 26}, (_, i) => {
          const atr = i * 2;
          const tq = Math.max(0, f - atr - e('b0', 37));
          if (tq <= 0) return null;
          const p = pB.clone().add(new THREE.Vector3(random(`sx${i}`) * 4 - 2, atr * 1.6, atr * 1.1));
          return <mesh key={i} position={p} scale={2 + i * 0.35}><sphereGeometry args={[1, 10, 8]} /><meshStandardMaterial color="#3a3836" transparent opacity={0.55} depthWrite={false} /></mesh>;
        })}
        {/* bola de fogo do tanque + pedaços */}
        {pal && fogo > 0 && (
          <group position={[0, -2, 12]}>
            {Array.from({length: 14}, (_, i) => {
              const d = new THREE.Vector3(random(`bx${i}`) - 0.5, random(`by${i}`) - 0.4, random(`bz${i}`) - 0.5).normalize().multiplyScalar(4 + 16 * fogo * random(`br${i}`));
              const s = (4 + 9 * random(`bs${i}`)) * Math.min(1, fogo * 1.6) * (1.2 - 0.5 * fogo);
              return <mesh key={i} position={d} scale={s}><sphereGeometry args={[1, 14, 10]} /><meshBasicMaterial color={i % 3 === 0 ? '#fff1a8' : i % 3 === 1 ? '#ff9a2e' : '#ff5a1f'} transparent opacity={0.9 - 0.45 * T(e('b0', 37) + 10, dur, false)} depthWrite={false} /></mesh>;
            })}
            {Array.from({length: 16}, (_, i) => {
              const tq = Math.max(0, f - e('b0', 37)) / fps;
              const v = new THREE.Vector3(random(`dx${i}`) - 0.5, random(`dy${i}`) * 0.6, random(`dz${i}`) - 0.5).multiplyScalar(28);
              const p = v.clone().multiplyScalar(tq).add(new THREE.Vector3(0, -0.5 * 30 * tq * tq, 0));
              return <mesh key={`d${i}`} position={p} rotation={[tq * 4 + i, tq * 3, 0]}><boxGeometry args={[1.6 + random(`ds${i}`) * 2.5, 0.25, 1.1]} /><meshStandardMaterial color="#9aa2aa" metalness={0.6} roughness={0.4} /></mesh>;
            })}
          </group>
        )}
        {bombas.map((b, i) => <Bomba key={i} p={b.p} rot={b.rot} para={b.para} />)}
        {/* costa da Espanha lá embaixo: mar + areia */}
        {pal && (
          <group position={[0, -900, 0]}>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -9900]}><planeGeometry args={[30000, 20000]} /><meshStandardMaterial color="#14466b" roughness={0.4} metalness={0.1} /></mesh>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.3, 112]}><planeGeometry args={[30000, 26]} /><meshBasicMaterial color="#eef6f8" /></mesh>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.5, 10125]}><planeGeometry args={[30000, 20000]} /><meshStandardMaterial map={tex.coast_sand_01_diff} color="#e8d6a6" roughness={0.95} /></mesh>
          </group>
        )}
      </ThreeCanvas>
      {pal && fogo > 0 && fogo < 1 && <div style={{position: 'absolute', inset: 0, background: '#fff', opacity: 0.85 * (1 - fogo)}} />}
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
