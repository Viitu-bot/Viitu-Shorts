import * as THREE from 'three';
import {usePersonagem} from './Personagem3D';

// ROUPAS DE FRIO do personagem do canal (vd029, dono 02/12: "ele fala de vestir camadas, mas não veste camadas de roupas no personagem").
// 3 camadas de verdade presas nos OSSOS (seguem qualquer pose): 1ª BASE (térmica branca) · 2ª ISOLANTE (fleece laranja) · 3ª CASCA (parka azul com
// capuz de pele, luvas e botas). Cada camada é uma lista de objetos; `camada(i, p)` faz a camada "entrar" (p 0 → 1 com pulinho) ou sumir.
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
  const osso = (n: string) => pers.ossos.find((o) => o.name.startsWith(n));
  const W = (n: string) => osso(n)!.getWorldPosition(new THREE.Vector3());
  const hips = W('Hips'), neck = W('Neck_'), cab = W('Head_05'), topo = W('HeadTop');
  const H = topo.distanceTo(cab);
  const S = W('LeftArm').distanceTo(W('RightArm'));
  const camadas: THREE.Object3D[][] = [[], [], []];
  const alvo = new Map<THREE.Object3D, THREE.Vector3>();
  const reg = (i: number, o: THREE.Object3D) => { camadas[i].push(o); alvo.set(o, o.scale.clone()); };
  const mat = (cor: string, rug = 0.85) => new THREE.MeshStandardMaterial({color: cor, roughness: rug, metalness: 0});
  const seg = (i: number, os: THREE.Bone, a: THREE.Vector3, b: THREE.Vector3, r: number, m: THREE.Material) => {
    const dir = b.clone().sub(a), len = dir.length();
    const g = new THREE.Group();
    g.add(new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 14), m));
    const s1 = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 10), m); s1.position.set(0, len / 2, 0); g.add(s1);
    const s2 = new THREE.Mesh(new THREE.SphereGeometry(r, 12, 10), m); s2.position.set(0, -len / 2, 0); g.add(s2);
    g.position.copy(a.clone().add(b).multiplyScalar(0.5));
    g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize());
    prender(os, g); reg(i, g);
  };
  const elip = (i: number, os: THREE.Bone, centro: THREE.Vector3, rx: number, ry: number, rz: number, m: THREE.Material) => {
    const e = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 20), m);
    e.scale.set(rx, ry, rz); e.position.copy(centro);
    prender(os, e); reg(i, e);
  };
  const cores = ['#eef4ff', '#ff9a3d', '#2f7de1'];
  const pad = [0, 0.016, 0.034];                                   // cada camada fica um pouco maior que a de baixo (m, na escala do personagem)
  const tronco = hips.clone().add(neck).multiplyScalar(0.5); tronco.y -= (neck.y - hips.y) * 0.05;
  const Lh = neck.y - hips.y;
  const r0 = S * 0.115;
  [0, 1, 2].forEach((i) => {
    const m = mat(cores[i]);
    const k = 1 + pad[i] / (S * 0.5);
    // tronco
    elip(i, osso('Spine1_')!, tronco, S * 0.62 * k, Lh * 0.62 * k, S * 0.5 * k, m);
    // braços (as 3 camadas) e pernas (base e casca)
    for (const lado of ['Left', 'Right']) {
      const r = r0 * (1 + (pad[i] / r0) * 0.7);
      seg(i, osso(lado + 'Arm_')!, W(lado + 'Arm_'), W(lado + 'ForeArm_'), r, m);
      seg(i, osso(lado + 'ForeArm_')!, W(lado + 'ForeArm_'), W(lado + 'Hand_0'), r * 0.95, m);
      if (i !== 1) {
        seg(i, osso(lado + 'UpLeg_')!, W(lado + 'UpLeg_'), W(lado + 'Leg_0'), r * 1.05, m);
        seg(i, osso(lado + 'Leg_0')!, W(lado + 'Leg_0'), W(lado + 'Foot_'), r * 0.98, m);
      }
    }
  });
  // CASCA: luvas, botas, capuz com pele
  const luva = mat('#1f5fb8'), pele = mat('#f6f8ff', 0.95), bota = mat('#3a2a22');
  for (const lado of ['Left', 'Right']) {
    const mao = W(lado + 'Hand_0');
    const l = new THREE.Mesh(new THREE.SphereGeometry(r0 * 1.7, 16, 12), luva); l.position.copy(mao); prender(osso(lado + 'Hand_0')!, l); reg(2, l);
    const bt = new THREE.Mesh(new THREE.SphereGeometry(r0 * 1.75, 16, 12), bota); const pe = W(lado + 'Foot_'); bt.position.set(pe.x, pe.y - r0 * 0.2, pe.z + r0 * 0.8); bt.scale.set(1, 0.9, 1.55); prender(osso(lado + 'Foot_')!, bt); reg(2, bt);
  }
  const capuz = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 18), mat('#2f7de1'));
  capuz.scale.set(H * 0.95, H * 0.9, H * 0.7); capuz.position.set(cab.x, cab.y + H * 0.06, cab.z - H * 0.22);
  prender(osso('Head_05')!, capuz); reg(2, capuz);
  const anel = new THREE.Mesh(new THREE.TorusGeometry(H * 0.7, H * 0.12, 12, 30), pele);
  anel.position.set(cab.x, cab.y + H * 0.02, cab.z + H * 0.32); prender(osso('Head_05')!, anel); reg(2, anel);
  const gola = new THREE.Mesh(new THREE.TorusGeometry(S * 0.34, S * 0.075, 10, 24), pele);
  gola.rotation.x = Math.PI / 2; gola.position.set(neck.x, neck.y - H * 0.02, neck.z); prender(osso('Neck_')!, gola); reg(2, gola);

  // controle por quadro: p 0 = fora; 0..1 = entra com pulinho (passa de 1 e assenta)
  const camada = (i: number, p: number) => {
    camadas[i].forEach((o) => {
      o.visible = p > 0.001;
      const k = p <= 0 ? 0 : p < 1 ? p * (1 + 0.18 * Math.sin(Math.min(1, p) * Math.PI)) : 1;
      o.scale.copy(alvo.get(o)!).multiplyScalar(k);
    });
  };
  return {camada, H, S};
};
