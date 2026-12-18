import React from 'react';
import {useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';

// Teste: mostra um modelo de public/modelos (eventos.m = índice da lista), enquadrado pelo tamanho; eventos.ang = giro (graus)
const LISTA = ['plantas.glb', 'palmeiras.glb', 'arisaka.glb', 'vaca_a.glb', 'vaca_b.glb', 'pers_casual.glb'];
export const VerModelo3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({eventos}) => {
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const m = useModelo(LISTA[eventos.m ?? 0]);
  const t = (m?.userData.tamanho as any) ?? {x: 1, y: 1, z: 1};
  const R = Math.max(t.x, t.y, t.z);
  const a = ((eventos.ang ?? 30) * Math.PI) / 180, el = (eventos.el ?? 20) * Math.PI / 180, d = R * (eventos.d ?? 140) / 100;
  const cam: [number, number, number] = [Math.sin(a) * Math.cos(el) * d, Math.sin(el) * d, Math.cos(a) * Math.cos(el) * d];
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: R / 200, far: R * 50}}>
      <Camera pos={cam} alvo={[0, 0, 0]} />
      <Liberar pronto={pronto && !!m} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <hemisphereLight args={['#ffffff', '#887766', 1.2]} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      {m && <primitive object={m} />}
    </ThreeCanvas>
  );
};
