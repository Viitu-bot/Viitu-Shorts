import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';

// vd026 — "Por que o porco não consegue olhar pro céu?" · segue edicao/manual_3d.md (antecipação, arco, follow-through,
// peso real, câmera que acompanha). Modelo: "Piglet" (sgrosjean, Sketchfab CC BY) com esqueleto: neck/head (eixo x:
// + levanta, − abaixa), earbase (orelhas), tailbase (rabo), thigh/leg (pernas). Cabeça do porco aponta para −z.
// Fases: pescoco · trava · tiozinho · ceu. Eventos em quadros desde o início da cena.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const FPS = 30;
const LIM = 0.42;                                  // limite da cabeça em pé (rad): trava bem antes de olhar pra cima

export const Porco3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff']);
  const porco = usePersonagem('porco.glb', 0.95, false);
  const usaFaz = fase === 'tiozinho';
  const faz = usePersonagem(usaFaz ? 'pers_chibi.glb' : '', 1.0, true, 'fazendeiro');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const Y0 = porco ? porco.alt / 2 * 0.62 : 0.3;   // altura do centro do porco em pé

  // músculos do pescoço (raio-X): presos no osso do pescoço, acendem em vermelho
  const musc = useMemo(() => {
    if (!porco) return null;
    const pesc = porco.ossos.find((o) => o.name.includes('neck'));
    if (!pesc) return null;
    porco.cena.updateMatrixWorld(true);
    const g = new THREE.Group();
    const mat = new THREE.MeshStandardMaterial({color: '#ff2a2a', emissive: '#ff1a1a', emissiveIntensity: 0.6, transparent: true, opacity: 0.85, depthTest: false});
    [[0, 0.03, 0.08, 1], [0.05, -0.01, 0.06, 0.8], [-0.05, -0.01, 0.06, 0.8], [0, -0.05, 0.02, 0.7]].forEach(([x, y, z, s]) => {
      const m = new THREE.Mesh(new THREE.SphereGeometry(0.06 * s, 14, 10), mat); m.scale.set(1, 0.8, 1.6); m.position.set(x, y, z); m.renderOrder = 10; g.add(m);
    });
    const pw = pesc.getWorldPosition(new THREE.Vector3());
    g.position.copy(pw);
    pesc.updateWorldMatrix(true, false); g.updateMatrix();
    const local = pesc.matrixWorld.clone().invert().multiply(g.matrix);
    local.decompose(g.position, g.quaternion, g.scale);
    pesc.add(g);
    return {g, mat};
  }, [porco]);

  let cam: [number, number, number] = [2.2, 0.6, 0.2], alvo: [number, number, number] = [0, 0.35, 0];
  let rotZ = 0, yPorco = Y0, opPorco = 1;
  let extra: React.ReactNode = null;
  const pose: Record<string, [number, number, number]> = {};
  const respira = Math.sin(f * 0.25) * 0.02;
  const rabo = Math.sin(f * 0.6) * 0.5;
  pose['tailbase'] = [0, rabo, 0];

  if (fase === 'pescoco') {
    // raio-X: o corpo fica transparente e os músculos do pescoço acendem; câmera aproxima até o pescoço (dolly in)
    opPorco = interpolate(f, [0, 12], [1, 0.35], suave);
    pose['neck'] = [-0.15 + respira, 0, 0]; pose['head'] = [-0.1, 0, 0];
    cam = [interpolate(k, [0, 1], [1.9, 1.05]), interpolate(k, [0, 1], [0.55, 0.52]), interpolate(k, [0, 1], [0.1, -0.12])];
    alvo = [0, interpolate(k, [0, 1], [0.4, 0.47]), interpolate(k, [0, 1], [-0.05, -0.12])];
    if (musc) { const pul = 0.5 + 0.5 * Math.sin(f * 0.5); musc.mat.emissiveIntensity = 0.4 + 0.8 * pul * Math.min(1, f / 10); musc.g.visible = true; }
  } else if (fase === 'trava') {
    // antecipação (abaixa) → sobe em arco → TRAVA no limite com tranco → orelhas e câmera continuam (follow-through)
    const tT = e('trava', 34);
    const ant = interpolate(f, [0, 8, 14], [0, -0.25, -0.25], suave);
    const sobe = interpolate(f, [14, tT], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    const tranco = f >= tT ? Math.exp(-(f - tT) / 4) * Math.sin((f - tT) * 1.6) * 0.06 : 0;
    const ang = ant + sobe * (LIM + 0.25) - tranco;
    pose['neck'] = [ang * 0.55, 0, 0]; pose['head'] = [ang * 0.45, 0, 0];
    const ore = f >= tT ? Math.exp(-(f - tT) / 6) * Math.sin((f - tT) * 1.2) * 0.5 : 0;
    pose['earbase.L'] = [ore, 0, 0]; pose['earbase.R'] = [ore, 0, 0];
    // câmera em travelling: sobe junto com a cabeça e treme de leve na trava
    const treme = f >= tT ? Math.exp(-(f - tT) / 5) * Math.sin((f - tT) * 2.2) * 0.012 : 0;
    cam = [1.25, 0.42 + sobe * 0.2 + treme, -0.75];
    alvo = [0, 0.42 + sobe * 0.18, -0.38];
    // batente vermelho: a barreira invisível acima do focinho aparece no instante da trava
    const opB = interpolate(f, [tT - 2, tT + 3, dur], [0, 1, 0.85], cl);
    extra = opB > 0.02 ? (
      <mesh position={[0, 0.78, -0.42]} rotation={[0, 0, 0]}><boxGeometry args={[0.5, 0.025, 0.04]} /><meshBasicMaterial color="#ff2a2a" transparent opacity={opB} /></mesh>
    ) : null;
  } else if (fase === 'tiozinho') {
    // o fazendeiro (personagem do canal) com a mão no pescoço tenta olhar pra cima e trava igual ao porco
    const tT = e('trava', 22);
    const sobe = interpolate(f, [4, tT], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    const tranco = f >= tT ? Math.exp(-(f - tT) / 4) * Math.sin((f - tT) * 1.6) * 0.08 : 0;
    pose['neck'] = [(sobe * LIM - tranco) * 0.55, 0, 0]; pose['head'] = [(sobe * LIM - tranco) * 0.45, 0, 0];
    if (faz) posar(faz, {'RightArm': [-1.9, 0, -0.6], 'RightForeArm': [0, 0, -1.6], 'LeftArm': [0, 0, 0.9], 'Head': [-(sobe * 0.35 - tranco), 0, 0.12]});
    // o fazendeiro fica na frente do focinho, virado pra câmera; a câmera gira devagar em volta dos dois
    const ang = interpolate(k, [0, 1], [-0.25, 0.05]);
    cam = [Math.cos(ang) * 2.7, 0.62, -0.62 + Math.sin(ang) * 2.7];
    alvo = [0, 0.45, -0.62];
    extra = faz ? <group position={[0.05, faz.alt / 2, -0.95]} rotation={[0, Math.PI / 2 - 0.35, 0]}><primitive object={faz.cena} /></group> : null;
  } else {
    // ceu: o porco tomba de barriga pra cima (antecipação, rolagem com peso, quique) e a câmera desce até o rosto com o céu
    const tR = e('rola', 10);
    const ant = interpolate(f, [tR - 8, tR], [0, -0.18], suave);
    const rola = interpolate(f, [tR, tR + 16], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    const quique = f >= tR + 16 ? Math.exp(-(f - tR - 16) / 5) * Math.abs(Math.sin((f - tR - 16) * 0.9)) * 0.06 : 0;
    rotZ = ant + rola * Math.PI;
    yPorco = interpolate(rola, [0, 0.5, 1], [Y0, Y0 + 0.08, 0.2]) + quique;
    const pedal = rola >= 1 ? Math.sin(f * 0.7) * 0.35 : 0;   // folgado: perninhas pro ar mexendo
    ['thigh', 'leg_upper', 'arm_upper'].forEach((b, i) => { pose[b] = [pedal * (i % 2 ? 1 : -1), 0, 0]; });
    pose['neck'] = [0.2, 0, 0];
    const d = interpolate(f, [tR + 10, dur], [0, 1], suave);
    cam = [interpolate(d, [0, 1], [1.8, 1.25]), interpolate(d, [0, 1], [0.7, 0.3]), interpolate(d, [0, 1], [0.0, -1.25])];
    alvo = [interpolate(d, [0, 1], [0, 0]), interpolate(d, [0, 1], [0.3, 0.42]), interpolate(d, [0, 1], [0, -0.25])];
  }
  if (porco) {
    posar(porco, pose);
    porco.cena.traverse((o) => {
      const m = o as THREE.Mesh; if (!m.isMesh) return;
      const mats = Array.isArray(m.material) ? m.material : [m.material];
      mats.forEach((mt) => { const t = opPorco < 0.98; mt.transparent = t; mt.depthWrite = !t; (mt as THREE.Material).opacity = t ? opPorco : 1; });
    });
    if (musc && fase !== 'pescoco') musc.g.visible = false;
  }
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.02, far: 200}}>
      <Camera pos={cam} alvo={alvo} />
      <Liberar pronto={pronto && !!porco && (!usaFaz || !!faz)} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[80, 80]} /><meshStandardMaterial map={rep(tex.grass_path_2_diff, 30, 30)} roughness={1} /></mesh>
      {porco && <group position={[0, yPorco, 0]} rotation={[0, 0, rotZ]}><primitive object={porco.cena} /></group>}
      {extra}
      {void FPS}
    </ThreeCanvas>
  );
};
