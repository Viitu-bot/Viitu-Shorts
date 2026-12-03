import * as THREE from 'three';
import {usePersonagem} from './Personagem3D';

// FARDA DE BOMBEIRO do personagem do canal (vd030): capacete vermelho com aba e escudo, casaco bege de combate com faixas refletivas,
// calça, botas, luvas, cilindro de ar nas costas (camada 0 = sempre) e arnês vermelho de segurança (camada 1 = só no treino).
type Pers = NonNullable<ReturnType<typeof usePersonagem>>;
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};

export const vestirBombeiro = (pers: Pers) => {
  const c = pers.cena;
  c.updateMatrixWorld(true);
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n))!;
  const W = (n: string) => osso(n).getWorldPosition(new THREE.Vector3());
  const f = pers.alt / 1.126;                                          // modelo → mundo (altura do modelo 1,126)
  const oy = W('Hips_00').y - 0.236 * f;                               // a origem do personagem fica no centro do corpo
  const P = (x: number, y: number, z = 0.003) => new THREE.Vector3(x * f, y * f + oy, z * f);
  const camadas: THREE.Object3D[][] = [[], []];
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

  const kaki = mat('#c9a15a', 0.95), kakiEsc = mat('#a8803f', 0.95), refl = mat('#d9ff3a', 0.4), preto = mat('#25252b', 0.8), verm = mat('#d02a1f', 0.45), amar = mat('#ffd23f', 0.5), cinza = mat('#9aa3ad', 0.4), arnes = mat('#e8321e', 0.6);
  const lados = ['Left', 'Right'];
  const sg = (l: string) => (l === 'Left' ? 1 : -1);
  // casaco + calça + botas + luvas + faixas refletivas
  tubo(0, osso('Spine1_'), P(0, 0.19), P(0, 0.468), 0.145, kaki, 0, 0.152);
  anel(0, osso('Spine1_'), P(0, 0.215), 0.15, 0.011, refl);
  anel(0, osso('Spine1_'), P(0, 0.31), 0.145, 0.011, refl);
  anel(0, osso('Neck_'), P(0, 0.472), 0.085, 0.034, kakiEsc);
  for (const l of lados) {
    const s = sg(l);
    tubo(0, osso(l + 'Arm_'), P(s * 0.142, 0.417, 0.003), P(s * 0.181, 0.36, -0.032), 0.058, kaki, 0);
    tubo(0, osso(l + 'ForeArm_'), P(s * 0.181, 0.36, -0.032), P(s * 0.226, 0.281, -0.011), 0.054, kaki, 0);
    anel(0, osso(l + 'ForeArm_'), P(s * 0.205, 0.32, -0.02), 0.056, 0.01, refl, [Math.PI / 2 - 0.5 * s, 0, 0.45 * s]);
    bola(0, osso(l + 'Hand_0'), P(s * 0.236, 0.255, -0.004), 0.052, 0.052, 0.052, preto);
    tubo(0, osso(l + 'UpLeg_'), P(s * 0.078, 0.211, 0.004), P(s * 0.077, 0.1, 0.019), 0.066, kaki, 0);
    tubo(0, osso(l + 'Leg_0'), P(s * 0.077, 0.1, 0.019), P(s * 0.076, 0.035, 0.0), 0.06, kaki, 0);
    anel(0, osso(l + 'Leg_0'), P(s * 0.076, 0.07, 0.01), 0.061, 0.01, refl);
    bola(0, osso(l + 'Foot_'), P(s * 0.076, 0.03, 0.016), 0.064, 0.044, 0.098, preto);
  }
  // cilindro de ar nas costas (amarelo) + correias
  const cil = new THREE.Mesh(new THREE.CylinderGeometry(0.052 * f, 0.052 * f, 0.26 * f, 16), amar);
  cil.position.copy(P(0.0, 0.35, -0.2)); prender(osso('Spine1_'), cil); reg(0, cil);
  const topo = new THREE.Mesh(new THREE.SphereGeometry(0.052 * f, 14, 10), amar); topo.position.copy(P(0, 0.48, -0.2)); prender(osso('Spine1_'), topo); reg(0, topo);
  const valv = new THREE.Mesh(new THREE.CylinderGeometry(0.014 * f, 0.014 * f, 0.04 * f, 8), cinza); valv.position.copy(P(0, 0.515, -0.2)); prender(osso('Spine1_'), valv); reg(0, valv);
  for (const l of lados) {
    const s = sg(l);
    tubo(0, osso('Spine1_'), P(s * 0.075, 0.45, 0.07), P(s * 0.075, 0.28, -0.14), 0.012, preto, 0);
  }
  // CAPACETE: cúpula vermelha + aba + escudo amarelo na frente + faixa traseira (cabelo cacheado fica por baixo)
  const cup = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), verm);
  cup.scale.set(0.45 * f, 0.34 * f, 0.46 * f); cup.position.copy(P(0, 0.9, -0.03)); prender(osso('Head_05'), cup); reg(0, cup);
  const aba = new THREE.Mesh(new THREE.TorusGeometry(0.45 * f, 0.028 * f, 10, 40), verm);
  aba.rotation.x = Math.PI / 2; aba.scale.set(1, 1.0, 1); aba.position.copy(P(0, 0.9, -0.03)); prender(osso('Head_05'), aba); reg(0, aba);
  const cauda = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), verm);
  cauda.scale.set(0.4 * f, 0.03 * f, 0.12 * f); cauda.position.copy(P(0, 0.9, -0.5)); prender(osso('Head_05'), cauda); reg(0, cauda);
  const esc = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), amar);
  esc.scale.set(0.15 * f, 0.13 * f, 0.03 * f); esc.position.copy(P(0, 1.02, 0.43)); prender(osso('Head_05'), esc); reg(0, esc);
  const cristaM = new THREE.Mesh(new THREE.BoxGeometry(0.04 * f, 0.07 * f, 0.6 * f), verm);
  cristaM.position.copy(P(0, 1.24, -0.03)); prender(osso('Head_05'), cristaM); reg(0, cristaM);
  // ARNÊS vermelho (só no treino): cruza o peito e a cintura, argola atrás
  for (const s of [1, -1]) tubo(1, osso('Spine1_'), P(s * 0.1, 0.45, 0.075), P(-s * 0.075, 0.22, 0.08), 0.014, arnes, 0);
  anel(1, osso('Spine1_'), P(0, 0.215), 0.152, 0.012, arnes);
  const argola = new THREE.Mesh(new THREE.TorusGeometry(0.03 * f, 0.008 * f, 8, 16), cinza); argola.position.copy(P(0, 0.4, -0.16)); prender(osso('Spine1_'), argola); reg(1, argola);

  const camada = (i: number, p: number) => {
    camadas[i].forEach((o) => { o.visible = p > 0.001; o.scale.copy(alvo.get(o)!).multiplyScalar(p <= 0 ? 0 : Math.min(1, p)); });
  };
  return {camada, f, argola};
};
