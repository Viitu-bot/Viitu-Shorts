import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';

// vd025 — "Esse tanque foi feito pra explodir" (MOLDE STUKA: 3D realista na maior parte).
// Modelos: abrams.glb e t72.glb (Sketchfab CC BY 4.0, MirzaArrafiERV_45) + PERSONAGEM DO CANAL (carregador).
// Fases (uma por cena): gancho · generico · torre · raiox · explode · porta · carregador · cta.
// Abrams (centrado pelo useModelo): frente = +z, traseira = −z; munição no compartimento atrás da torre (z ≈ −2,55),
// porta blindada em z ≈ −1,98, teto do compartimento y ≈ 1,13, chão y ≈ −1,69 (medidas do vd010).
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const FPS = 30;
const TETO = 1.13, ZC = -2.55, YC = 0.86, ZPORTA = -1.98, CHAO = -1.69;

const clonar = (m: THREE.Group | null) => {
  if (!m) return null;
  const c = m.clone(true);
  c.traverse((o) => { const x = o as THREE.Mesh; if (x.isMesh) x.material = (x.material as THREE.Material).clone(); });
  return c;
};
const transp = (g: THREE.Object3D | null, op: number) => g?.traverse((o) => {
  const m = o as THREE.Mesh; if (!m.isMesh) return;
  const mat = m.material as THREE.MeshStandardMaterial;
  const tr = op < 0.98; mat.transparent = tr; mat.depthWrite = !tr; mat.opacity = tr ? op : 1;
});

// T-72 partido em CASCO e TORRE (o modelo vem fundido): triângulos acima do convés e perto do centro = torre
const usePartido = (m: THREE.Group | null) => useMemo(() => {
  if (!m) return null;
  const casco = new THREE.Group(), torre = new THREE.Group();
  const t = m.userData.tamanho as THREE.Vector3;
  m.updateMatrixWorld(true);
  const corteY = -t.y / 2 + t.y * 0.52;                             // altura do convés
  m.traverse((o) => {
    const mesh = o as THREE.Mesh;
    if (!mesh.isMesh) return;
    const g = mesh.geometry.clone().applyMatrix4(mesh.matrixWorld).toNonIndexed();
    const pos = g.getAttribute('position');
    const nTri = pos.count / 3;
    const cima: number[] = [], baixo: number[] = [];
    for (let i = 0; i < nTri; i++) {
      const y = (pos.getY(i * 3) + pos.getY(i * 3 + 1) + pos.getY(i * 3 + 2)) / 3;
      const x = (pos.getX(i * 3) + pos.getX(i * 3 + 1) + pos.getX(i * 3 + 2)) / 3;
      (y > corteY && Math.abs(x) < t.x * 0.42 ? cima : baixo).push(i);
    }
    const parte = (tris: number[]) => {
      const ng = new THREE.BufferGeometry();
      Object.entries(g.attributes).forEach(([nome, at]) => {
        const a = at as THREE.BufferAttribute, n = a.itemSize, arr = new Float32Array(tris.length * 3 * n);
        tris.forEach((tri, k) => { for (let v = 0; v < 3; v++) for (let c = 0; c < n; c++) arr[(k * 3 + v) * n + c] = a.array[(tri * 3 + v) * n + c] as number; });
        ng.setAttribute(nome, new THREE.BufferAttribute(arr, n));
      });
      return new THREE.Mesh(ng, (mesh.material as THREE.Material).clone());
    };
    if (cima.length) torre.add(parte(cima));
    if (baixo.length) casco.add(parte(baixo));
  });
  return {casco, torre, t, corteY};
}, [m]);

// coluna de fogo reto pra cima (partículas que sobem e escurecem em fumaça)
const Fogo: React.FC<{t: number; x: number; y: number; z: number; forca?: number}> = ({t, x, y, z, forca = 1}) => (
  <>
    {Array.from({length: 45}, (_, i) => {
      const fase = ((t * 1.5 + random(`p${i}`)) % 1);
      const yy = y + fase * 6 * forca * Math.min(1, t * 3);
      const s = (0.12 + fase * 0.55) * forca;
      const xx = x + (random(`x${i}`) - 0.5) * (0.4 + fase * 0.9), zz = z + (random(`z${i}`) - 0.5) * (0.5 + fase * 0.8);
      const cor = fase < 0.12 ? '#ffd27a' : fase < 0.45 ? '#ff6a10' : fase < 0.65 ? '#b8360a' : '#2a2a2a';
      return (
        <mesh key={i} position={[xx, yy, zz]} scale={[s, s * 1.7, s]}>
          <sphereGeometry args={[1, 10, 8]} />
          <meshBasicMaterial color={cor} transparent opacity={(1 - fase) * 0.42} blending={fase < 0.45 ? THREE.AdditiveBlending : THREE.NormalBlending} depthWrite={false} />
        </mesh>
      );
    })}
  </>
);

// projétil 120 mm (estojo dourado + ponta escura)
const Bala: React.FC<{p: [number, number, number]; rx?: number; brilho?: number}> = ({p, rx = Math.PI / 2, brilho = 0}) => (
  <group position={p} rotation={[rx, 0, 0]}>
    <mesh><cylinderGeometry args={[0.06, 0.06, 0.8, 16]} /><meshStandardMaterial color="#c9a23a" metalness={0.85} roughness={0.28} emissive="#ff5a00" emissiveIntensity={brilho} /></mesh>
    <mesh position={[0, 0.5, 0]}><coneGeometry args={[0.065, 0.2, 16]} /><meshStandardMaterial color="#4c5257" metalness={0.7} roughness={0.35} /></mesh>
  </group>
);

const Seta: React.FC<{p: [number, number, number]; op: number; rot?: number}> = ({p, op, rot = 0}) => op < 0.02 ? null : (
  <group position={p} rotation={[0, 0, rot]}>
    <mesh position={[0, 0.45, 0]}><cylinderGeometry args={[0.07, 0.07, 0.7, 14]} /><meshBasicMaterial color="#ff2a2a" transparent opacity={op} /></mesh>
    <mesh rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.2, 0.36, 18]} /><meshBasicMaterial color="#ff2a2a" transparent opacity={op} /></mesh>
  </group>
);

export const TanqueExplode3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'dirt_floor_diff']);
  // cada cena carrega SÓ o que aparece nela (render rápido): tanque russo só nas fases dele, personagens só no interior/explosão
  const usaT = fase === 'generico' || fase === 'torre', usaA = !usaT;
  const usaCarr = ['porta', 'carregador', 'cta'].includes(fase), usaTrip = fase === 'raiox' || fase === 'explode';
  const mA = useModelo(usaA ? 'abrams.glb' : '');
  const mT = useModelo(usaT ? 't72.glb' : '');
  const abrams = useMemo(() => clonar(mA), [mA]);
  const t72 = usePartido(mT);
  const carregador = usePersonagem(usaCarr ? 'pers_chibi.glb' : '', 1.2, true, 'soldado');
  // tripulação = o PERSONAGEM DO CANAL de soldado (3 cópias)
  const pT = usaTrip ? 'pers_chibi.glb' : '';
  const trip1 = usePersonagem(pT, 0.95, true, 'soldado');
  const trip2 = usePersonagem(pT, 0.95, true, 'soldado');
  const trip3 = usePersonagem(pT, 0.95, true, 'soldado');
  const trip = [trip1, trip2, trip3];
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);

  let cam: [number, number, number] = [7, 3, -7], alvo: [number, number, number] = [0, 0.5, -1];
  let opA = 1, mostraA = false, mostraT = false, opT = 1;
  let conteudo: React.ReactNode = null;

  if (fase === 'gancho') {
    // o teto de trás ESTOURA e sobe a coluna de fogo; câmera baixa girando
    mostraA = true;
    const tE = e('explode', 12), tv = Math.max(0, f - tE) / FPS;
    const flash = interpolate(f, [tE, tE + 3, tE + 12], [0, 1, 0], cl);
    const ang = interpolate(k, [0, 1], [-2.25, -1.85]);
    cam = [Math.cos(ang) * 13, interpolate(k, [0, 1], [1.4, 2.4]), Math.sin(ang) * 13];
    alvo = [0, 0.7 + Math.min(tv, 1) * 1.3, -0.8];
    conteudo = (
      <>
        <pointLight position={[0, YC + 1, ZC]} intensity={flash * 120 + (f >= tE ? 25 : 0)} color="#ff8a2a" distance={18} />
        {[-0.38, 0.38].map((x, i) => {
          const y = TETO + 0.02 + (f >= tE ? (9 + i * 1.5) * tv - 4.9 * tv * tv : 0);
          return <mesh key={i} position={[x * (1 + tv), Math.max(y, CHAO), ZC + tv * (i ? -0.7 : 0.5)]} rotation={[tv * (i ? 7 : -6), tv * 2, tv * (i ? 3 : -4)]}>
            <boxGeometry args={[0.62, 0.05, 0.85]} /><meshStandardMaterial color="#8b8f74" metalness={0.6} roughness={0.5} /></mesh>;
        })}
        {f >= tE && <Fogo t={tv} x={0} y={TETO} z={ZC} forca={1.2} />}
      </>
    );
  } else if (fase === 'generico' || fase === 'torre') {
    // "muito tanque": munição num CARROSSEL embaixo da torre → pegou fogo → a torre voa igual tampa de panela
    mostraT = true;
    const raio = fase === 'generico' ? interpolate(f, [2, 14], [1, 0.25], suave) : interpolate(f, [0, 6], [0.25, 1], suave);
    opT = raio;
    const tF = e('fogo', 8), tV = e('voa', 36);
    const tv = fase === 'torre' ? Math.max(0, f - tV) / FPS : 0;
    const brilho = fase === 'generico' ? 0.4 + 0.4 * Math.sin(f * 0.5) : interpolate(f, [tF, tF + 6], [0.3, 2.5], cl);
    const yBase = t72 ? t72.corteY - 0.25 : 0;
    const ang = interpolate(k, [0, 1], fase === 'generico' ? [0.7, 0.95] : [0.95, 1.15]);
    const R = fase === 'generico' ? 8.5 : 11;
    cam = [Math.cos(ang) * R, fase === 'generico' ? 2.6 : 2.2, Math.sin(ang) * R];
    alvo = [0, fase === 'torre' ? 0.6 + Math.min(tv, 1.2) * 2.2 : 0.2, 0];
    const flash = fase === 'torre' ? interpolate(f, [tV - 2, tV + 2, tV + 16], [0, 1, 0], cl) : 0;
    conteudo = (
      <>
        {t72 && <primitive object={t72.casco} />}
        {t72 && <group position={[0, tv * 14 - 4.9 * tv * tv * 0.35, 0]} rotation={[tv * 1.8, tv * 3.2, tv * 0.9]}><primitive object={t72.torre} /></group>}
        {/* carrossel de munição embaixo da torre */}
        {(fase === 'generico' || f < tV + 2) && Array.from({length: 22}, (_, i) => {
          const a = (i / 22) * Math.PI * 2;
          return <group key={i} position={[Math.cos(a) * 0.95, yBase, Math.sin(a) * 0.95]} rotation={[0, -a, 0]}>
            <Bala p={[0, 0, 0]} rx={0} brilho={brilho * 0.3} />
          </group>;
        })}
        {fase === 'generico' && <Seta p={[0, yBase + 1.6, 0.9]} op={interpolate(f, [8, 14], [0, 1], cl)} />}
        <pointLight position={[0, yBase + 0.5, 0]} intensity={flash * 150 + (fase === 'torre' && f >= tF ? 12 : 0)} color="#ff8a2a" distance={18} />
        {fase === 'torre' && f >= tV && <Fogo t={tv} x={0} y={yBase + 0.4} z={0} forca={1.4} />}
      </>
    );
  } else if (fase === 'raiox' || fase === 'explode') {
    // Abrams em raio-X: munição ATRÁS da torre, porta fechada, teto que pulsa ("fraco de propósito") → explode PRA CIMA
    mostraA = true;
    opA = fase === 'raiox' ? interpolate(f, [0, 10], [1, 0.22], suave) : 0.22;
    const tE = e('explode', 4), tv = fase === 'explode' ? Math.max(0, f - tE) / FPS : 0;
    const pulso = fase === 'raiox' ? 0.5 + 0.5 * Math.sin(f * 0.55) : 0;
    const flash = fase === 'explode' ? interpolate(f, [tE, tE + 3, tE + 14], [0, 1, 0], cl) : 0;
    const sobe = fase === 'explode' ? interpolate(f, [tE, e('trip', 40)], [0, 0.6], suave) : 0;   // sobe com o fogo e para: a tripulação saindo fica no quadro
    cam = [interpolate(k, [0, 1], fase === 'raiox' ? [6.8, 5.6] : [5.6, 6.4]), interpolate(k, [0, 1], [3.0, 3.4]) + sobe * 2.6, interpolate(k, [0, 1], fase === 'raiox' ? [-5.5, -3.8] : [-3.8, -4.6])];
    alvo = [0, YC + sobe * 2.2, ZC + 0.7 + (fase === 'explode' ? interpolate(f, [e('trip', 40), dur], [0, 1.0], suave) : 0)];
    conteudo = (
      <>
        <pointLight position={[0, YC, ZC]} intensity={flash * 80 + (fase === 'explode' && f >= tE ? 10 : 0)} color="#ff8a2a" distance={14} />
        {(fase === 'raiox' || f < tE + 2) && Array.from({length: 12}, (_, i) => <Bala key={i} p={[-0.5 + (i % 6) * 0.2, YC + (i < 6 ? 0.09 : -0.09), ZC]} brilho={pulso * 0.2} />)}
        <mesh position={[0, YC - 0.05, ZPORTA]}><boxGeometry args={[1.45, 0.5, 0.07]} /><meshStandardMaterial color="#6f767c" metalness={0.85} roughness={0.25} emissive="#3dff6a" emissiveIntensity={0.35} /></mesh>
        {[-0.38, 0.38].map((x, i) => {
          const y = TETO + 0.02 + (fase === 'explode' && f >= tE ? (9 + i * 1.5) * tv - 4.9 * tv * tv : 0);
          return <mesh key={i} position={[x * (1 + tv * 0.8), Math.max(y, CHAO), ZC + tv * (i ? -0.6 : 0.4)]} rotation={[tv * (i ? 7 : -6), tv * 2, tv * (i ? 3 : -4)]}>
            <boxGeometry args={[0.62, 0.05, 0.85]} />
            <meshStandardMaterial color={pulso > 0 ? '#ffd23d' : '#8b8f74'} emissive="#ff2a00" emissiveIntensity={pulso * 1.4} metalness={0.6} />
          </mesh>;
        })}
        {/* tripulação = personagem do canal de soldado, num halo verde (protegida); em "tripulação" sai pelo teto e vai andando */}
        <mesh position={[0, YC - 0.3, ZPORTA + 0.75]}><boxGeometry args={[1.5, 0.9, 1.3]} /><meshBasicMaterial color="#3dff6a" transparent opacity={0.1} depthWrite={false} /></mesh>
        {trip.map((p, i) => {
          if (!p) return null;
          const x0 = -0.45 + i * 0.45, z0 = ZPORTA + 0.55 + (i === 1 ? 0.35 : 0);
          const tT = e('trip', 40) + i * 4;
          const sai = fase === 'explode' ? interpolate(f, [tT, tT + 14], [0, 1], cl) : 0;            // pulo pra fora (arco)
          const anda = fase === 'explode' ? Math.max(0, f - tT - 14) / FPS : 0;
          const xx = interpolate(sai, [0, 1], [x0, 0.35 + (i - 1) * 0.4]);                       // pousa no convés do casco (lado da câmera)
          const yy = interpolate(sai, [0, 1], [YC - 0.75, 0.3]) + Math.sin(Math.PI * sai) * 1.3;
          const zz = interpolate(sai, [0, 1], [z0, -1.4 + i * 0.45]) + anda * 0.45;                 // e sai andando pra frente pelo casco
          const passo = Math.sin(anda * 11) * 0.6 * Math.min(1, anda * 4);
          posar(p, {'RightUpLeg': [passo, 0, 0], 'LeftUpLeg': [-passo, 0, 0], 'RightArm': [-passo * 0.6, 0, -1.1], 'LeftArm': [passo * 0.6, 0, 1.1]});
          return <group key={i} position={[xx, yy + p.alt / 2, zz]} rotation={[0, sai > 0.5 ? 0 : Math.PI / 2, 0]}><primitive object={p.cena} /></group>;
        })}
        {fase === 'explode' && f >= tE && <Fogo t={tv} x={0} y={TETO} z={ZC} />}
      </>
    );
  } else {
    // porta · carregador · cta: DENTRO da torre (casco quase invisível), PERSONAGEM DO CANAL é o carregador
    mostraA = false;   // interior em CORTE limpo (sem o casco transparente por cima)
    const tJ = e('joelho', 16), tS = e('sozinha', 66);
    const abre = fase === 'carregador' ? interpolate(f, [tJ, tJ + 8, tS - 6, tS + 4], [0, 1, 1, 0], suave) : 0;
    const joelho = fase === 'carregador' ? interpolate(f, [tJ - 6, tJ, tJ + 10], [0, 1, 0], cl) : 0;
    const pega = fase === 'carregador' ? interpolate(f, [tJ + 10, tS - 8], [0, 1], suave) : fase === 'cta' ? 1 : 0;
    const poe = fase === 'cta' ? interpolate(f, [4, 24], [0, 1], suave) : 0;
    // bala: rack → mãos → culatra (frente)
    const pBala: [number, number, number] = fase === 'cta'
      ? [interpolate(poe, [0, 1], [0.75, 1.15]), YC - 0.55, interpolate(poe, [0, 1], [ZPORTA + 0.4, ZPORTA + 1.25])]   // vira pra câmera com a bala do lado
      : [interpolate(pega, [0, 1], [0.2, 0.75]), YC - 0.05 - pega * 0.3, interpolate(pega, [0, 1], [ZC, ZPORTA + 0.4])];
    if (carregador) {
      posar(carregador, {
        'RightUpLeg': [-1.1 * joelho, 0, 0], 'RightLeg': [1.2 * joelho, 0, 0],
        'RightArm': [-1.0 * (0.4 + pega * 0.6), 0, -0.9], 'LeftArm': [-1.0 * (0.4 + pega * 0.6), 0, 0.9],
        'Head': [fase === 'cta' ? 0.25 * Math.sin(Math.max(0, f - 30) * 0.35) : 0, 0, 0],   // no CTA: acena com a cabeça pra câmera
      });
    }
    const viraCam = fase === 'cta' ? interpolate(f, [24, 40], [0, 1], suave) : 0;
    // por cima do ombro do carregador, olhando para a porta (vertical: herói embaixo, porta e munição no centro)
    // câmera DE LADO (+x): porta à esquerda do quadro, carregador de perfil virado pra ela
    if (fase === 'porta') { cam = [interpolate(k, [0, 1], [2.2, 1.8]), YC + 0.4, ZPORTA + 0.15]; alvo = [-0.2, YC - 0.05, ZPORTA]; }
    else if (fase === 'carregador') { cam = [interpolate(k, [0, 1], [4.4, 4.1]), YC + 0.8, ZPORTA + 0.4]; alvo = [0.5, YC - 0.3, ZPORTA + 0.35]; }   // carregador à esquerda, porta e munição à direita
    else { cam = [interpolate(viraCam, [0, 1], [3.4, 3.0]), YC + 0.55, ZPORTA + 0.85]; alvo = [0.95, YC - 0.25, ZPORTA + 0.75]; }
    conteudo = (
      <>
        <pointLight position={[1.2, YC + 0.9, ZPORTA + 1.0]} intensity={9} color="#ffe2b0" distance={7} />
        {/* CORTE da torre: piso, parede do fundo e o compartimento da munição atrás da porta */}
        <mesh position={[0.2, -0.27, ZPORTA + 0.6]}><boxGeometry args={[2.6, 0.06, 2.8]} /><meshStandardMaterial color="#5b6066" metalness={0.6} roughness={0.5} /></mesh>
        <mesh position={[-1.05, YC - 0.2, ZPORTA + 0.6]}><boxGeometry args={[0.06, 2.2, 2.8]} /><meshStandardMaterial color="#c8bf9c" roughness={0.8} /></mesh>
        <mesh position={[0.2, YC - 0.05, ZC - 0.5]}><boxGeometry args={[2.6, 0.9, 0.06]} /><meshStandardMaterial color="#4a4f54" metalness={0.5} roughness={0.6} /></mesh>
        <mesh position={[0.2, YC - 0.32, ZC]}><boxGeometry args={[1.6, 0.06, 1.1]} /><meshStandardMaterial color="#4a4f54" metalness={0.5} roughness={0.6} /></mesh>
        {Array.from({length: 12}, (_, i) => (i === 3 && pega > 0.05) ? null : <Bala key={i} p={[-0.5 + (i % 6) * 0.2, YC + (i < 6 ? 0.09 : -0.09), ZC]} />)}
        {pega > 0.05 && <Bala p={pBala} rx={fase === 'cta' ? interpolate(poe, [0, 1], [Math.PI / 2, 0]) : Math.PI / 2} />}
        {/* porta blindada: desliza de lado e volta SOZINHA */}
        <mesh position={[-abre * 1.25, YC - 0.05, ZPORTA]}><boxGeometry args={[1.45, 0.5, 0.07]} /><meshStandardMaterial color="#7a8187" metalness={0.85} roughness={0.25} emissive={fase === 'porta' ? '#ffcc00' : '#000000'} emissiveIntensity={fase === 'porta' ? 0.35 + 0.25 * Math.sin(f * 0.5) : 0} /></mesh>
        {/* culatra do canhão (frente) */}
        <mesh position={[0, YC + 0.02, ZPORTA + 1.75]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.16, 0.18, 0.9, 20]} /><meshStandardMaterial color="#3d4246" metalness={0.8} roughness={0.35} /></mesh>
        {carregador && <group position={[0.95, -0.24 + carregador.alt / 2, ZPORTA + 0.75]} rotation={[0, fase === 'cta' ? interpolate(f, [8, 26], [Math.PI - 0.45, Math.PI / 2], suave) : Math.PI - 0.45, 0]}><primitive object={carregador.cena} /></group>}
      </>
    );
  }
  transp(abrams, opA);
  if (t72) { transp(t72.casco, opT); transp(t72.torre, opT); }
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 42, position: cam, near: 0.05, far: 500}}>
      <Camera pos={cam} alvo={alvo} />
      <Liberar pronto={pronto && (!usaA || !!abrams) && (!usaT || !!t72) && (!usaCarr || !!carregador) && (!usaTrip || trip.every(Boolean))} h={h} />   {/* desenha só com TUDO carregado */}
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={0.95} />
      <hemisphereLight args={['#eaf2fb', '#6b5a45', 0.7]} />
      <directionalLight position={[8, 12, 6]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, CHAO, 0]}><planeGeometry args={[220, 220]} /><meshStandardMaterial map={rep(tex.dirt_floor_diff, 40, 40)} roughness={1} /></mesh>
      {mostraA && abrams && <primitive object={abrams} />}
      {mostraT && t72 && null}
      {conteudo}
    </ThreeCanvas>
  );
};
