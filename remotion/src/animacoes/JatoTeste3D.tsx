import React, {useMemo} from 'react';
import * as THREE from 'three';
import {useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';

// teste do modelo f16.glb: cor nas peças da cabine e caixa de cada uma no console
export const JatoTeste3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({eventos}) => {
  useCurrentFrame();
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const m = useModelo('f16.glb');
  const obj = useMemo(() => {
    if (!m) return null;
    const r = m.clone(true);
    const t = m.userData.tamanho as THREE.Vector3;
    console.log('TAM', t.x.toFixed(2), t.y.toFixed(2), t.z.toFixed(2));
    r.scale.setScalar(16 / Math.max(t.x, t.y, t.z));
    r.updateMatrixWorld(true);
    r.traverse((o: any) => {
      if (o.isMesh) {
        o.material = o.material.clone();
        const b = new THREE.Box3().setFromObject(o);
        const n = o.parent?.name || o.name;
        if (/cab|front_part|main_body|nozzle/.test(n)) console.log('BOX', n, b.min.toArray().map((v: number) => v.toFixed(2)).join(','), '|', b.max.toArray().map((v: number) => v.toFixed(2)).join(','));
        if (n === 'cab_around') o.material.color = new THREE.Color('#ff0000');
        if (n === 'cab_keep') o.material.color = new THREE.Color('#00ff00');
      }
    });
    return r;
  }, [m]);
  const cam: [number, number, number] = [(eventos.cx ?? 0) / 100, (eventos.cy ?? 300) / 100, (eventos.cz ?? 2000) / 100];
  const alvo: [number, number, number] = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 0) / 100, (eventos.az ?? 0) / 100];
  return (
    <div style={{position: 'absolute', inset: 0, background: '#9cd'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 600}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronto && !!obj} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.5]} />
        <directionalLight position={[6, 12, 14]} intensity={2.2} />
        {obj && <primitive object={obj} />}
        <mesh position={[0, 0, 0]}><sphereGeometry args={[0.15]} /><meshBasicMaterial color="#000" /></mesh>
        <mesh position={[3, 0, 0]}><sphereGeometry args={[0.15]} /><meshBasicMaterial color="#f0f" /></mesh>
      </ThreeCanvas>
    </div>
  );
};
