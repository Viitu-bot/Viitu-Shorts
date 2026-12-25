import React, {useEffect, useMemo, useState} from 'react';
import * as THREE from 'three';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {continueRender, delayRender, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';

// PERSONAGEM DO CANAL (dono 29/11): humano com esqueleto (braços nos ombros, juntas que dobram), modelo real do
// Sketchfab (CC BY), sempre com as mesmas cores = identidade visual reconhecível em todo 3D.
// Modelo: pers_chibi.glb (Mini Chibi Kid, joaobaltieri, CC BY) — cabeção caricato (dono 01/12).
// Pose: rotações (rad) por osso, procurado por pedaço do nome (ossos Mixamo: LeftArm, LeftForeArm, LeftUpLeg, Spine2, Head…).
// Braço do chibi: eixo z abaixa o braço (+ no esquerdo, − no direito); eixo x levanta pra frente.
export type Pose = Record<string, [number, number, number]>;

// ROUPA por contexto (dono 01/12: "no vídeo são soldados então quero ele como soldado"): o personagem é SEMPRE o mesmo
// (rosto, olhos grandes, barba, pele, cachos aparecendo) e só troca a roupa: 'padrao' (logo) · 'soldado' (tanquista).
export type Roupa = 'padrao' | 'soldado' | 'fazendeiro' | 'operario' | 'instrutor' | 'jaleco' | 'piloto' | 'preso' | 'japones' | 'livreiro' | 'otis' | 'ascensorista' | 'yamaguchi' | 'ferido' | 'idoso' | 'fuzileiro';
export const usePersonagem = (arquivo = 'pers_chibi.glb', altura = 1.6, cores = true, roupa: Roupa = 'padrao') => {
  const m = useModelo(arquivo);
  const [h] = useState(() => (arquivo ? delayRender('personagem', {timeoutInMilliseconds: 120000}) : 0));
  const res = useMemo(() => {
    if (!m) return null;
    const c = cloneEsqueleto(m) as THREE.Group;
    const t = (m.userData.tamanho as THREE.Vector3) ?? new THREE.Vector3(1, 1, 1);
    const alt = Math.max(t.y, t.z);
    c.scale.setScalar(altura / alt);
    const ossos: THREE.Bone[] = [];
    c.traverse((o) => { if ((o as THREE.Bone).isBone) ossos.push(o as THREE.Bone); (o as THREE.Mesh).frustumCulled = false; });
    const base = new Map(ossos.map((b) => [b, b.quaternion.clone()]));
    if (cores) pintarLogo(c, roupa);
    if (cores) acessorios(c, ossos, roupa);
    return {cena: c, ossos, base, alt: altura};
  }, [m, roupa]);
  useEffect(() => { if (res) { const t = setTimeout(() => continueRender(h), 150); return () => clearTimeout(t); } }, [res]);
  return res;
};

// CORES DO LOGO: cada vértice lê a cor da textura-paleta original (pelo UV) e ganha a cor do logo por categoria
// (pele → morena · roupa clara → moletom preto · azul → calça preta · escuro → tênis branco). Boné sai (vira cabelo).
const pintarLogo = (c: THREE.Group, roupa: Roupa = 'padrao') => {
  const sold = roupa === 'soldado', faz = roupa === 'fazendeiro', inst = roupa === 'instrutor', jal = roupa === 'jaleco', pil = roupa === 'piloto', pre = roupa === 'preso';
  const jap = roupa === 'japones', liv = roupa === 'livreiro' || roupa === 'idoso';
  const yam = roupa === 'yamaguchi' || roupa === 'ferido', ido = roupa === 'idoso';   // vd062: camisa branca (1945) | velhinho de 93 (grisalho, óculos, suéter azul)   // vd053: soldado japonês de 1944 (farda cáqui) | o chefe que virou livreiro (terno marrom)
  const fuz = roupa === 'fuzileiro';   // vd066: fuzileiro inglês do 60º (1831): casaca verde, gola vermelha, barretina preta
  const oti = roupa === 'otis', asc = roupa === 'ascensorista';  // vd054: Elisha Otis em 1854 (sobrecasaca marrom-escura) | ascensorista de 1945 (uniforme vermelho)
  const somas = [new THREE.Vector3(), new THREE.Vector3()], ns = [0, 0];
  c.traverse((o) => {                                               // centro de cada olho (esquerdo/direito) nas 2 malhas dos olhos
    const mm = o as THREE.Mesh;
    if (!mm.isMesh || !['Object_38', 'Object_39'].includes(mm.name)) return;
    const pos = mm.geometry.getAttribute('position');
    for (let i = 0; i < pos.count; i++) { const k = pos.getX(i) < 0 ? 0 : 1; somas[k].add(new THREE.Vector3(pos.getX(i), pos.getY(i), pos.getZ(i))); ns[k]++; }
  });
  const centrosOlhos = somas.map((v, k) => v.divideScalar(Math.max(1, ns[k])));
  c.traverse((o) => {
    const mesh = o as THREE.Mesh;
    if (!mesh.isMesh) return;
    let nome = ''; for (let q: THREE.Object3D | null = mesh; q; q = q.parent) nome += ' ' + q.name.toLowerCase();
    if (nome.includes('cap') || ['Object_41', 'Object_42'].includes(mesh.name)) { mesh.visible = false; return; }   // boné do chibi sai (vira cabelo)
    const mat0 = mesh.material as THREE.MeshStandardMaterial;
    const img = mat0.map?.image as HTMLImageElement | ImageBitmap | undefined;
    const uv = mesh.geometry.getAttribute('uv') as THREE.BufferAttribute | undefined;
    if (!img || !(img as any).width || !uv) return;
    const W = (img as any).width, Hh = (img as any).height;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = Hh;
    const cx = cv.getContext('2d'); if (!cx) return;
    cx.drawImage(img as any, 0, 0);
    const px = cx.getImageData(0, 0, W, Hh).data;
    const flip = mat0.map!.flipY;
    const geo = mesh.geometry.clone(); mesh.geometry = geo;
    if (['Object_38', 'Object_39'].includes(mesh.name)) {          // OLHOS MAIORES (dono 01/12: "mais marcados")
      const pos = geo.getAttribute('position') as THREE.BufferAttribute;
      for (let i = 0; i < pos.count; i++) {                          // cada olho cresce em volta do PRÓPRIO centro
        const ce = centrosOlhos[pos.getX(i) < 0 ? 0 : 1];
        pos.setXYZ(i, ce.x + (pos.getX(i) - ce.x) * 1.55, ce.y + (pos.getY(i) - ce.y) * 1.55, pos.getZ(i) + 0.012);
      }
      pos.needsUpdate = true; geo.computeBoundingSphere();
    }
    const cor = new Float32Array(uv.count * 3);
    const olhos = nome.includes('eye') || ['Object_38', 'Object_39'].includes(mesh.name);   // olhos do chibi: cor original
    const cabeca = mesh.name === 'Object_36';
    for (let i = 0; i < uv.count; i++) {
      const u = ((uv.getX(i) % 1) + 1) % 1, v = ((uv.getY(i) % 1) + 1) % 1;
      const X = Math.min(W - 1, Math.floor(u * W)), Y = Math.min(Hh - 1, Math.floor((flip ? 1 - v : v) * Hh));
      const k = (Y * W + X) * 4;
      let r = px[k], g = px[k + 1], b = px[k + 2];
      const lum = (r + g + b) / 3;
      if (!olhos) {
        if (r > g && g > b && r > 170 && r - b > 25 && lum > 150) { const f = lum / 215; r = 226 * f; g = 156 * f; b = 110 * f; }   // pele morena clara (dono 01/12: um pouco mais clara)
        else if (cabeca) { if (liv) { r = 170; g = 170; b = 166; } else { r = 20; g = 18; b = 18; } }                                                                                 // resto da cabeça (sob o boné) → cabelo preto
        else if (b > r + 25) { if (fuz) { r = 34; g = 74; b = 48; } else if (yam) { r = 58; g = 58; b = 66; } else if (oti) { r = 84; g = 82; b = 80; } else if (asc) { r = 24; g = 24; b = 30; } else if (jap) { r = 118; g = 106; b = 70; } else if (liv) { r = 58; g = 58; b = 64; } else if (pre) { r = 236; g = 108; b = 14; } else if (sold) { r = 74; g = 78; b = 50; } else if (faz) { r = 52; g = 82; b = 128; } else if (inst) { r = 181; g = 156; b = 108; } else { r = 22; g = 23; b = 30; } }   // inst: bermuda cáqui   // calça: preta | oliva | JEANS                            // azul → calça (preta | verde-oliva)
        else if (lum > 190) {                                                                                                         // roupa clara → moletom preto | farda camuflada
          if (fuz) { r = 40; g = 128; b = 70; }
          else if (yam) { r = 236; g = 234; b = 228; }   // camisa branca de botão (vd062)
          else if (ido) { r = 62; g = 90; b = 124; }   // suéter azul do velhinho
          else if (jap) { const m = (i * 2654435761 >>> 0) % 3; [r, g, b] = m === 0 ? [146, 132, 88] : m === 1 ? [134, 121, 80] : [152, 139, 94]; }   // farda cáqui do exército japonês (foto de 1944)
          else if (liv) { r = 104; g = 74; b = 50; }   // paletó marrom do livreiro
          else if (oti) { r = 66; g = 46; b = 34; }    // sobrecasaca marrom-escura (gravura de 1854)
          else if (asc) { r = 172; g = 28; b = 36; }   // uniforme vermelho de ascensorista (anos 1940)
          else if (sold) { const m = (i * 2654435761 >>> 0) % 3; [r, g, b] = m === 0 ? [96, 102, 62] : m === 1 ? [70, 76, 46] : [118, 110, 78]; }
          else if (faz) { const P = geo.getAttribute('position'); if (!geo.boundingBox) geo.computeBoundingBox(); const bx = geo.boundingBox!; const q = (Math.floor((P.getX(i) - bx.min.x) / (bx.max.x - bx.min.x + 1e-6) * 10) + Math.floor((P.getY(i) - bx.min.y) / (bx.max.y - bx.min.y + 1e-6) * 14)) & 1; [r, g, b] = q ? [178, 38, 34] : [92, 22, 20]; }   // camisa XADREZ
          else if (inst) { r = 30; g = 44; b = 92; }   // instrutor da piscina (vd044): camiseta azul-marinho
          else if (pre) { r = 244; g = 116; b = 16; }   // macacão laranja de presidiário (vd050)
          else if (jal || pil) { r = 238; g = 240; b = 244; }   // jaleco branco de laboratório (vd045) | camisa branca de piloto (vd049)
          else { r = 26; g = 27; b = 34; }
        }
        else if (lum < 90) { if (fuz) { r = 24; g = 22; b = 22; } else if (liv || oti || asc || yam) { r = 28; g = 26; b = 26; } else if (sold || faz || inst || jap) { r = 52; g = 40; b = 28; } else { r = 236; g = 236; b = 236; } }   // tênis branco | bota/coturno                          // escuro → tênis branco | coturno
      }
      cor[i * 3] = Math.pow(r / 255, 2.2); cor[i * 3 + 1] = Math.pow(g / 255, 2.2); cor[i * 3 + 2] = Math.pow(b / 255, 2.2);
    }
    geo.setAttribute('color', new THREE.BufferAttribute(cor, 3));
    const mat = new THREE.MeshStandardMaterial({vertexColors: true, roughness: 0.75, metalness: 0});
    (mat as any).skinning = true;
    mesh.material = mat;
  });
};

// Acessórios do logo presos nos ossos (seguem a cabeça e o pescoço): cabelo CACHEADO preto, corrente PRATEADA,
// lua + nuvens no peito. Construídos em metros no espaço do personagem e convertidos para o espaço do osso.
const prender = (osso: THREE.Bone, obj: THREE.Object3D) => {
  osso.updateWorldMatrix(true, false);
  obj.updateMatrix();
  const local = osso.matrixWorld.clone().invert().multiply(obj.matrix);
  local.decompose(obj.position, obj.quaternion, obj.scale);
  osso.add(obj);
};
const acessorios = (c: THREE.Group, ossos: THREE.Bone[], roupa: Roupa = 'padrao') => {
  const sold = roupa === 'soldado', faz = roupa === 'fazendeiro', oper = roupa === 'operario', inst = roupa === 'instrutor', pil = roupa === 'piloto';
  const jap = roupa === 'japones', liv = roupa === 'livreiro' || roupa === 'idoso';
  const yam = roupa === 'yamaguchi' || roupa === 'ferido';
  const oti = roupa === 'otis', asc = roupa === 'ascensorista', fuz = roupa === 'fuzileiro';
  c.updateMatrixWorld(true);
  const ach = (n: string, sem = '#') => ossos.find((o) => o.name.includes(n) && !o.name.includes(sem));
  const cab = ach('Head', 'Nub') ?? ach('Head_'), topo = ach('HeadNub') ?? ach('HeadTop'), pesc = ach('Neck'), peito = ach('Spine2', 'Dummy') ?? ach('Spine1');
  if (!cab || !topo || !pesc || !peito) return;
  const pc = cab.getWorldPosition(new THREE.Vector3()), pt = topo.getWorldPosition(new THREE.Vector3());
  const pn = pesc.getWorldPosition(new THREE.Vector3()), pp = peito.getWorldPosition(new THREE.Vector3());
  const H = pt.distanceTo(pc);                                     // altura da cabeça (m)
  const oe = ach('LeftArm'), od = ach('RightArm');
  const S = oe && od ? oe.getWorldPosition(new THREE.Vector3()).distanceTo(od.getWorldPosition(new THREE.Vector3())) : H;   // largura dos ombros (m)
  const preto = new THREE.MeshStandardMaterial({color: liv ? '#b4b4b0' : '#141212', roughness: 0.85});   // livreiro: cabelo e barba grisalhos (30 anos depois)
  // cabelo cacheado: caixa da cabeça medida nos vértices que o osso da cabeça move → cachos numa calota elipsoidal
  const cx0 = new THREE.Box3();
  const iCab = ossos.indexOf(cab);
  c.traverse((o) => {
    const sm = o as THREE.SkinnedMesh;
    if (!sm.isSkinnedMesh || !sm.visible) return;
    const si = sm.geometry.getAttribute('skinIndex'), sw = sm.geometry.getAttribute('skinWeight');
    const iOsso = sm.skeleton.bones.indexOf(cab);
    if (iOsso < 0 && iCab < 0) return;
    const v = new THREE.Vector3();
    for (let k = 0; k < si.count; k++) {
      let w = 0;
      for (let j = 0; j < 4; j++) if (si.getComponent(k, j) === iOsso) w += sw.getComponent(k, j);
      if (w < 0.6) continue;
      sm.getVertexPosition(k, v); sm.localToWorld(v); cx0.expandByPoint(v);
    }
  });
  if (cx0.isEmpty()) cx0.setFromCenterAndSize(pc.clone().add(new THREE.Vector3(0, H * 0.5, 0)), new THREE.Vector3(H, H, H));
  const cc = cx0.getCenter(new THREE.Vector3()), tam = cx0.getSize(new THREE.Vector3());
  const cabelo = new THREE.Group();
  const cacho = new THREE.SphereGeometry(tam.x * 0.12, 10, 8);
  for (let i = 0; i < 160; i++) {
    const u = (i * 0.618034) % 1, v = (i + 0.5) / 160;          // espiral de Fibonacci: cachos espalhados por igual
    const th = u * Math.PI * 2, ph = Math.acos(1 - v * 1.12);                       // calota de cima + nuca
    const dir = new THREE.Vector3(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th));
    if (dir.z > 0.3 && dir.y < 0.75) continue;                       // testa e rosto livres
    if (fuz && dir.y > 0.62) continue;
    if ((sold || faz || oper || inst || pil || jap) && dir.y > 0.25) continue;                               // soldado: o capacete cobre o alto, os cachos escapam nos lados e na nuca
    const m = new THREE.Mesh(cacho, preto);
    m.position.set(dir.x * tam.x * 0.47, dir.y * tam.y * 0.5, dir.z * tam.z * 0.55);
    m.scale.setScalar(0.8 + 0.4 * ((i * 7) % 5) / 4);
    cabelo.add(m);
  }
  cabelo.position.set(cc.x, cc.y + tam.y * 0.12, cc.z - tam.z * 0.04);
  prender(cab, cabelo);
  if (sold) {
    // capacete de tanquista (CVC): casco verde-oliva + protetores de orelha + microfone
    const cap = new THREE.Group();
    const oliva = new THREE.MeshStandardMaterial({color: '#4d5434', roughness: 0.7, metalness: 0.1});
    const casco = new THREE.Mesh(new THREE.SphereGeometry(0.5, 20, 12, 0, Math.PI * 2, 0, Math.PI * 0.55), oliva);
    casco.scale.set(tam.x * 1.12, tam.y * 1.0, tam.z * 1.15); cap.add(casco);
    [-1, 1].forEach((sx) => {
      const ore = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.13, tam.x * 0.13, tam.x * 0.08, 16), oliva);
      ore.rotation.z = Math.PI / 2; ore.position.set(sx * tam.x * 0.53, -tam.y * 0.08, 0); cap.add(ore);
    });
    cap.position.set(cc.x, cc.y + tam.y * 0.06, cc.z - tam.z * 0.02);
    prender(cab, cap);
  }
  if (fuz) {
    // barretina (shako) de 1831: cilindro preto alto que abre em cima, aba, chapa e cordão dourados, pompom verde
    const q = new THREE.Group(), feltro = new THREE.MeshStandardMaterial({color: '#17181c', roughness: 0.75}), ouro = new THREE.MeshStandardMaterial({color: '#f2c038', metalness: 0.75, roughness: 0.3});
    const copa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.45, tam.x * 0.4, tam.y * 0.6, 32), feltro); copa.position.y = tam.y * 0.3; q.add(copa);
    const topoB = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.47, tam.x * 0.455, tam.y * 0.06, 32), ouro); topoB.position.y = tam.y * 0.6; q.add(topoB);
    const faixa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.415, tam.x * 0.41, tam.y * 0.08, 32), ouro); faixa.position.y = tam.y * 0.02; q.add(faixa);
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.33, tam.x * 0.33, tam.y * 0.035, 24, 1, false, -Math.PI * 0.5, Math.PI), new THREE.MeshStandardMaterial({color: '#0c0c0f', roughness: 0.25}));
    aba.position.set(0, -tam.y * 0.0, tam.x * 0.3); aba.rotation.x = 0.16; q.add(aba);
    const chapa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.11, tam.x * 0.11, tam.y * 0.03, 8), ouro); chapa.rotation.x = Math.PI / 2 - 0.1; chapa.position.set(0, tam.y * 0.3, tam.x * 0.43); q.add(chapa);
    const pompom = new THREE.Mesh(new THREE.SphereGeometry(tam.x * 0.09, 18, 14), new THREE.MeshStandardMaterial({color: '#35c46a', roughness: 0.8})); pompom.scale.y = 1.5; pompom.position.set(0, tam.y * 0.72, tam.x * 0.36); q.add(pompom);
    q.position.set(cc.x, cc.y + tam.y * 0.4, cc.z - tam.z * 0.02);
    prender(cab, q);
  }
  if (jap) {
    // quepe de campanha japonês (foto de 1944): copa de pano cáqui ARREDONDADA e maior que os cachos (reclamação #45: nada quadrado
    // na cabeça), aba curta de couro marrom e a estrela amarela na frente
    const q = new THREE.Group();
    const pano = new THREE.MeshStandardMaterial({color: '#8a7c52', roughness: 0.9});
    const copa = new THREE.Mesh(new THREE.SphereGeometry(0.5, 26, 14, 0, Math.PI * 2, 0, Math.PI * 0.5), pano);
    copa.scale.set(tam.x * 1.12, tam.y * 0.95, tam.z * 1.16); q.add(copa);
    const faixa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.565, tam.x * 0.57, tam.y * 0.12, 28, 1, true), pano);
    faixa.scale.set(1, 1, 1.03); faixa.position.y = -tam.y * 0.04; q.add(faixa);
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.36, tam.x * 0.36, tam.y * 0.03, 20, 1, false, -Math.PI * 0.5, Math.PI), new THREE.MeshStandardMaterial({color: '#4a3220', roughness: 0.4}));
    aba.position.set(0, -tam.y * 0.08, tam.z * 0.52); aba.scale.set(1.05, 1.2, 0.8); aba.rotation.x = 0.1; q.add(aba);
    const forma = new THREE.Shape();
    for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + (i * Math.PI) / 5, rr = (i % 2 ? 0.42 : 1) * tam.x * 0.085; i ? forma.lineTo(Math.cos(a) * rr, Math.sin(a) * rr) : forma.moveTo(Math.cos(a) * rr, Math.sin(a) * rr); }
    const estrela = new THREE.Mesh(new THREE.ShapeGeometry(forma), new THREE.MeshStandardMaterial({color: '#ffd23f', emissive: '#ffb000', emissiveIntensity: 0.25, side: THREE.DoubleSide}));
    estrela.position.set(0, tam.y * 0.07, tam.z * 0.59); estrela.rotation.x = -0.25; q.add(estrela);
    q.position.set(cc.x, cc.y + tam.y * 0.24, cc.z - tam.z * 0.02);
    prender(cab, q);
  }
  if (liv) {
    // óculos redondos de aro fino (o livreiro)
    const ocu = new THREE.Group();
    const aro = new THREE.MeshStandardMaterial({color: '#2a2016', roughness: 0.4, metalness: 0.3});
    [-1, 1].forEach((sx) => { const a = new THREE.Mesh(new THREE.TorusGeometry(tam.x * 0.12, tam.x * 0.014, 8, 24), aro); a.position.set(sx * tam.x * 0.17, 0, 0); ocu.add(a); });
    const ponte = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.012, tam.x * 0.012, tam.x * 0.1, 6), aro); ponte.rotation.z = Math.PI / 2; ocu.add(ponte);
    ocu.position.set(cc.x, cc.y - tam.y * 0.15, cc.z + tam.z * 0.53); ocu.scale.setScalar(0.92);
    prender(cab, ocu);
  }
  if (faz) {
    // chapéu de palha: aba larga + copa, cor de palha
    const chap = new THREE.Group();
    const palha = new THREE.MeshStandardMaterial({color: '#d9b36a', roughness: 0.9});
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.74, tam.x * 0.76, tam.y * 0.035, 28), palha); chap.add(aba);
    const copa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.4, tam.x * 0.5, tam.y * 0.3, 24), palha);
    copa.position.y = tam.y * 0.17; chap.add(copa);
    const fita = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.505, tam.x * 0.505, tam.y * 0.06, 24, 1, true), new THREE.MeshStandardMaterial({color: '#5a3a1e'}));
    fita.position.y = tam.y * 0.04; chap.add(fita);
    chap.position.set(cc.x, cc.y + tam.y * 0.36, cc.z - tam.z * 0.02); chap.rotation.x = -0.12;
    prender(cab, chap);
  }
  if (oper) {
    // capacete de obra (vd043, guindaste): casco amarelo MAIOR que os cachos (lição vd030), crista no meio e aba na frente
    const cap = new THREE.Group();
    const amar = new THREE.MeshStandardMaterial({color: '#ffcf1a', roughness: 0.45, metalness: 0.05});
    const casco = new THREE.Mesh(new THREE.SphereGeometry(0.5, 24, 14, 0, Math.PI * 2, 0, Math.PI * 0.5), amar);
    casco.scale.set(tam.x * 1.16, tam.y * 0.92, tam.z * 1.2); cap.add(casco);
    const crista = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.06, 8, 24, Math.PI), amar);
    crista.rotation.y = Math.PI / 2; crista.scale.set(tam.z * 1.2, tam.y * 0.92, tam.x * 0.4); cap.add(crista);
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.62, tam.x * 0.64, tam.y * 0.035, 28, 1, false, -Math.PI * 0.42, Math.PI * 0.84), amar);
    aba.position.set(0, tam.y * 0.01, tam.z * 0.06); aba.scale.set(1, 1, 1.25); cap.add(aba);
    const borda = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.585, tam.x * 0.585, tam.y * 0.05, 28, 1, true), amar);
    borda.scale.set(1, 1, 1.03); cap.add(borda);
    cap.position.set(cc.x, cc.y + tam.y * 0.1, cc.z - tam.z * 0.02);
    prender(cab, cap);
  }
  if (inst) {
    // boné azul-marinho de instrutor (vd044): copa arredondada + aba pra frente + apito prateado no peito (abaixo)
    const bone = new THREE.Group();
    const azm = new THREE.MeshStandardMaterial({color: '#1e2c58', roughness: 0.7});
    const copa = new THREE.Mesh(new THREE.SphereGeometry(0.5, 22, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), azm);
    copa.scale.set(tam.x * 1.1, tam.y * 0.7, tam.z * 1.12); bone.add(copa);
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.36, tam.x * 0.36, tam.y * 0.03, 20, 1, false, -Math.PI * 0.5, Math.PI), azm);
    aba.position.set(0, tam.y * 0.0, tam.z * 0.5); aba.scale.set(1.2, 1, 1.1); bone.add(aba);
    bone.position.set(cc.x, cc.y + tam.y * 0.14, cc.z - tam.z * 0.02);
    prender(cab, bone);
  }
  if (pil) {
    // quepe de piloto (vd049): copa azul-marinho MAIOR que os cachos + faixa dourada + aba preta + distintivo dourado
    const q = new THREE.Group();
    const azm = new THREE.MeshStandardMaterial({color: '#14213f', roughness: 0.7});
    const ouro = new THREE.MeshStandardMaterial({color: '#e8c24a', roughness: 0.35, metalness: 0.7});
    const copa = new THREE.Mesh(new THREE.SphereGeometry(0.5, 24, 14, 0, Math.PI * 2, 0, Math.PI * 0.5), azm);
    copa.scale.set(tam.x * 1.14, tam.y * 0.78, tam.z * 1.18); q.add(copa);
    const faixa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.575, tam.x * 0.575, tam.y * 0.07, 28, 1, true), ouro);
    faixa.scale.set(1, 1, 1.03); faixa.position.y = tam.y * 0.04; q.add(faixa);
    const aba = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.4, tam.x * 0.4, tam.y * 0.035, 20, 1, false, -Math.PI * 0.5, Math.PI), new THREE.MeshStandardMaterial({color: '#0b0b0e', roughness: 0.3}));
    aba.position.set(0, tam.y * 0.0, tam.z * 0.52); aba.scale.set(1.3, 1, 1.0); q.add(aba);
    const dist = new THREE.Mesh(new THREE.SphereGeometry(tam.x * 0.07, 12, 8), ouro); dist.position.set(0, tam.y * 0.1, tam.z * 0.6); dist.scale.set(1, 1, 0.4); q.add(dist);
    q.position.set(cc.x, cc.y + tam.y * 0.16, cc.z - tam.z * 0.02);
    prender(cab, q);
  }
  // barba e bigode pretos (iguais ao logo): cachinhos na parte de baixo e nos lados do rosto
  const barba = new THREE.Group();
  const pelo = new THREE.SphereGeometry(tam.x * 0.055, 8, 6);
  for (let i = 0; i < 420; i++) {
    const u = (i * 0.618034) % 1, v = (i + 0.5) / 420;
    const th = u * Math.PI * 2, ph = Math.acos(1 - 2 * v);
    const d = new THREE.Vector3(Math.sin(ph) * Math.cos(th), Math.cos(ph), Math.sin(ph) * Math.sin(th));
    const queixo = d.y < -0.74 && d.z > 0.05;                         // queixo e mandíbula
    const costeleta = d.y < -0.15 && d.y >= -0.74 && Math.abs(d.x) > 0.86 && d.z > -0.1;
    if (!queixo && !costeleta) continue;
    const m = new THREE.Mesh(pelo, preto);
    m.position.set(d.x * tam.x * 0.5, d.y * tam.y * 0.5, d.z * tam.z * 0.5);
    barba.add(m);
  }
  // (sem bigode — dono 01/12: "retirar o bigode para ele ficar um pouco mais infantilizado")
  barba.position.copy(cc);
  if (!asc) prender(cab, barba);   // vd054: a ascensorista (mulher) sem barba
  if (roupa === 'ferido') {   // vd062: faixas de curativo (testa, bochecha, antebraço) — sem sangue
    const gaze = new THREE.MeshStandardMaterial({color: '#f3efe4', roughness: 0.95, side: THREE.DoubleSide});
    const testa = new THREE.Mesh(new THREE.CylinderGeometry(tam.x * 0.6, tam.x * 0.6, tam.y * 0.16, 36, 1, true), gaze);
    testa.scale.set(1, 1, 1.06); testa.position.set(cc.x, cc.y + tam.y * 0.14, cc.z - tam.z * 0.03); testa.rotation.z = 0.13; prender(cab, testa);
    const boch = new THREE.Mesh(new THREE.CircleGeometry(tam.x * 0.085, 18), gaze);
    boch.position.set(cc.x + tam.x * 0.24, cc.y - tam.y * 0.27, cc.z + tam.z * 0.52); boch.rotation.y = 0.45; prender(cab, boch);
    const ante = ach('LeftForeArm'), mao = ach('LeftHand');
    if (ante && mao) {
      const a = ante.getWorldPosition(new THREE.Vector3()), b = mao.getWorldPosition(new THREE.Vector3());
      const br = new THREE.Mesh(new THREE.CylinderGeometry(S * 0.14, S * 0.13, a.distanceTo(b) * 0.75, 18), gaze);
      br.position.copy(a).lerp(b, 0.55);
      br.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize());
      prender(ante, br);
    }
  }
  // caixa do TRONCO (vértices movidos pelos ossos da coluna), para corrente e estampa ficarem por fora do corpo
  const bb = new THREE.Box3();
  c.traverse((o) => {
    const sm = o as THREE.SkinnedMesh;
    if (!sm.isSkinnedMesh || !sm.visible) return;
    const si = sm.geometry.getAttribute('skinIndex'), sw = sm.geometry.getAttribute('skinWeight');
    const tronco = sm.skeleton.bones.map((b, i) => (/Spine/.test(b.name) ? i : -1)).filter((i) => i >= 0);
    const v = new THREE.Vector3();
    for (let k = 0; k < si.count; k++) {
      let w = 0;
      for (let j = 0; j < 4; j++) if (tronco.includes(si.getComponent(k, j))) w += sw.getComponent(k, j);
      if (w < 0.6) continue;
      sm.getVertexPosition(k, v); sm.localToWorld(v); bb.expandByPoint(v);
    }
  });
  if (bb.isEmpty()) bb.setFromCenterAndSize(pp, new THREE.Vector3(S, S, S * 0.5));
  const bc = bb.getCenter(new THREE.Vector3()), bt = bb.getSize(new THREE.Vector3());
  // corrente prateada grossa (elos torcidos) na base do pescoço
  const corrente = new THREE.Group();
  const prata = new THREE.MeshStandardMaterial({color: '#e8ecf0', metalness: 0.9, roughness: 0.22});
  const elo = new THREE.TorusGeometry(bt.x * 0.045, bt.x * 0.018, 8, 14);
  const R = bt.x * 0.4, N = 30;
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    const m = new THREE.Mesh(elo, prata);
    m.position.set(Math.sin(a) * R, -Math.max(0, Math.cos(a)) * bt.y * 0.22, Math.cos(a) * Math.max(bt.z * 0.62, R * 0.45));
    m.rotation.order = 'YXZ'; m.rotation.set(i % 2 ? Math.PI / 2 : 0, a + Math.PI / 2, 0);   // corrente de elos alternados (cartier)
    corrente.add(m);
  }
  corrente.position.set(bc.x, bb.max.y - bt.y * 0.04, bc.z);
  if (!sold && !faz && !inst && !jap && !liv && !oti && !asc && !yam && !fuz) prender(peito, corrente);
  if (fuz) {   // gola vermelha e botões dourados
    const gola = new THREE.Mesh(new THREE.TorusGeometry(bt.x * 0.3, bt.x * 0.07, 10, 28), new THREE.MeshStandardMaterial({color: '#e2342b', roughness: 0.7}));
    gola.rotation.x = Math.PI / 2; gola.position.set(bc.x, bb.max.y - bt.y * 0.02, bc.z); prender(peito, gola);
    const ouro = new THREE.MeshStandardMaterial({color: '#f2c038', metalness: 0.75, roughness: 0.3});
    [-1, 1].forEach((sx) => [0, 1, 2].forEach((j) => { const b2 = new THREE.Mesh(new THREE.SphereGeometry(bt.x * 0.045, 10, 8), ouro); b2.position.set(bc.x + sx * bt.x * 0.15, bc.y + bt.y * (0.2 - j * 0.22), bb.max.z + 0.006); prender(peito, b2); }));
  }
  if (inst) {   // apito prateado pendurado num cordão
    const ap = new THREE.Group();
    const cord = new THREE.Mesh(new THREE.TorusGeometry(bt.x * 0.36, bt.x * 0.008, 6, 28), new THREE.MeshStandardMaterial({color: '#d8d8d8'}));
    cord.rotation.x = Math.PI / 2 - 0.5; ap.add(cord);
    const api = new THREE.Mesh(new THREE.CylinderGeometry(bt.x * 0.035, bt.x * 0.035, bt.x * 0.12, 12), new THREE.MeshStandardMaterial({color: '#eef2f6', metalness: 0.9, roughness: 0.2}));
    api.rotation.z = Math.PI / 2; api.position.set(0, -bt.y * 0.25, bt.x * 0.34); ap.add(api);
    ap.position.set(bc.x, bb.max.y - bt.y * 0.05, bc.z);
    prender(peito, ap);
  }
  // estampa do peito: lua crescente + nuvens brancas
  const est = new THREE.Group();
  const branco = new THREE.MeshBasicMaterial({color: '#f4f6ff'});
  const lua = new THREE.Mesh(new THREE.RingGeometry(bt.x * 0.09, bt.x * 0.15, 24, 1, Math.PI * 0.55, Math.PI * 1.1), new THREE.MeshBasicMaterial({color: '#fff3a8', side: THREE.DoubleSide}));
  est.add(lua);
  [[-0.12, -0.2, 0.09], [0.02, -0.24, 0.11], [0.16, -0.2, 0.08], [0.28, -0.24, 0.07]].forEach(([x, y, r]) => {
    const n = new THREE.Mesh(new THREE.CircleGeometry(bt.x * r * 0.75, 16), branco); n.position.set(bt.x * x * 0.75, bt.x * y * 0.75, 0.002); est.add(n);
  });
  est.position.set(bc.x - bt.x * 0.05, bc.y + bt.y * 0.05, bb.max.z + 0.004);
  if (asc) {   // botões dourados do uniforme (duas fileiras) — nada na cabeça (reclamação #45)
    const ouro = new THREE.MeshStandardMaterial({color: '#e8c24a', metalness: 0.8, roughness: 0.3});
    [-1, 1].forEach((sx) => [0, 1, 2].forEach((j) => { const bt2 = new THREE.Mesh(new THREE.SphereGeometry(bt.x * 0.035, 10, 8), ouro); bt2.position.set(bc.x + sx * bt.x * 0.13, bc.y + bt.y * (0.12 - j * 0.2), bb.max.z + 0.006); prender(peito, bt2); }));
  }
  if (oti) {   // gravata-borboleta preta (cavalheiro de 1854)
    const gb = new THREE.Group(); const pr = new THREE.MeshStandardMaterial({color: '#0e0e10', roughness: 0.6});
    [-1, 1].forEach((sx) => { const a = new THREE.Mesh(new THREE.ConeGeometry(bt.x * 0.07, bt.x * 0.14, 4), pr); a.rotation.z = sx * Math.PI / 2; a.position.x = sx * bt.x * 0.06; gb.add(a); });
    gb.position.set(bc.x, bb.max.y - bt.y * 0.1, bb.max.z + 0.01); prender(peito, gb);
  }
  if (sold || faz || inst || jap || liv || oti || asc || yam) { est.scale.setScalar(0.5); est.position.set(bc.x + bt.x * 0.22, bc.y + bt.y * 0.2, bb.max.z + 0.004); }   // patch da lua no peito da farda
  if (!fuz) prender(peito, est);
};

export const posar = (p: NonNullable<ReturnType<typeof usePersonagem>>, pose: Pose) => {
  p.ossos.forEach((b) => b.quaternion.copy(p.base.get(b)!));
  Object.entries(pose).forEach(([nome, [x, y, z]]) => {
    const b = p.ossos.find((o) => o.name.replace(/_/g, ' ').includes(nome));
    if (!b) return;
    b.quaternion.multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z)));
  });
};

// Teste: os dois candidatos lado a lado, em pé com os braços para baixo
export const Personagem3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({eventos}) => {
  const {width, height} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'asphalt_02_diff']);
  const a = usePersonagem('pers_chibi.glb', 1.6, !eventos.cru, eventos.sold ? 'soldado' : eventos.faz ? 'fazendeiro' : eventos.jap ? 'japones' : eventos.liv ? 'livreiro' : 'padrao');
  const ang = (eventos.ang ?? 0) / 100, ax = eventos.ax ?? 2;
  const v = (k: number): [number, number, number] => [ax === 0 ? k : 0, ax === 1 ? k : 0, ax === 2 ? k : 0];
  if (a) posar(a, {'LeftArm': v(ang), 'RightArm': v(-ang)});
  const perto = eventos.perto ?? 0;
  const cam: [number, number, number] = perto ? [0.4, 1.1, 2.2] : [0, 1.0, 4.2];
  return (
    <ThreeCanvas width={width} height={height} camera={{fov: 40, position: cam, near: 0.05, far: 200}}>
      <Camera pos={cam} alvo={perto ? [0, 1.05, 0] : [0, 0.8, 0]} />
      <Liberar pronto={pronto && !!a} h={h} />
      <Ambiente tex={tex.ceu_nuvens_hdri} fundo forca={1} />
      <directionalLight position={[3, 6, 4]} intensity={2.2} />
      <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[60, 60]} /><meshStandardMaterial map={rep(tex.asphalt_02_diff, 12, 12)} roughness={0.9} /></mesh>
      {a && <group position={[0, a.alt / 2, 0]}><primitive object={a.cena} /></group>}
    </ThreeCanvas>
  );
};
