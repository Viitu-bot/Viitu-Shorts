import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {Baloes, Balao} from './Baloes';

// vd073 — O travesseiro que vira forno (dono 25/12: "falta clipes fortes… muito genérico"). Símbolo: travesseiro = forno.
// Tudo de brinquedo feito em código: cama, travesseiro com a frente aberta, porta de forno, celular na assadeira.
// Fases:
//   abafa · ele ronca de máscara com a cabeça no travesseiro; a câmera entra na abertura: o celular carregando fica em brasa e o
//           calor sobe, bate no pano e volta (b0: balão CALOR PRESO)
//   forno · o travesseiro ganha porta de forno, que abre com fogo dentro (b0); a máscara sobe e ele arregala o olho
//   mesa  · o celular carregando em cima da mesa, na frente; ele ronca tranquilo na cama atrás (b0: balão AQUI PODE)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.12, ES = ALT / 1.6;
const COLCHAO = 0.5;                                        // altura do tampo do colchão
const A = 0.7, B = 0.29, C = 0.46;                         // travesseiro: meia largura, meia altura, meia profundidade
const PY = COLCHAO + B - 0.02;                              // centro do travesseiro
const JX = 0.4, JY0 = -0.2, JY1 = 0.1;                    // abertura da frente (no espaço do travesseiro)

export const tela = (w: number, h: number, desenha: (x: CanvasRenderingContext2D) => void) => {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  desenha(c.getContext('2d')!);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.wrapS = t.wrapT = THREE.RepeatWrapping;
  return t;
};
const sp = (v: number, e: number) => Math.sign(v) * Math.pow(Math.abs(v), e);

// travesseiro fofo (superelipsoide) com pregas; "aberto" tira o pano da frente para a gente ver dentro
const fazTravesseiro = (aberto: boolean) => {
  const N = 150, M = 76, pos: number[] = [], uv: number[] = [], idx: number[] = [];
  const p = (i: number, j: number) => {
    const u = -Math.PI / 2 + (j / M) * Math.PI, v = -Math.PI + (i / N) * Math.PI * 2;
    let x = A * sp(Math.cos(u), 0.8) * sp(Math.cos(v), 0.42), y = B * sp(Math.sin(u), 0.95), z = C * sp(Math.cos(u), 0.8) * sp(Math.sin(v), 0.42);
    const canto = Math.pow(Math.abs(x / A) * Math.abs(z / C), 3);
    x *= 1 + canto * 0.16; z *= 1 + canto * 0.16;                                   // pontinhas do travesseiro
    if (y > 0) y *= 1 - 0.3 * Math.exp(-(x * x) / 0.09 - (z * z) / 0.12);           // afunda onde a cabeça apoia
    y += 0.007 * Math.sin(x * 17 + z * 9) * Math.cos(z * 13);                       // pregas
    return [x, y, z];
  };
  for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) { const [x, y, z] = p(i, j); pos.push(x, y, z); uv.push(x / A * 0.5 + 0.5, (y / B + z / C) * 0.35 + 0.5); }
  const id = (i: number, j: number) => j * (N + 1) + i;
  for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) {
    const q = [id(i, j), id(i + 1, j), id(i + 1, j + 1), id(i, j + 1)];
    const cx = q.reduce((s, k) => s + pos[k * 3], 0) / 4, cy = q.reduce((s, k) => s + pos[k * 3 + 1], 0) / 4, cz = q.reduce((s, k) => s + pos[k * 3 + 2], 0) / 4;
    if (aberto && cz > 0.05 && Math.abs(cx) < JX && cy > JY0 && cy < JY1) continue;
    idx.push(q[0], q[2], q[1], q[0], q[3], q[2]);
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setIndex(idx); g.computeVertexNormals();
  return g;
};

export const caixaRedonda = (w: number, h: number, d: number, r: number) => {
  const s = new THREE.Shape(); const x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  const g = new THREE.ExtrudeGeometry(s, {depth: d, bevelEnabled: true, bevelSize: Math.min(r, d) * 0.25, bevelThickness: Math.min(r, d) * 0.25, bevelSegments: 3, curveSegments: 10});
  g.translate(0, 0, -d / 2); return g;
};
const moldura = (w: number, h: number, borda: number, d: number) => {
  const f = (a: number, b: number, r: number) => { const s = new THREE.Shape(); s.moveTo(-a + r, -b); s.lineTo(a - r, -b); s.quadraticCurveTo(a, -b, a, -b + r); s.lineTo(a, b - r); s.quadraticCurveTo(a, b, a - r, b); s.lineTo(-a + r, b); s.quadraticCurveTo(-a, b, -a, b - r); s.lineTo(-a, -b + r); s.quadraticCurveTo(-a, -b, -a + r, -b); return s; };
  const fora = f(w / 2 + borda, h / 2 + borda, 0.05); fora.holes.push(f(w / 2, h / 2, 0.03) as unknown as THREE.Path);
  return new THREE.ExtrudeGeometry(fora, {depth: d, bevelEnabled: true, bevelSize: 0.008, bevelThickness: 0.008, bevelSegments: 3, curveSegments: 10});
};

const GOTA = new THREE.LatheGeometry([[0, 0], [0.11, 0.025], [0.185, 0.11], [0.2, 0.22], [0.165, 0.36], [0.1, 0.52], [0.045, 0.66], [0, 0.8]].map(([x, y]) => new THREE.Vector2(x, y)), 24);
export const Chama: React.FC<{p: [number, number, number]; s: number; f: number; semente: string}> = ({p, s, f, semente}) => {
  if (s <= 0) return null;
  const q = Math.floor(f / 2), t = (k: number) => 0.84 + random(`${semente}${k}-${q}`) * 0.32, vai = (k: number) => (random(`${semente}v${k}-${q}`) - 0.5) * 0.24;
  return (
    <group position={p} scale={s}>
      {([['#ff4d00', 1.12, 1.18, 0.85], ['#ffa000', 0.78, 0.86, 0.95], ['#ffe98a', 0.44, 0.5, 1]] as [string, number, number, number][]).map(([cor, lx, ly, op], i) => (
        <mesh key={i} geometry={GOTA} position={[0, 0.005 * i, 0.012 * i]} rotation={[0, 0, vai(i)]} scale={[lx * t(i), ly * t(i + 3), lx * t(i + 6)]}><meshBasicMaterial color={cor} transparent opacity={op} toneMapped={false} depthWrite={false} /></mesh>
      ))}
    </group>
  );
};

// celular de brinquedo: deitado mostra a tela com a pilha carregando
const Celular: React.FC<{quente: number; mapa: THREE.Texture; s?: number}> = ({quente, mapa, s = 1}) => (
  <group scale={s}>
    <mesh geometry={useMemo(() => caixaRedonda(0.17, 0.34, 0.016, 0.028), [])}><meshStandardMaterial color="#1b1d22" metalness={0.5} roughness={0.35} emissive="#ff2a00" emissiveIntensity={quente * 1.1} /></mesh>
    <mesh position={[0, 0, 0.0135]}><planeGeometry args={[0.15, 0.315]} /><meshBasicMaterial map={mapa} toneMapped={false} color={new THREE.Color('#ffffff').lerp(new THREE.Color('#ff7a4a'), quente * 0.7)} /></mesh>
  </group>
);

export const TravesseiroToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = f / fps;
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const eu = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const aberto = fase !== 'mesa';
  const geoTrav = useMemo(() => fazTravesseiro(aberto), [aberto]);
  const m = useMemo(() => ({
    fronha: tela(512, 512, (x) => { x.fillStyle = '#fbfaf6'; x.fillRect(0, 0, 512, 512); for (let i = 0; i < 16; i++) { x.fillStyle = 'rgba(120,170,225,0.33)'; x.fillRect(i * 32 + 8, 0, 9, 512); } }),
    colcha: tela(512, 512, (x) => { x.fillStyle = '#2f7fd6'; x.fillRect(0, 0, 512, 512); x.strokeStyle = 'rgba(255,255,255,0.35)'; x.lineWidth = 7; for (let i = -8; i < 16; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64 + 512, 512); x.stroke(); x.beginPath(); x.moveTo(i * 64, 512); x.lineTo(i * 64 + 512, 0); x.stroke(); } }),
    madeira: tela(512, 256, (x) => { x.fillStyle = '#b97c46'; x.fillRect(0, 0, 512, 256); for (let i = 0; i < 46; i++) { x.strokeStyle = `rgba(92,50,20,${0.14 + random(`tm${i}`) * 0.2})`; x.lineWidth = 1 + random(`tl${i}`) * 2.4; x.beginPath(); const y = random(`ty${i}`) * 256; x.moveTo(0, y); x.bezierCurveTo(170, y + 14, 340, y - 14, 512, y + 4); x.stroke(); } }),
    pilha: tela(300, 630, (x) => { const g = x.createLinearGradient(0, 0, 0, 630); g.addColorStop(0, '#10203a'); g.addColorStop(1, '#1f4f8f'); x.fillStyle = g; x.fillRect(0, 0, 300, 630); x.strokeStyle = '#fff'; x.lineWidth = 12; x.strokeRect(75, 190, 150, 240); x.fillStyle = '#fff'; x.fillRect(120, 162, 60, 24); x.fillStyle = '#35d46a'; x.fillRect(90, 260, 120, 156); x.fillStyle = '#ffe14a'; x.beginPath(); x.moveTo(168, 228); x.lineTo(108, 330); x.lineTo(146, 330); x.lineTo(130, 400); x.lineTo(194, 292); x.lineTo(154, 292); x.closePath(); x.fill(); }),
    onda: tela(128, 256, (x) => { x.strokeStyle = '#ff5a1f'; x.lineWidth = 20; x.lineCap = 'round'; x.beginPath(); x.moveTo(64, 246); x.bezierCurveTo(6, 196, 122, 150, 64, 104); x.bezierCurveTo(30, 76, 78, 54, 64, 40); x.stroke(); x.fillStyle = '#ff5a1f'; x.beginPath(); x.moveTo(64, 2); x.lineTo(104, 52); x.lineTo(24, 52); x.closePath(); x.fill(); }),
    mascara: tela(512, 200, (x) => { x.fillStyle = '#6a3fc0'; x.fillRect(0, 0, 512, 200); x.strokeStyle = '#ffe9a8'; x.lineWidth = 13; x.lineCap = 'round'; [150, 362].forEach((cx) => { x.beginPath(); x.arc(cx, 78, 52, 0.25, Math.PI - 0.25); x.stroke(); [-0.55, 0, 0.55].forEach((a) => { x.beginPath(); x.moveTo(cx + Math.sin(a) * 54, 78 + Math.cos(a) * 54); x.lineTo(cx + Math.sin(a) * 80, 78 + Math.cos(a) * 80); x.stroke(); }); }); }),
  }), []);
  const geos = useMemo(() => ({
    colchao: caixaRedonda(4.2, 0.3, 1.5, 0.08), cabeceira: caixaRedonda(4.4, 1.0, 0.1, 0.12), saia: caixaRedonda(4.3, 0.42, 0.05, 0.02), aro: moldura(JX * 2 - 0.02, JY1 - JY0 - 0.02, 0.045, 0.05), barra: moldura(JX * 2 - 0.02, JY1 - JY0 - 0.02, 0.035, 0.04), porta: moldura(JX * 2 - 0.1, JY1 - JY0 - 0.1, 0.07, 0.025),
    colcha: (() => { const g = new THREE.SphereGeometry(1, 48, 32); const q = g.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i); q.setY(i, q.getY(i) + 0.05 * Math.sin(x * 7 + z * 4) * Math.cos(z * 6)); } g.computeVertexNormals(); return g; })(),
  }), []);

  // ---- estado do quadro ------------------------------------------------------------------------------------------
  const b0 = e('b0', Math.round(dur * 0.4));
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const respira = Math.sin(T * 3.2) * 0.012;
  let cam: [number, number, number] = [0, 1, 4], alvo: [number, number, number] = [0, 0.9, 0];
  let quente = 0, porta = 0, trim = 0, fogo = 0, mascY = 0, pula = 0;
  let pose: Pose = {'Head': [0.1 + respira, 0, 0]};
  const baloes: Balao[] = [];
  const mola = (t: number) => (t <= 0 ? 0 : 1 - Math.exp(-t / 3.2) * Math.cos(t * 0.75));
  if (fase === 'abafa') {
    quente = interpolate(f, [0, dur * 0.75], [0.25, 1], cl);
    cam = [0.06 - k * 0.1, 1.05 - k * 0.3, 3.9 - k * 1.75]; alvo = [0.02, 1.0 - k * 0.2, 0];
    if (f >= b0) baloes.push({txt: 'CALOR PRESO', f0: b0, w: V(0.02, 1.3 - k * 0.04, 0.5), cor: 'v', tam: 1.1});
  } else if (fase === 'forno') {
    quente = 1; trim = mola(f - 1); fogo = interpolate(f, [b0 - 2, b0 + 6], [0.35, 1], cl);
    porta = interpolate(f, [b0 - 3, b0 + 5, b0 + 9, b0 + 13], [0, 1.72, 1.48, 1.57], cl);
    pula = interpolate(f, [b0 + 1, b0 + 5, b0 + 11], [0, 1, 0.55], cl); mascY = interpolate(f, [b0 + 1, b0 + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    pose = {'Head': [-0.12 * pula, 0, 0], 'LeftArm': [-1.2 * pula, 0, 0.2], 'RightArm': [-1.3 * pula, 0, -0.3 * pula]};
    const trem = f > b0 ? Math.exp(-(f - b0) / 7) * 0.02 : 0;
    cam = [0.32 - k * 0.32 + Math.sin(f * 2.4) * trem, 1.0 + Math.cos(f * 2.1) * trem, 3.35 - k * 0.5]; alvo = [0.02, 0.98, 0];
  } else {
    if (f >= b0) baloes.push({txt: 'AQUI PODE', f0: b0, w: V(-0.02, 1.5, 1.7), cor: 'g', tam: 1.15});
    cam = [0.25 - k * 0.2, 1.42, 4.35 - k * 0.45]; alvo = [0.02, 1.02, 0.6];
  }
  if (eu) posar(eu, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 100); c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c); return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const jy = (JY0 + JY1) / 2, jh = JY1 - JY0;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#8fd0f5 0%,#bfe4f8 60%,#dff1fb 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 100}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronto && !!eu} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.7} />
        <hemisphereLight args={['#ffffff', '#c9b79c', 1.0]} />
        <directionalLight position={[2.5, 5, 4]} intensity={1.5} color="#fff2dc" />

        {/* quarto: parede clara, quadro da lua, cabeceira, colchão, colcha azul */}
        <mesh position={[0, 2.2, -1.1]}><planeGeometry args={[12, 6]} /><meshBasicMaterial color="#a5dcfb" toneMapped={false} /></mesh>
        <mesh position={[0, -0.02, 1]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[12, 6]} /><meshStandardMaterial color="#d9a877" roughness={0.9} /></mesh>
        <mesh geometry={geos.cabeceira} position={[0, 0.72, -0.86]}><meshStandardMaterial map={m.madeira} roughness={0.7} /></mesh>
        <mesh geometry={geos.colchao} position={[0, COLCHAO - 0.17, 0]}><meshStandardMaterial color="#fffaf0" emissive="#fff3e0" emissiveIntensity={0.25} roughness={0.95} /></mesh>
        <mesh geometry={geos.saia} position={[0, 0.17, 0.79]}><meshStandardMaterial map={m.colcha} emissive="#1d5fb0" emissiveIntensity={0.25} roughness={0.95} /></mesh>
        <mesh position={[0, 0.1, 0]}><boxGeometry args={[4.1, 0.2, 1.4]} /><meshStandardMaterial map={m.madeira} roughness={0.7} /></mesh>
        <mesh geometry={geos.colcha} position={[1.5, 0.72, 0.02]} scale={[1.05, 0.56, 0.72]} rotation={[0, 0, -0.1]}><meshStandardMaterial map={m.colcha} roughness={0.95} /></mesh>

        {/* travesseiro */}
        <group position={[0, PY, 0]}>
          <mesh geometry={geoTrav}><meshStandardMaterial map={m.fronha} emissive="#ffffff" emissiveIntensity={0.12} roughness={0.95} side={THREE.DoubleSide} /></mesh>
          {aberto && (
            <group>
              {/* câmara por dentro: do pano claro até a brasa */}
              <mesh position={[0, jy, 0.06]}><boxGeometry args={[JX * 2, jh, 0.62]} /><meshStandardMaterial color={new THREE.Color('#f0c9a0').lerp(new THREE.Color('#ff6a1a'), quente * 0.85)} emissive="#ff4a00" emissiveIntensity={0.15 + quente * 0.65} roughness={1} side={THREE.BackSide} /></mesh>
              <pointLight position={[0, 0.0, 0.25]} intensity={0.8 + quente * 2.2 + fogo * 2} distance={1.6} color="#ff8a30" />
              {/* assadeira e celular */}
              <mesh position={[0, JY0 + 0.03, 0.16]} geometry={useMemo(() => caixaRedonda(0.56, 0.02, 0.3, 0.008), [])}><meshStandardMaterial color="#9aa3ad" metalness={0.8} roughness={0.3} /></mesh>
              <group position={[0, JY0 + 0.105, 0.17]} rotation={[-1.0, 0, 0]}><group rotation={[0, 0, Math.PI / 2]}><Celular quente={quente * 0.75} mapa={m.pilha} s={1.05} /></group></group>
              {/* calor que sobe, bate no pano e volta */}
              {fase === 'abafa' && Array.from({length: 7}, (_, i) => {
                const t = ((f / 26 + i / 7) % 1), sobe = Math.sin(t * Math.PI), x = -0.3 + i * 0.1;
                return <mesh key={i} position={[x + Math.sin(t * 6) * 0.012, JY0 + 0.1 + sobe * 0.1, 0.3]} rotation={[0, 0, t > 0.5 ? Math.PI : 0]}><planeGeometry args={[0.055, 0.12]} /><meshBasicMaterial map={m.onda} transparent opacity={Math.min(1, sobe * 1.6)} toneMapped={false} depthWrite={false} /></mesh>;
              })}
              {fogo > 0 && [-0.31, -0.2, 0.2, 0.31, -0.08, 0.08].map((x, i) => <Chama key={i} p={[x, JY0 + 0.03, i > 3 ? -0.05 : 0.12]} s={(0.2 + (i % 2) * 0.05) * fogo} f={f + i * 5} semente={`fr${i}`} />)}
              {/* barra de pano em volta da abertura */}
              {trim < 0.6 && <mesh geometry={geos.barra} position={[0, jy, C - 0.02]}><meshStandardMaterial color="#8fbdf0" roughness={0.95} /></mesh>}
              {/* frente de forno */}
              {trim > 0 && (
                <group position={[0, jy, C - 0.03]} scale={[trim, trim, 1]}>
                  <mesh geometry={geos.aro}><meshStandardMaterial color="#dfe5ea" metalness={0.85} roughness={0.25} /></mesh>
                  <group position={[0, -jh / 2 - 0.02, 0.07]} rotation={[porta, 0, 0]}>
                    <mesh geometry={geos.porta} position={[0, jh / 2 + 0.02, 0]}><meshStandardMaterial color="#30353c" metalness={0.5} roughness={0.35} /></mesh>
                    <mesh position={[0, jh / 2 + 0.02, 0.012]}><planeGeometry args={[JX * 2 - 0.1, jh - 0.1]} /><meshStandardMaterial color="#ffb46a" transparent opacity={0.35} roughness={0.1} side={THREE.DoubleSide} /></mesh>
                    <mesh position={[0, jh - 0.02, 0.045]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.014, 0.014, 0.56, 14]} /><meshStandardMaterial color="#f1f4f6" metalness={0.9} roughness={0.2} /></mesh>
                  </group>
                </group>
              )}
            </group>
          )}
        </group>

        {/* ele, deitado de lado virado pra câmera, com máscara de dormir */}
        {eu && (
          <group position={[0.27, 1.25 + respira * 0.8 + pula * 0.1, 0.06]} rotation={[0, 0, 1.24 - pula * 0.2]}>
            <primitive object={eu.cena} />
            <group scale={ES} position={[0, (0.075 + mascY * 0.33) * ES, 0.06 * ES]} rotation={[-0.3 * mascY, 0, 0]}>
              <mesh rotation={[0, -0.95, 0]}><cylinderGeometry args={[0.44, 0.44, 0.2, 40, 1, true, 0, 1.9]} /><meshStandardMaterial map={m.mascara} roughness={0.7} side={THREE.DoubleSide} /></mesh>
            </group>
          </group>
        )}

        {/* a mesa na frente, com o celular em pé no apoio */}
        {fase === 'mesa' && (
          <group position={[0, 0, 1.75]}>
            <mesh position={[0, 0.72, 0]} geometry={useMemo(() => caixaRedonda(1.3, 0.07, 0.6, 0.03), [])}><meshStandardMaterial map={m.madeira} roughness={0.6} /></mesh>
            {[-0.52, 0.52].map((x) => <mesh key={x} position={[x, 0.35, 0.15]}><cylinderGeometry args={[0.035, 0.028, 0.7, 14]} /><meshStandardMaterial map={m.madeira} /></mesh>)}
            <group position={[0, 0.98, 0.02]} rotation={[-0.2, 0.0, 0]}><Celular quente={0} mapa={m.pilha} s={1.35} /></group>
            <mesh position={[0, 0.775, 0.02]}><boxGeometry args={[0.26, 0.04, 0.16]} /><meshStandardMaterial color="#e9edf0" metalness={0.6} roughness={0.3} /></mesh>
            <mesh geometry={useMemo(() => new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0.1, 0.78, 0.06), V(0.32, 0.77, 0.16), V(0.5, 0.77, 0.02), V(0.68, 0.7, 0.05), V(0.7, 0.2, 0.05)]), 40, 0.011, 8, false), [])}><meshStandardMaterial color="#ffffff" roughness={0.5} /></mesh>
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
