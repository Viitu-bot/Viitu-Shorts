import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import {Ambiente, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd048 — Trégua de Natal de 1914. Mapa: projetos/vd048_tregua_natal/direcao.md
// Tudo de brinquedo feito em código, à noite: duas trincheiras de sacos de areia frente a frente (inglesa em z = 0,
// alemã em z = -D), arame farpado, crateras na terra de ninguém, árvores de Natal com velas em cima da alemã.
// O personagem do canal é o soldado inglês (roupa 'soldado'); os alemães são bonequinhos de capacete com ponta.
// Fases (uma por cena 3D; o corte interno é o evento c2):
//   trincheiras · a câmera sobe de trás do parapeito inglês até o alto: as duas trincheiras e a régua vermelha (b0)
//   velas       · a trincheira alemã de perto: as velas acendem nas árvores (b0), eles cantam, notas sobem (b1: balão)
//   sai         · A notas voltando do lado inglês, ele canta · B (c2) ele sobe o saco de areia de mãos pra cima
//                 e entra na terra de ninguém (b1: balão SEM ARMA!)
//   pose        · teste de pose (eventos ax/ay/az em centésimos)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const D = 12;            // distância entre as trincheiras (brinquedo)
const MURO = 0.7;        // altura do parapeito de sacos

const Cam: React.FC<{pos: THREE.Vector3; alvo: THREE.Vector3; fov: number}> = ({pos, alvo, fov}) => {
  const {camera} = useThree();
  const c = camera as THREE.PerspectiveCamera;
  c.position.copy(pos); c.up.set(0, 1, 0); c.lookAt(alvo);
  if (c.fov !== fov) { c.fov = fov; c.updateProjectionMatrix(); }
  return null;
};

// parapeito: 3 fileiras de sacos (achatados) ao longo de x, centrado em z
const fazMuro = (z: number, mat: THREE.Material, semente: string) => {
  const n = 34, fil = 3;
  const geo = new THREE.SphereGeometry(0.5, 12, 8);
  const inst = new THREE.InstancedMesh(geo, mat, n * fil);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(), p = new THREE.Vector3();
  let i = 0;
  for (let r = 0; r < fil; r++) for (let k = 0; k < n; k++) {
    const x = -8.5 + k * 0.5 + (r % 2) * 0.25 + (random(`${semente}x${i}`) - 0.5) * 0.05;
    p.set(x, 0.12 + r * 0.22, z + (random(`${semente}z${i}`) - 0.5) * 0.06);
    q.setFromEuler(new THREE.Euler(0, (random(`${semente}r${i}`) - 0.5) * 0.2, (random(`${semente}t${i}`) - 0.5) * 0.12));
    s.set(0.56, 0.26, 0.4);
    m.compose(p, q, s); inst.setMatrixAt(i++, m);
  }
  inst.instanceMatrix.needsUpdate = true;
  return inst;
};

// arame farpado: postes + rolos (anéis) ao longo de x
const fazArame = (z: number, matPoste: THREE.Material, matArame: THREE.Material) => {
  const g = new THREE.Group();
  for (let k = 0; k < 9; k++) {
    const x = -8 + k * 2;
    const p1 = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.9, 6), matPoste); p1.position.set(x, 0.42, z); p1.rotation.z = 0.25; g.add(p1);
    const p2 = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.9, 6), matPoste); p2.position.set(x, 0.42, z); p2.rotation.z = -0.25; g.add(p2);
  }
  const aneis = new THREE.InstancedMesh(new THREE.TorusGeometry(0.3, 0.008, 4, 20), matArame, 110);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion().setFromEuler(new THREE.Euler(0, Math.PI / 2, 0)), s = new THREE.Vector3(1, 1, 1);
  for (let i = 0; i < 110; i++) { m.compose(new THREE.Vector3(-8.2 + i * 0.15, 0.32, z), q, s); aneis.setMatrixAt(i, m); }
  aneis.instanceMatrix.needsUpdate = true; g.add(aneis);
  return g;
};

// bonequinho alemão: corpo cinza-esverdeado, cabeção, capacete de ponta (Pickelhaube)
const fazAlemao = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.24, 0.7, 14), mats.feldgrau); corpo.position.y = 0.35; g.add(corpo);
  const cab = new THREE.Mesh(new THREE.SphereGeometry(0.3, 18, 14), mats.pele); cab.position.y = 0.98; g.add(cab);
  const cap = new THREE.Mesh(new THREE.SphereGeometry(0.31, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), mats.capacete); cap.position.y = 1.04; g.add(cap);
  const ponta = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.22, 10), mats.metal); ponta.position.y = 1.44; g.add(ponta);
  const aba = new THREE.Mesh(new THREE.CylinderGeometry(0.33, 0.33, 0.02, 18), mats.capacete); aba.position.set(0, 1.03, 0.04); g.add(aba);
  [-0.1, 0.1].forEach((x) => { const o = new THREE.Mesh(new THREE.SphereGeometry(0.04, 10, 8), mats.olho); o.position.set(x, 0.98, 0.27); g.add(o); });
  const boca = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 8), mats.boca); boca.position.set(0, 0.85, 0.27); boca.scale.set(1, 0.4, 0.4); g.add(boca);
  const bigode = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.03, 0.03), mats.olho); bigode.position.set(0, 0.9, 0.29); g.add(bigode);
  g.userData.boca = boca;
  return g;
};

// árvore de Natal de brinquedo com velas (chamas guardadas em userData)
const fazArvore = (mats: Record<string, THREE.Material>) => {
  const g = new THREE.Group();
  [[0.42, 0.5, 0.25], [0.33, 0.42, 0.55], [0.22, 0.34, 0.82]].forEach(([r, hh, y]) => { const c = new THREE.Mesh(new THREE.ConeGeometry(r, hh, 14), mats.pinho); c.position.y = y; g.add(c); });
  const tronco = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.18, 8), mats.tronco); tronco.position.y = 0.0; g.add(tronco);
  const chamas: THREE.Mesh[] = [];
  for (let i = 0; i < 9; i++) {
    const a = i * 2.4, y = 0.18 + (i % 3) * 0.27, r = 0.36 - (i % 3) * 0.1;
    const vela = new THREE.Mesh(new THREE.CylinderGeometry(0.012, 0.012, 0.07, 6), mats.vela); vela.position.set(Math.cos(a) * r, y + 0.05, Math.sin(a) * r); g.add(vela);
    const ch = new THREE.Mesh(new THREE.SphereGeometry(0.022, 8, 6), mats.chama); ch.position.set(Math.cos(a) * r, y + 0.1, Math.sin(a) * r); ch.scale.set(1, 1.6, 1); g.add(ch); chamas.push(ch);
  }
  const estrela = new THREE.Mesh(new THREE.OctahedronGeometry(0.06), mats.chama); estrela.position.y = 1.0; g.add(estrela); chamas.push(estrela);
  g.userData.chamas = chamas;
  return g;
};

export const TrincheiraToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'brown_mud_02_diff']);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const c2 = e('c2', Math.round(dur * 0.55));
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'soldado');

  const mats = useMemo(() => ({
    saco: new THREE.MeshStandardMaterial({color: '#a8956a', roughness: 0.95}),
    sacoAlemao: new THREE.MeshStandardMaterial({color: '#8f8a6a', roughness: 0.95}),
    poste: new THREE.MeshStandardMaterial({color: '#4a3524', roughness: 0.9}),
    arame: new THREE.MeshStandardMaterial({color: '#7d7f83', roughness: 0.4, metalness: 0.7}),
    cratera: new THREE.MeshStandardMaterial({color: '#2b2118', roughness: 1}),
    borda: new THREE.MeshStandardMaterial({color: '#4a3a2a', roughness: 1}),
    feldgrau: new THREE.MeshStandardMaterial({color: '#6e7258', roughness: 0.8}),
    pele: new THREE.MeshStandardMaterial({color: '#e7b48f', roughness: 0.7}),
    capacete: new THREE.MeshStandardMaterial({color: '#1f1f1f', roughness: 0.35, metalness: 0.3}),
    metal: new THREE.MeshStandardMaterial({color: '#c9b46a', roughness: 0.3, metalness: 0.8}),
    olho: new THREE.MeshStandardMaterial({color: '#111111', roughness: 0.4}),
    boca: new THREE.MeshStandardMaterial({color: '#5a1a1a', roughness: 0.6}),
    pinho: new THREE.MeshStandardMaterial({color: '#1f6b3a', roughness: 0.8}),
    tronco: new THREE.MeshStandardMaterial({color: '#5a3a22', roughness: 0.9}),
    vela: new THREE.MeshStandardMaterial({color: '#f4efe0', roughness: 0.5}),
    chama: new THREE.MeshStandardMaterial({color: '#ffd36a', emissive: '#ffb02e', emissiveIntensity: 2.2, roughness: 0.4}),
    apagada: new THREE.MeshStandardMaterial({color: '#3a3020', roughness: 0.8}),
    regua: new THREE.MeshStandardMaterial({color: '#ff2d2d', emissive: '#ff2d2d', emissiveIntensity: 0.6, roughness: 0.5}),
  }), []);
  const chao = useMemo(() => {
    const t = tex.brown_mud_02_diff;
    if (t) { t.repeat.set(10, 10); t.wrapS = t.wrapT = THREE.RepeatWrapping; }
    const m = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({map: t ?? null, color: '#b89c7e', roughness: 1}));
    m.rotation.x = -Math.PI / 2; m.position.set(0, 0, -D / 2);
    return m;
  }, [tex.brown_mud_02_diff]);
  const muroIng = useMemo(() => fazMuro(0, mats.saco, 'mi'), [mats]);
  const muroAle = useMemo(() => fazMuro(-D, mats.sacoAlemao, 'ma'), [mats]);
  const arames = useMemo(() => { const g = new THREE.Group(); g.add(fazArame(-1.6, mats.poste, mats.arame)); g.add(fazArame(-D + 1.6, mats.poste, mats.arame)); return g; }, [mats]);
  const crateras = useMemo(() => {
    const g = new THREE.Group();
    for (let i = 0; i < 16; i++) {
      const x = (random(`cx${i}`) - 0.5) * 14, z = -2.8 - random(`cz${i}`) * (D - 5.6), r = 0.3 + random(`cr${i}`) * 0.5;
      const d = new THREE.Mesh(new THREE.CircleGeometry(r, 20), mats.cratera); d.rotation.x = -Math.PI / 2; d.position.set(x, 0.01, z); g.add(d);
      const b = new THREE.Mesh(new THREE.TorusGeometry(r, 0.08, 6, 20), mats.borda); b.rotation.x = -Math.PI / 2; b.position.set(x, 0.02, z); b.scale.set(1, 1, 0.5); g.add(b);
    }
    return g;
  }, [mats]);
  const arvores = useMemo(() => [-3.2, 0, 3.2].map(() => fazArvore(mats)), [mats]);
  const XA = [-2.1, -0.85, 0.85, 2.1];
  const alemaes = useMemo(() => XA.map(() => fazAlemao(mats)), [mats]);
  const corpo = useMemo(() => { if (!pers) return null; const g = new THREE.Group(); g.add(pers.cena); return g; }, [pers]);

  // ---- estado do quadro -----------------------------------------------------------------------------------------------
  let cam = V(1.5, 1.2, 2.5), alvo = V(0, 0.5, -D / 2), fov = 50;
  let pPos: THREE.Vector3 | null = V(-1.2, 0.35 + ALT / 2 - 0.55, 0.55), pRotY = Math.PI;
  let pose: Pose = {'LeftArm': [-0.1, 0, 0.12], 'RightArm': [-0.1, 0, 0.12]};
  let regua = 0, acesas = 0, cantoAle = 0, cantoIng = 0, alemaesY = -0.55;
  const baloes: Balao[] = [];
  const notas: {w: THREE.Vector3; f0: number}[] = [];

  if (fase === 'trincheiras') {
    // ele espiando por cima do parapeito inglês (de costas pra câmera, olhando o inimigo); a câmera sobe até o alto
    const tb = e('b0', Math.round(dur * 0.6));
    pPos = V(-0.35, ALT / 2 - 0.3, 0.6); pRotY = Math.PI;
    alemaesY = -0.62;
    regua = interpolate(f, [tb - 2, tb + 10], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(0.9 + k * 4.2, 1.25 + k * 7.5, 2.6 + k * 3.5); alvo = V(0, 0.3, -D * (0.35 + k * 0.15)); fov = 50;
  } else if (fase === 'velas') {
    const tv = e('b0', Math.round(dur * 0.35)), tn = e('b1', Math.round(dur * 0.7));
    pPos = null;
    acesas = interpolate(f, [tv - 4, tv + 8], [0, 1], cl);
    alemaesY = interpolate(f, [tv, tv + 10], [-0.6, 0.02], {...cl, easing: Easing.out(Easing.back(1.4))});
    cantoAle = f >= tn - 4 ? 1 : 0;
    if (f >= tn) baloes.push({txt: '♪ NOITE FELIZ ♪', f0: tn, w: V(0, 2.2, -D), cor: 'v', tam: 1.15});
    if (cantoAle) for (let i = 0; i < 4; i++) notas.push({w: V(XA[i], 1.6, -D + 0.2), f0: tn - 4 + i * 3});
    const k = interpolate(f, [0, dur], [0, 1], suave);
    cam = V(0.8 - k * 0.6, 1.1 + k * 0.1, -D + 5.2 - k * 1.6); alvo = V(0, 0.85, -D); fov = 50;
  } else if (fase === 'sai') {
    const ta = e('b1', Math.round(dur * 0.85));
    acesas = 1; alemaesY = 0.02;
    if (f < c2) {
      // A: do lado alemão, olhando a trincheira inglesa: notas voltam; ele aparece por cima do muro cantando
      cantoIng = 1;
      pPos = V(1.0, ALT / 2 - 0.25 + Math.max(0, Math.sin(f * 0.25)) * 0.03, 0.6); pRotY = Math.PI;
      pose = {'Head': [0.1 + Math.sin(f * 0.3) * 0.08, 0, Math.sin(f * 0.2) * 0.1]};
      for (let i = 0; i < 5; i++) notas.push({w: V(-0.2 + i * 0.6, 1.5, 0.2), f0: i * 4});
      const k = interpolate(f, [0, c2], [0, 1], suave);
      cam = V(1.1 - k * 0.1, 1.1, -4.6 + k * 0.8); alvo = V(1.0, 0.95, 0.2); fov = 50;
    } else {
      // B: ele sobe o saco de areia de mãos pra cima e anda pra terra de ninguém
      const sobe = interpolate(f, [c2, c2 + 10], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
      const anda = interpolate(f, [c2 + 10, dur], [0, 1], cl);
      const passo = Math.abs(Math.sin((f - c2) * 0.45));
      pPos = V(1.0, ALT / 2 - 0.25 + sobe * 0.55 - Math.min(1, anda * 4) * 0.3 + passo * 0.04 * anda, 0.6 - sobe * 1.0 - anda * 2.4); pRotY = Math.PI;
      pose = {'RightArm': [-1.5, 0, -1.5], 'LeftArm': [-1.5, 0, 1.5], 'Head': [0.05, 0, 0], 'RightUpLeg': [-0.5 * passo * anda, 0, 0], 'LeftUpLeg': [0.5 * passo * anda, 0, 0]};
      if (f >= ta) baloes.push({txt: 'SEM ARMA!', f0: ta, w: V(1.0, ALT + 0.7, pPos.z), cor: 'v', tam: 1.2});
      const k = interpolate(f, [c2, dur], [0, 1], suave);
      cam = V(5.6 - k * 0.4, 1.5, -2.2 - k * 0.6); alvo = V(0.8, 0.85, -0.9 - k * 1.3); fov = 50;   // de lado: ele cruzando o muro e entrando na terra de ninguém
    }
  } else if (fase === 'pose') {
    const g = (k: string) => (eventos[k] ?? 0) / 100;
    pPos = V(0, ALT / 2, 1.5); pRotY = 0;
    pose = {'RightArm': [g('ax'), g('ay'), g('az')], 'LeftArm': [g('ax'), -g('ay'), -g('az')]};
    cam = V(0, 1.0, 5); alvo = V(0, 0.9, 1.5); fov = 40;
  }

  // ---- aplica -------------------------------------------------------------------------------------------------------
  if (pers) posar(pers, pose);
  if (corpo && pPos) { corpo.position.copy(pPos); corpo.rotation.set(0, pRotY, 0); corpo.updateMatrixWorld(true); }
  arvores.forEach((a, i) => {
    a.position.set(-3.2 + i * 3.2, MURO - 0.05, -D - 0.1);
    (a.userData.chamas as THREE.Mesh[]).forEach((ch, j) => {
      const on = acesas >= (j + 1) / 11;
      ch.material = on ? mats.chama : mats.apagada;
      const fl = on ? 1 + Math.sin(f * 0.9 + j * 1.7 + i) * 0.15 : 0.6;
      ch.scale.set(fl, fl * 1.6, fl);
    });
  });
  alemaes.forEach((a, i) => {
    a.position.set(XA[i], alemaesY + Math.sin(f * 0.2 + i) * 0.015, -D - 0.5);
    (a.userData.boca as THREE.Mesh).scale.set(1, cantoAle ? 0.4 + Math.abs(Math.sin(f * 0.35 + i)) * 0.9 : 0.35, 0.4);
  });

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 400);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;
  const brilho = acesas > 0 ? 1.8 * acesas : 0;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#0a1430 0%,#1c2c52 55%,#3a3550 100%)'}}>
      {/* estrelas */}
      <svg width={width} height={height} style={{position: 'absolute', inset: 0}}>
        {Array.from({length: 70}, (_, i) => <circle key={i} cx={random(`ex${i}`) * width} cy={random(`ey${i}`) * height * 0.5} r={1.5 + random(`er${i}`) * 2.5} fill="#ffffff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f * 0.05 + i))} />)}
      </svg>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 50, position: [1, 1, 3], near: 0.05, far: 400}}>
        <Cam pos={cam} alvo={alvo} fov={fov} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.8} />
        <hemisphereLight args={['#b4c6ee', '#5a4632', 1.7]} />
        <directionalLight position={[-4, 8, 5]} intensity={2.2} color="#d6e0ff" />
        {[-3.2, 0, 3.2].map((x, i) => brilho > 0 && <pointLight key={i} position={[x, MURO + 0.7, -D + 0.4]} intensity={brilho} distance={5} color="#ffb347" />)}
        <pointLight position={[0, 2.2, 1.6]} intensity={0.8} distance={6} color="#ffe2b0" />
        <primitive object={chao} />
        <primitive object={muroIng} />
        <primitive object={muroAle} />
        <primitive object={arames} />
        <primitive object={crateras} />
        {arvores.map((a, i) => <primitive key={`a${i}`} object={a} />)}
        {alemaes.map((a, i) => <primitive key={`s${i}`} object={a} />)}
        {corpo && pPos && <primitive object={corpo} />}
        {/* régua: de muro a muro, com pontas */}
        {regua > 0 && (
          <group position={[0.4, 0.08, 0]}>
            <mesh position={[0, 0, -0.35 - (D - 0.7) * regua / 2]} rotation={[Math.PI / 2, 0, 0]} material={mats.regua}><cylinderGeometry args={[0.06, 0.06, (D - 0.7) * regua, 10]} /></mesh>
            <mesh position={[0, 0, -0.35]} rotation={[Math.PI / 2, 0, 0]} material={mats.regua}><coneGeometry args={[0.18, 0.4, 12]} /></mesh>
            {regua > 0.97 && <mesh position={[0, 0, -D + 0.35]} rotation={[-Math.PI / 2, 0, 0]} material={mats.regua}><coneGeometry args={[0.18, 0.4, 12]} /></mesh>}
          </group>
        )}
      </ThreeCanvas>
      {/* notas musicais subindo */}
      <svg width={width} height={height} style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
        {notas.filter((n) => f >= n.f0).map((n, i) => {
          const t = ((f - n.f0) % 30) / 30;
          const [px, py] = projeta(n.w.clone().add(V(Math.sin((f + i * 7) * 0.15) * 0.2, t * 1.2, 0)));
          return <text key={i} x={px * width} y={py * height} fontSize={86} fill="#fff6c8" stroke="#111" strokeWidth={6} paintOrder="stroke" opacity={1 - t * 0.8} fontFamily="Arial">{i % 2 ? '♪' : '♫'}</text>;
        })}
      </svg>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
