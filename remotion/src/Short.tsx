import React from 'react';
import {
  AbsoluteFill, Audio, Easing, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig,
} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {Video} from '@remotion/media';
import {zoomBlur} from '@remotion/effects/zoom-blur';
import {chromaticAberration} from '@remotion/effects/chromatic-aberration';
import {Contrafogo} from './animacoes/Contrafogo';
import {Contrafogo3D} from './animacoes/Contrafogo3D';
import {Turbina3D} from './animacoes/Turbina3D';
import {PassarosJanela3D} from './animacoes/PassarosJanela3D';
import {Diferencial3D} from './animacoes/Diferencial3D';
import {Lama3D} from './animacoes/Lama3D';
import {Starship3D, FaseStarship} from './animacoes/Starship3D';
import {Tanque3D, FaseTanque} from './animacoes/Tanque3D';
import {Abrams3D} from './animacoes/Abrams3D';
import {Bola3D} from './animacoes/Bola3D';
import {Prensa3D} from './animacoes/Prensa3D';
import {Gude3D} from './animacoes/Gude3D';
import {Bulbo3D} from './animacoes/Bulbo3D';
import {Porta3D} from './animacoes/Porta3D';
import {Porca3D} from './animacoes/Porca3D';
import {Caminhao3D} from './animacoes/Caminhao3D';
import {Vertedouro3D} from './animacoes/Vertedouro3D';
import {Estrada3D} from './animacoes/Estrada3D';
import {BanheiroTrem3D} from './animacoes/BanheiroTrem3D';
import {Canhao3D} from './animacoes/Canhao3D';
import {Stuka3D} from './animacoes/Stuka3D';
import {TanqueExplode3D} from './animacoes/TanqueExplode3D';
import {Porco3D} from './animacoes/Porco3D';
import {Transito3D} from './animacoes/Transito3D';
import {TransitoToy3D} from './animacoes/TransitoToy3D';
import {TerraToy3D} from './animacoes/TerraToy3D';
import {FrioToy3D} from './animacoes/FrioToy3D';
import {BombeiroToy3D} from './animacoes/BombeiroToy3D';
import {MigToy3D} from './animacoes/MigToy3D';
import {TrenaToy3D} from './animacoes/TrenaToy3D';
import {MarchaToy3D} from './animacoes/MarchaToy3D';
import {TorreToy3D} from './animacoes/TorreToy3D';
import {Reabastece3D} from './animacoes/Reabastece3D';
import {CacaTanque3D} from './animacoes/CacaTanque3D';
import {Mergulho3D} from './animacoes/Mergulho3D';
import {Trem3D} from './animacoes/Trem3D';
import {Linha3D} from './animacoes/Linha3D';
import {Calca3D} from './animacoes/Calca3D';
import {PedraGelo3D} from './animacoes/PedraGelo3D';
import {PortaGiratoria3D} from './animacoes/PortaGiratoria3D';
import {PombosBomba3D} from './animacoes/PombosBomba3D';

// fonte local (o navegador do render não baixa do Google Fonts atrás do proxy)
const fontFamily = 'Anton';
const AZUL_CANAL = '#2f8fff';           // azul da paleta do canal (dono 06/12) — mesmo da assinatura do capacete
loadFont({family: fontFamily, url: staticFile('Anton-Regular.ttf')});

// Corte seco de enquadramento dentro do 3D (perto/longe), sem reiniciar a animação — montagem R9.
const CorteCamera: React.FC<{cortes?: {f: number; zoom: number; foco: number[]}[]; children: React.ReactNode}> = ({cortes, children}) => {
  const f = useCurrentFrame();
  const ativo = (cortes ?? []).filter((c) => c.f <= f).pop();
  if (!ativo || ativo.zoom === 1) return <AbsoluteFill>{children}</AbsoluteFill>;
  const [fx, fy] = ativo.foco;
  return <AbsoluteFill style={{transform: `scale(${ativo.zoom})`, transformOrigin: `${fx * 100}% ${fy * 100}%`}}>{children}</AbsoluteFill>;
};

export type Palavra = {texto: string; f0: number; f1: number; destaque: boolean; y: number};
export type Marca = {f0: number; f1: number; cena_f0: number; pos: [number, number, number][]; tipo?: 'circulo' | 'seta'};
export type Plano = {
  fps: number; duracao_frames: number; palavras: Palavra[]; marcas: Marca[];
  cortes: number[]; impactos: number[]; tremidas?: number[]; duck?: number[]; duck_fx?: number[]; duck_assado?: boolean; foley?: {f0: number; f1: number; som: string; vol: number}[]; foley_mix?: boolean;
  kit?: Record<string, string[]>; mix?: Record<string, number>; visual?: Record<string, number | boolean>; sfx?: {f: number; som: string; vol?: number; dur?: number}[];
  animacoes?: {nome: string; fase: string; f0: number; f1: number; eventos: Record<string, number>; cortes?: {f: number; zoom: number; foco: number[]}[]}[]; cta: {f0: number; f1?: number | null; texto: string} | null;
  marcas_erro?: {f: number; tipo: string}[]; contadores?: {f0: number; f1: number; de: number; ate: number; prefixo: string; sufixo: string}[];
};

const AMARELO = '#FFD400';

// ---------- identidade: flash TRANSPARENTE branco → amarelo nos primeiros 0,2 s (dono 06/12, conselho 2026-12-06_2146:
// a imagem do gancho aparece desde o quadro 0 e o loop emenda liso; antes o branco opaco escondia o 1º quadro) ----------
const FlashIdentidade: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame > 7) return null;
  const branco = interpolate(frame, [0, 2, 4], [0.55, 0.4, 0], {extrapolateRight: 'clamp'});
  const amarelo = interpolate(frame, [1, 3, 7], [0, 0.5, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <>
      <AbsoluteFill style={{backgroundColor: AMARELO, opacity: amarelo, mixBlendMode: 'screen'}} />
      <AbsoluteFill style={{backgroundColor: 'white', opacity: branco}} />
    </>
  );
};

// ---------- círculo perfeito que se desenha e acompanha o objeto ----------
const CirculoMarca: React.FC<{marca: Marca}> = ({marca}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - marca.f0;
  if (local < 0 || frame >= marca.f1) return null;
  const i = Math.min(Math.max(frame - marca.cena_f0, 0), marca.pos.length - 1);
  const [x, y, r] = marca.pos[i];
  const traco = spring({frame: local, fps, config: {damping: 200}, durationInFrames: 11});
  const pop = spring({frame: local, fps, config: {damping: 10, stiffness: 200, mass: 0.6}});
  const escala = interpolate(pop, [0, 1], [0.6, 1]);
  const saida = interpolate(frame, [marca.f1 - 5, marca.f1], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const circ = 2 * Math.PI * r;
  const anel = (cor: string, largura: number, dx = 0, dy = 0) => (
    <circle cx={dx} cy={dy} r={r} fill="none" stroke={cor} strokeWidth={largura} strokeLinecap="round"
      strokeDasharray={circ} strokeDashoffset={circ * (1 - traco)} transform="rotate(-90)" />
  );
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible', opacity: saida}}>
      <g transform={`translate(${x},${y}) scale(${escala})`}>
        {anel('rgba(0,0,0,0.5)', 22, 3, 5)}
        {anel('#FF2020', 13)}
        {anel('rgba(255,255,255,0.35)', 3)}
      </g>
    </svg>
  );
};

// ---------- seta vermelha que entra deslizando e "cutuca" o alvo (padrão dos canais grandes) ----------
const SetaMarca: React.FC<{marca: Marca}> = ({marca}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const local = frame - marca.f0;
  if (local < 0 || frame >= marca.f1) return null;
  const i = Math.min(Math.max(frame - marca.cena_f0, 0), marca.pos.length - 1);
  const [x, y, r] = marca.pos[i];
  // a seta vem da diagonal de cima/esquerda (ou direita, se o alvo estiver à esquerda)
  const lado = x < 420 ? 1 : -1;
  const ang = lado === -1 ? 225 : 315;                   // graus: aponta para baixo, na direção do alvo
  const entra = spring({frame: local, fps, config: {damping: 13, stiffness: 160}});
  const cutuca = local > 10 ? Math.sin(((local - 10) / fps) * Math.PI * 4) * 12 : 0;
  const dist = r + 12 + interpolate(entra, [0, 1], [260, 0]) + Math.abs(cutuca);   // ponta na BORDA do alvo (dono 24/11, vd016)
  const rad = (ang * Math.PI) / 180;
  const px = x - Math.cos(rad) * dist;
  const py = y + Math.sin(rad) * dist;
  const saida = interpolate(frame, [marca.f1 - 5, marca.f1], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const forma = 'M0,-20 L130,-20 L130,-52 L210,0 L130,52 L130,20 L0,20 Z';   // seta apontando para +x
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible', opacity: saida * entra}}>
      <g transform={`translate(${px},${py}) rotate(${-ang}) scale(1.45) translate(-210,0)`}>
        <path d={forma} fill="rgba(0,0,0,0.45)" transform="translate(4,6)" />
        <path d={forma} fill="#FF1E1E" stroke="white" strokeWidth={8} strokeLinejoin="round" />
      </g>
    </svg>
  );
};

// ---------- impacto: flash curto + tremida de câmera ----------
const useTremida = (impactos: number[]) => {
  const frame = useCurrentFrame();
  for (const f of impactos) {
    const k = frame - f;
    if (k >= 0 && k < 9) {
      const a = (1 - k / 9) * 14;
      return {x: Math.sin(k * 2.7) * a, y: Math.cos(k * 3.3) * a};
    }
  }
  return {x: 0, y: 0};
};

const FlashImpacto: React.FC<{f: number}> = ({f}) => {
  const frame = useCurrentFrame();
  const o = interpolate(frame - f, [0, 1, 4], [0, 0.6, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <AbsoluteFill style={{backgroundColor: 'white', opacity: o}} />;
};

// ---------- legenda: uma palavra por vez, com mola ----------
const PalavraNaTela: React.FC<{p: Palavra}> = ({p}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame, fps, config: {damping: 11, stiffness: 220, mass: 0.5}});
  const escala = interpolate(s, [0, 1], [0.55, 1]);
  const subida = interpolate(s, [0, 1], [24, 0]);
  return (
    <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: p.y - 80}}>
      <div style={{
        position: 'relative', fontFamily, fontSize: p.destaque ? 138 : 124, letterSpacing: 2,
        transform: `translateY(${subida}px) scale(${escala}) rotate(${p.destaque ? -2 : 0}deg)`,
      }}>
        {/* PALETA DO CANAL (dono 06/12, /conselho): amarelo ouro + contorno PRETO + ANEL AZUL por fora (lua amarela no céu azul do logo) */}
        <div style={{color: AZUL_CANAL, WebkitTextStroke: `30px ${AZUL_CANAL}`, paintOrder: 'stroke fill', textShadow: '0 8px 18px rgba(0,0,0,0.55)'}}>{p.texto}</div>
        <div style={{position: 'absolute', inset: 0, color: '#FFD700', WebkitTextStroke: '14px black', paintOrder: 'stroke fill'}}>{p.texto}</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- chamada para se inscrever (final) ----------

// X VERMELHO / ✔ VERDE (formatos.md §2): desenha em 6 quadros, dá um "pulo" e some em 1,5 s
const MarcaErro: React.FC<{tipo: string}> = ({tipo}) => {
  const f = useCurrentFrame();
  const t = interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'});
  const pulo = interpolate(f, [6, 10, 14], [1, 1.12, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const some = interpolate(f, [36, 45], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const x = tipo === 'x';
  const cor = x ? '#ff2a2a' : '#2bd94f';
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', opacity: some}}>
      <svg width={520} height={520} viewBox="0 0 100 100" style={{transform: `scale(${pulo})`, filter: 'drop-shadow(0 0 10px rgba(0,0,0,0.8))'}}>
        {x ? (<>
          <line x1="18" y1="18" x2={18 + 64 * t} y2={18 + 64 * t} stroke={cor} strokeWidth="13" strokeLinecap="round" />
          <line x1="82" y1="18" x2={82 - 64 * Math.max(0, t * 1.6 - 0.6)} y2={18 + 64 * Math.max(0, t * 1.6 - 0.6)} stroke={cor} strokeWidth="13" strokeLinecap="round" />
        </>) : (
          <polyline points="16,54 40,78 86,26" fill="none" stroke={cor} strokeWidth="13" strokeLinecap="round" strokeLinejoin="round"
            strokeDasharray="120" strokeDashoffset={120 * (1 - t)} />
        )}
      </svg>
    </AbsoluteFill>
  );
};

// CONTADOR (número/dinheiro/escala): sobe até o valor em 24 quadros, amarelo da legenda, contorno preto
const Contador: React.FC<{de: number; ate: number; prefixo: string; sufixo: string}> = ({de, ate, prefixo, sufixo}) => {
  const f = useCurrentFrame();
  // número pequeno (2 litros) entra pronto (sem "1 LITROS"); ano (1900–2100) sem ponto de milhar
  const v = ate < 10 ? ate : interpolate(f, [0, 24], [de, ate], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const ano = ate >= 1900 && ate <= 2100 && de >= 1000;
  const pulo = interpolate(f, [24, 28, 32], [1, 1.1, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', paddingBottom: 220}}>
      <div style={{position: 'relative', fontFamily: 'Anton, Impact, sans-serif', fontSize: 150, transform: `scale(${pulo})`, letterSpacing: 2}}>
        <div style={{color: AZUL_CANAL, WebkitTextStroke: `26px ${AZUL_CANAL}`, paintOrder: 'stroke fill'}}>{prefixo}{ano ? String(Math.round(v)) : Math.round(v).toLocaleString('pt-BR')}{sufixo}</div>
        <div style={{position: 'absolute', inset: 0, color: '#FFD700', WebkitTextStroke: '10px black', paintOrder: 'stroke fill'}}>
          {prefixo}{ano ? String(Math.round(v)) : Math.round(v).toLocaleString('pt-BR')}{sufixo}
        </div>
      </div>
    </AbsoluteFill>
  );
};

const BotaoInscrever: React.FC<{texto: string}> = ({texto}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const entra = spring({frame, fps, config: {damping: 11, stiffness: 180}});
  const clique = frame >= 14 && frame < 20 ? 0.92 : 1;
  const inscrito = frame >= 17;
  return (
    <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', paddingTop: 1330}}>
      <div style={{
        transform: `scale(${interpolate(entra, [0, 1], [0.3, 1]) * clique})`, opacity: entra,
        backgroundColor: texto === 'INSCREVA-SE' && inscrito ? '#3d3d3d' : '#FF0000', color: 'white', fontFamily, fontSize: 84,
        letterSpacing: 2, padding: '18px 44px', borderRadius: 999, boxShadow: '0 10px 30px rgba(0,0,0,0.5)',
      }}>{texto === 'INSCREVA-SE' ? (inscrito ? '✓ INSCRITO' : '🔔 INSCREVA-SE') : texto}</div>
    </AbsoluteFill>
  );
};

// ---------- "punch" de câmera nas palavras de destaque ----------
const usePunch = (palavras: Palavra[]) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  let z = 1;
  for (const p of palavras) {
    if (!p.destaque || frame < p.f0 || frame > p.f0 + 20) continue;
    const s = spring({frame: frame - p.f0, fps, config: {damping: 12, stiffness: 200}});
    z = Math.max(z, 1 + 0.045 * Math.sin(Math.min(s, 1) * Math.PI));
  }
  return z;
};

const WOOSHES = ['woosh.mp3', 'whip.mp3', 'woosh2.mp3', 'woosh3.mp3'];
// kit de identidade (assets/kit): alterna as 3 variações de cada função; cai no som próprio se faltar
// MIXAGEM POR REGRA: ganho de cada camada vem do plano (edicao/especificacao.json); reserva = valores antigos
const RESERVA: Record<string, number> = {voz: 1, musica_fala: 0.11, musica_pausa: 0.2, som_original: 0.35, whoosh: 0.32,
  pop: 0.55, boom: 0.8, riser: 0.32, ding: 0.85, clique: 0.6};
const M = (plano: Plano, camada: string) => plano.mix?.[camada] ?? RESERVA[camada] ?? 0.5;
// SIDECHAIN: ganho por quadro calculado em viitu/mixagem.py para o fundo ficar sempre ≥ 10 dB abaixo da voz
// volumes em degraus de 1,5 dB: inaudível, mas mantém pequena a fórmula de volume que o Remotion passa ao ffmpeg
// (com valores contínuos a fórmula estoura o limite e o render falha — vd009, 18/11)
const Q = (v: number) => (v <= 0.0005 ? 0 : Math.pow(10, (Math.round((20 * Math.log10(v)) / 1.5) * 1.5) / 20));
const D = (plano: Plano, f: number) => plano.duck?.[Math.max(0, Math.round(f))] ?? 1;
// faixas contínuas: o duck já vem gravado no arquivo *_d.m4a (viitu/mixagem.assar_duck)
const DC = (plano: Plano, f: number) => (plano.duck_assado ? 1 : D(plano, f));
// efeitos curtos (whoosh, sfx de ação, virada, pop, ding): duck próprio, leve (−3 dB sob a voz, piso 0,4)
const DF = (plano: Plano, f: number) => plano.duck_fx?.[Math.max(0, Math.round(f))] ?? D(plano, f);
const kitSom = (plano: Plano, funcao: string, i: number, reserva: string) => {
  const l = plano.kit?.[funcao];
  return l && l.length ? l[i % l.length] : reserva;
};

const FundoComEfeitos: React.FC<{plano: Plano}> = ({plano}) => {
  const frame = useCurrentFrame();
  let zb = 0;
  let ca = 0;
  for (const f of plano.impactos) {
    const k = frame - f;
    if (k >= 0 && k < 10) {
      zb = Math.max(zb, interpolate(k, [0, 1, 10], [0, 70, 0]));
      ca = Math.max(ca, interpolate(k, [0, 1, 10], [0, 22, 0]));
    }
  }
  if (plano.visual?.glitch_no_corte !== false) {          // canais usam corte SECO; glitch só se a especificação pedir
    for (const c of plano.cortes) {
      const k = frame - c;
      if (k >= 0 && k < 4) ca = Math.max(ca, interpolate(k, [0, 1, 4], [0, 9, 0]));
    }
  }
  return (
    <Video src={staticFile('fundo.mp4')} muted
      effects={[
        zoomBlur({amount: zb, disabled: zb < 0.5}),
        chromaticAberration({amount: ca, angle: 0, disabled: ca < 0.5}),
      ]} />
  );
};

// ---------- acabamento de imagem: cor unificada + vinheta + grão (clipes de fontes diferentes viram "um filme") ----------
const Acabamento: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 75% 60% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.42) 100%)'}} />
      <AbsoluteFill style={{opacity: 0.07, mixBlendMode: 'overlay'}}>
        <svg width={1080} height={1920}>
          <filter id="grao"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={frame % 12} /></filter>
          <rect width="100%" height="100%" filter="url(#grao)" />
        </svg>
      </AbsoluteFill>
    </>
  );
};

export const Short: React.FC<{plano: Plano}> = ({plano}) => {
  const {durationInFrames} = useVideoConfig();
  const z = usePunch(plano.palavras);
  const t = useTremida([...plano.impactos, ...(plano.tremidas ?? [])]);
  const falando = (f: number) => plano.palavras.some((p) => f >= p.f0 - 2 && f <= p.f1 + 2);
  // VÁCUO SONORO: o mundo "prende a respiração" 10 quadros antes do impacto e volta com mais força depois
  const vacuo = (f: number) => {
    let v = 1;
    for (const i of plano.impactos) {
      if (f >= i - 10 && f < i) v = Math.min(v, interpolate(f, [i - 10, i - 6], [1, 0.05], {extrapolateRight: 'clamp'}));
      if (f >= i && f < i + 36) v = Math.max(v, interpolate(f, [i, i + 4, i + 36], [0.05, 1.35, 1], {extrapolateRight: 'clamp'}));
    }
    return v;
  };
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <AbsoluteFill style={{transform: `translate(${t.x}px, ${t.y}px) scale(${z * (t.x ? 1.03 : 1)})`,
        filter: `contrast(${plano.visual?.contraste ?? 1.07}) saturate(${plano.visual?.saturacao ?? 1.12})`}}>
        <FundoComEfeitos plano={plano} />
      </AbsoluteFill>
      {/* animações explicativas próprias (motion graphics) cobrem a cena inteira */}
      {(plano.animacoes ?? []).map((a, k) => (
        <Sequence key={`an${k}`} from={a.f0} durationInFrames={Math.max(a.f1 - a.f0, 1)}>
         <CorteCamera cortes={a.cortes}>
          {a.nome === 'contrafogo' && <Contrafogo fase={a.fase as 'faixa' | 'apaga'} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'diferencial3d' && a.fase === 'lama' && <Lama3D dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'diferencial3d' && a.fase !== 'lama' && <Diferencial3D fase={a.fase as 'dentro' | 'lama'} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'passarosjanela' && <PassarosJanela3D dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'turbina3d' && <Turbina3D fase={a.fase as 'ar' | 'quebra' | 'teste' | 'bando'} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'reabastece3d' && <Reabastece3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'cacatanque3d' && <CacaTanque3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'mergulho3d' && <Mergulho3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'trem3d' && <Trem3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'linha3d' && <Linha3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'calca3d' && <Calca3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'pedragelo3d' && <PedraGelo3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'pombosbomba3d' && <PombosBomba3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'portagiratoria3d' && <PortaGiratoria3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'abrams3d' && <Abrams3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'bola3d' && <Bola3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'prensa3d' && <Prensa3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'gude3d' && <Gude3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'bulbo3d' && <Bulbo3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'porta3d' && <Porta3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'porca3d' && <Porca3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'caminhao3d' && <Caminhao3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'vertedouro3d' && <Vertedouro3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'estrada3d' && <Estrada3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'banheiro3d' && <BanheiroTrem3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'canhao3d' && <Canhao3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'stuka3d' && <Stuka3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'tanque3d_v25' && <TanqueExplode3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'porco3d' && <Porco3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'transito3d' && <Transito3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'transitotoy3d' && <TransitoToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'terratoy3d' && <TerraToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'bombeirotoy3d' && <BombeiroToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'migtoy3d' && <MigToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'trenatoy3d' && <TrenaToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'marchatoy3d' && <MarchaToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'torretoy3d' && <TorreToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'friotoy3d' && <FrioToy3D fase={a.fase} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'tanque3d' && <Tanque3D fase={a.fase as FaseTanque} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'starship3d' && <Starship3D fase={a.fase as FaseStarship} dur={a.f1 - a.f0} eventos={a.eventos} />}
          {a.nome === 'contrafogo3d' && <Contrafogo3D fase={a.fase as 'ar' | 'encontro'} dur={a.f1 - a.f0} eventos={a.eventos} />}
         </CorteCamera>
        </Sequence>
      ))}
      <Acabamento />

      {plano.marcas.map((m, k) => (
        <React.Fragment key={k}>
          {m.tipo === 'seta' ? <SetaMarca marca={m} /> : <CirculoMarca marca={m} />}
          <Sequence from={m.f0} durationInFrames={30}><Audio src={staticFile(kitSom(plano, 'pop_marca', k, 'pop.mp3'))} volume={(x) => Q(M(plano,'pop') * DF(plano, m.f0 + x))} /></Sequence>
        </React.Fragment>
      ))}

      {/* com o número grande na tela, a legenda some (dono 24/11: "aparece 625 e 625 m ao mesmo tempo") */}
      {plano.palavras.filter((p) => p.texto && !(plano.contadores ?? []).some((c) => p.f0 >= c.f0 - 2 && p.f0 < c.f1)).map((p, k) => (
        <Sequence key={k} from={p.f0} durationInFrames={Math.max(p.f1 - p.f0, 1)}>
          <PalavraNaTela p={p} />
        </Sequence>
      ))}

      {plano.impactos.map((f, k) => (
        <React.Fragment key={k}>
          <FlashImpacto f={f} />
          <Sequence from={Math.max(f - 50, 0)} durationInFrames={52}><Audio src={staticFile(kitSom(plano, 'riser_tensao', k, 'tensao.mp3'))} volume={(x) => Q(M(plano,'riser') * DF(plano, Math.max(f - 50, 0) + x))} /></Sequence>
          <Sequence from={f} durationInFrames={60}><Audio src={staticFile(kitSom(plano, 'impacto_revelacao', k, 'boom.mp3'))} volume={(x) => {
            // o boom termina (fade) antes da PRÓXIMA palavra depois da pausa: nunca ressoa por cima da fala
            const prox = plano.palavras.find((p) => p.f0 > f + 4)?.f0 ?? f + 60;
            const corte = interpolate(x, [Math.max(prox - f - 8, 2), Math.max(prox - f - 1, 3)], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
            return Q(M(plano,'boom') * DF(plano, f + x) * corte);
          }} /></Sequence>
        </React.Fragment>
      ))}

      {(plano.marcas_erro ?? []).map((m, k) => (
        <Sequence key={`me${k}`} from={m.f} durationInFrames={45}><MarcaErro tipo={m.tipo} /></Sequence>
      ))}
      {(plano.contadores ?? []).map((c, k) => (
        <Sequence key={`ct${k}`} from={c.f0} durationInFrames={Math.max(c.f1 - c.f0, 30)}><Contador de={c.de} ate={c.ate} prefixo={c.prefixo} sufixo={c.sufixo} /></Sequence>
      ))}
      {plano.cta && (
        <Sequence from={plano.cta.f0} durationInFrames={Math.max(1, Math.min(75, (plano.cta.f1 ?? plano.cta.f0 + 75) - plano.cta.f0))}>
          <BotaoInscrever texto={plano.cta.texto} />
          <Audio src={staticFile('pop.mp3')} volume={M(plano,'pop')} />
          <Sequence from={14} durationInFrames={20}><Audio src={staticFile('clique.mp3')} volume={M(plano,'clique')} /></Sequence>
        </Sequence>
      )}

      {/* efeitos sonoros: woosh variado em cada corte (começa um pouco antes) */}
      {plano.cortes.filter((c, i) => !plano.impactos.includes(c) && i < plano.cortes.length - 1).map((c, k) => (   /* whoosh na maioria dos cortes (BÍBLIA §3) */   /* sem whoosh na emenda do loop */
        <Sequence key={k} from={Math.max(c - 4, 0)} durationInFrames={24}>
          <Audio src={staticFile(plano.kit?.whoosh_corte ? plano.kit.whoosh_corte[k % plano.kit.whoosh_corte.length] : WOOSHES[k % WOOSHES.length])} volume={(x) => Q(M(plano,'whoosh') * DF(plano, Math.max(c - 4, 0) + x))} />
        </Sequence>
      ))}

      {/* sons de FUNÇÃO (número → ding, dinheiro → moeda, mito → buzzer...) */}
      {(plano.sfx ?? []).map((e, k) => (
        <Sequence key={`sx${k}`} from={e.f} durationInFrames={e.dur ?? 60}><Audio src={staticFile(e.som)} volume={(x) => Q((e.vol ?? M(plano,'ding')) * DF(plano, e.f + x))} /></Sequence>
      ))}

      <FlashIdentidade />
      <Sequence from={0} durationInFrames={30}><Audio src={staticFile('ding.mp3')} volume={(x) => Q(M(plano,'ding') * DF(plano, x))} /></Sequence>

      {/* FOLEY já mixado em Python: corte em J/L (entra antes do corte) + pan estéreo pelo lado do sujeito */}
      {plano.foley_mix ? (
        <Audio src={staticFile(plano.duck_assado ? 'foley_d.m4a' : 'foley.m4a')}
          volume={(f) => Q(vacuo(f) * (falando(f) ? 0.85 : 1) * DC(plano, f))} />
      ) : (plano.foley ?? []).map((f, k) => (
        <Sequence key={`fo${k}`} from={f.f0} durationInFrames={Math.max(f.f1 - f.f0, 1)}>
          <Audio src={staticFile(f.som)} loop
            volume={(x) => f.vol * interpolate(x, [0, 6, f.f1 - f.f0 - 6, f.f1 - f.f0], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
        </Sequence>
      ))}

      {/* trilha com DUCKING (abaixa sob a voz) + VÁCUO antes do impacto (silêncio → boom → trilha volta mais forte) */}
      <Audio src={staticFile(plano.duck_assado ? 'musica_d.m4a' : 'musica.mp3')} loop
        volume={(f) => {
          // LOOP: a trilha SOBE nos últimos 1,5 s (padrão dos canais grandes) e não some — o fim emenda no começo
          // sobe só DEPOIS da última fala longa (no loop a voz vai até o fim: o sidechain segura o resto)
          const ultimaPausa = plano.palavras.length ? plano.palavras[plano.palavras.length - 1].f1 : durationInFrames;
          const sobe = interpolate(f, [Math.max(durationInFrames - 45, ultimaPausa), Math.max(durationInFrames - 5, ultimaPausa + 1)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
          const base = falando(f) ? M(plano,'musica_fala') : M(plano,'musica_pausa');
          // cresce depois do boom da virada e volta em 2,5 s (dinâmica; igual ao viitu/mixagem.py)
          const pos = (plano.impactos ?? []).reduce((g, i) => (f >= i && f < i + 90 ? 2.0 - 1.0 * Math.pow((f - i) / 90, 2) : g), 1);
          return Q((base + (M(plano,'musica_pausa') * 1.3 - base) * sobe) * pos * vacuo(f) * DC(plano, f));
        }} />
      {/* som original dos clipes por baixo da voz (padrão dos virais: chiado, raspagem, bicho) */}
      <Audio src={staticFile(plano.duck_assado ? 'ambiente_d.m4a' : 'ambiente.m4a')} volume={(f) => Q(M(plano,'som_original') * vacuo(f) * DC(plano, f))} />
      <Audio src={staticFile('audio.m4a')} volume={M(plano,'voz')} />
    </AbsoluteFill>
  );
};
