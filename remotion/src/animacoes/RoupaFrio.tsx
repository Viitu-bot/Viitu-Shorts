import * as THREE from 'three';
import {usePersonagem} from './Personagem3D';

// ROUPAS DE FRIO do personagem do canal (vd029 v3, dono 02/12: "faz um bagulho bem feito").
// 3 camadas presas nos OSSOS (seguem qualquer pose): 1ª BASE térmica branca justa · 2ª ISOLANTE fleece laranja · 3ª CASCA parka azul acolchoada
// (gomos), calça acolchoada, botas, luvas grossas, cachecol listrado, gola e gorro ushanka de pele (orelheiras).
// Medidas do modelo (unidades do .glb, altura 1,13): quadril y .236 · pescoço .465 · cabeça .533 (topo do cabelo 1,126) · ombro x ±.142.
type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

export const vestirFrio = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;                                          // modelo → mundo (altura do modelo 1,126)
  const oy = W('Hips_00').y - 0.236 * f;                               // a origem do personagem fica no centro do corpo
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const camadas: THREE.Object3D[][] = [[], [], []];
  const alvo = new Map<THREE.Object3D, THREE.Vector3>();
  const reg = (i: number, o: THREE.Object3D) => { camadas[i].push(o); alvo.set(o, o.scale.clone()); };
  const mat = (cor: string, rug = 0.9) => new THREE.MeshStandardMaterial({color: cor, roughness: rug, metalness: 0});
  const Y = new THREE.Vector3(0, 1, 0);

  // tubo acolchoado de a até b (raio r em unidades do modelo), com n gomos (lathe) — manga, perna, tronco
  const tubo = (i: number, os: THREE.Bone, a: THREE.Vector3, b: THREE.Vector3, r: number, m: THREE.Material, gomos = 0, ra?: number) => {
    const len = a.distanceTo(b), rb = r * f, rA = (ra ?? r) * f;
    const pts: THREE.Vector2[] = [];
    const N = 24;
    for (let k = 0; k <= N; k++) {
      const t = k / N, rr = rA + (rb - rA) * t;
      const bulge = gomos ? 1 + 0.09 * Math.abs(Math.sin(t * Math.PI * gomos)) : 1;
      const cap = k === 0 || k === N ? 0.8 : 1;
      pts.push(new THREE.Vector2(rr * bulge * cap, (t - 0.5) * len));
    }
    const g = new THREE.Mesh(new THREE.LatheGeometry(pts, 20), m);
    const s1 = new THREE.Mesh(new THREE.SphereGeometry(rA * 0.82, 14, 10), m); s1.position.y = -len / 2; g.add(s1);
    const s2 = new THREE.Mesh(new THREE.SphereGeometry(rb * 0.82, 14, 10), m); s2.position.y = len / 2; g.add(s2);
    g.position.copy(a.clone().add(b).multiplyScalar(0.5));
    g.quaternion.setFromUnitVectors(Y, b.clone().sub(a).normalize());
    prender(os, g); reg(i, g);
    return g;
  };
  const bola = (i: number, os: THREE.Bone, p: THREE.Vector3, rx: number, ry: number, rz: number, m: THREE.Material) => {
    const e = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), m);
    e.scale.set(rx * f, ry * f, rz * f); e.position.copy(p);
    prender(os, e); reg(i, e); return e;
  };
  const anel = (i: number, os: THREE.Bone, p: THREE.Vector3, R: number, r: number, m: THREE.Material, rot: [number, number, number] = [Math.PI / 2, 0, 0], sz = 1) => {
    const t = new THREE.Mesh(new THREE.TorusGeometry(R * f, r * f, 10, 28), m);
    t.rotation.set(...rot); t.position.copy(p); t.scale.z = sz; prender(os, t); reg(i, t); return t;
  };

  const base = mat('#eef4ff'), fle = mat('#ff9a3d'), par = mat('#2f7de1', 0.6), parEsc = mat('#1d5fb8', 0.6), pele = mat('#f3ead8', 1), pelo = mat('#7a5c46', 1), botaM = mat('#3a2a22'), luvaM = mat('#c8421f', 0.7);
  const listra1 = mat('#ff3b30'), listra2 = mat('#ffffff');
  const lados = ['Left', 'Right'];
  const sg = (l: string) => (l === 'Left' ? 1 : -1);

  // ===== camada 0: BASE térmica justa (manga comprida + calça) =====
  tubo(0, osso('Spine1_'), P(0, 0.215), P(0, 0.455), 0.118, base, 0);
  for (const l of lados) {
    const s = sg(l);
    tubo(0, osso(l + 'Arm_'), P(s * 0.142, 0.417, 0.003), P(s * 0.181, 0.36, -0.032), 0.036, base);
    tubo(0, osso(l + 'ForeArm_'), P(s * 0.181, 0.36, -0.032), P(s * 0.226, 0.281, -0.011), 0.034, base);
    tubo(0, osso(l + 'UpLeg_'), P(s * 0.078, 0.211, 0.004), P(s * 0.077, 0.1, 0.019), 0.052, base);
    tubo(0, osso(l + 'Leg_0'), P(s * 0.077, 0.1, 0.019), P(s * 0.076, 0.03, 0.0), 0.046, base);
  }
  // ===== camada 1: FLEECE laranja (tronco fofo + mangas + gola alta) =====
  tubo(1, osso('Spine1_'), P(0, 0.2), P(0, 0.465), 0.13, fle, 2);
  anel(1, osso('Neck_'), P(0, 0.475), 0.075, 0.032, fle);
  for (const l of lados) {
    const s = sg(l);
    tubo(1, osso(l + 'Arm_'), P(s * 0.142, 0.417, 0.003), P(s * 0.181, 0.36, -0.032), 0.046, fle, 1);
    tubo(1, osso(l + 'ForeArm_'), P(s * 0.181, 0.36, -0.032), P(s * 0.226, 0.281, -0.011), 0.043, fle, 1);
  }
  // ===== camada 2: CASCA — parka acolchoada azul =====
  tubo(2, osso('Spine1_'), P(0, 0.185), P(0, 0.468), 0.152, par, 4, 0.17);
  anel(2, osso('Spine1_'), P(0, 0.215), 0.158, 0.012, parEsc);                        // barra
  anel(2, osso('Spine1_'), P(0, 0.33), 0.138, 0.009, parEsc);                         // cinto
  for (const l of lados) {
    const s = sg(l);
    tubo(2, osso(l + 'Arm_'), P(s * 0.142, 0.417, 0.003), P(s * 0.181, 0.36, -0.032), 0.062, par, 2);
    tubo(2, osso(l + 'ForeArm_'), P(s * 0.181, 0.36, -0.032), P(s * 0.226, 0.281, -0.011), 0.058, par, 2);
    bola(2, osso(l + 'Hand_0'), P(s * 0.236, 0.255, -0.004), 0.058, 0.058, 0.058, luvaM);   // luva grossa
    bola(2, osso(l + 'Hand_0'), P(s * 0.252, 0.268, -0.006), 0.024, 0.032, 0.03, luvaM);    // polegar
    tubo(2, osso(l + 'UpLeg_'), P(s * 0.078, 0.211, 0.004), P(s * 0.077, 0.1, 0.019), 0.068, par, 2);
    tubo(2, osso(l + 'Leg_0'), P(s * 0.077, 0.1, 0.019), P(s * 0.076, 0.035, 0.0), 0.062, par, 2);
    bola(2, osso(l + 'Foot_'), P(s * 0.076, 0.03, 0.016), 0.062, 0.042, 0.095, botaM);       // bota
    anel(2, osso(l + 'Leg_0'), P(s * 0.076, 0.058, 0.01), 0.062, 0.014, pele);              // cano com pele
  }
  // cachecol listrado + gola de pele
  anel(2, osso('Neck_'), P(0, 0.478), 0.105, 0.036, pele);
  anel(2, osso('Neck_'), P(0, 0.462), 0.098, 0.032, listra1);
  anel(2, osso('Neck_'), P(0, 0.446), 0.1, 0.028, listra2);
  const ponta = bola(2, osso('Neck_'), P(0.07, 0.38, 0.115), 0.028, 0.075, 0.016, listra1);  // ponta do cachecol caída no peito
  ponta.rotation.z = 0.15;
  // protetores de orelha de pele + arco vermelho (o cabelo afro não deixa gorro: protetor de orelha cabe e é legível)
  const fofo = mat('#dfe5ee', 1);
  for (const l of lados) {
    const s = sg(l);
    bola(2, osso('Head_05'), P(s * 0.345, 0.72, -0.01), 0.085, 0.11, 0.1, fofo);
    bola(2, osso('Head_05'), P(s * 0.37, 0.72, -0.01), 0.05, 0.08, 0.075, fofo);
  }
  const arco = new THREE.Mesh(new THREE.TorusGeometry(0.36 * f, 0.016 * f, 8, 30, Math.PI), listra1);
  arco.position.copy(P(0, 0.76, -0.02)); arco.scale.z = 0.95; prender(osso('Head_05'), arco); reg(2, arco);

  // controle por quadro: p 0 = fora; 0..1 = entra com pulinho (passa de 1 e assenta)
  const camada = (i: number, p: number) => {
    camadas[i].forEach((o) => {
      o.visible = p > 0.001;
      const k = p <= 0 ? 0 : p < 1 ? p * (1 + 0.18 * Math.sin(Math.min(1, p) * Math.PI)) : 1;
      o.scale.copy(alvo.get(o)!).multiplyScalar(k);
    });
  };
  return {camada, f};
};

// GOTA DE SUOR presa no osso da cabeça (dono 02/12: "a gota sai da testa e escorre no lugar correto"): nasce na testa, escorre pela
// bochecha seguindo a superfície do rosto e pinga do queixo. `pos(x,y,z,r,esticar)` em unidades do modelo (centro da cabeça ≈ y .78).
export const criarGota = (pers: Pers) => {
  pers.cena.updateMatrixWorld(true);
  const osso = pers.ossos.find((o) => o.name.startsWith('Head_05'))!;
  const f = pers.alt / 1.126;
  const oy = pers.ossos.find((o) => o.name.startsWith('Hips_00'))!.getWorldPosition(new THREE.Vector3()).y - 0.236 * f;
  const g = new THREE.Group();
  const m = new THREE.MeshStandardMaterial({color: '#2f8fff', roughness: 0.15, emissive: '#1a6fd8', emissiveIntensity: 0.35, transparent: true, opacity: 0.96});
  const corpo = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), m);
  const ponta = new THREE.Mesh(new THREE.ConeGeometry(0.62, 1.5, 12), m); ponta.position.y = 0.95;
  g.add(corpo, ponta);
  g.visible = false;
  osso.updateWorldMatrix(true, false);
  const inv = osso.matrixWorld.clone().invert();
  const ref = new THREE.Object3D(); ref.add(g); ref.updateMatrix();
  // escala local para "1 unidade do modelo" em mundo
  const sc = new THREE.Vector3(); osso.matrixWorld.decompose(new THREE.Vector3(), new THREE.Quaternion(), sc);
  osso.add(g);
  const pos = (x: number, y: number, z: number, r: number, esticar = 1, vis = true) => {
    const w = new THREE.Vector3(x * f, y * f + oy, z * f).applyMatrix4(inv);
    g.position.copy(w);
    const e = r * f / sc.x;
    g.scale.set(e, e * esticar, e);
    g.visible = vis;
  };
  return {pos};
};
// superfície do rosto (elipsoide da cabeça, unidades do modelo)
export const rosto = (x: number, y: number) => {
  const v = 1 - ((y - 0.78) / 0.31) ** 2 - (x / 0.33) ** 2;
  return 0.3 * Math.sqrt(Math.max(0.03, v)) + 0.012;
};
