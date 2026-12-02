import React from 'react';
import * as THREE from 'three';
import {interpolate, spring} from 'remotion';

// BALÕES e ETIQUETAS na tela (dono 02/12): explicam cada passo, amarrados às palavras. Posição: ponto 3D projetado ou fixa em tela (0..1).
export type Balao = {txt: string; f0: number; f1?: number; w?: THREE.Vector3; s?: [number, number]; cor?: 'v' | 'b' | 'g' | 'a'; tam?: number};
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export const Baloes: React.FC<{lista: Balao[]; f: number; fps: number; projeta: (v: THREE.Vector3) => [number, number]}> = ({lista, f, fps, projeta}) => (
  <>
    {lista.map((b, i) => {
      const f1 = b.f1 !== undefined ? Math.max(b.f1, b.f0 + 36) : undefined;      // legível: nunca some antes de 1,2 s (dono 02/12)
      const t = f - b.f0;
      if (t < 0 || (f1 !== undefined && f > f1)) return null;
      const pop = spring({frame: t, fps, config: {damping: 9, stiffness: 160, mass: 0.7}});
      const sai = f1 !== undefined ? interpolate(f, [f1 - 4, f1], [1, 0], cl) : 1;
      const bal = 1 + Math.sin(t * 0.35) * Math.exp(-t / 14) * 0.08;               // balançadinha ao entrar
      const [px0, py0] = b.w ? projeta(b.w) : b.s!;
      const px = Math.min(0.72, Math.max(0.28, px0)), py = Math.min(0.9, Math.max(0.1, py0));
      const cor = b.cor === 'v' ? {bg: '#ff3b30', fg: '#fff'} : b.cor === 'g' ? {bg: '#2fcf6a', fg: '#fff'} : b.cor === 'a' ? {bg: '#ffd23f', fg: '#111'} : {bg: '#fff', fg: '#111'};
      const tam = (b.tam ?? 1) * 64;
      return (
        <div key={i} style={{position: 'absolute', left: `${px * 100}%`, top: `${py * 100}%`, transform: `translate(-50%,-100%) scale(${pop * sai * bal})`, transformOrigin: '50% 100%', pointerEvents: 'none'}}>
          <div style={{background: cor.bg, color: cor.fg, fontFamily: 'Anton, Impact, sans-serif', fontSize: tam, lineHeight: 1.05, padding: '10px 26px 8px', borderRadius: 28, border: '7px solid #111', boxShadow: '0 8px 0 rgba(0,0,0,0.35)', whiteSpace: 'nowrap', letterSpacing: 1}}>{b.txt}</div>
          <div style={{width: 0, height: 0, margin: '-3px auto 0', borderLeft: '16px solid transparent', borderRight: '16px solid transparent', borderTop: '26px solid #111'}} />
        </div>
      );
    })}
  </>
);
