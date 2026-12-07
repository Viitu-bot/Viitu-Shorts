import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, random, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd036 (MODO AUTOMÁTICO) — por que o mergulhador cai de costas do barco. Bloco 3D contínuo de 2 fases:
//  gangorra (b0 «pé», b1 «gangorra»): o personagem do canal (capuz de neoprene com VIITU SHORTS, máscara, cilindro nas
//           costas, nadadeiras) fica DE PÉ na borda do bote; o peso alto inclina o bote como gangorra, a água entra pela
//           borda, ele se debate. Câmera RECUA do close até mostrar o bote pequeno no mar aberto (dono 07/12).
//  tomba    (b0 «tomba», b1 «primeiro»): sentado na borda, de costas pro mar, mão na máscara; tomba pra trás, o CILINDRO
//           bate primeiro na água (anel vermelho no cilindro), splash, as nadadeiras aparecem. Câmera MERGULHA junto,
//           de dentro do bote até a linha d'água.
// Modelos REAIS (Sketchfab, CC BY 4.0): bote "Zodiac boat" (RedC130) e "Scuba equipment" (steren). 1 unidade = 1 m.
// Ambientação: mar com ondas, costa ao fundo, boia com a bandeira de mergulho, outro bote longe, gaivota.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const ALT = 0.95;
let ZP = -0.8;                            // posição do personagem ao longo do bote (longe do painel)

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// ondas: soma de senos (determinística pelo quadro)
const onda = (x: number, z: number, t: number) =>
  0.11 * Math.sin(0.55 * x + 1.1 * t) + 0.07 * Math.sin(0.8 * z - 0.9 * t + 1.3) + 0.04 * Math.sin(1.7 * (x + z) + 2.1 * t);

// capuz de neoprene preto (com a assinatura), máscara, respirador com mangueira, nadadeiras amarelas e o equipamento
// (cilindro + colete) preso nas costas
const vestirMergulhador = (pers: Pers, equip: THREE.Group | null, ev: Record<string, number>) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (cor: string, rug = 0.6, met = 0) => new THREE.MeshStandardMaterial({color: cor, roughness: rug, metalness: met});
  const neo = mat('#16181b', 0.55), amarelo = mat('#ffd21f', 0.45), vidro = mat('#7fb6d9', 0.05, 0.4);
  vidro.transparent = true; vidro.opacity = 0.55;
  // capuz
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), neo);
  cup.scale.set(0.53 * f, 0.42 * f, 0.55 * f); cup.position.copy(P(0, 1.0, -0.03)); cup.visible = !ev.semcapuz; prender(osso('Head_05'), cup);
  // máscara: moldura preta + vidro, tira em volta da cabeça
  const mold = new THREE.Mesh(new THREE.BoxGeometry(0.5 * f, 0.22 * f, 0.1 * f), neo);
  mold.position.copy(P(0, 0.86, 0.5)); prender(osso('Head_05'), mold);
  const vid = new THREE.Mesh(new THREE.BoxGeometry(0.44 * f, 0.17 * f, 0.02 * f), vidro);
  vid.position.copy(P(0, 0.86, 0.555)); prender(osso('Head_05'), vid);
  const tira = new THREE.Mesh(new THREE.TorusGeometry(0.55 * f, 0.03 * f, 8, 32), neo);
  tira.position.copy(P(0, 0.88, -0.02)); tira.rotation.set(Math.PI / 2, 0, 0); tira.scale.set(1, 1.02, 1); prender(osso('Head_05'), tira);
  // respirador na boca + mangueira amarela até o ombro
  const reg = new THREE.Mesh(new THREE.CylinderGeometry(0.06 * f, 0.07 * f, 0.12 * f, 14), neo);
  reg.rotation.set(Math.PI / 2, 0, 0); reg.position.copy(P(0.02, 0.68, 0.52)); prender(osso('Head_05'), reg);
  const mang = new THREE.Mesh(new THREE.TorusGeometry(0.22 * f, 0.022 * f, 8, 20, Math.PI * 1.1), amarelo);
  mang.position.copy(P(0.2, 0.6, 0.3)); mang.rotation.set(0, Math.PI / 2, 0.4); prender(osso('Head_05'), mang);
  // nadadeiras
  for (const s of ['Left', 'Right']) {
    const pe = pers.ossos.find((o) => o.name.startsWith(s + 'Foot'));
    if (!pe) continue;
    const pw = pe.getWorldPosition(new THREE.Vector3());
    const nad = new THREE.Mesh(new THREE.BoxGeometry(0.2 * f, 0.025 * f, 0.55 * f), amarelo);
    nad.position.set(pw.x, pw.y - 0.02 * f, pw.z + 0.3 * f); prender(pe, nad);
  }
  // cilindro de alumínio amarelo (≈ 15 kg) + válvula + colete preto nas costas
  const tanque = new THREE.Group();
  const cil = new THREE.Mesh(new THREE.CylinderGeometry(0.16 * f, 0.16 * f, 0.62 * f, 24), mat('#f2c318', 0.3, 0.35));
  tanque.add(cil);
  const domo = new THREE.Mesh(new THREE.SphereGeometry(0.16 * f, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), mat('#f2c318', 0.3, 0.35));
  domo.position.y = 0.31 * f; tanque.add(domo);
  const valv = new THREE.Mesh(new THREE.CylinderGeometry(0.045 * f, 0.05 * f, 0.12 * f, 12), mat('#c9ced6', 0.25, 0.85));
  valv.position.y = 0.5 * f; tanque.add(valv);
  const torn = new THREE.Mesh(new THREE.TorusGeometry(0.05 * f, 0.015 * f, 8, 16), mat('#222', 0.5));
  torn.position.set(0.07 * f, 0.52 * f, 0); torn.rotation.y = Math.PI / 2; tanque.add(torn);
  for (const y of [0.12, -0.16]) {
    const cinta = new THREE.Mesh(new THREE.TorusGeometry(0.165 * f, 0.022 * f, 8, 24), neo);
    cinta.rotation.x = Math.PI / 2; cinta.position.y = y * f; tanque.add(cinta);
  }
  tanque.position.copy(P(0, 0.4 + (ev.eqy ?? 0) / 100, -0.3 + (ev.eqz ?? 0) / 100));
  prender(osso('Spine1_') ?? osso('Spine'), tanque);
  // colete: placa nas costas + alças nos ombros
  const placa = new THREE.Mesh(new THREE.BoxGeometry(0.42 * f, 0.4 * f, 0.08 * f), neo);
  placa.position.copy(P(0, 0.4, -0.15)); prender(osso('Spine1_') ?? osso('Spine'), placa);
  void equip;
  const assinar = (tex: THREE.Texture) => {
    const fx = faixaCapacete(tex, cup.scale.clone(), new THREE.Vector3());
    cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);
    return fx;
  };
  return {assinar, tanque};
};

// bote real normalizado: comprimento em z (proa em −z), fundo em y = 0
const usarBote = (cena: THREE.Group | null, comp: number, ry: number) => useMemo(() => {
  if (!cena) return null;
  const c = cena.clone(true);
  c.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.frustumCulled = false; });
  const g = new THREE.Group();
  const giro = new THREE.Group(); giro.rotation.set(0, ry, 0); giro.add(c); g.add(giro);
  g.updateMatrixWorld(true);
  const t = new THREE.Box3().setFromObject(g).getSize(new THREE.Vector3());
  g.scale.setScalar(comp / Math.max(t.z, 0.001));
  g.updateMatrixWorld(true);
  const bx = new THREE.Box3().setFromObject(g);
  const ctr = bx.getCenter(new THREE.Vector3());
  g.position.set(-ctr.x, -bx.min.y, -ctr.z);
  const pai = new THREE.Group(); pai.add(g);
  pai.updateMatrixWorld(true);
  const tam = bx.getSize(new THREE.Vector3());
  // altura do tubo lateral (raio de cima para baixo perto da borda)
  const topo = (x: number, z: number) => {
    const h = new THREE.Raycaster(new THREE.Vector3(x, 50, z), new THREE.Vector3(0, -1, 0)).intersectObject(pai, true)[0];
    return h ? h.point.y : tam.y * 0.6;
  };
  const xt = tam.x / 2 - tam.x * 0.09;
  return {obj: pai, tam, xt, yt: Math.max(topo(xt, ZP), topo(-xt, ZP))};
}, [cena]);

const Mar: React.FC<{t: number; centro: THREE.Vector3}> = ({t, centro}) => {
  const geo = useMemo(() => new THREE.PlaneGeometry(90, 90, 110, 110), []);
  const pos = geo.getAttribute('position') as THREE.BufferAttribute;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i) + centro.x, z = -pos.getY(i) + centro.z;
    pos.setZ(i, onda(x, z, t));
  }
  pos.needsUpdate = true; geo.computeVertexNormals();
  return (
    <group>
      <mesh geometry={geo} rotation={[-Math.PI / 2, 0, 0]} position={[centro.x, 0, centro.z]}>
        <meshStandardMaterial color="#1b6a96" roughness={0.18} metalness={0.15} />
      </mesh>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.05, 0]}><planeGeometry args={[6000, 6000]} /><meshStandardMaterial color="#1a5f88" roughness={0.3} metalness={0.1} /></mesh>
    </group>
  );
};

// splash: coluna de gotas + anel de espuma (t em s desde o impacto)
const Splash: React.FC<{p: THREE.Vector3; t: number; forca?: number}> = ({p, t, forca = 1}) => {
  if (t < 0 || t > 2.2) return null;
  return (
    <group position={p}>
      {Array.from({length: 46}, (_, i) => {
        const a = random(`sa${i}`) * Math.PI * 2, v = (1.2 + random(`sv${i}`) * 2.6) * forca, up = (2.2 + random(`su${i}`) * 3.4) * forca;
        const y = up * t - 4.9 * t * t;
        if (y < -0.1) return null;
        const r = v * t;
        return <mesh key={i} position={[Math.cos(a) * r, y, Math.sin(a) * r]} scale={0.05 + random(`ss${i}`) * 0.08}><sphereGeometry args={[1, 6, 5]} /><meshStandardMaterial color="#f4fbff" roughness={0.2} transparent opacity={0.9} /></mesh>;
      })}
      {[0, 1].map((k) => (
        <mesh key={k} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.06, 0]} scale={(0.4 + (1.6 + k) * Math.min(1, t * 1.3)) * forca}>
          <ringGeometry args={[0.7, 1, 36]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.85 * Math.max(0, 1 - t / 2.1)} side={THREE.DoubleSide} />
        </mesh>
      ))}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.05, 0]} scale={(0.5 + 1.2 * Math.min(1, t * 2)) * forca}>
        <circleGeometry args={[1, 32]} /><meshBasicMaterial color="#e9f6fb" transparent opacity={0.75 * Math.max(0, 1 - t / 2.2)} />
      </mesh>
    </group>
  );
};

// boia com a bandeira de mergulho (vermelha com faixa branca na diagonal)
const useBandeira = () => useMemo(() => {
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 96;
  const g = cv.getContext('2d')!;
  g.fillStyle = '#e3261f'; g.fillRect(0, 0, 128, 96);
  g.strokeStyle = '#ffffff'; g.lineWidth = 20; g.beginPath(); g.moveTo(0, 0); g.lineTo(128, 96); g.stroke();
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace;
  return t;
}, []);

export const Mergulho3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const boteM = useModelo('bote_rib.glb');
  const eqM = null as THREE.Group | null;
  const gaiM = useModelo('gaivota.glb');
  const pers = usePersonagem('pers_chibi.glb', ALT, true, 'padrao');
  const roupa = useMemo(() => (pers ? vestirMergulhador(pers, eqM, eventos) : null), [pers]);
  const ass = useAssinatura();
  useMemo(() => (roupa && ass ? roupa.assinar(ass) : null), [roupa, ass]);
  const bote = usarBote(boteM, 4.6, (eventos.bry ?? 0) / 100);
  const bote2 = usarBote(boteM, 4.6, (eventos.bry ?? 0) / 100);
  const bandeira = useBandeira();

  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number, ease = true) => (b <= a ? (f >= a ? 1 : 0) : interpolate(f, [a, b], [0, 1], ease ? suave : cl));
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const ts = f / fps;
  const baloes: Balao[] = [];

  ZP = (eventos.zp ?? -80) / 100;
  const xt = bote ? bote.xt : 0.85, yt = bote ? bote.yt : 0.5;
  const afunda = 0.22;                                   // quanto o casco fica dentro d'água
  // bote boiando: sobe e desce com a onda do centro + balanço leve
  let rolB = Math.sin(ts * 1.7) * 0.03, picB = Math.sin(ts * 1.3 + 1) * 0.02, yB = onda(0, 0, ts) - afunda;
  // personagem: grupo pai (pivô) dentro do bote, depois o corpo
  let piv = new THREE.Vector3(-xt, yt, ZP), pivRz = 0, pivMundo = false;
  let corpoP = new THREE.Vector3(0, ALT / 2, 0), corpoRy = Math.PI / 2;
  let pose: Record<string, [number, number, number]> = {};
  let cam = new THREE.Vector3(3, 2, 5), alvo = new THREE.Vector3(0, 0.8, 0);
  let splashT = -1, splashP = new THREE.Vector3(), anel = 0;

  if (fase === 'peso') {
    // sentado na borda de −x, de frente pro mar; close no cilindro (anel vermelho + "20 KG"), câmera sobe e mostra o bote balançando
    const b0 = e('b0', 8), b1 = e('b1', 70);
    rolB += Math.sin(ts * 2.1) * 0.07 * T(0, b1); picB += Math.sin(ts * 1.6 + 0.5) * 0.04;
    yB += Math.sin(ts * 2.1 + 1) * 0.06;
    piv = new THREE.Vector3(-xt, yt, ZP);
    corpoRy = -Math.PI / 2;
    corpoP = new THREE.Vector3(0.05, ALT / 2 - 0.34 * ALT + (eventos.sy ?? 22) / 100 + 0.02, 0);
    pose = {'LeftUpLeg': [-1.45, 0, 0.1], 'RightUpLeg': [-1.45, 0, -0.1], 'LeftLeg ': [1.5, 0, 0], 'RightLeg ': [1.5, 0, 0],
      'LeftArm': [-0.3, 0, 0.9], 'RightArm': [-0.3, 0, -0.9], 'LeftForeArm': [-0.4, 0, 0], 'RightForeArm': [-0.4, 0, 0],
      'Spine1': [0.12, 0, Math.sin(ts * 2.1) * 0.06], 'Head 05': [0.05, Math.sin(ts * 1.2) * 0.2, 0]};
    anel = T(b0 - 4, b0 + 4) * (1 - T(b1 - 6, b1));
    const c0 = new THREE.Vector3(-xt + 1.5, yt + 0.85, ZP + 1.1), a0 = new THREE.Vector3(-xt + 0.15, yt + 0.45, ZP);
    const c1 = new THREE.Vector3(3.2, 3.4, ZP + 6.5), a1 = new THREE.Vector3(-0.7, 0.3, ZP);
    cam = c0.clone().lerp(c1, k); alvo = a0.clone().lerp(a1, k);
    baloes.push({txt: '20 KG', f0: b0, f1: b1 - 10, w: new THREE.Vector3(-xt + 0.3, yt + 1.2, ZP), cor: 'v', tam: 1.3});
    baloes.push({txt: 'BOTE PEQUENO', f0: b1 - 8, s: [0.5, 0.2], cor: 'a', tam: 1.0});
  } else if (fase === 'gangorra') {
    const b0 = e('b0', 3), b1 = e('b1', 63);
    const lev = T(b0, b0 + 14);                          // levanta da borda
    const inc = T(b0 + 8, b1 + 6);                       // o peso alto vai inclinando o bote
    const bal = Math.sin(f * 0.32) * 0.07 * inc;
    rolB += 0.4 * inc + bal;                            // + = borda de −x (onde ele está) desce
    yB -= 0.08 * inc;
    // em pé no tubo de −x, de frente pro mar (−x)
    piv = new THREE.Vector3(-xt, yt, ZP);
    corpoRy = -Math.PI / 2;
    const sentar = 1 - lev;
    corpoP = new THREE.Vector3(0.05 * sentar, ALT / 2 - 0.34 * ALT * sentar + (eventos.sy ?? 22) / 100 * sentar + 0.02, 0);
    const deb = inc * Math.sin(f * 0.55);                // braços se debatendo pra se equilibrar
    pose = {
      'LeftUpLeg': [-1.45 * sentar, 0, 0.1], 'RightUpLeg': [-1.45 * sentar, 0, -0.1], 'LeftLeg ': [1.5 * sentar, 0, 0], 'RightLeg ': [1.5 * sentar, 0, 0],
      'LeftArm': [-0.3 - 0.6 * inc + 0.5 * deb, 0, 0.9 - 1.6 * inc], 'RightArm': [-0.3 - 0.6 * inc - 0.5 * deb, 0, -0.9 + 1.6 * inc],
      'LeftForeArm': [-0.4, 0, 0], 'RightForeArm': [-0.4, 0, 0],
      'Spine1': [0.15 * deb, 0, -0.25 * inc + 0.12 * deb], 'Head 05': [0.1, 0.25 * deb, 0.1 * inc],
    };
    // água entrando pela borda que afundou
    if (f > b1 - 14) { splashT = (f - (b1 - 14)) / fps; splashP = new THREE.Vector3(-xt - 0.5, 0, 0.6); }
    // câmera: close 3/4 do rosto → recua alto e de lado mostrando o bote pequeno no mar aberto
    const c0 = new THREE.Vector3(-xt - 2.7, yt + 1.25, ZP + 2.2), a0 = new THREE.Vector3(-xt, yt + 0.6, ZP);
    const c1 = new THREE.Vector3(-8.5, 4.6, ZP + 11), a1 = new THREE.Vector3(-0.6, 0.3, ZP);
    cam = c0.clone().lerp(c1, k); alvo = a0.clone().lerp(a1, k);
    baloes.push({txt: 'DE PÉ', f0: b0 + 4, f1: b1 - 6, w: new THREE.Vector3(-xt, yt + 1.7, ZP), cor: 'a', tam: 1.1});
    baloes.push({txt: 'VIRA!', f0: b1, w: new THREE.Vector3(-xt - 0.6, 1.2, ZP), cor: 'v', tam: 1.3});
  } else {
    // tomba: sentado no tubo de +x, de costas pro mar (+x), mão na máscara; tomba pra trás
    const b0 = e('b0', 26), b1 = e('b1', 77);
    const imp = b1 - 2;                                  // o cilindro bate na água («bate»)
    const gira = T(b0, imp, false);
    const ang = 1.85 * gira ** 1.6;                      // costas pra trás (cilindro desce primeiro)
    corpoRy = -Math.PI / 2;                              // de frente pra dentro do bote (−x)
    pivMundo = f >= b0;
    const sai = T(b0 + 6, imp, false);
    // pivô sai do tubo e cai até a água (gravidade)
    const p0 = new THREE.Vector3(xt, yt, ZP);
    piv = new THREE.Vector3(xt + 0.85 * sai, yt - (yt + 0.35) * sai ** 2, ZP);
    if (f >= imp) piv = new THREE.Vector3(xt + 0.85 + 0.2 * T(imp, dur), -0.35 - 0.9 * T(imp, dur, false), ZP);
    pivRz = -ang - (f >= imp ? 0.6 * T(imp, dur) : 0);
    corpoP = new THREE.Vector3(0, ALT / 2 - 0.34 * ALT + (eventos.sy ?? 22) / 100, 0);
    pose = {
      'LeftUpLeg': [-1.45, 0, 0.1], 'RightUpLeg': [-1.45, 0, -0.1], 'LeftLeg ': [1.5 - 1.0 * gira, 0, 0], 'RightLeg ': [1.5 - 1.0 * gira, 0, 0],
      // mão direita segura máscara e respirador; a esquerda segura a tira atrás da cabeça
      'RightArm': [-1.2, 0, 0.35], 'RightForeArm': [-2.0, 0, 0], 'LeftArm': [-0.9, 0, -0.9], 'LeftForeArm': [-1.9, 0, 0],
      'Spine1': [0.1, 0, 0], 'Head 05': [0.35, 0, 0],      // queixo no peito
    };
    if (f >= imp) { splashT = (f - imp) / fps; splashP = new THREE.Vector3(xt + 1.1, 0, ZP); }
    anel = T(imp - 10, imp - 4) * (1 - T(imp + 14, imp + 24));
    rolB -= 0.09 * T(b0, imp) * (1 - T(imp, dur)) + Math.sin(Math.max(0, f - imp) * 0.3) * 0.04 * T(imp, imp + 3);
    void p0;
    // câmera: de dentro do bote, de frente pra ele → passa por cima do tubo e mergulha até a linha d'água
    const c0 = new THREE.Vector3(xt - 3.2, yt + 1.3, ZP + 2.4), a0 = new THREE.Vector3(xt, yt + 0.5, ZP);
    const cM = new THREE.Vector3(xt + 0.3, yt + 1.0, ZP + 4.3), aM = new THREE.Vector3(xt + 0.4, yt + 0.35, ZP);
    const c1 = new THREE.Vector3(xt + 2.0, 0.45, ZP + 4.2), a1 = new THREE.Vector3(xt + 1.0, 0.3, ZP);
    cam = k < 0.5 ? c0.clone().lerp(cM, k * 2) : cM.clone().lerp(c1, (k - 0.5) * 2);
    alvo = k < 0.5 ? a0.clone().lerp(aM, k * 2) : aM.clone().lerp(a1, (k - 0.5) * 2);
    baloes.push({txt: 'SENTADO', f0: 2, f1: b0 + 10, w: new THREE.Vector3(xt, yt + 1.65, ZP), cor: 'a', tam: 1.1});
    baloes.push({txt: 'CILINDRO PRIMEIRO', f0: b1 - 4, s: [0.5, 0.2], cor: 'g', tam: 1.0});
  }

  if (eventos.cx !== undefined) {
    cam = new THREE.Vector3(eventos.cx / 100, (eventos.cy ?? 0) / 100, (eventos.cz ?? 0) / 100);
    alvo = new THREE.Vector3((eventos.ax ?? 0) / 100, (eventos.ay ?? 0) / 100, (eventos.az ?? 0) / 100);
  }
  if (pers) posar(pers, pose);
  if (eventos.cf) { const pw = piv.clone().add(new THREE.Vector3(0, yB, 0)); cam = pw.clone().add(new THREE.Vector3(-eventos.cf / 100, (eventos.cfy ?? 90) / 100, 0.05)); alvo = pw.clone().add(new THREE.Vector3(0, (eventos.cfy ?? 90) / 100, 0)); }

  // matriz do bote (o personagem vai junto enquanto está nele)
  const boteMat = new THREE.Matrix4().compose(new THREE.Vector3(0, yB, 0), new THREE.Quaternion().setFromEuler(new THREE.Euler(picB, 0, rolB)), new THREE.Vector3(1, 1, 1));
  const pivW = pivMundo ? piv.clone().add(new THREE.Vector3(0, yB, 0)) : piv.clone().applyMatrix4(boteMat);
  const rotPiv = pivMundo ? new THREE.Euler(0, 0, pivRz) : new THREE.Euler(picB, 0, rolB + pivRz);

  // anel vermelho em volta do cilindro (posição no mundo)
  let anelP: THREE.Vector3 | null = null;
  if (anel > 0.01 && pers && roupa?.tanque) {
    const gC = new THREE.Group(); gC.position.copy(pivW); gC.rotation.copy(rotPiv);
    const gB = new THREE.Group(); gB.position.copy(corpoP); gB.rotation.set(0, corpoRy, 0); gC.add(gB);
    gC.updateMatrixWorld(true);
    pers.cena.updateMatrixWorld(true);
    const rel = pers.cena.parent ? pers.cena.parent.matrixWorld.clone().invert().multiply(roupa.tanque.matrixWorld) : roupa.tanque.matrixWorld.clone();
    anelP = new THREE.Vector3().setFromMatrixPosition(gB.matrixWorld.clone().multiply(rel));
  }

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 6000);
    c.position.copy(cam); c.lookAt(alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!bote && !!pers && !!roupa && !!ass && !!gaiM;
  const camT = cam.toArray() as [number, number, number], alvoT = alvo.toArray() as [number, number, number];
  const gai = gaiM;
  const gx = -14 + ts * 3.2;

  return (
    <div style={{position: 'absolute', inset: 0}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: camT, near: 0.05, far: 6000}}>
        <Camera pos={camT} alvo={alvoT} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo />
        <hemisphereLight args={['#eaf2fb', '#4d6f86', 0.7]} />
        <directionalLight position={[30, 60, 20]} intensity={2.6} color="#fff4e2" />
        <fog attach="fog" args={['#cfe0ee', 120, 1400]} />
        <Mar t={ts} centro={new THREE.Vector3(0, 0, 0)} />
        {bote && (
          <group position={[0, yB, 0]} rotation={[picB, 0, rolB]}>
            <primitive object={bote.obj} />
          </group>
        )}
        {pers && (
          <group position={pivW} rotation={rotPiv}>
            <group position={corpoP} rotation={[0, corpoRy, 0]}>
              <primitive object={pers.cena} />
            </group>
          </group>
        )}
        {anelP && (
          <group position={anelP} rotation={[picB * (pivMundo ? 0 : 1), 0, pivRz + (pivMundo ? 0 : rolB)]} scale={anel}>
            <mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.24, 0.03, 10, 36]} /><meshBasicMaterial color={VERM} /></mesh>
          </group>
        )}
        {splashT >= 0 && <Splash p={splashP} t={splashT} forca={fase === 'gangorra' ? 0.55 : 1} />}
        {/* ambientação: costa ao fundo, boia com bandeira de mergulho, outro bote longe, gaivota */}
        {[[-180, -420, 90, 26], [-40, -480, 140, 38], [120, -450, 110, 30], [260, -400, 80, 22]].map(([x, z, r, hh], i) => (
          <mesh key={i} position={[x, -2, z]} scale={[r, hh, r * 0.6]}><sphereGeometry args={[1, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2]} /><meshStandardMaterial color={i % 2 ? '#4f6b45' : '#5d7550'} roughness={1} /></mesh>
        ))}
        <group position={[-7, onda(-7, -9, ts) - 0.1, -9]} rotation={[Math.sin(ts * 1.4) * 0.12, 0, Math.cos(ts * 1.1) * 0.1]}>
          <mesh position={[0, 0.2, 0]}><sphereGeometry args={[0.35, 16, 12]} /><meshStandardMaterial color="#ff7a1a" roughness={0.5} /></mesh>
          <mesh position={[0, 0.9, 0]}><cylinderGeometry args={[0.025, 0.025, 1.4, 8]} /><meshStandardMaterial color="#dddddd" metalness={0.6} roughness={0.3} /></mesh>
          <mesh position={[0.32, 1.35, 0]}><planeGeometry args={[0.6, 0.45]} /><meshStandardMaterial map={bandeira} side={THREE.DoubleSide} roughness={0.8} /></mesh>
        </group>
        {bote2 && (
          <group position={[16, onda(16, -38, ts) - afunda, -38]} rotation={[0, 0.8, Math.sin(ts * 1.5) * 0.04]}>
            <primitive object={bote2.obj} />
          </group>
        )}
        {gai && (
          <group position={[gx, 7 + Math.sin(ts * 2) * 0.4, -12]} rotation={[0, Math.PI / 2, Math.sin(ts * 3) * 0.15]} scale={0.6}>
            <primitive object={gai} />
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
    </div>
  );
};
