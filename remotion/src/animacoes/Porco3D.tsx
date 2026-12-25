import React, {useContext, useMemo} from 'react';
import {LimpoCtx} from '../estetica';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';

// vd026 — "O porco nunca viu o céu" · segue edicao/manual_3d.md (antecipação, arco, follow-through, peso real, câmera com intenção,
// AMBIENTAÇÃO do lugar real). Modelos (Sketchfab, CC BY): "Piglet" sgrosjean (porco, esqueleto: neck/head, earbase, tailbase,
// thigh/leg/arm), "Old Wooden Barn"/"Simple Stylized Barn" PIXELOKAY (celeiro), "Hay bales" zbrojmistrz (palha), "Wooden fence
// Building Farm" ahmagh2e (cerca) + personagem do canal de fazendeiro. Cena: CHIQUEIRO DENTRO DA FAZENDA (≤ 6 elementos).
// Fases (uma por cena): tentativa · pescoco · tiozinho · tombo · ceu. Cabeça do porco aponta para −z. Eventos em quadros.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const LIM = 0.42;                                  // limite da cabeça em pé (rad)

// objeto de cenário: escala pelo maior lado, apoia no chão, projeta sombra
const Prop: React.FC<{m: THREE.Group | null; alvo: number; pos: [number, number, number]; ry?: number}> = ({m, alvo, pos, ry = 0}) => {
  const o = useMemo(() => {
    if (!m) return null;
    const c = m.clone(true);
    const t = m.userData.tamanho as THREE.Vector3;
    c.scale.setScalar(alvo / Math.max(t.x, t.y, t.z));
    c.updateMatrixWorld(true);
    const b = new THREE.Box3().setFromObject(c);
    c.position.y -= b.min.y;
    c.traverse((x) => { const mm = x as THREE.Mesh; if (mm.isMesh) { mm.castShadow = true; mm.receiveShadow = true; } });
    const g = new THREE.Group(); g.add(c); return g;
  }, [m]);
  return o ? <group position={pos} rotation={[0, ry, 0]}><primitive object={o} /></group> : null;
};

// acabamento de cinema: vinheta + grão + leve tom quente
export const Cinema: React.FC = () => {
  const limpo = useContext(LimpoCtx);                                // exagero limpo: sem borda escura
  return (
  <div style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}>
    {!limpo && <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)'}} />}
    <div style={{position: 'absolute', inset: 0, background: 'rgba(255,170,90,0.05)', mixBlendMode: 'overlay'}} />
    <svg width="100%" height="100%" style={{position: 'absolute', inset: 0, opacity: 0.07, mixBlendMode: 'overlay'}}>
      <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" /></filter>
      <rect width="100%" height="100%" filter="url(#g)" />
    </svg>
  </div>
  );
};

export const Porco3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff', 'brown_mud_02_diff']);
  const porco = usePersonagem('porco.glb', 0.95, false);
  const usaFaz = fase === 'tiozinho';
  const faz = usePersonagem(usaFaz ? 'pers_chibi.glb' : '', 1.0, true, 'fazendeiro');
  const mCeleiro = useModelo('celeiro.glb');
  const mPalha = useModelo('palha.glb');
  const mCerca = useModelo('cerca.glb');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const Y0 = porco ? porco.alt / 2 * 0.62 : 0.3;

  // músculos do pescoço (raio-X): meshes soltos no mundo, posicionados a cada quadro no meio entre os ossos neck e head
  const musc = useMemo(() => {
    if (!porco) return null;
    const pesc = porco.ossos.find((o) => o.name.includes('neck'));
    const cab = porco.ossos.find((o) => o.name === 'head' || o.name.includes('head'));
    if (!pesc) return null;
    const g = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({color: '#ff2a2a', emissive: '#ff1a1a', emissiveIntensity: 0.6, transparent: true, opacity: 0.9, depthTest: false});
    [[0, 0.03, 0, 1], [0, -0.02, 0.02, 0.85], [0.045, 0, 0, 0.7], [-0.045, 0, 0, 0.7]].forEach(([x, y, z, s]) => {
      const m = new THREE.Mesh(new THREE.SphereGeometry(0.055 * s, 14, 10), mat); m.scale.set(0.8, 0.9, 1.7); m.position.set(x, y, z); m.renderOrder = 10; g.add(m);
    });
    return {g, mat, pesc, cab};
  }, [porco]);
  const centroPesc = () => {
    if (!porco || !musc) return new THREE.Vector3(0, 0.45, -0.3);
    porco.cena.updateMatrixWorld(true);
    const a = musc.pesc.getWorldPosition(new THREE.Vector3());
    const c = musc.cab ? musc.cab.getWorldPosition(new THREE.Vector3()) : a.clone();
    const v = a.add(c).multiplyScalar(0.5);
    const par = porco.cena.parent;                       // depois de entrar no <group>, a posição do osso já inclui o grupo
    if (par) { par.updateMatrixWorld(true); v.applyMatrix4(par.matrixWorld.clone().invert()); }
    return v.add(new THREE.Vector3(0, Y0 - 0.04, 0));
  };

  let cam: [number, number, number] = [2.2, 0.6, 0.2], alvo: [number, number, number] = [0, 0.35, 0];
  let rotZ = 0, yPorco = Y0, opPorco = 1, zPorco = 0;
  let extra: React.ReactNode = null;
  const pose: Record<string, [number, number, number]> = {};
  const respira = Math.sin(f * 0.25) * 0.02;
  pose['tailbase'] = [0, Math.sin(f * 0.6) * 0.5, 0];
  const mao = (a: number) => Math.sin(f * 1.7) * a;          // câmera na mão: tremor leve
  const trancoDe = (t0: number, a: number) => (f >= t0 ? Math.exp(-(f - t0) / 4) * Math.sin((f - t0) * 1.6) * a : 0);

  if (fase === 'tentativa') {
    // perfil, câmera baixa e dolly in: antecipação (abaixa) → sobe em arco → TRAVA com tranco; orelhas e câmera continuam
    const tT = e('trava', 30);
    const ant = interpolate(f, [0, 7, 11], [0, -0.22, -0.22], suave);
    const sobe = interpolate(f, [11, tT], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    const ang = ant + sobe * (LIM + 0.12) - trancoDe(tT, 0.07);
    pose['neck'] = [ang * 0.55, 0, 0]; pose['head'] = [ang * 0.45, 0, 0];
    const ore = f >= tT ? Math.exp(-(f - tT) / 6) * Math.sin((f - tT) * 1.2) * 0.5 : 0;
    pose['earbase.L'] = [ore, 0, 0]; pose['earbase.R'] = [ore, 0, 0];
    const treme = f >= tT ? Math.exp(-(f - tT) / 5) * Math.sin((f - tT) * 2.2) * 0.012 : 0;
    cam = [interpolate(k, [0, 1], [2.1, 1.35]) + mao(0.004), 0.36 + sobe * 0.16 + treme, interpolate(k, [0, 1], [0.35, -0.55])];
    alvo = [0, 0.4 + sobe * 0.12, -0.42];
    const opB = interpolate(f, [tT - 2, tT + 3, dur], [0, 1, 0.9], cl);
    extra = opB > 0.02 ? <mesh position={[0, 0.8, -0.44]}><boxGeometry args={[0.5, 0.025, 0.04]} /><meshBasicMaterial color="#ff2a2a" transparent opacity={opB} /></mesh> : null;
  } else if (fase === 'pescoco') {
    // raio-X: corpo transparente, músculos do pescoço acendem; dolly in até o pescoço
    opPorco = interpolate(f, [0, 12], [1, 0.42], suave);
    pose['neck'] = [-0.12 + respira, 0, 0]; pose['head'] = [-0.08, 0, 0];
    const P = centroPesc();
    const dd = interpolate(k, [0, 1], [1.7, 0.8]);
    cam = [P.x + dd + mao(0.003), P.y + 0.08, P.z + 0.12];
    alvo = [P.x, P.y, P.z];
    if (musc) { const pul = 0.5 + 0.5 * Math.sin(f * 0.5); musc.mat.emissiveIntensity = 0.5 + 0.9 * pul * Math.min(1, f / 10); musc.g.position.copy(P); musc.g.visible = true; }
  } else if (fase === 'tiozinho') {
    // o fazendeiro (personagem do canal) de mão no pescoço tenta olhar pra cima e trava igual; câmera orbita
    const tT = e('trava', 14), tI = e('imita', 45);
    const sobe = interpolate(f, [4, tT], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    pose['neck'] = [(sobe * LIM - trancoDe(tT, 0.08)) * 0.55, 0, 0]; pose['head'] = [(sobe * LIM - trancoDe(tT, 0.08)) * 0.45, 0, 0];
    const im = interpolate(f, [tT + 8, tI], [0, 1], suave);
    if (faz) posar(faz, {'RightArm': [-1.9 * Math.min(1, im * 1.6), 0, -0.6], 'RightForeArm': [0, 0, -1.6 * Math.min(1, im * 1.6)], 'LeftArm': [0, 0, 0.9],
      'Head': [-(im * 0.38 - trancoDe(tI, 0.1)), 0, 0.12 * im]});
    const ang = interpolate(k, [0, 1], [-0.3, 0.1]);
    cam = [Math.cos(ang) * 2.5 + mao(0.004), 0.6 + k * 0.08, -0.62 + Math.sin(ang) * 2.5];
    alvo = [0, 0.46, -0.62];
    extra = faz ? <group position={[0.05, faz.alt / 2, -0.98]} rotation={[0, Math.PI / 2 - 0.35, 0]}><primitive object={faz.cena} /></group> : null;
  } else if (fase === 'tombo') {
    // peso real: passo curto → antecipação (abaixa) → rola de lado (ease in) → quique → perninhas pro ar; câmera segue em arco
    const tR = e('rola', 33);
    const ant = interpolate(f, [tR - 14, tR - 2], [0, -0.16], suave);
    const rola = interpolate(f, [tR, tR + 17], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    const quique = f >= tR + 17 ? Math.exp(-(f - tR - 17) / 5) * Math.abs(Math.sin((f - tR - 17) * 0.9)) * 0.06 : 0;
    rotZ = ant + rola * Math.PI;
    yPorco = interpolate(rola, [0, 0.5, 1], [Y0, Y0 + 0.07, 0.2]) + quique;
    zPorco = interpolate(f, [0, tR], [0.25, 0], suave);
    const pedal = rola >= 1 ? Math.sin(f * 0.75) * 0.4 : 0;
    ['thigh', 'leg_upper', 'arm_upper'].forEach((b, i) => { pose[b] = [pedal * (i % 2 ? 1 : -1), 0, 0]; });
    pose['neck'] = [interpolate(rola, [0, 1], [-0.1, 0.25]), 0, 0];
    const arc = interpolate(f, [tR - 6, tR + 24], [0, 1], suave);
    cam = [interpolate(arc, [0, 1], [2.3, 1.45]) + mao(0.004), interpolate(arc, [0, 1], [0.62, 0.3]), interpolate(arc, [0, 1], [0.7, -0.45])];
    alvo = [0, interpolate(arc, [0, 1], [0.33, 0.28]), interpolate(arc, [0, 1], [-0.1, -0.35])];
  } else {
    // ceu: barriga pra cima; a câmera DESCE até o olho do porco com o céu atrás
    rotZ = Math.PI; yPorco = 0.2 + Math.sin(f * 0.18) * 0.004;
    const pedal = Math.sin(f * 0.6) * 0.25;
    ['thigh', 'leg_upper', 'arm_upper'].forEach((b, i) => { pose[b] = [pedal * (i % 2 ? 1 : -1), 0, 0]; });
    pose['neck'] = [0.2, 0, 0]; pose['earbase.L'] = [Math.sin(f * 0.3) * 0.1, 0, 0];
    cam = [interpolate(k, [0, 1], [1.7, 0.95]) + mao(0.003), interpolate(k, [0, 1], [0.75, 0.22]), interpolate(k, [0, 1], [-0.1, -1.1])];
    alvo = [0, interpolate(k, [0, 1], [0.32, 0.4]), interpolate(k, [0, 1], [-0.3, -0.45])];
  }
  if (porco) {
    posar(porco, pose);
    porco.cena.traverse((o) => {
      const m = o as THREE.Mesh; if (!m.isMesh) return;
      m.castShadow = true;
      const mats = Array.isArray(m.material) ? m.material : [m.material];
      mats.forEach((mt) => { const t = opPorco < 0.98; mt.transparent = t; mt.depthWrite = !t; (mt as THREE.Material).opacity = t ? opPorco : 1; });
    });
    if (musc && fase !== 'pescoco') musc.g.visible = false;
  }
  const pronta = pronto && !!porco && (!usaFaz || !!faz) && !!mCeleiro && !!mPalha && !!mCerca;
  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} shadows camera={{fov: 40, position: cam, near: 0.02, far: 300}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
        <fog attach="fog" args={['#cddff0', 9, 46]} />
        <directionalLight position={[4, 7, 3]} intensity={2.4} castShadow shadow-mapSize-width={1024} shadow-mapSize-height={1024}
          shadow-camera-left={-4} shadow-camera-right={4} shadow-camera-top={4} shadow-camera-bottom={-4} shadow-bias={-0.0005} />
        {/* chão: grama + lama do chiqueiro */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow><planeGeometry args={[120, 120]} /><meshStandardMaterial map={rep(tex.grass_path_2_diff, 40, 40)} roughness={1} /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.004, 0]} receiveShadow><circleGeometry args={[2.9, 48]} /><meshStandardMaterial map={rep(tex.brown_mud_02_diff, 3, 3)} roughness={1} /></mesh>
        {/* cerca do chiqueiro (fundo), palha, cocho e o celeiro da fazenda ao longe */}
        <Prop m={mCerca} alvo={3.2} pos={[-3.0, 0, -1.6]} ry={Math.PI / 2} />
        <Prop m={mCerca} alvo={3.2} pos={[-3.0, 0, 1.6]} ry={Math.PI / 2} />
        <Prop m={mCerca} alvo={3.2} pos={[-1.5, 0, -3.1]} ry={0} />
        <Prop m={mPalha} alvo={1.1} pos={[-2.2, 0, 0.9]} ry={0.4} />
        <Prop m={mPalha} alvo={1.1} pos={[-2.9, 0, -0.2]} ry={0.9} />
        <Prop m={mCeleiro} alvo={7} pos={[-26, 0, -9]} ry={Math.PI / 2 - 0.25} />
        <group position={[-1.4, 0, -2.2]} rotation={[0, 0.3, 0]}>
          <mesh position={[0, 0.17, 0]} castShadow receiveShadow><boxGeometry args={[1.1, 0.34, 0.4]} /><meshStandardMaterial color="#7a5a3a" roughness={0.9} /></mesh>
          <mesh position={[0, 0.3, 0]}><boxGeometry args={[0.96, 0.02, 0.28]} /><meshStandardMaterial color="#5c7f93" roughness={0.2} metalness={0.3} /></mesh>
        </group>
        {porco && <group position={[0, yPorco, zPorco]} rotation={[0, 0, rotZ]}><primitive object={porco.cena} /></group>}
        {extra}
        {musc && <primitive object={musc.g} />}
      </ThreeCanvas>
      <Cinema />
    </div>
  );
};
