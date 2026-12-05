import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd031 — Belenko e o MiG-25: o avião é desmontado, "só interceptador" e a conta. Estilo BRINQUEDO + BALÕES, hangar de desenho,
// MiG-25 REAL (mig25.glb, manilov.ap CC BY), personagem do canal como o técnico que mexe no avião.
// Fases: desmonta (peças saem do avião e pousam no chão) · interceptador (câmera chega no avião aberto, técnico coça a cabeça) ·
// conta (30 caixas, 20 vazias em vermelho, conta de 10 milhões voa do navio soviético até o Japão) · teste (debug).
// Eventos (palavras): b1, b2 = quando entra cada balão.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const COMP = 5.4;                                              // comprimento do MiG em unidades da cena (brinquedo: maior que o técnico)

const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; op?: number; emis?: number}> = ({p, s, c, op = 1, emis = 0}) => (
  <mesh position={p}><boxGeometry args={s} /><meshStandardMaterial color={c} transparent={op < 1} opacity={op} depthWrite={op >= 1} roughness={0.9} emissive={c} emissiveIntensity={emis} /></mesh>
);

// peças do MiG que saem na desmontagem: nome do nó no .glb · direção do deslize (mundo: +x = nariz do avião na cena, +y = cima, +z = câmera) · quando sai (0..1) · onde pousa
type Peca = {nos: string[]; d: [number, number, number]; t0: number; chao: [number, number]};
const PECAS: Peca[] = [
  {nos: ['ROKET_LEV01', 'ROKET_LEV02'], d: [0.5, -0.75, 2.9], t0: 0.12, chao: [0, 0]},
  {nos: ['ROKET_PRAV01', 'ROKET_PRAV02'], d: [0.9, -0.75, -2.9], t0: 0.22, chao: [0, 0]},
  {nos: ['soplo_left', 'soplo_left01'], d: [-2.6, -1.1, 0.6], t0: 0.46, chao: [0, 0]},
  {nos: ['vozd_dvig_left', 'vozd_dvig_left01'], d: [0.4, -0.9, 2.4], t0: 0.6, chao: [0, 0]},
];

const Hangar: React.FC<{f: number}> = ({f}) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}><planeGeometry args={[60, 40]} /><meshStandardMaterial color="#9aa3ad" flatShading /></mesh>
    {Array.from({length: 7}, (_, i) => <Caixa key={i} p={[-9 + i * 3, 0.005, 0]} s={[0.12, 0.01, 22]} c="#f4d03f" />)}
    <Caixa p={[0, 4, -9]} s={[30, 8, 0.4]} c="#d9dde3" />
    <Caixa p={[0, 3, -8.75]} s={[9, 6, 0.1]} c="#7c8794" />
    {Array.from({length: 6}, (_, i) => <Caixa key={i} p={[0, 0.5 + i, -8.68]} s={[9, 0.08, 0.06]} c="#5b6672" />)}
    <Caixa p={[-14.8, 4, 0]} s={[0.4, 8, 20]} c="#c9ced6" />
    {[-9, 0, 9].map((x) => <Caixa key={x} p={[x, 7.7, -2]} s={[3.2, 0.2, 1.1]} c="#fffbe0" emis={0.9} />)}
    {[[-8.5, -7.6], [8.8, -7.4]].map(([x, z], i) => (
      <group key={i} position={[x, 0, z]}>
        <Caixa p={[0, 0.5, 0]} s={[1.6, 1.0, 1.4]} c="#b9722f" />
        <Caixa p={[0.2, 1.35, 0]} s={[1.2, 0.7, 1.2]} c="#c98a45" />
        <Caixa p={[0, 1.0, 0.71]} s={[1.62, 0.06, 0.02]} c="#6b3f12" />
      </group>
    ))}
    <group position={[-5.5, 0, -6]}>
      <Caixa p={[0, 0.8, 0]} s={[3.2, 0.12, 1.2]} c="#8a5e3b" />
      {[[-1.4, -0.45], [1.4, -0.45], [-1.4, 0.45], [1.4, 0.45]].map(([x, z], i) => <Caixa key={i} p={[x, 0.4, z]} s={[0.12, 0.8, 0.12]} c="#5b3d24" />)}
      <Caixa p={[-0.6, 0.95, 0]} s={[0.5, 0.18, 0.3]} c="#e3342b" />
      <Caixa p={[0.5, 0.95, 0.1]} s={[0.12, 0.12, 0.7]} c="#cfd3da" />
    </group>
    <Caixa p={[0, 0.03, 0]} s={[0.01, 0.01, 0.01]} c="#fff" op={0.01} />
    <Caixa p={[Math.sin(f * 0.02) * 0.001, 0, 0]} s={[0.001, 0.001, 0.001]} c="#fff" op={0.01} />
  </group>
);

const Cais: React.FC<{f: number}> = ({f}) => (
  <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}><planeGeometry args={[80, 50]} /><meshStandardMaterial color="#2f8fd8" flatShading /></mesh>
    {/* ondinhas */}
    {Array.from({length: 10}, (_, i) => <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[-12 + i * 2.6 + Math.sin(f * 0.05 + i) * 0.25, 0.01, -2 + (i % 4) * 2.2]}><planeGeometry args={[1.2, 0.07]} /><meshStandardMaterial color="#bfe4ff" /></mesh>)}
    {/* cais do Japão, à direita */}
    <Caixa p={[3.8, 0.35, 0.3]} s={[9.4, 0.7, 9]} c="#b7bcc4" />
    <Caixa p={[3.8, 0.72, 0.3]} s={[9.4, 0.04, 9]} c="#8f959e" />
    {/* navio soviético, à esquerda */}
    <group position={[-4.3, 0, -0.2]} scale={0.62}>
      <Caixa p={[0, 0.8, 0]} s={[8.4, 1.6, 3.2]} c="#b32525" />
      <Caixa p={[0, 1.65, 0]} s={[8.4, 0.1, 3.2]} c="#2a2f38" />
      <Caixa p={[-2.4, 2.5, 0]} s={[2.2, 1.6, 2.0]} c="#f1f1f1" />
      <Caixa p={[-2.4, 3.55, 0]} s={[1.5, 0.5, 1.5]} c="#dfe3e8" />
      <Caixa p={[-2.4, 4.1, 0]} s={[0.35, 0.6, 0.35]} c="#e3342b" />
      <Caixa p={[1.4, 2.0, 0]} s={[1.0, 0.8, 1.4]} c="#7a3b1d" />
      <Caixa p={[2.5, 2.0, 0]} s={[1.0, 0.8, 1.4]} c="#2f6bd6" />
      {/* bandeira vermelha */}
      <Caixa p={[3.9, 3.0, 0]} s={[0.07, 2.6, 0.07]} c="#555" />
      <Caixa p={[4.55, 3.8, 0]} s={[1.3, 0.8, 0.05]} c={VERM} />
      <mesh position={[4.35, 3.82, 0.04]}><circleGeometry args={[0.16, 5]} /><meshStandardMaterial color="#ffd23f" emissive="#ffd23f" emissiveIntensity={0.6} /></mesh>
    </group>
    {/* Japão: mastro com bandeira branca e círculo vermelho, e um torii */}
    <Caixa p={[8.0, 2.0, 0]} s={[0.1, 3.4, 0.1]} c="#555" />
    <Caixa p={[8.9, 3.0, 0]} s={[1.7, 1.1, 0.05]} c="#ffffff" />
    <mesh position={[8.9, 3.0, 0.04]}><circleGeometry args={[0.32, 24]} /><meshStandardMaterial color={VERM} emissive={VERM} emissiveIntensity={0.4} /></mesh>
    <group position={[5.6, 0.7, -3.0]}>
      <Caixa p={[-0.8, 1.0, 0]} s={[0.22, 2.0, 0.22]} c={VERM} />
      <Caixa p={[0.8, 1.0, 0]} s={[0.22, 2.0, 0.22]} c={VERM} />
      <Caixa p={[0, 2.0, 0]} s={[2.4, 0.22, 0.28]} c="#222" />
      <Caixa p={[0, 1.6, 0]} s={[1.9, 0.14, 0.2]} c={VERM} />
    </group>
  </group>
);

const Papel: React.FC<{p: [number, number, number]; rz: number; esc: number}> = ({p, rz, esc}) => {
  const tex = useMemo(() => {
    const c = document.createElement('canvas'); c.width = 512; c.height = 640;
    const g = c.getContext('2d')!;
    g.fillStyle = '#fffdf0'; g.fillRect(0, 0, 512, 640);
    g.strokeStyle = '#d9d2b0'; g.lineWidth = 6; g.strokeRect(14, 14, 484, 612);
    g.fillStyle = '#222'; g.font = 'bold 70px Anton, Impact, sans-serif'; g.textAlign = 'center';
    g.fillText('CONTA', 256, 120);
    g.fillStyle = '#c8c3a4'; for (let i = 0; i < 4; i++) g.fillRect(70, 160 + i * 38, 372, 12);
    g.fillStyle = VERM; g.font = 'bold 118px Anton, Impact, sans-serif'; g.fillText('US$', 256, 400);
    g.font = 'bold 150px Anton, Impact, sans-serif'; g.fillText('10 MI', 256, 560);
    const t = new THREE.CanvasTexture(c); t.needsUpdate = true; return t;
  }, []);
  return (
    <group position={p} rotation={[0, 0, rz]} scale={esc}>
      <mesh><boxGeometry args={[1.5, 1.9, 0.04]} /><meshStandardMaterial color="#fffdf0" roughness={0.9} /></mesh>
      <mesh position={[0, 0, 0.025]}><planeGeometry args={[1.42, 1.78]} /><meshBasicMaterial map={tex} /></mesh>
      <mesh position={[0, 0, -0.025]} rotation={[0, Math.PI, 0]}><planeGeometry args={[1.42, 1.78]} /><meshBasicMaterial color="#fffdf0" /></mesh>
    </group>
  );
};

export const MigToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const noCais = fase === 'conta' || fase === 'caixas';
  const usaAviao = !noCais;
  const mig = useModelo(usaAviao ? 'mig25.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', 1.5, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const T = (a: number, b: number, ease = false) => interpolate(f / dur, [a, b], [0, 1], ease ? suave : cl);

  // MiG: escala, orientação e peças móveis (deslocamento mundial → local de cada nó)
  const aviao = useMemo(() => {
    if (!mig) return null;
    const raiz = mig.clone(true) as THREE.Group;
    const t = mig.userData.tamanho as THREE.Vector3;
    const maior = Math.max(t.x, t.y, t.z);
    const esc = COMP / maior;
    const eixoNariz = t.x >= t.z ? 'x' : 'z';
    const rot = new THREE.Group(); rot.add(raiz);
    raiz.scale.setScalar(esc);
    rot.rotation.y = eixoNariz === 'z' ? -Math.PI / 2 : Math.PI;      // nariz do modelo aponta p/ −x: gira p/ o nariz ficar em +x
    const pivo = new THREE.Group(); pivo.add(rot); pivo.updateMatrixWorld(true);
    const nos = new Map<string, THREE.Object3D>();
    raiz.traverse((o) => { if (o.name) nos.set(o.name, o); });
    const base = new Map<THREE.Object3D, THREE.Vector3>();
    const lista = PECAS.map((p) => p.nos.map((n) => nos.get(n)).filter(Boolean) as THREE.Object3D[]);
    lista.flat().forEach((o) => base.set(o, o.position.clone()));
    return {pivo, raiz, lista, base, esc};
  }, [mig]);
  const pecaCentro = useMemo(() => new Map<THREE.Object3D, THREE.Vector3>(), []);
  if (aviao) {
    // quanto cada peça já se afastou: t0..t0+0.2 sobe/desliza; depois desce até o chão
    const prog = (p: Peca) => T(p.t0, p.t0 + 0.2, true);
    PECAS.forEach((p, i) => {
      const quase = fase === 'desmonta' ? prog(p) : fase === 'interceptador' ? 1 : 0;
      const arco = fase === 'desmonta' ? Math.sin(Math.PI * Math.min(1, quase)) * 0.9 : 0;
      aviao.lista[i].forEach((o) => {
        const b = aviao.base.get(o)!;
        const par = o.parent!;
        par.updateWorldMatrix(true, false);
        const pq = new THREE.Quaternion(); const ps = new THREE.Vector3(); par.matrixWorld.decompose(new THREE.Vector3(), pq, ps);
        const dm = new THREE.Vector3(p.d[0] * quase, p.d[1] * quase + arco, p.d[2] * quase);
        dm.applyQuaternion(pq.clone().invert()); dm.divide(ps);
        o.position.copy(b).add(dm);
      });
    });
    void pecaCentro;
  }

  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 3, 12], alvo: [number, number, number] = [0, 1.5, 0];
  let pose: Record<string, [number, number, number]> = {};
  let Hp: [number, number, number] = [-2.2, 0.74, 3.8], ryP = 0.7;
  let crates = 0, falta = 0, conta = 0;
  const sh = Math.sin(f * 0.25);

  if (fase === 'desmonta') {
    // câmera dá a volta em 3/4 enquanto as peças saem uma a uma; o técnico aponta pro avião
    cam = [interpolate(k, [0, 1], [-3.2, 3.2]), interpolate(k, [0, 1], [2.6, 4.2]), interpolate(k, [0, 1], [14.5, 13.5])]; alvo = [0, 1.1, 0.3];
    Hp = [cam[0] - 0.7, 0.74, 3.0]; ryP = 0.55;
    pose = {'RightArm': [-1.2 + sh * 0.08, 0, -0.2], 'RightForeArm': [-0.3, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
    baloes.push({txt: 'DESMONTADO', f0: e('b1', Math.round(dur * 0.45)), s: [0.5, 0.2], cor: 'v', tam: 1.3});
  } else if (fase === 'interceptador') {
    // câmera chega perto da fuselagem aberta e o técnico, de frente, coça a cabeça (ah, era só isso)
    const c = T(0.25, 0.8, true);
    cam = [interpolate(k, [0, 1], [2.0, -0.2]), interpolate(k, [0, 1], [3.6, 2.4]), interpolate(k, [0, 1], [13.0, 10.8])]; alvo = [interpolate(k, [0, 1], [0.3, -0.1]), 1.2, 0.6];
    Hp = [cam[0] - 0.6, 0.74, 2.9]; ryP = 0.5;
    pose = {'RightArm': [-2.4 + sh * 0.12 * c, 0, -0.1], 'RightForeArm': [-1.7 * c - 0.3, 0, 0], 'LeftArm': [-0.2, 0, 0.1], 'Head 05': [0.05, 0.25 * Math.sin(f * 0.12) * c, 0]};
    baloes.push({txt: 'SÓ INTERCEPTADOR', f0: e('b1', Math.round(dur * 0.4)), s: [0.5, 0.22], cor: 'a', tam: 1.1});
  } else if (fase === 'caixas') {
    // vista 1 do cais: 30 caixas, 20 viram vazias em vermelho; câmera chega devagar nas caixas
    crates = 30;
    falta = T(0.15, 0.85);
    cam = [interpolate(k, [0, 1], [3.6, 3.0]), interpolate(k, [0, 1], [4.6, 3.6]), interpolate(k, [0, 1], [17.0, 14.0])]; alvo = [interpolate(k, [0, 1], [3.4, 3.0]), 1.4, 0];
    Hp = [0.5, 1.46, 3.2]; ryP = 0.9;
    pose = {'RightArm': [-1.2 + sh * 0.06, 0, -0.2], 'RightForeArm': [-0.3, 0, 0]};
    baloes.push({txt: 'FALTAM 20 PEÇAS', f0: e('b1', Math.round(dur * 0.2)), s: [0.5, 0.2], cor: 'v', tam: 1.1});
  } else if (fase === 'conta') {
    // cais: 30 caixas em fila no cais do Japão, 20 viram vazias vermelhas, o papel da conta voa do navio soviético até o Japão
    crates = 30;
    falta = 1;
    conta = T(0.15, 0.95, true);
    const cx = interpolate(k, [0, 0.3, 1], [0.4, 0.2, 5.6], suave);
    cam = [cx, interpolate(k, [0, 1], [4.4, 3.4]), interpolate(k, [0, 1], [17.5, 15.0])]; alvo = [cx - 0.2, 1.5, 0];
    Hp = [0.5, 1.46, 3.2]; ryP = 0.9;
    pose = {'RightArm': [-1.2 + sh * 0.06, 0, -0.2], 'RightForeArm': [-0.3, 0, 0]};
    baloes.push({txt: 'A CONTA', f0: e('b1', Math.round(dur * 0.3)), s: [0.5, 0.3], cor: 'a', tam: 1.3});
  } else if (fase === 'teste') {
    cam = [(eventos.cx ?? 0) / 100, (eventos.cy ?? 300) / 100, (eventos.cz ?? 1200) / 100]; alvo = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 100) / 100, 0];
  }
  if (pers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (!usaAviao || !!aviao);
  const hipsLocal = pers ? -(0.563 - 0.236) * (pers.alt / 1.126) : -0.4;

  // caixas do cais: 6 x 5; as 20 últimas esvaziam (ficam vermelhas translúcidas) uma a uma
  const caixas = Array.from({length: 30}, (_, i) => {
    const col = i % 6, lin = Math.floor(i / 6);
    const vaz = i >= 10 && (i - 10) / 20 < falta;
    return {p: [1.4 + col * 0.9, 0.74 + 0.38, -1.6 + lin * 0.95] as [number, number, number], vaz};
  });
  const pap = (() => { const t = conta; const x = interpolate(t, [0, 1], [-3.4, 6.4]); const y = 3.4 + Math.sin(t * Math.PI) * 2.4 - t * 0.6; return [x, y, 0.4] as [number, number, number]; })();

  return (
    <div style={{position: 'absolute', inset: 0, background: noCais ? 'linear-gradient(180deg,#8fd3ff 0%,#cdeeff 60%,#eaf8ff 100%)' : 'linear-gradient(180deg,#cfd6df 0%,#e8ecf1 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.55} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.6]} />
        <directionalLight position={[6, 12, 14]} intensity={2.2} color="#ffffff" />
        {noCais ? <Cais f={f} /> : <Hangar f={f} />}
        {aviao && usaAviao && (
          <group position={[0, 1.3, 0]} rotation={[0, -0.4, 0]}><primitive object={aviao.pivo} /></group>
        )}
        {noCais && (
          <group>
            {caixas.map((c, i) => (
              <group key={i} position={c.p}>
                <mesh><boxGeometry args={[0.8, 0.7, 0.8]} /><meshStandardMaterial color={c.vaz ? VERM : '#c98a45'} transparent={c.vaz} opacity={c.vaz ? 0.4 : 1} depthWrite={!c.vaz} roughness={0.9} emissive={c.vaz ? VERM : '#000'} emissiveIntensity={c.vaz ? 0.4 : 0} /></mesh>
                <mesh position={[0, 0.351, 0]}><boxGeometry args={[0.82, 0.03, 0.12]} /><meshStandardMaterial color="#6b3f12" /></mesh>
              </group>
            ))}
            {conta > 0 && <Papel p={pap} rz={Math.sin(conta * 9) * 0.25} esc={1.0} />}
          </group>
        )}
        {pers && (
          <group position={Hp} rotation={[0, ryP, 0]}>
            <group position={[0, -hipsLocal * 0 + 0, 0]}><primitive object={pers.cena} /></group>
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
