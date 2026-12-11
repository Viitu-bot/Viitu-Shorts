import React from 'react';
import * as THREE from 'three';
import {interpolate, spring} from 'remotion';

// BALÕES e ETIQUETAS na tela (dono 02/12): explicam cada passo, amarrados às palavras. Posição: ponto 3D projetado ou fixa em tela (0..1).
export type Balao = {txt: string; f0: number; f1?: number; w?: THREE.Vector3; s?: [number, number]; cor?: 'v' | 'b' | 'g' | 'a'; tam?: number; colar?: boolean};
// colar (dono 11/12, vd042): o balão nasce COLADO na legenda (centro da tela, logo acima das palavras), nunca solto pelo cenário — o olho já está lá.
export const LEGENDA_TOPO = 0.255;
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

// Quadro 1080×1920. Tamanho do balão estimado pela fonte Anton (~0,5 da altura por letra) + borda/padding/rabicho.
const W = 1080, H = 1920, MARGEM = 36;
const caixa = (b: Balao) => {
  const tam = (b.tam ?? 1) * 64;
  return {w: [...b.txt].length * tam * 0.52 + 52 + 14, h: tam * 1.05 + 18 + 14 + 23};
};
// Fim de cada balão: o que foi pedido (≥ 1,2 s) ou, sem f1, quando o próximo balão entra (+ 0,4 s) — antes ficavam
// todos empilhados até o fim da cena (dono 06/12: "balões fora do lugar").
const fimDe = (lista: Balao[], i: number) => {
  const b = lista[i];
  if (b.f1 !== undefined) return Math.max(b.f1, b.f0 + 36);
  const prox = lista.filter((o) => o.f0 > b.f0).map((o) => o.f0).sort((x, y) => x - y)[0];
  return prox !== undefined ? Math.max(prox + 12, b.f0 + 36) : undefined;
};

export const Baloes: React.FC<{lista: Balao[]; f: number; fps: number; projeta: (v: THREE.Vector3) => [number, number]}> = ({lista, f, fps, projeta}) => {
  // 1) posição desejada (ponta do rabicho) em px, já com a caixa INTEIRA dentro do quadro (antes: só o centro era preso)
  const pos = lista.map((b) => {
    const {w, h} = caixa(b);
    const [x0, y0] = b.colar ? [0.5, LEGENDA_TOPO] : b.w ? projeta(b.w) : b.s!;
    const x = Math.min(W - MARGEM - w / 2, Math.max(MARGEM + w / 2, x0 * W));
    const y = Math.min(H * 0.9, Math.max(MARGEM + h, y0 * H));
    return {x, y, w, h};
  });
  // 2) balões visíveis ao mesmo tempo não se cobrem: o que entrou depois desce (ou sobe, se não cabe embaixo)
  const vivos = lista.map((b, i) => i).filter((i) => {
    const f1 = fimDe(lista, i);
    return f >= lista[i].f0 && (f1 === undefined || f <= f1);
  }).sort((a, c) => lista[a].f0 - lista[c].f0);
  for (let k = 1; k < vivos.length; k++) {
    const a = pos[vivos[k]];
    for (let j = 0; j < k; j++) {
      const o = pos[vivos[j]];
      const cobreX = Math.abs(a.x - o.x) < (a.w + o.w) / 2 + 12;
      const cobreY = a.y > o.y - o.h - 12 && a.y - a.h < o.y + 12;
      if (cobreX && cobreY) {
        const baixo = o.y + a.h + 16;
        a.y = baixo <= H * 0.9 ? baixo : Math.max(MARGEM + a.h, o.y - o.h - 16);
      }
    }
  }
  return (
  <>
    {lista.map((b, i) => {
      const f1 = fimDe(lista, i);                                                  // legível: nunca some antes de 1,2 s (dono 02/12)
      const t = f - b.f0;
      if (t < 0 || (f1 !== undefined && f > f1)) return null;
      const pop = spring({frame: t, fps, config: {damping: 9, stiffness: 160, mass: 0.7}});
      const sai = f1 !== undefined ? interpolate(f, [f1 - 4, f1], [1, 0], cl) : 1;
      const bal = 1 + Math.sin(t * 0.35) * Math.exp(-t / 14) * 0.08;               // balançadinha ao entrar
      const gira = b.colar ? Math.sin(t * 0.55) * Math.exp(-t / 9) * 7 : 0;        // inclina e endireita (efeito de entrada)
      const estouro = b.colar ? interpolate(t, [0, 12], [0, 1], cl) : 1;           // raios de impacto nos primeiros quadros
      const px = pos[i].x / W, py = pos[i].y / H;
      const cor = b.cor === 'v' ? {bg: '#ff3b30', fg: '#fff'} : b.cor === 'g' ? {bg: '#2fcf6a', fg: '#fff'} : b.cor === 'a' ? {bg: '#ffd23f', fg: '#111'} : {bg: '#fff', fg: '#111'};
      const tam = (b.tam ?? 1) * 64;
      return (
        <div key={i} style={{position: 'absolute', left: `${px * 100}%`, top: `${py * 100}%`, transform: `translate(-50%,-100%) rotate(${gira}deg) scale(${pop * sai * bal})`, transformOrigin: '50% 100%', pointerEvents: 'none'}}>
          {b.colar && estouro < 1 && (
            <svg width="100%" height="100%" viewBox="-100 -100 200 200" style={{position: 'absolute', left: '50%', top: '50%', width: '150%', height: '240%', transform: 'translate(-50%,-55%)', overflow: 'visible', opacity: 1 - estouro}}>
              {Array.from({length: 14}, (_, k) => {
                const a = (k / 14) * Math.PI * 2, r0 = 62 + estouro * 30, r1 = r0 + 22 + estouro * 16;
                return <line key={k} x1={Math.cos(a) * r0 * 1.5} y1={Math.sin(a) * r0 * 0.8} x2={Math.cos(a) * r1 * 1.5} y2={Math.sin(a) * r1 * 0.8} stroke="#fff" strokeWidth={5} strokeLinecap="round" />;
              })}
            </svg>
          )}
          <div style={{background: cor.bg, color: cor.fg, fontFamily: 'Anton, Impact, sans-serif', fontSize: tam, lineHeight: 1.05, padding: '10px 26px 8px', borderRadius: 28, border: '7px solid #111', boxShadow: '0 8px 0 rgba(0,0,0,0.35)', whiteSpace: 'nowrap', letterSpacing: 1}}>{b.txt}</div>
          <div style={{width: 0, height: 0, margin: '-3px auto 0', borderLeft: '16px solid transparent', borderRight: '16px solid transparent', borderTop: '26px solid #111'}} />
        </div>
      );
    })}
  </>
  );
};
