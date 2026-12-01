import React from 'react';
import {useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useTexturas} from './comum3d';
import {usePersonagem} from './Personagem3D';

// Teste: candidatos a personagem do canal lado a lado (cores originais)
const Um: React.FC<{arq: string; x: number}> = ({arq, x}) => {
  const p = usePersonagem(arq, 1.75, false);
  return p ? <group position={[x, p.alt / 2, 0]}><primitive object={p.cena} /></group> : null;
};
export const Galeria3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({eventos}) => {
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'asphalt_02_diff']);
  const n = eventos.n ?? 1;
  const cam: [number, number, number] = [0, 1.2, 3.6];
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 200}}>
      <Camera pos={cam} alvo={[0, 1.0, 0]} />
      <Liberar pronto={pronto} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 12, 12)} roughness={0.9} /></mesh>
      <Um arq={`cand${n}.glb`} x={0} />
    </ThreeCanvas>
  );
};
