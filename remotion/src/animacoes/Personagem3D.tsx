import React, {useEffect, useMemo, useState} from 'react';
import * as THREE from 'three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {continueRender, delayRender, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';

// PERSONAGEM DO CANAL (dono 29/11): humano com esqueleto (braços nos ombros, juntas que dobram), modelo real do
// Sketchfab (CC BY), sempre com as mesmas cores = identidade visual reconhecível em todo 3D.
// Pose: rotações (rad) por osso, procurado por pedaço do nome ("UpperArm L" / "LeftArm" etc.).
export type Pose = Record<string, [number, number, number]>;

export const usePersonagem = (arquivo = 'pers_casual.glb', altura = 1.75, cores = true) => {
  const m = useModelo(arquivo);
  const [h] = useState(() => delayRender('personagem'));
  const res = useMemo(() => {
    if (!m) return null;
    const c = cloneEsqueleto(m) as THREE.Group;
    const t = (m.userData.tamanho as THREE.Vector3) ?? new THREE.Vector3(1, 1, 1);
    const alt = Math.max(t.y, t.z);
    c.scale.setScalar(altura / alt);
    const ossos: THREE.Bone[] = [];
    c.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
    const base = new Map(ossos.map((b) => [b, b.quaternion.clone()]));
    if (cores) c.traverse((o) => {
      const mesh = o as THREE.Mesh;
      if (!mesh.isMesh) return;
      const mat = (mesh.material as THREE.MeshStandardMaterial).clone();
      mesh.material = mat;
      const img = mat.map?.image as HTMLImageElement | ImageBitmap | undefined;
      if (!img || !(img as any).width) return;
      const cv = document.createElement('canvas'); cv.width = (img as any).width; cv.height = (img as any).height;
      const cx = cv.getContext('2d'); if (!cx) return;
      cx.drawImage(img as any, 0, 0);
      const d = cx.getImageData(0, 0, cv.width, cv.height), px = d.data;
      for (let i = 0; i < px.length; i += 4) {
        const r = px[i], g = px[i + 1], b = px[i + 2];
        const lum = (r + g + b) / 3;
        if (b > r + 30 && b >= g) {                       // roupa azul original → MOLETOM PRETO do logo
          const k = lum / 160; px[i] = 14 + 14 * k; px[i + 1] = 15 + 16 * k; px[i + 2] = 19 + 26 * k;
        } else if (r > g && g > b && r > 150 && r - b > 30 && lum > 120) {   // pele clara → pele MORENA do logo
          const k = Math.min(1.1, lum / 200); px[i] = 205 * k; px[i + 1] = 122 * k; px[i + 2] = 72 * k;
        } else if (lum < 140 && r - b < 70) {             // cabelo/barba (marrom/acinzentado) → PRETO
          px[i] = 14; px[i + 1] = 12; px[i + 2] = 12;
        }
      }
      cx.putImageData(d, 0, 0);
      const t = new THREE.CanvasTexture(cv);
      t.colorSpace = THREE.SRGBColorSpace; t.flipY = mat.map!.flipY; t.wrapS = mat.map!.wrapS; t.wrapT = mat.map!.wrapT;
      t.magFilter = mat.map!.magFilter; t.minFilter = mat.map!.minFilter;
      mat.map = t; mat.needsUpdate = true;
    });
    if (cores) acessorios(c, ossos);
    return {cena: c, ossos, base, alt: altura};
  }, [m]);
  useEffect(() => { if (res) { const t = setTimeout(() => continueRender(h), 150); return () => clearTimeout(t); } }, [res]);
  return res;
};

// Acessórios do logo presos nos ossos (seguem a cabeça e o pescoço): cabelo CACHEADO preto, corrente PRATEADA,
// lua + nuvens no peito. Construídos em metros no espaço do personagem e convertidos para o espaço do osso.
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};
const acessorios = (c: THREE.Group, ossos: THREE.Bone[]) => {
  c.updateMatrixWorld(true);
  const ach = (n: string, sem = '#') => ossos.find((o) => o.name.includes(n) && !o.name.includes(sem));
  const cab = ach('Head', 'Nub'), topo = ach('HeadNub'), pesc = ach('Neck'), peito = ach('Spine1');
  if (!cab || !topo || !pesc || !peito) return;
  const pc = cab.getWorldPosition(new THREE.Vector3()), pt = topo.getWorldPosition(new THREE.Vector3());
  const pn = pesc.getWorldPosition(new THREE.Vector3()), pp = peito.getWorldPosition(new THREE.Vector3());
  const H = pt.distanceTo(pc);                                     // altura da cabeça (m)
  const preto = new THREE.MeshStandardMaterial({color: '#141212', roughness: 0.85});
  // cabelo cacheado: caixa da cabeça medida nos vértices que o osso da cabeça move → cachos numa calota elipsoidal
  const cx0 = new THREE.Box3();
  const iCab = ossos.indexOf(cab);
  c.traverse((o) => {
    const sm = o as THREE.SkinnedMesh;
    if (!sm.isSkinnedMesh) return;
    const si = sm.geometry.getAttribute('skinIndex'), sw = sm.geometry.getAttribute('skinWeight');
    const iOsso = sm.skeleton.bones.indexOf(cab);
    if (iOsso < 0 && iCab < 0) return;
    const v = new THREE.Vector3();
    for (let k = 0; k < si.count; k++) {
      let w = 0;
      for (let j = 0; j < 4; j++) if (si.getComponent(k, j) === iOsso) w += sw.getComponent(k, j);
      if (w < 0.6) continue;
      sm.getVertexPosition(k, v); sm.localToWorld(v); cx0.expandByPoint(v);
    }
  });
  if (cx0.isEmpty()) cx0.setFromCenterAndSize(pc.clone().add(new THREE.Vector3(0, H * 0.5, 0)), new THREE.Vector3(H, H, H));
  const cc = cx0.getCenter(new THREE.Vector3()), tam = cx0.getSize(new THREE.Vector3());
  const cabelo = new THREE.Group();
  const cacho = new THREE.SphereGeometry(tam.x * 0.12, 10, 8);
  for (let i = 0; i < 160; i++) {
    const u = (i * 0.618034) % 1, v = (i + 0.5) / 160;          // espiral de Fibonacci: cachos espalhados por igual
    const th = u * Math.PI * 2, ph = Math.acos(1 - v * 1.12);                       // calota de cima + nuca
    const dir = new THREE.Vector3(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th));
    if (dir.z > 0.3 && dir.y < 0.75) continue;                       // testa e rosto livres
    const m = new THREE.Mesh(cacho, preto);
    m.position.set(dir.x * tam.x * 0.47, dir.y * tam.y * 0.5, dir.z * tam.z * 0.55);
    m.scale.setScalar(0.8 + 0.4 * ((i * 7) % 5) / 4);
    cabelo.add(m);
  }
  cabelo.position.set(cc.x, cc.y + tam.y * 0.12, cc.z - tam.z * 0.04);
  prender(cab, cabelo);
  // corrente prateada grossa (elos torcidos) na base do pescoço
  const corrente = new THREE.Group();
  const prata = new THREE.MeshStandardMaterial({color: '#e8ecf0', metalness: 0.9, roughness: 0.22});
  const elo = new THREE.TorusGeometry(H * 0.055, H * 0.022, 8, 14);
  const R = H * 0.5, N = 30;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    const m = new THREE.Mesh(elo, prata);
    m.position.set(Math.sin(a) * R, -Math.max(0, Math.cos(a)) * H * 0.35, Math.cos(a) * R * 0.9);
    m.rotation.order = 'YXZ'; m.rotation.set(i % 2 ? Math.PI / 2 : 0, a + Math.PI / 2, 0);   // corrente de elos alternados (cartier)
    corrente.add(m);
  }
  corrente.position.set(pn.x, pn.y - H * 0.12, pn.z + H * 0.05);
  prender(pesc, corrente);
  // estampa do peito: lua crescente + nuvens brancas
  const est = new THREE.Group();
  const branco = new THREE.MeshBasicMaterial({color: '#f4f6ff'});
  const lua = new THREE.Mesh(new THREE.RingGeometry(H * 0.12, H * 0.2, 24, 1, Math.PI * 0.55, Math.PI * 1.1), new THREE.MeshBasicMaterial({color: '#fff3a8', side: THREE.DoubleSide}));
  est.add(lua);
  [[-0.12, -0.2, 0.09], [0.02, -0.24, 0.11], [0.16, -0.2, 0.08], [0.28, -0.24, 0.07]].forEach(([x, y, r]) => {
    const n = new THREE.Mesh(new THREE.CircleGeometry(H * r, 16), branco); n.position.set(H * x, H * y, 0.002); est.add(n);
  });
  est.position.set(pp.x, pp.y + H * 0.3, pp.z + H * 0.62);
  prender(peito, est);
};

export const posar = (p: NonNullable<ReturnType<typeof usePersonagem>>, pose: Pose) => {
  p.ossos.forEach((b) => b.quaternion.copy(p.base.get(b)!));
  Object.entries(pose).forEach(([nome, [x, y, z]]) => {
    const b = p.ossos.find((o) => o.name.replace(/_/g, ' ').includes(nome));
    if (!b) return;
    b.quaternion.multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z)));
  });
};

// Teste: os dois candidatos lado a lado, em pé com os braços para baixo
export const Personagem3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({eventos}) => {
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'asphalt_02_diff']);
  const a = usePersonagem('pers_casual.glb');
  const ang = (eventos.ang ?? 0) / 100, ax = eventos.ax ?? 2;
  const v = (k: number): [number, number, number] => [ax === 0 ? k : 0, ax === 1 ? k : 0, ax === 2 ? k : 0];
  if (a) posar(a, {'L UpperArm': v(ang), 'R UpperArm': v(-ang)});
  const perto = eventos.perto ?? 0;
  const cam: [number, number, number] = perto ? [0.3, 1.6, 1.6] : [0, 1.3, 5.5];
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 200}}>
      <Camera pos={cam} alvo={perto ? [0, 1.5, 0] : [0, 1.0, 0]} />
      <Liberar pronto={pronto} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 12, 12)} roughness={0.9} /></mesh>
      {a && <group position={[0, a.alt / 2, 0]}><primitive object={a.cena} /></group>}
    </ThreeCanvas>
  );
};
