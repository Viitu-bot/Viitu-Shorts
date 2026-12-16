import React from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd052 — Ejetar de um caça te deixa mais baixo. Estilo BRINQUEDO + BALÕES (padrão desde o vd027), céu HDRI.
// Fases: dispara (foguete embaixo do assento lança o piloto pra cima) · forca (18 G, o peso vira uma tonelada em cima da coluna)
//        coluna (ossinhos empilhados amassam, régua mostra a altura que some) · teste (debug de câmera).
// Eventos (palavras): b1, b2 = quando entra cada balão; fogo = instante da ejeção (dispara).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const OSSO = '#f1e6c8';
const DISCO = '#3aa0e8';

const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; op?: number; emis?: number; rot?: [number, number, number]}> = ({p, s, c, op = 1, emis = 0, rot}) => (
  <mesh position={p} rotation={rot}><boxGeometry args={s} /><meshStandardMaterial color={c} transparent={op < 1} opacity={op} depthWrite={op >= 1} roughness={0.85} emissive={c} emissiveIntensity={emis} /></mesh>
);

// assento ejetor de brinquedo (de frente pra +x: o piloto olha pra +x; o encosto fica em −x). Origem = pé do piloto.
const Assento: React.FC<{fogo: number; pot: number}> = ({fogo, pot}) => (
  <group>
    <Caixa p={[-0.05, 1.25, 0]} s={[1.1, 0.14, 0.9]} c="#37404a" />                       {/* banco */}
    <Caixa p={[-0.6, 2.15, 0]} s={[0.16, 2.5, 0.9]} c="#2a323b" />                       {/* encosto */}
    <Caixa p={[-0.5, 3.3, 0]} s={[0.3, 0.5, 0.7]} c="#444e5a" />                        {/* apoio da cabeça */}
    <Caixa p={[-0.5, 3.75, 0]} s={[0.14, 0.18, 0.5]} c="#ffd23f" emis={0.3} />             {/* argola amarela (puxar) */}
    <Caixa p={[0.75, 0.3, 0]} s={[0.9, 0.08, 1.0]} c="#6b7480" />                         {/* apoio dos pés */}
    {[-0.45, 0.45].map((z) => <Caixa key={z} p={[0.2, 1.55, z]} s={[0.6, 0.1, 0.1]} c="#ffd23f" />)}   {/* alças laterais */}
    {/* foguete embaixo do banco */}
    <mesh position={[-0.55, 0.05, 0]}><cylinderGeometry args={[0.2, 0.24, 0.9, 14]} /><meshStandardMaterial color="#d93a2b" roughness={0.6} metalness={0.4} /></mesh>
    <mesh position={[-0.55, -0.47, 0]}><cylinderGeometry args={[0.16, 0.28, 0.14, 14]} /><meshStandardMaterial color="#2a2f38" metalness={0.7} roughness={0.4} /></mesh>
    {fogo > 0 && (
      <group position={[-0.55, -0.55, 0]}>
        <mesh position={[0, -pot * 0.9, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.3 + pot * 0.1, 0.5 + pot * 1.8, 14]} /><meshBasicMaterial color="#ffb02e" transparent opacity={0.95} /></mesh>
        <mesh position={[0, -pot * 0.55, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.18 + pot * 0.06, 0.35 + pot * 1.1, 12]} /><meshBasicMaterial color="#fff6c2" /></mesh>
      </group>
    )}
  </group>
);

const Rastro: React.FC<{y: number; t: number}> = ({y, t}) => (
  <group>
    {Array.from({length: 9}, (_, i) => {
      const yy = y - 0.7 - i * 0.9;
      if (yy < 0) return null;
      const r = 0.35 + i * 0.12;
      return <mesh key={i} position={[-0.55 + Math.sin(i + t) * 0.12, yy, Math.cos(i * 2) * 0.12]}><sphereGeometry args={[r, 10, 8]} /><meshStandardMaterial color="#e9edf2" transparent opacity={Math.max(0, 0.75 - i * 0.08)} depthWrite={false} /></mesh>;
    })}
  </group>
);

// coluna de brinquedo: n vértebras (ossinho + disco azul entre elas). comp = 0..1 quanto amassou. fratura = quantas ficam vermelhas.
const Coluna: React.FC<{comp: number; fratura: number; n?: number}> = ({comp, fratura, n = 9}) => {
  const hDisc = 0.16 * (1 - 0.7 * comp);
  const hOsso = 0.34 * (1 - 0.1 * comp);
  const passo = hDisc + hOsso;
  return (
    <group>
      {Array.from({length: n}, (_, i) => {
        const y = i * passo;
        const larg = 1.0 - i * 0.045;
        const quebra = i >= 3 && i < 3 + fratura;
        return (
          <group key={i} position={[0, y, 0]}>
            <mesh position={[0, hOsso / 2, 0]}><cylinderGeometry args={[larg * 0.55, larg * 0.6, hOsso, 14]} /><meshStandardMaterial color={quebra ? VERM : OSSO} roughness={0.7} emissive={quebra ? VERM : '#000'} emissiveIntensity={quebra ? 0.45 : 0} /></mesh>
            <mesh position={[-larg * 0.55, hOsso / 2, 0]}><boxGeometry args={[0.22, hOsso * 0.8, 0.22]} /><meshStandardMaterial color={quebra ? VERM : OSSO} roughness={0.7} /></mesh>
            <mesh position={[0, hOsso + hDisc / 2, 0]}><cylinderGeometry args={[larg * 0.5, larg * 0.5, hDisc, 14]} /><meshStandardMaterial color={DISCO} roughness={0.5} /></mesh>
          </group>
        );
      })}
    </group>
  );
};

const Fundo: React.FC = () => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}><planeGeometry args={[400, 400]} /><meshStandardMaterial color="#6fae5b" flatShading /></mesh>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.0, 0]}><planeGeometry args={[14, 220]} /><meshStandardMaterial color="#7d848c" flatShading /></mesh>
    {Array.from({length: 14}, (_, i) => <Caixa key={i} p={[0, 0.01, -80 + i * 12]} s={[0.4, 0.01, 5]} c="#f4f4f4" />)}
  </group>
);

export const EjetorToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const pers = usePersonagem('pers_chibi.glb', 2.0, true, 'piloto');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const sh = Math.sin(f * 0.3);
  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 3, 10], alvo: [number, number, number] = [0, 2, 0];
  let pose: Record<string, [number, number, number]> = {};
  let yAss = 0, fogo = 0, pot = 0, comp = 0, fratura = 0;
  let mostraAss = true, mostraPers = true, mostraColuna = false, peso = 0, seta = 0, regua = 0;
  const sentado = (extra: Record<string, [number, number, number]> = {}) => ({
    'LeftUpLeg': [-1.45, 0, 0.05], 'RightUpLeg': [-1.45, 0, -0.05], 'LeftLeg ': [1.5, 0, 0], 'RightLeg ': [1.5, 0, 0],
    'LeftArm': [-0.25, 0, 0.55], 'RightArm': [-0.25, 0, -0.55], 'LeftForeArm': [-1.1, 0, 0], 'RightForeArm': [-1.1, 0, 0], ...extra,
  } as Record<string, [number, number, number]>);

  if (fase === 'dispara') {
    // 0..fogo: câmera lateral chega perto do assento (piloto firme, mãos nas alças) · fogo: foguete acende, o assento SOBE em arco de parábola e a câmera acompanha
    const f0 = e('fogo', Math.round(dur * 0.35));
    const t = Math.max(0, (f - f0) / fps);
    fogo = f >= f0 ? 1 : 0;
    pot = Math.min(1, t * 3);
    yAss = fogo ? 0.5 * 55 * t * t : 0;                       // sobe forte, escala de brinquedo (m → unidades da cena)
    const ant = f < f0 && f > f0 - 6 ? -0.04 * (1 - (f0 - f) / 6) : 0;   // antecipação: o assento afunda um tiquinho antes
    yAss += ant;
    const seg = Math.max(0, yAss - 1.4);                       // câmera segue com atraso
    cam = [interpolate(k, [0, 1], [6.5, 8.5]), 2.2 + seg * 0.8, 9.5 + (f < f0 ? -k * 2 : 0)];
    alvo = [0, 1.9 + seg * 0.92, 0];
    pose = sentado({'Spine1': [0.02, 0, 0], 'Head 05': [-0.1 * pot, 0, 0]});
    if (fogo) pose['Head 05'] = [-0.25 * pot, 0, sh * 0.04 * pot];
    baloes.push({txt: 'FOGUETE', f0: e('b1', Math.round(dur * 0.18)), s: [0.5, 0.2], cor: 'v', tam: 1.3});
  } else if (fase === 'forca') {
    // assento já no ar (enquadramento fechado): seta vermelha de baixo pra cima "18 G"; o peso do piloto vira um bloco de ~1,4 t sobre a coluna dele
    const f0 = e('b1', Math.round(dur * 0.2)), f1 = e('b2', Math.round(dur * 0.55));
    yAss = 6 + 40 * Math.max(0, f / fps) * 0.0 + k * 3;
    fogo = 1; pot = 0.9;
    peso = interpolate(f, [f1, f1 + 10], [0, 1], suave);
    seta = interpolate(f, [f0, f0 + 8], [0, 1], suave);
    const afunda = peso * 0.08;
    cam = [interpolate(k, [0, 1], [5.2, 4.2]), yAss + 2.2, interpolate(k, [0, 1], [7.5, 6.0])]; alvo = [0, yAss + 2.2 - afunda * 0.5, 0];
    pose = sentado({'Spine1': [0.1 * peso, 0, 0], 'Head 05': [0.2 * peso, 0, 0]});
    baloes.push({txt: '18 G', f0, s: [0.5, 0.22], cor: 'v', tam: 1.6});
    baloes.push({txt: '80 KG = 1,4 TON', f0: f1, s: [0.5, 0.36], cor: 'a', tam: 1.0});
  } else if (fase === 'coluna') {
    // só a coluna de ossinhos: câmera chega, a força empurra de baixo, discos amassam, 2 ossinhos ficam vermelhos, régua marca a altura perdida
    mostraAss = false; mostraPers = false; mostraColuna = true;
    const fA = e('b1', Math.round(dur * 0.12)), fB = e('b2', Math.round(dur * 0.5)), fC = e('b3', Math.round(dur * 0.78));
    comp = interpolate(f, [fA, fA + 12], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    comp = comp + Math.sin((f - fA) * 0.9) * 0.05 * Math.exp(-(f - fA) / 8) * (f > fA ? 1 : 0);
    fratura = f >= fB ? 2 : 0;
    seta = interpolate(f, [fA - 6, fA], [0, 1], cl) * (1 - interpolate(f, [fA + 14, fA + 22], [0, 1], cl));
    regua = interpolate(f, [fC, fC + 8], [0, 1], suave);
    cam = [interpolate(k, [0, 1], [3.4, 2.6]), 2.0, interpolate(k, [0, 1], [8.5, 6.8])]; alvo = [0.2, 1.9, 0];
    baloes.push({txt: 'AMASSA', f0: fA, s: [0.5, 0.2], cor: 'v', tam: 1.5});
    baloes.push({txt: 'QUEBRA', f0: fB, s: [0.5, 0.3], cor: 'v', tam: 1.2});
    baloes.push({txt: '−2,5 CM', f0: fC, s: [0.5, 0.5], cor: 'a', tam: 1.3});
  } else if (fase === 'teste') {
    cam = [(eventos.cx ?? 0) / 100, (eventos.cy ?? 300) / 100, (eventos.cz ?? 1000) / 100]; alvo = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 200) / 100, 0];
    pose = eventos.sempose ? {} : eventos.pernas ? {'LeftUpLeg': [-1.45, 0, 0], 'RightUpLeg': [-1.45, 0, 0]} : sentado(); fogo = eventos.fogo ? 1 : 0; pot = 0.8; yAss = (eventos.y ?? 0) / 100;
    mostraColuna = !!eventos.col; comp = (eventos.comp ?? 0) / 100; fratura = eventos.fr ?? 0; regua = (eventos.reg ?? 0);
    if (mostraColuna) { mostraAss = false; mostraPers = false; }
  }
  if (pers && mostraPers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers;
  const alturaCol = 9 * (0.5 * (1 - 0.7 * comp * 0.0)) ;                  // referência
  const passoVivo = (0.16 * (1 - 0.7 * comp)) + 0.34 * (1 - 0.1 * comp);
  const passo0 = 0.5;
  const topoVivo = 9 * passoVivo, topo0 = 9 * passo0;
  void alturaCol;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#8fd3ff 0%,#cdeeff 60%,#eaf8ff 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 600}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={mostraAss} forca={0.6} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.5]} />
        <directionalLight position={[6, 12, 14]} intensity={2.2} color="#ffffff" />
        {mostraAss && <Fundo />}
        {mostraAss && (
          <group position={[0, yAss, 0]}>
            <Assento fogo={fogo} pot={pot} />
            {pers && mostraPers && (
              <group position={[-0.2, 1.37, 0]} rotation={[0, Math.PI / 2, 0]}><primitive object={pers.cena} /></group>
            )}
            {peso > 0 && (
              <group position={[-0.1, 5.0 - peso * 1.5, 0]}>
                <Caixa p={[0, 0, 0]} s={[1.3, 0.8, 1.1]} c="#59616c" />
                <Caixa p={[0, 0.42, 0]} s={[1.0, 0.1, 0.8]} c="#2a2f38" />
                <Caixa p={[0, 0, 0.56]} s={[0.9, 0.35, 0.02]} c="#ffd23f" />
              </group>
            )}
          </group>
        )}
        {mostraAss && yAss > 3 && <Rastro y={yAss} t={f * 0.2} />}
        {seta > 0 && mostraAss && (
          <group position={[-0.55, yAss - 1.6 - (1 - seta) * 0.6, 0]}>
            <mesh><cylinderGeometry args={[0.12, 0.12, 1.0, 10]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
            <mesh position={[0, 0.65, 0]}><coneGeometry args={[0.3, 0.45, 12]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
          </group>
        )}
        {mostraColuna && (
          <group position={[0, 0.2, 0]}>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}><circleGeometry args={[2.6, 28]} /><meshStandardMaterial color="#e8d9b8" roughness={1} /></mesh>
            <Coluna comp={comp} fratura={fratura} />
            {/* peso no topo: desce junto com a coluna que amassa */}
            <group position={[0, topoVivo + 0.35, 0]}>
              <Caixa p={[0, 0, 0]} s={[1.5, 0.5, 1.2]} c="#59616c" />
              <Caixa p={[0, 0, 0.62]} s={[1.1, 0.25, 0.02]} c="#ffd23f" />
            </group>
            {seta > 0 && (
              <group position={[0, -0.1, 1.2]}>
                <mesh position={[0, -0.5, 0]}><cylinderGeometry args={[0.14, 0.14, 0.9, 10]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
                <mesh position={[0, 0.1, 0]}><coneGeometry args={[0.34, 0.5, 12]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
              </group>
            )}
            {/* régua: traço do topo original (tracejado verde) e do topo novo (vermelho) */}
            {regua > 0 && (
              <group position={[1.7, 0, 0.4]}>
                <Caixa p={[0, topo0 / 2, 0]} s={[0.07, topo0, 0.07]} c="#ffffff" />
                {Array.from({length: 10}, (_, i) => <Caixa key={i} p={[0.12, (i * topo0) / 9, 0]} s={[0.25, 0.04, 0.04]} c="#111" />)}
                <Caixa p={[-1.7, topo0 + 0.35, 0]} s={[3.4 * regua, 0.05, 0.05]} c="#2fcf6a" emis={0.6} />
                <Caixa p={[-1.7, topoVivo + 0.35, 0]} s={[3.4 * regua, 0.05, 0.05]} c={VERM} emis={0.6} />
              </group>
            )}
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
