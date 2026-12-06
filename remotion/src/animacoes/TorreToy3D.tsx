import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';
import {faixaCapacete, useAssinatura} from './Assinatura';

// vd034 — escalador de torre que nunca solta os dois ganchos (corda dupla / talabarte em Y).
// Torre REAL (torre_telecom.glb, unmanned.lifemail, Sketchfab CC BY) esticada para 80 m + céu HDRI + capim com textura.
// Personagem do canal de capacete branco e cinto laranja com 2 cordas; gancho VERDE = preso, VERMELHO = solto.
// Fases (bloco contínuo, a câmera emenda): troca (b0 «prende», b1 «outra») · preso (b1) · soltos (b1 «duas») · regua (b1 «oitenta»).
// A QUEDA NUNCA APARECE (normas do YouTube). Eventos = quadro dentro da cena em que cada balão/clique entra.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERDE = '#2bd65a', VERM = '#ff3b30', LARANJA = '#ff8a1f';
const ALT = 88;                       // altura da torre (m) — relatório: queda de 260 pés ≈ 79 m
const LARG = 16.25;                   // largura da face (m) — modelo em escala uniforme (3,26 × 88/17,65)
const ZF = LARG / 2;                  // face da frente
const YP = 70;                       // pé do escalador (degrau onde ele está, no meio do fuste)
const YB = YP + 0.5;                  // barra onde os ganchos prendem (altura do peito: braço do chibi é curto e o cabeção tapa o que fica acima)
const ZC = ZF - 0.42;                 // centro do corpo: DENTRO da torre, de frente pra câmera (vê o rosto e os ganchos no peito)
const X0 = 2.2, DIR = -1;             // longe da escada; a direita dele (ry = 0) é −x no mundo
const wx = (u: number) => X0 + DIR * u;

type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

// capacete branco + cinto paraquedista laranja (cintura, coxas, peito) + argola da frente onde as 2 cordas nascem
const vestirEscalador = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;
  const oy = W('Hips_00').y - 0.236 * f;
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const mat = (cor: string, rug = 0.7, met = 0) => new THREE.MeshStandardMaterial({color: cor, roughness: rug, metalness: met});
  const Y = new THREE.Vector3(0, 1, 0);
  const fita = mat(LARANJA, 0.6), branco = mat('#f4f4f2', 0.35), aco = mat('#c9ced6', 0.3, 0.8);
  const tubo = (os: THREE.Bone, a: THREE.Vector3, b: THREE.Vector3, r: number, m: THREE.Material) => {
    const g = new THREE.Mesh(new THREE.CylinderGeometry(r * f, r * f, a.distanceTo(b), 10), m);
    g.position.copy(a.clone().add(b).multiplyScalar(0.5));
    g.quaternion.setFromUnitVectors(Y, b.clone().sub(a).normalize());
    prender(os, g);
  };
  const anel = (os: THREE.Bone, p: THREE.Vector3, R: number, r: number, m: THREE.Material, rot: [number, number, number] = [Math.PI / 2, 0, 0]) => {
    const t = new THREE.Mesh(new THREE.TorusGeometry(R * f, r * f, 10, 28), m);
    t.rotation.set(...rot); t.position.copy(p); prender(os, t); return t;
  };
  // cinto: cintura + alças cruzando o peito + perneiras
  anel(osso('Spine1_'), P(0, 0.215), 0.152, 0.016, fita);
  for (const s of [1, -1]) {
    tubo(osso('Spine1_'), P(s * 0.08, 0.45, 0.085), P(s * 0.06, 0.22, 0.13), 0.014, fita);
    tubo(osso('Spine1_'), P(s * 0.08, 0.45, -0.12), P(s * 0.06, 0.22, -0.13), 0.014, fita);
    anel(osso((s > 0 ? 'Left' : 'Right') + 'UpLeg_'), P(s * 0.078, 0.17, 0.01), 0.07, 0.013, fita);
  }
  tubo(osso('Spine1_'), P(-0.085, 0.36, 0.105), P(0.085, 0.36, 0.105), 0.012, fita);
  const argola = anel(osso('Spine1_'), P(0, 0.215, 0.165), 0.03, 0.009, aco, [0, 0, 0]);
  // capacete branco (maior que o cabelo cacheado — diário vd030) com aba curta na frente
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), branco);
  cup.scale.set(0.52 * f, 0.4 * f, 0.54 * f); cup.position.copy(P(0, 1.0, -0.03)); prender(osso('Head_05'), cup);
  const aba = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 8, 0, Math.PI * 2, 0, Math.PI / 2), branco);
  aba.scale.set(0.36 * f, 0.03 * f, 0.24 * f); aba.position.copy(P(0, 1.0, 0.47)); prender(osso('Head_05'), aba);
  const crista = new THREE.Mesh(new THREE.BoxGeometry(0.05 * f, 0.06 * f, 0.7 * f), branco);
  crista.position.copy(P(0, 1.39, -0.03)); prender(osso('Head_05'), crista);
  // jugular
  for (const s of [1, -1]) tubo(osso('Head_05'), P(s * 0.5, 1.0, 0.02), P(s * 0.25, 0.62, 0.15), 0.008, mat('#222'));
  // ASSINATURA: "VIITU SHORTS" na frente do capacete (chamada quando a fonte carrega)
  const assinar = (tex: THREE.Texture) => {
    const fx = faixaCapacete(tex, cup.scale.clone(), new THREE.Vector3());
    cup.add(fx); fx.scale.set(1.012, 1.012, 1.012);                  // filho da cúpula: herda centro, raios e osso
    return fx;
  };
  return {argola, maoD: osso('RightHand'), maoE: osso('LeftHand'), assinar};
};

// posição no MUNDO de um objeto preso no personagem: o grupo do personagem é (C, giro em y); a parte de dentro vem da cena
const mundo = (pers: Pers, obj: THREE.Object3D, C: THREE.Vector3, ry: number, rx = 0) => {
  pers.cena.updateMatrixWorld(true);
  const pai = pers.cena.parent ? pers.cena.parent.matrixWorld.clone().invert() : new THREE.Matrix4();
  const rel = pai.multiply(obj.matrixWorld);
  const g = new THREE.Matrix4().compose(C, new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, 0, 'YXZ')), new THREE.Vector3(1, 1, 1));
  return new THREE.Vector3().setFromMatrixPosition(g.multiply(rel));
};

// corda de a até b com barriga (folga 0..1 em m)
const Corda: React.FC<{a: THREE.Vector3; b: THREE.Vector3; folga: number; cor: string; vento: number}> = ({a, b, folga, cor, vento}) => {
  const N = 16;
  const pts = Array.from({length: N + 1}, (_, i) => {
    const t = i / N, s = Math.sin(t * Math.PI);
    return new THREE.Vector3(a.x + (b.x - a.x) * t + s * vento, a.y + (b.y - a.y) * t - s * folga, a.z + (b.z - a.z) * t + s * folga * 0.25);
  });
  return (
    <group>
      {pts.slice(0, -1).map((p, i) => {
        const q = pts[i + 1], d = q.clone().sub(p);
        return <mesh key={i} position={p.clone().add(q).multiplyScalar(0.5)} quaternion={new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize())}>
          <cylinderGeometry args={[0.018, 0.018, d.length() + 0.004, 6]} /><meshStandardMaterial color={cor} roughness={0.6} /></mesh>;
      })}
    </group>
  );
};

// mosquetão: elo oval de aço + "luz" da cor do estado (verde preso / vermelho solto), pulso no clique
const Gancho: React.FC<{p: THREE.Vector3; preso: boolean; pulso: number}> = ({p, preso, pulso}) => {
  const cor = preso ? VERDE : VERM;
  return (
    <group position={p}>
      <mesh scale={[0.7, 1.15, 1]}><torusGeometry args={[0.11, 0.026, 10, 24]} /><meshStandardMaterial color="#d7dce3" metalness={0.85} roughness={0.25} emissive={cor} emissiveIntensity={0.25} /></mesh>
      <mesh><sphereGeometry args={[0.16 + pulso * 0.14, 16, 12]} /><meshBasicMaterial color={cor} transparent opacity={0.35 * (1 - pulso * 0.6)} depthWrite={false} /></mesh>
    </group>
  );
};

export const TorreToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'grass_path_2_diff']);
  const torre = useModelo('torre_telecom.glb');
  const pers = usePersonagem('pers_chibi.glb', 1.7, true, 'padrao');
  const roupa = useMemo(() => (pers ? vestirEscalador(pers) : null), [pers]);
  const ass = useAssinatura();
  const marca = useMemo(() => (roupa && ass ? roupa.assinar(ass) : null), [roupa, ass]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const T = (a: number, b: number, ease = true) => interpolate(f, [a, b], [0, 1], ease ? suave : cl);
  const baloes: Balao[] = [];
  const vento = Math.sin(f * 0.21) * 0.04 + Math.sin(f * 0.53) * 0.02;

  // ---- estado de cada fase: x do corpo, ganchos (âncora ou na mão), pose, câmera
  let cx = 0; const ry = 0;                                      // cx em metros pro lado da mão direita dele
  let A = {x: 0.25, preso: true, mao: 0, pulso: 0};              // gancho da mão direita (vai na frente, +x)
  let B = {x: -0.25, preso: true, mao: 0, pulso: 0};             // gancho da mão esquerda
  let pose: Record<string, [number, number, number]> = {};
  let cam: [number, number, number] = [2.6, YP + 2.4, ZC + 3.6], alvo: [number, number, number] = [0.3, YP + 1.2, ZF];
  let treme = 0, regua = 0, olhar = 0;
  let quedaY = 0, quedaZ = 0, gira = 0;              // queda (dono 06/12: «animar o bonequinho caindo, sem mostrar ele se espatifando»)
  // braços: x− levanta pra frente, z abre pro lado (direito z−, esquerdo z+)
  const braco = (lado: 'Left' | 'Right', ergue: number, abre: number, dobra: number) => {
    const s = lado === 'Left' ? 1 : -1;
    pose[lado + 'Arm'] = [-0.2 - ergue * 2.35, 0, s * (0.1 + abre)];
    pose[lado + 'ForeArm'] = [-0.25 - dobra, 0, 0];
  };
  const pernas = (passo: number) => {
    pose['LeftUpLeg'] = [-0.15 - Math.max(0, passo) * 0.5, 0, 0.12]; pose['LeftLeg '] = [0.3 + Math.max(0, passo) * 0.5, 0, 0];
    pose['RightUpLeg'] = [-0.15 - Math.max(0, -passo) * 0.5, 0, -0.12]; pose['RightLeg '] = [0.3 + Math.max(0, -passo) * 0.5, 0, 0];
  };

  // mão segue o gancho: abre o braço até a posição do gancho em relação ao corpo (direito +x, esquerdo −x)
  const alcanca = (lado: 'Left' | 'Right', rel: number, ergue = 0.5, dobra = 0.15) => {
    const lat = lado === 'Right' ? rel : -rel;                      // quanto pro lado de fora
    braco(lado, ergue, Math.max(0.15, Math.min(1.25, 0.25 + lat * 1.7)), dobra);
  };
  const XA0 = 0.25, XA1 = 0.62, XB0 = -0.25, XB1 = 0.12, CX1 = 0.37;   // ganchos na barra e corpo (m)
  if (fase === 'troca' || fase === 'teste') {
    const b0 = e('b0', Math.round(dur * 0.35)), b1 = e('b1', Math.round(dur * 0.7));
    // 1) solta A, leva na mão pra frente, PRENDE em b0
    const solA = b0 - 22, levA = T(solA + 4, b0 - 2), mA = T(solA, solA + 5, false) * (1 - T(b0, b0 + 4, false));
    A = {x: interpolate(levA, [0, 1], [XA0, XA1]), preso: f < solA || f >= b0, mao: mA, pulso: f >= b0 ? Math.sin(T(b0, b0 + 10, false) * Math.PI) : 0};
    // 2) desliza o corpo pra frente entre b0 e b1
    cx = interpolate(T(b0 + 2, b1 - 2), [0, 1], [0, CX1]);
    // 3) SÓ DEPOIS solta B (b1), leva e prende perto de A
    const levB = T(b1 + 3, b1 + 17), mB = T(b1 - 1, b1 + 3, false) * (1 - T(b1 + 18, b1 + 22, false));
    B = {x: interpolate(levB, [0, 1], [XB0, XB1]), preso: f < b1 || f >= b1 + 18, mao: mB, pulso: f >= b1 + 18 ? Math.sin(T(b1 + 18, b1 + 28, false) * Math.PI) : 0};
    alcanca('Right', A.x - cx, 0.5 + 0.12 * mA);
    alcanca('Left', B.x - cx, 0.5 + 0.12 * mB);
    pernas(Math.sin(T(b0 + 2, b1 - 2, false) * Math.PI * 3) * (f > b0 && f < b1 ? 1 : 0));
    const k = T(0, dur);
    cam = [wx(cx + interpolate(k, [0, 1], [-0.5, 0.25])), YP + interpolate(k, [0, 1], [1.6, 1.3]), ZF + interpolate(k, [0, 1], [5.0, 3.9])];
    alvo = [wx(cx + 0.15), YP + 0.5, ZC];
    baloes.push({txt: 'PRESO ✓', f0: b0, w: new THREE.Vector3(wx(XA1), YB + 0.15, ZF), cor: 'g', tam: 1.25});
    baloes.push({txt: 'AGORA SOLTA', f0: b1, w: new THREE.Vector3(wx(XB0 + 0.22), YB + 0.15, ZF), cor: 'a', tam: 1.05});
  } else if (fase === 'preso') {
    // os dois presos; ele vira a cabeça pra câmera e faz joinha; a câmera abre em órbita pro outro lado
    const b1 = e('b1', Math.round(dur * 0.3));
    cx = CX1;
    A = {x: XA1, preso: true, mao: 0, pulso: Math.max(0, Math.sin(f * 0.35)) * 0.6};
    B = {x: XB1, preso: true, mao: 0, pulso: Math.max(0, Math.sin(f * 0.35 + 1.5)) * 0.6};
    olhar = T(0, 14);
    alcanca('Right', XA1 - cx);
    pose['LeftArm'] = [-0.6 - 0.4 * olhar, 0, 0.3 + 0.5 * olhar]; pose['LeftForeArm'] = [-0.3 - 1.3 * olhar, 0, 0];   // joinha
    pose['Head 05'] = [0.12 * Math.sin(olhar * Math.PI), 0, -0.12 * olhar];
    pernas(0);
    const k = T(0, dur);
    cam = [wx(cx + interpolate(k, [0, 1], [0.25, 1.6])), YP + interpolate(k, [0, 1], [1.3, 1.05]), ZF + interpolate(k, [0, 1], [3.9, 3.6])];
    alvo = [wx(cx + 0.05), YP + 0.53, ZC];
    baloes.push({txt: 'SEMPRE 1 PRESO', f0: b1, w: new THREE.Vector3(wx(0.4), YB + 0.2, ZF), cor: 'g', tam: 1.1});
  } else if (fase === 'soltos') {
    // «Mas…»: câmera fecha, vento sobe; em b1 («duas») ele tira OS DOIS da barra — ganchos vermelhos nas mãos, longe da barra
    const b1 = e('b1', Math.round(dur * 0.6));
    cx = CX1;
    const sol = T(b1 - 2, b1 + 8);
    const m = T(b1 - 6, b1 - 1, false);
    A = {x: XA1, preso: f < b1 - 1, mao: m, pulso: 0};
    B = {x: XB1, preso: f < b1 - 1, mao: m, pulso: 0};
    alcanca('Right', XA1 - cx, 0.5 - 0.15 * sol, 0.15 + 0.7 * sol);
    alcanca('Left', XB1 - cx, 0.5 - 0.15 * sol, 0.15 + 0.7 * sol);
    pose['Head 05'] = [-0.25 * sol, 0, 0];
    pernas(0);
    treme = T(b1 - 8, b1 + 4, false);
    const k = T(0, dur);
    cam = [wx(cx + interpolate(k, [0, 1], [1.6, 0.3])), YP + interpolate(k, [0, 1], [1.05, 1.3]), ZF + interpolate(k, [0, 1], [3.6, 3.5])];
    alvo = [wx(cx + 0.05), YP + 0.8, ZC];
    baloes.push({txt: '✗ DOIS SOLTOS', f0: b1, w: new THREE.Vector3(wx(0.3), YB - 0.22, ZF), cor: 'v', tam: 1.15});
  } else if (fase === 'regua') {
    // chicote pra trás: a torre inteira (80 m) com a régua; em b0 («caiu») ele escorrega pra fora da barra e CAI em queda
    // livre de verdade (½·g·t², 9,81 m/s²) — a cena corta muito antes do chão (≈ 16 m de queda em 1,8 s): nunca o impacto
    const b1 = e('b1', Math.round(dur * 0.35)), b0 = e('b0', Math.round(dur * 0.15));
    const tq = Math.max(0, (f - b0) / fps);
    quedaY = 0.5 * 9.81 * tq * tq;
    quedaZ = 2.2 * T(b0 - 2, b0 + 9);                              // tomba pra fora da barra antes de despencar
    gira = 0.45 * T(b0 - 2, b0 + 10) + 0.12 * Math.sin(tq * 6);       // tomba pra trás de leve (o rosto continua pra câmera)
    const deb = tq > 0 ? Math.sin(f * 0.9) : 0;                       // braços e pernas se debatendo
    cx = CX1;
    A = {x: XA1, preso: false, mao: 1, pulso: 0};
    B = {x: XB1, preso: false, mao: 1, pulso: 0};
    if (tq > 0) { braco('Right', 0.9 + 0.25 * deb, 0.9, 0.3); braco('Left', 0.9 - 0.25 * deb, 0.9, 0.3); pernas(deb); }
    else { alcanca('Right', XA1 - cx, 0.35, 0.85); alcanca('Left', XB1 - cx, 0.35, 0.85); pernas(0); }
    pose['Head 05'] = [-0.25, 0, 0];
    // câmera ACOMPANHA a queda: afasta um pouco e desce junto, atrasada (ele vai escorregando pra baixo no quadro e a
    // treliça passa voando); a régua amarela corre ao lado com as marcas de 10 m passando
    const pb = T(b0 - 4, b0 + 14);
    const Cy = YP + 0.85 - quedaY;
    cam = [wx(cx) + interpolate(pb, [0, 1], [-0.3, -3.2]), Cy + interpolate(pb, [0, 1], [0.45, 1.0]) + Math.min(quedaY * 0.25, 3), ZF + quedaZ + interpolate(pb, [0, 1], [3.5, 9])];
    alvo = [wx(cx) - 0.2 * pb, Cy - 0.05 + Math.min(quedaY * 0.18, 2.2), ZC + quedaZ];
    regua = 1;
    treme = 0.3 + 0.5 * pb;
    baloes.push({txt: '80 m', f0: b1, w: new THREE.Vector3(wx(cx) - 2.2, Cy + 1.2 + Math.min(quedaY * 0.18, 2.2), ZF + quedaZ + 0.6), cor: 'v', tam: 1.5});
  }
  if (fase === 'teste') {
    cam = [wx((eventos.cx ?? 0) / 100), YP + (eventos.cy ?? 140) / 100, ZF + (eventos.cz ?? 450) / 100];
    alvo = [wx((eventos.ax ?? 0) / 100), YP + (eventos.ay ?? 72) / 100, ZC];
    if (eventos.longe) { cam = [44, 44, 165]; alvo = [9, 42, 0]; }
  }
  // câmera com respiração + tremida (vento / tensão)
  const sh = 0.02 + treme * 0.07;
  cam = [cam[0] + Math.sin(f * 1.7) * sh, cam[1] + Math.sin(f * 2.3 + 1) * sh, cam[2]];

  const C = new THREE.Vector3(wx(cx), YP + 0.85 - quedaY, ZC + quedaZ);
  if (pers) posar(pers, pose);
  const ancora = (u: number) => new THREE.Vector3(wx(u), YB, ZF - 0.03);
  let argW = new THREE.Vector3(wx(cx), YP + 0.75, ZC + 0.18), maoD = ancora(0.4), maoE = ancora(0);
  if (pers && roupa) {
    argW = mundo(pers, roupa.argola, C, ry, gira);
    maoD = mundo(pers, roupa.maoD, C, ry, gira);
    maoE = mundo(pers, roupa.maoE, C, ry, gira);
  }
  const posG = (g: typeof A, mao: THREE.Vector3) => ancora(g.x).lerp(mao.clone().add(new THREE.Vector3(0, 0.05, 0)), g.mao);
  const pA = posG(A, maoD), pB = posG(B, maoE);

  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  // torre: modelo centrado (useModelo) → esticado para ALT × LARG, pé no chão
  const tam = torre ? (torre.userData.tamanho as THREE.Vector3) : new THREE.Vector3(3, 17.6, 3);
  const alto = Math.max(tam.y, tam.z), deitado = tam.z > tam.y;
  const sY = ALT / alto, sXZ = sY;
  const grama = rep(tex.grass_path_2_diff, 120, 120);
  const pronta = pronto && !!pers && !!roupa && !!torre && !!marca;
  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#7cc4ff 0%,#cdeeff 60%,#eaf8ff 100%)'}}>
      <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 600}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={0.6} />
        <fog attach="fog" args={['#cfe6f5', 60, 420]} />
        <hemisphereLight args={['#ffffff', '#9fb38a', 1.3]} />
        <directionalLight position={[30, 80, 60]} intensity={2.2} color="#fff6e8" />
        {/* chão lá embaixo: capim, estradinha de terra, mato e casinhas pra dar escala */}
        <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, 0]}><planeGeometry args={[1200, 1200]} /><meshStandardMaterial map={grama} color="#a9c98a" /></mesh>
        <mesh rotation={[-Math.PI / 2, 0, 0.35]} position={[20, 0.05, 20]}><planeGeometry args={[4, 500]} /><meshStandardMaterial color="#b58d5f" /></mesh>
        {Array.from({length: 26}, (_, i) => {
          const a = i * 2.4, r = 22 + (i * 37) % 90;
          return <group key={i} position={[Math.cos(a) * r, 0, Math.sin(a) * r - 10]} scale={2.2 + (i % 4) * 0.6}>
            <mesh position={[0, 0.6, 0]}><cylinderGeometry args={[0.14, 0.2, 1.2, 6]} /><meshStandardMaterial color="#7a5230" flatShading /></mesh>
            <mesh position={[0, 1.8, 0]}><coneGeometry args={[0.9, 2.2, 7]} /><meshStandardMaterial color={i % 2 ? '#2f8f4e' : '#3fa65a'} flatShading /></mesh></group>;
        })}
        {[[-26, 14], [32, -22], [-40, -40]].map(([x, z], i) => (
          <group key={'c' + i} position={[x, 0, z]}>
            <mesh position={[0, 1.6, 0]}><boxGeometry args={[6, 3.2, 5]} /><meshStandardMaterial color={['#f2e6d0', '#e8d2b0', '#dfe7ee'][i]} /></mesh>
            <mesh position={[0, 3.9, 0]} rotation={[0, 0, Math.PI / 4]}><boxGeometry args={[4.4, 4.4, 5.2]} /><meshStandardMaterial color="#c4552f" /></mesh>
          </group>
        ))}
        {/* base de concreto */}
        <mesh position={[0, 0.4, 0]}><boxGeometry args={[LARG + 2, 0.8, LARG + 2]} /><meshStandardMaterial color="#c9c6bf" /></mesh>
        {torre && (
          <group position={[0, ALT / 2 + 0.8, 0]} scale={[sXZ, sY, sXZ]}>
            <group rotation={deitado ? [-Math.PI / 2, 0, 0] : [0, 0, 0]}><primitive object={torre} /></group>
          </group>
        )}
        {/* barras de aço da face onde os ganchos prendem + degrau dos pés (mesmo cinza da torre) */}
        {[[YB, ZF], [YP - 0.04, ZC]].map(([y, z], i) => (
          <mesh key={'bar' + i} position={[0, y, z]} rotation={[0, 0, Math.PI / 2]}><cylinderGeometry args={[0.045, 0.045, LARG, 10]} /><meshStandardMaterial color="#8d949c" metalness={0.7} roughness={0.35} /></mesh>
        ))}
        {[-0.9, 1.4].map((x, i) => <mesh key={'mon' + i} position={[wx(x), YP + 0.8, ZF]}><cylinderGeometry args={[0.05, 0.05, 2.0, 10]} /><meshStandardMaterial color="#8d949c" metalness={0.7} roughness={0.35} /></mesh>)}
        {/* cordas (talabarte em Y) da argola do cinto até cada gancho */}
        <Corda a={argW} b={pA} folga={A.mao ? 0.05 : 0.18} cor="#ffd23f" vento={vento} />
        <Corda a={argW} b={pB} folga={B.mao ? 0.05 : 0.18} cor="#3aa0ff" vento={-vento} />
        <Gancho p={pA} preso={A.preso} pulso={A.pulso} />
        <Gancho p={pB} preso={B.preso} pulso={B.pulso} />
        {pers && (
          <group position={C.toArray()} rotation={[gira, ry, 0, 'YXZ']}><primitive object={pers.cena} /></group>
        )}
        {/* marcador do escalador no plano aberto (anel vermelho) */}
        {fase === 'regua' && <mesh position={[wx(cx), YP + 1 - quedaY, ZF + 0.5 + quedaZ]} rotation={[0, 0.25, 0]}><torusGeometry args={[1.5, 0.12, 8, 40]} /><meshBasicMaterial color={VERM} /></mesh>}
        {/* RÉGUA de 80 m ao lado da torre: barra amarela que cresce do chão até o escalador, marcas a cada 10 m */}
        {regua > 0 && (
          <group position={[wx(cx) + 2.4, 0, ZF + 1.6]}>
            <mesh position={[0, (YP + 1) * regua / 2, 0]}><boxGeometry args={[0.35, (YP + 1) * regua + 0.01, 0.2]} /><meshBasicMaterial color="#ffd23f" /></mesh>
            {Array.from({length: 14}, (_, i) => (i + 1) * 5).filter((y) => y <= (YP + 1) * regua).map((y) => (
              <mesh key={y} position={[-0.35, y, 0]}><boxGeometry args={[0.8, y % 10 ? 0.12 : 0.22, 0.22]} /><meshBasicMaterial color="#1a1a1a" /></mesh>
            ))}
            <mesh position={[0, (YP + 1) * regua, 0]}><boxGeometry args={[1.2, 0.2, 0.22]} /><meshBasicMaterial color={VERM} /></mesh>
          </group>
        )}
        {/* riscos de vento passando (sobem com a tensão) */}
        {fase !== 'regua' && Array.from({length: 14}, (_, i) => {
          const ci = (f * (0.025 + treme * 0.03) + i * 0.071) % 1;
          return <mesh key={'v' + i} position={[X0 - 4.5 + ci * 9, YP + 0.2 + (i % 7) * 0.45, ZF + 0.6 + (i % 3) * 0.5]} rotation={[0, 0, Math.PI / 2]}>
            <cylinderGeometry args={[0.006, 0.006, 0.9, 4]} /><meshBasicMaterial color="#ffffff" transparent opacity={0.55 * Math.sin(ci * Math.PI)} /></mesh>;
        })}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
