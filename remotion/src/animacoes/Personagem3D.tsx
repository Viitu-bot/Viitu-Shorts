import React, {useMemo} from 'react';
import * as THREE from 'three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';

// PERSONAGEM DO CANAL (dono 29/11): humano com esqueleto (braços nos ombros, juntas que dobram), modelo real do
// Sketchfab (CC BY), sempre com as mesmas cores = identidade visual reconhecível em todo 3D.
// Pose: rotações (rad) por osso, procurado por pedaço do nome ("UpperArm L" / "LeftArm" etc.).
export type Pose = Record<string, [number, number, number]>;

export const usePersonagem = (arquivo = 'pers_casual.glb', altura = 1.75, cores = true) => {
  const m = useModelo(arquivo);
  return useMemo(() => {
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
        if (b > r + 30 && b >= g) {                       // tons de azul da roupa original
          const lum = (r + g + b) / 3;
          if (lum > 110) { const k = Math.min(1.15, lum / 170); px[i] = 255 * Math.min(1, k); px[i + 1] = 196 * k; px[i + 2] = 20; }   // jaqueta AMARELA (cor da legenda)
          else { const k = lum / 90; px[i] = 28 * k; px[i + 1] = 28 * k; px[i + 2] = 32 * k; }                                         // camiseta e calça PRETAS
        }
      }
      cx.putImageData(d, 0, 0);
      const t = new THREE.CanvasTexture(cv);
      t.colorSpace = THREE.SRGBColorSpace; t.flipY = mat.map!.flipY; t.wrapS = mat.map!.wrapS; t.wrapT = mat.map!.wrapT;
      t.magFilter = mat.map!.magFilter; t.minFilter = mat.map!.minFilter;
      mat.map = t; mat.needsUpdate = true;
    });
    return {cena: c, ossos, base, alt: altura};
  }, [m]);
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
  const cam: [number, number, number] = [0, 1.3, 5.5];
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 200}}>
      <Camera pos={cam} alvo={[0, 1.0, 0]} />
      <Liberar pronto={pronto} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 12, 12)} roughness={0.9} /></mesh>
      {a && <group position={[0, a.alt / 2, 0]}><primitive object={a.cena} /></group>}
    </ThreeCanvas>
  );
};
