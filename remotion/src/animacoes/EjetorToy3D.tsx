import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd052 — Ejetar de um caça te deixa mais baixo. v2 (reclamação #43, dono 17/12: "falta dinamismo… ele voando com o caça,
// a câmera na janela mostrando que está em movimento, e quando for falar do ponto ele ejeta do avião").
// F-16 REAL (f16.glb, rickslash CC BY) VOANDO: nuvens, chão e riscos de vento passando; o personagem do canal na cabine.
// Fases: voo (câmera na janela da cabine → raio-X mostra o foguete embaixo do assento → canopi voa e o assento DISPARA pra fora)
//        forca (o assento subindo no céu, o caça indo embora lá embaixo; 18 G e o peso de uma tonelada)
//        coluna (a coluna de ossinhos em cima do banco, subindo no tranco: amassa, quebra, régua da altura)
//        reto (na cabine: o piloto encolhido endireita a coluna e o assento dispara) · teste (debug de câmera).
// Eventos (palavras): b1, b2, b3 = balões; foguete = raio-X do foguete (voo); fogo = instante da ejeção (voo, reto).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const OSSO = '#f1e6c8';
const DISCO = '#3aa0e8';
const COMP = 24;                         // comprimento do F-16 em unidades da cena (brinquedo: cabe o cabeção do personagem)
const SA = 0.62;                         // escala do assento+personagem dentro da cabine
const S0: [number, number, number] = [4.35, -1.25, 0];   // pé do assento dentro da cabine (nariz do caça = +x)
const VEL = 70;                          // velocidade aparente do ar (unidades/s) — nuvens e chão passando

const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; op?: number; emis?: number; rot?: [number, number, number]}> = ({p, s, c, op = 1, emis = 0, rot}) => (
  <mesh position={p} rotation={rot}><boxGeometry args={s} /><meshStandardMaterial color={c} transparent={op < 1} opacity={op} depthWrite={op >= 1} roughness={0.85} emissive={c} emissiveIntensity={emis} /></mesh>
);

// assento ejetor de brinquedo (o piloto olha pra +x; o encosto fica em −x). Origem = pé do piloto.
const Assento: React.FC<{fogo: number; pot: number; brilho?: number; f: number}> = ({fogo, pot, brilho = 0, f}) => (
  <group>
    <Caixa p={[-0.05, 1.25, 0]} s={[1.1, 0.14, 0.9]} c="#37404a" />
    {/* encosto termina ABAIXO da nuca (reclamação #45: a caixa de cima virava um "capacete" quadrado na cabeça do personagem) */}
    <Caixa p={[-0.6, 1.75, 0]} s={[0.16, 1.7, 0.9]} c="#2a323b" />
    <Caixa p={[-0.6, 2.62, 0]} s={[0.18, 0.08, 0.7]} c="#ffd23f" emis={0.3} />
    <Caixa p={[0.75, 0.3, 0]} s={[0.9, 0.08, 1.0]} c="#6b7480" />
    {[-0.45, 0.45].map((z) => <Caixa key={z} p={[0.2, 1.55, z]} s={[0.6, 0.1, 0.1]} c="#ffd23f" />)}
    {/* foguete embaixo do banco (amarelo e preto, de foguete): brilha por cima de tudo no raio-X */}
    <group position={[-0.35, 0.68, 0]} rotation={[0, 0, 0]}>
      <mesh renderOrder={brilho > 0.3 ? 20 : 0}><cylinderGeometry args={[0.26, 0.26, 0.8, 16]} /><meshStandardMaterial color="#ffd23f" roughness={0.5} emissive="#ffb000" emissiveIntensity={brilho * (0.9 + 0.5 * Math.sin(f * 0.5))} depthTest={brilho < 0.3} transparent={brilho > 0.3} /></mesh>
      {[-0.22, 0.02, 0.26].map((y) => <mesh key={y} position={[0, y, 0]} renderOrder={brilho > 0.3 ? 21 : 0}><cylinderGeometry args={[0.27, 0.27, 0.08, 16]} /><meshStandardMaterial color="#111" depthTest={brilho < 0.3} transparent={brilho > 0.3} /></mesh>)}
      <mesh position={[0, -0.5, 0]} renderOrder={brilho > 0.3 ? 21 : 0}><cylinderGeometry args={[0.16, 0.3, 0.22, 16]} /><meshStandardMaterial color="#2a2f38" metalness={0.7} roughness={0.4} depthTest={brilho < 0.3} transparent={brilho > 0.3} /></mesh>
    </group>
    {fogo > 0 && (
      <group position={[-0.35, 0.1, 0]}>
        <mesh position={[0, -pot * 1.0, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.34 + pot * 0.12, 0.6 + pot * 2.2 + Math.sin(f * 1.7) * 0.15, 14]} /><meshBasicMaterial color="#ffb02e" transparent opacity={0.95} /></mesh>
        <mesh position={[0, -pot * 0.6, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.2 + pot * 0.07, 0.4 + pot * 1.3, 12]} /><meshBasicMaterial color="#fff6c2" /></mesh>
      </group>
    )}
  </group>
);

// fumaça que o foguete deixa (em coordenadas do mundo: bolas que ficam pra trás e pra baixo)
const Fumaca: React.FC<{base: [number, number, number]; t: number; dx: number}> = ({base, t, dx}) => (
  <group>
    {Array.from({length: 14}, (_, i) => {
      const age = i * 0.05;
      if (age > t) return null;
      const r = 0.25 + age * 3.2;
      return <mesh key={i} position={[base[0] + dx * age * 8 + Math.sin(i * 1.7) * 0.2, base[1] - age * 9, base[2] + Math.cos(i * 2.3) * 0.25]}><sphereGeometry args={[r, 10, 8]} /><meshStandardMaterial color="#eef1f5" transparent opacity={Math.max(0, 0.8 - age * 0.9)} depthWrite={false} /></mesh>;
    })}
  </group>
);

// coluna de brinquedo: n vértebras (ossinho + disco azul). comp = 0..1 quanto amassou. fratura = quantas ficam vermelhas.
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

// NUVENS passando: tufos que andam com o vento relativo (vx: pra trás do caça; vy: pra baixo quando o assento sobe) e voltam do outro lado
const NUV = Array.from({length: 26}, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453; const r1 = a - Math.floor(a);
  const b = Math.sin(i * 78.233) * 12543.123; const r2 = b - Math.floor(b);
  const c = Math.sin(i * 39.425) * 9871.77; const r3 = c - Math.floor(c);
  const longe = i % 3 !== 0;
  return {x: r1 * 160 - 80, y: r2 * 70 - 35, z: longe ? -18 - r3 * 50 : 12 + r3 * 22, r: longe ? 4 + r3 * 5 : 2 + r3 * 2.5};
});
const Nuvens: React.FC<{dx: number; dy: number; centro: [number, number, number]}> = ({dx, dy, centro}) => (
  <group>
    {NUV.map((n, i) => {
      const x = ((((n.x - dx) % 160) + 240) % 160) - 80 + centro[0];
      const y = ((((n.y - dy) % 70) + 105) % 70) - 35 + centro[1];
      return (
        <group key={i} position={[x, y, n.z]}>
          <mesh><sphereGeometry args={[n.r, 12, 10]} /><meshStandardMaterial color="#ffffff" roughness={1} transparent opacity={0.92} /></mesh>
          <mesh position={[n.r * 0.9, -n.r * 0.2, 0.3]}><sphereGeometry args={[n.r * 0.7, 12, 10]} /><meshStandardMaterial color="#f4f7fb" roughness={1} transparent opacity={0.92} /></mesh>
          <mesh position={[-n.r * 0.85, -n.r * 0.25, -0.2]}><sphereGeometry args={[n.r * 0.6, 12, 10]} /><meshStandardMaterial color="#eef2f7" roughness={1} transparent opacity={0.92} /></mesh>
        </group>
      );
    })}
  </group>
);

// RISCOS DE VENTO perto da câmera (sensação de velocidade)
const Riscos: React.FC<{dx: number; dy: number; centro: [number, number, number]; vert: boolean}> = ({dx, dy, centro, vert}) => (
  <group>
    {Array.from({length: 14}, (_, i) => {
      const r = ((Math.sin(i * 91.7) * 4375.5) % 1 + 1) % 1;
      const q = ((Math.sin(i * 17.3) * 2311.1) % 1 + 1) % 1;
      const x = vert ? centro[0] - 4 + r * 8 : ((((r * 60 - dx * 1.6) % 60) + 90) % 60) - 30 + centro[0];
      const y = vert ? ((((q * 40 - dy * 1.6) % 40) + 60) % 40) - 20 + centro[1] : centro[1] - 4 + q * 8;
      return <mesh key={i} position={[x, y, 3 + (i % 4)]}><boxGeometry args={vert ? [0.03, 3.5, 0.03] : [3.5, 0.03, 0.03]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.55} /></mesh>;
    })}
  </group>
);

// CHÃO lá embaixo: colcha de plantações (textura desenhada), andando pra trás
const useChao = () => useMemo(() => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const g = c.getContext('2d')!;
  const cores = ['#6fae5b', '#88b85a', '#b9a65a', '#5e9a4f', '#a8c46a', '#7c9b4a', '#c7b06e'];
  for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) { g.fillStyle = cores[(i * 3 + j * 5) % cores.length]; g.fillRect(i * 64, j * 64, 64, 64); }
  g.strokeStyle = '#4d6b3a'; g.lineWidth = 3; for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(i * 64, 0); g.lineTo(i * 64, 512); g.stroke(); g.beginPath(); g.moveTo(0, i * 64); g.lineTo(512, i * 64); g.stroke(); }
  g.strokeStyle = '#7a8088'; g.lineWidth = 8; g.beginPath(); g.moveTo(0, 300); g.bezierCurveTo(160, 260, 340, 380, 512, 330); g.stroke();
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(30, 30); t.colorSpace = THREE.SRGBColorSpace; return t;
}, []);

export const EjetorToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const usaJato = fase !== 'coluna';
  const jatoM = useModelo(usaJato ? 'f16.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', 2.0, true, 'piloto');
  const chao = useChao();
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const T = f / fps;

  // F-16: escala, nariz em +x, materiais próprios (raio-X) e o CANOPI separado (voa na ejeção)
  const jato = useMemo(() => {
    if (!jatoM) return null;
    const raiz = jatoM.clone(true) as THREE.Group;
    const t = jatoM.userData.tamanho as THREE.Vector3;
    raiz.scale.setScalar(COMP / Math.max(t.x, t.y, t.z));
    const rot = new THREE.Group(); rot.add(raiz); rot.rotation.y = Math.PI / 2;      // nariz do modelo (+z) → +x da cena
    const pivo = new THREE.Group(); pivo.add(rot);
    const mats: THREE.Material[] = [];
    raiz.traverse((o: any) => { if (o.isMesh) { o.material = o.material.clone(); o.material.transparent = true; mats.push(o.material); } });
    pivo.updateMatrixWorld(true);
    const nomes = ['front_part', 'back_part', 'cab_keep'];
    const pecas: THREE.Object3D[] = [];
    raiz.traverse((o) => { if (nomes.includes(o.name)) pecas.push(o); });
    const caixa = new THREE.Box3(); pecas.forEach((p) => caixa.expandByObject(p));
    const centro = caixa.getCenter(new THREE.Vector3());
    const canopi = new THREE.Group(); canopi.position.copy(centro); pivo.add(canopi); pivo.updateMatrixWorld(true);
    pecas.forEach((p) => canopi.attach(p));
    // vidro claro: dá pra ver o piloto lá dentro (o modelo vem com vidro escuro)
    const vidros: THREE.Material[] = [];
    pecas.forEach((p) => p.traverse((o: any) => { if (o.isMesh && p.name !== 'cab_keep') { o.material.color = new THREE.Color('#dcefff'); o.material.map = null; o.material.opacity = 0.28; o.material.depthWrite = false; o.material.metalness = 0.2; o.material.roughness = 0.05; o.material.needsUpdate = true; vidros.push(o.material); } }));
    return {pivo, mats: mats.filter((m) => !vidros.includes(m)), canopi, c0: centro.clone()};
  }, [jatoM]);

  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 3, 12], alvo: [number, number, number] = [0, 0, 0];
  let pose: Record<string, [number, number, number]> = {};
  let seat: [number, number, number] = [...S0];             // pé do assento (mundo)
  let seatRz = 0, fogo = 0, pot = 0, brilho = 0, xray = 0, comp = 0, fratura = 0, regua = 0, peso = 0, seta = 0;
  let canT = 0;                                             // 0..1 canopi saindo
  let jx = 0, jy = 0;                                       // posição do caça (mundo)
  let dx = T * VEL, dy = 0;                                 // quanto o mundo andou (nuvens/chão)
  let mostraJato = usaJato, mostraPers = true, mostraColuna = false, riscosVert = false, fumaca = 0, tFogo = 0;
  let tremor = 0;
  let paraq: null | {P: [number, number, number]; abre: number; giro: number; seatQ: [number, number, number]; seatR: number} = null;
  const sentado = (extra: Record<string, [number, number, number]> = {}) => ({
    'LeftUpLeg': [-1.45, 0, 0.05], 'RightUpLeg': [-1.45, 0, -0.05], 'LeftLeg ': [1.5, 0, 0], 'RightLeg ': [1.5, 0, 0],
    'LeftArm': [-0.25, 0, 0.55], 'RightArm': [-0.25, 0, -0.55], 'LeftForeArm': [-1.1, 0, 0], 'RightForeArm': [-1.1, 0, 0], ...extra,
  } as Record<string, [number, number, number]>);

  // ejeção: a partir de fA (quadro) o canopi voa; 4 quadros depois o foguete acende e o assento sai em arco (sobe forte, fica pra trás do caça)
  const ejeta = (fA: number) => {
    canT = interpolate(f, [fA, fA + 9], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    const fF = fA + 4;
    tFogo = Math.max(0, (f - fF) / fps);
    fogo = f >= fF ? 1 : 0;
    pot = Math.min(1, tFogo * 4);
    const subida = 0.5 * 60 * Math.min(tFogo, 0.35) ** 2 + (tFogo > 0.35 ? 60 * 0.35 * (tFogo - 0.35) : 0);
    const atras = 0.5 * 18 * tFogo * tFogo;
    seat = [S0[0] - atras, S0[1] + subida, 0];
    seatRz = Math.min(0.3, tFogo * 0.45);                   // o vento empurra o assento pra trás (gira um pouco)
    fumaca = tFogo;
    tremor = f >= fF ? Math.exp(-(f - fF) / 6) : 0;
  };

  if (fase === 'voo' || fase === 'reto') {
    const fA = e('fogo', Math.round(dur * 0.6));
    const fX = fase === 'voo' ? e('foguete', Math.round(dur * 0.3)) : 99999;
    const fR = fase === 'reto' ? e('b1', Math.round(dur * 0.25)) : 99999;
    ejeta(fA);
    xray = fX + 6 < fA - 3 ? interpolate(f, [fX, fX + 6, fA - 3, fA + 1], [0, 1, 1, 0], cl) : 0;
    brilho = xray;
    const reto = interpolate(f, [fR, fR + 8], [0, 1], suave);
    const curva = fase === 'reto' ? 0.55 * (1 - reto) : 0;              // reto: começa encolhido e endireita
    pose = sentado({'Spine1': [curva, 0, 0], 'Spine': [curva * 0.5, 0, 0], 'Head 05': [fogo ? -0.3 * pot : curva * 0.4 + Math.sin(f * 0.13) * 0.04, Math.sin(f * 0.07) * 0.12 * (1 - fogo), 0],
      'RightArm': [-0.6, 0, -0.35], 'RightForeArm': [-1.3, 0, 0]});
    const bal = Math.sin(f * 0.21) * 0.06 + Math.sin(f * 0.37) * 0.03;   // turbulência leve do caça
    jy = bal;
    // CÂMERA: na janela (fora da cabine, de lado, um pouco acima) → no raio-X desce pro foguete → na ejeção abre e sobe junto
    const janela: [number, number, number] = [S0[0] + 3.6, S0[1] + 2.2 + bal, 6.6 - k * 1.2];
    const janelaAlvo: [number, number, number] = [S0[0] + 0.2, S0[1] + 1.2 + bal, 0];
    const raio: [number, number, number] = [S0[0] + 1.1, S0[1] - 0.35, 4.4];
    const raioAlvo: [number, number, number] = [S0[0] - 0.25, S0[1] + 0.55, 0];
    const mx = fX + 8 < fA - 2 ? interpolate(f, [fX, fX + 8, fA - 2, fA + 2], [0, 1, 1, 0], suave) : 0;
    cam = [janela[0] + (raio[0] - janela[0]) * mx, janela[1] + (raio[1] - janela[1]) * mx, janela[2] + (raio[2] - janela[2]) * mx];
    alvo = [janelaAlvo[0] + (raioAlvo[0] - janelaAlvo[0]) * mx, janelaAlvo[1] + (raioAlvo[1] - janelaAlvo[1]) * mx, 0];
    if (f >= fA) {
      const ab = interpolate(f, [fA, fA + 16], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
      // câmera acompanha o assento (x e y) e abre: o caça segue reto e sai do quadro pela frente
      // enquadra o assento E o caça juntos: mira no meio dos dois e afasta conforme eles se separam
      const sep = Math.hypot(seat[0] - S0[0], seat[1] - S0[1]);
      const mx2 = (seat[0] + S0[0]) / 2, my2 = (seat[1] + S0[1]) / 2;
      const camA: [number, number, number] = [mx2 + 3.6 + ab * 4, my2 + 2.2 + ab * 1.5, 6.6 + ab * 8 + sep * 0.95];
      const alvoA: [number, number, number] = [mx2 + 0.2 + ab * 1.5, my2 + 1.2, 0];
      // depois de ~0,6 s a câmera larga o caça (ele some lá embaixo) e sobe junto com o piloto
      const so = interpolate(f, [fA + 16, fA + 30], [0, 1], suave);
      const camB: [number, number, number] = [seat[0] + 4.0, seat[1] + 0.6, 10.5];
      const alvoB: [number, number, number] = [seat[0] + 0.3, seat[1] + 0.7, 0];
      cam = [camA[0] + (camB[0] - camA[0]) * so, camA[1] + (camB[1] - camA[1]) * so, camA[2] + (camB[2] - camA[2]) * so];
      alvo = [alvoA[0] + (alvoB[0] - alvoA[0]) * so, alvoA[1] + (alvoB[1] - alvoA[1]) * so, 0];
    }
    if (fase === 'voo') baloes.push({txt: 'FOGUETE', f0: fX - 5, f1: fA - 1, w: new THREE.Vector3(S0[0] + 0.25, S0[1] + 0.05, 0.4), cor: 'v', tam: 1.3});
    if (fase === 'reto') baloes.push({txt: 'COLUNA RETA', f0: fR + 6, f1: fA + 4, s: [0.5, 0.2], cor: 'g', tam: 1.2});
  } else if (fase === 'forca') {
    // o assento já fora do caça, subindo; o F-16 vai embora lá embaixo; nuvens e riscos descem (subida forte)
    const f0 = e('b1', Math.round(dur * 0.2)), f1 = e('b2', 99999);
    fogo = 1; pot = 0.9; tFogo = 1 + T; fumaca = 0.7;
    const sobe = 26 * T;
    seat = [0, 30 + sobe, 0]; seatRz = -0.12;
    dy = 40 * T; dx = 8 * T;
    jx = 30 + 55 * T; jy = 4 - 6 * T;                                    // o caça segue e some pra frente/baixo
    riscosVert = true;
    peso = interpolate(f, [f1, f1 + 10], [0, 1], suave);
    seta = interpolate(f, [f0, f0 + 8], [0, 1], suave);
    tremor = 0.35;
    const bal = Math.sin(f * 0.5) * 0.05;
    cam = [interpolate(k, [0, 1], [3.6, 2.9]) + bal, seat[1] + 1.7, interpolate(k, [0, 1], [5.6, 4.6])]; alvo = [-0.25, seat[1] + 1.25 - peso * 0.06, 0];
    pose = sentado({'Spine1': [0.12 * peso + 0.05, 0, 0], 'Head 05': [0.25 * peso + 0.1, 0, 0]});
    baloes.push({txt: '18 G', f0, w: new THREE.Vector3(-0.35 * SA, seat[1] - 0.9, 0), cor: 'v', tam: 1.6});
    baloes.push({txt: '80 KG = 1,4 TON', f0: f1, s: [0.5, 0.22], cor: 'a', tam: 1.0});
  } else if (fase === 'coluna') {
    // a coluna de ossinhos em cima do banco do assento, ainda subindo no céu: o tranco amassa os discos, 2 ossinhos quebram, régua da altura
    mostraPers = false; mostraColuna = true;
    const fA = e('b1', Math.round(dur * 0.12)), fB = e('b2', 99999), fC = e('b3', 99999);
    comp = interpolate(f, [fA, fA + 12], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    comp = comp + Math.sin((f - fA) * 0.9) * 0.05 * Math.exp(-(f - fA) / 8) * (f > fA ? 1 : 0);
    fratura = f >= fB ? 2 : 0;
    seta = interpolate(f, [fA - 6, fA], [0, 1], cl) * (1 - interpolate(f, [fA + 14, fA + 22], [0, 1], cl));
    regua = interpolate(f, [fC, fC + 8], [0, 1], suave);
    fogo = 1; pot = interpolate(f, [fA - 4, fA], [0.5, 1], cl); tFogo = 1;
    const sobe = 18 * T;
    seat = [0, 30 + sobe, 0];
    dy = 34 * T; dx = 4 * T; riscosVert = true;
    tremor = f >= fA ? Math.exp(-(f - fA) / 7) : 0.15;
    if (f >= fB && f < fB + 8) tremor = Math.max(tremor, Math.exp(-(f - fB) / 5));
    const ang = interpolate(k, [0, 1], [0.55, 0.15]);                    // órbita lenta em volta da coluna
    const rr = interpolate(k, [0, 1], [15.0, 12.5]);
    cam = [Math.sin(ang) * rr, seat[1] + 5.6, Math.cos(ang) * rr]; alvo = [0.2, seat[1] + 4.6, 0];
    baloes.push({txt: 'AMASSA', f0: fA, ...(fC < 99999 ? {f1: fC - 1} : {}), w: new THREE.Vector3(1.4, seat[1] + 4.6, 0), cor: 'v', tam: 1.5});
    baloes.push({txt: 'QUEBRA', f0: fB, w: new THREE.Vector3(1.3, seat[1] + 3.2, 0), cor: 'v', tam: 1.2});
    baloes.push({txt: '−2,5 CM', f0: fC, s: [0.5, 0.5], cor: 'a', tam: 1.3});
  } else if (fase === 'paraquedas') {
    // CTA: o piloto já salvo, descendo de paraquedas no céu; o assento vazio cai lá embaixo; no b1 ele faz joinha (balão MAIS ALTO)
    mostraJato = false; mostraPers = false;
    const fJ = e('b1', Math.round(dur * 0.5));
    const abre = interpolate(f, [0, 10], [0.75, 1], {...cl, easing: Easing.out(Easing.back(1.6))});
    const P: [number, number, number] = [0, 30 - 2.2 * T + Math.sin(f * 0.08) * 0.12, 0];
    const giro = Math.sin(f * 0.05) * 0.18;
    const jo = interpolate(f, [fJ, fJ + 7], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    pose = {'LeftArm': [-1.0, -0.6, 1.2], 'LeftForeArm': [-0.4, 0, 0],
      'RightArm': [-0.1 * jo, 0.6 * jo, -1.2 * jo],                                   // punho erguido de comemoração
      'LeftUpLeg': [-0.15 + Math.sin(f * 0.11) * 0.08, 0, 0.05], 'RightUpLeg': [-0.1 - Math.sin(f * 0.11) * 0.08, 0, -0.05],
      'LeftLeg ': [0.25, 0, 0], 'RightLeg ': [0.2, 0, 0], 'Head 05': [0.05, -0.25 * jo, 0]};
    const tq = T + 0.6;
    paraq = {P, abre, giro, seatQ: [2.4 + 0.4 * tq, P[1] - 1.0 - 1.7 * tq * tq, -0.8], seatR: tq * 2.1};
    dy = -6 * T; dx = 2 * T;
    const kk = interpolate(k, [0, 1], [0, 1]);
    cam = [2.2 - kk * 0.6, P[1] + 2.2, 18.5 - kk * 1.5]; alvo = [0, P[1] + 1.55, 0];
    seat = [P[0], P[1] - 16, 0];
    baloes.push({txt: 'MAIS ALTO', f0: fJ + 2, w: new THREE.Vector3(2.3, P[1] + 1.2, 0.3), cor: 'g', tam: 1.3});
  } else if (fase === 'teste') {
    cam = [(eventos.cx ?? 1200) / 100, (eventos.cy ?? 300) / 100, (eventos.cz ?? 1800) / 100]; alvo = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 0) / 100, 0];
    pose = sentado(); xray = (eventos.xray ?? 0) / 100; brilho = xray;
    if (eventos.fogo !== undefined) ejeta(eventos.fogo);
  }
  // tremida (foguete/impacto): pequena, amortecida
  if (tremor > 0) {
    const a = 0.07 * tremor;
    cam = [cam[0] + Math.sin(f * 2.7) * a, cam[1] + Math.sin(f * 3.3) * a, cam[2]];
  }
  if (pers && (mostraPers || paraq)) posar(pers, pose);
  if (jato) {
    jato.mats.forEach((m: any) => { m.opacity = 1 - 0.78 * xray; m.depthWrite = xray < 0.5; });
    const c = jato.canopi;
    c.position.set(jato.c0.x - canT * 5.5, jato.c0.y + canT * 4.2, jato.c0.z);
    c.rotation.set(0, 0, canT * 1.4);
    c.visible = canT < 0.98;
  }
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (!usaJato || !!jato);
  chao.offset.set(-dx / 40, 0);
  const passoVivo = (0.16 * (1 - 0.7 * comp)) + 0.34 * (1 - 0.1 * comp);
  const topoVivo = 9 * passoVivo, topo0 = 9 * 0.5;
  const centroNuv: [number, number, number] = [seat[0], seat[1], 0];
  const fogoBase: [number, number, number] = [seat[0] - 0.35 * SA, seat[1] + 0.05, 0];

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#5fb3ee 0%,#a9dbff 60%,#dff3ff 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 900}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.5]} />
        <directionalLight position={[6, 14, 10]} intensity={2.4} color="#ffffff" />
        {/* chão bem lá embaixo */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -160, 0]}><planeGeometry args={[2400, 2400]} /><meshStandardMaterial map={chao} roughness={1} /></mesh>
        <Nuvens dx={dx} dy={dy} centro={centroNuv} />
        <Riscos dx={dx} dy={dy} centro={[cam[0] - 3, cam[1], 0]} vert={riscosVert} />
        {jato && mostraJato && (
          <group position={[jx, jy, 0]}>
            <primitive object={jato.pivo} />
            {/* pós-combustor */}
            <mesh position={[-COMP * 0.47, -0.55, 0]} rotation={[0, 0, Math.PI / 2]}><coneGeometry args={[0.55, 2.4 + Math.sin(f * 1.9) * 0.3, 14]} /><meshBasicMaterial color="#ff9d2e" transparent opacity={0.85} /></mesh>
            <mesh position={[-COMP * 0.46, -0.55, 0]} rotation={[0, 0, Math.PI / 2]}><coneGeometry args={[0.32, 1.4, 12]} /><meshBasicMaterial color="#fff2b8" /></mesh>
          </group>
        )}
        {paraq && (() => {
          const {P, abre, giro, seatQ, seatR} = paraq;
          const topo = 5.6, R = 2.7 * abre;
          const ombro = new THREE.Vector3(0, 0.9, -0.45);
          return (
            <>
              <group position={P} rotation={[0, giro, Math.sin(f * 0.06) * 0.06]}>
                {pers && <group position={[0, 0.2, 0]} rotation={[0, 0.3, 0]} scale={1.7}><primitive object={pers.cena} /></group>}
                {/* cúpula do paraquedas: gomos vermelho e branco */}
                {Array.from({length: 12}, (_, i) => (
                  <mesh key={i} position={[0, topo, 0]} scale={[1, 0.62, 1]}>
                    <sphereGeometry args={[R, 6, 10, (i * Math.PI * 2) / 12, Math.PI * 2 / 12, 0, Math.PI / 2]} />
                    <meshStandardMaterial color={i % 2 ? '#ffffff' : VERM} roughness={0.7} side={THREE.DoubleSide} />
                  </mesh>
                ))}
                {/* cordas: da borda da cúpula até os ombros */}
                {Array.from({length: 8}, (_, i) => {
                  const a = (i * Math.PI * 2) / 8;
                  const borda = new THREE.Vector3(Math.cos(a) * R * 0.98, topo, Math.sin(a) * R * 0.98);
                  const d = borda.clone().sub(ombro), meio = borda.clone().add(ombro).multiplyScalar(0.5);
                  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize());
                  return <mesh key={i} position={meio} quaternion={q}><cylinderGeometry args={[0.015, 0.015, d.length(), 4]} /><meshStandardMaterial color="#e9e4d8" /></mesh>;
                })}
              </group>
              {/* o assento vazio caindo lá embaixo, girando */}
              <group position={seatQ} rotation={[seatR * 0.4, 0.5, seatR]} scale={SA}>
                <Assento fogo={0} pot={0} brilho={0} f={f} />
              </group>
            </>
          );
        })()}
        {/* assento + personagem */}
        {!paraq && <group position={seat} rotation={[0, 0, seatRz]}>
          <group scale={mostraColuna ? 1.4 : SA}>
            <Assento fogo={fogo} pot={pot} brilho={brilho} f={f} />
            {pers && mostraPers && (
              <group position={[-0.2, 1.37, 0]} rotation={[0, Math.PI / 2, 0]}><primitive object={pers.cena} /></group>
            )}
            {mostraColuna && (
              <group position={[0.05, 1.32, 0]} scale={0.95}>
                <Coluna comp={comp} fratura={fratura} />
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
            {peso > 0 && (
              <group position={[-0.1, 5.0 - peso * 1.5, 0]}>
                <Caixa p={[0, 0, 0]} s={[1.3, 0.8, 1.1]} c="#59616c" />
                <Caixa p={[0, 0.42, 0]} s={[1.0, 0.1, 0.8]} c="#2a2f38" />
                <Caixa p={[0, 0, 0.56]} s={[0.9, 0.35, 0.02]} c="#ffd23f" />
              </group>
            )}
            {seta > 0 && !mostraColuna && (
              <group position={[-0.35, -1.6 - (1 - seta) * 0.6, 0]}>
                <mesh><cylinderGeometry args={[0.16, 0.16, 1.2, 10]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
                <mesh position={[0, 0.8, 0]}><coneGeometry args={[0.38, 0.55, 12]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.5} /></mesh>
              </group>
            )}
          </group>
        </group>}
        {fumaca > 0 && <Fumaca base={fogoBase} t={Math.min(fumaca, 0.7)} dx={fase === 'forca' || fase === 'coluna' ? -0.2 : -1} />}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
