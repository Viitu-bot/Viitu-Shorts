import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing, random} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, rep, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem, Pose} from './Personagem3D';
import {clone as cloneEsqueleto} from 'three/examples/jsm/utils/SkeletonUtils.js';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd053 — Hiroo Onoda: 29 anos lutando numa guerra que já tinha acabado. Mapa: projetos/vd053_onoda/direcao.md
// O personagem do canal faz o Onoda (roupa 'japones': farda cáqui + quepe redondo com estrela, como na foto de 1944);
// o chefe que virou livreiro é o mesmo boneco grisalho de óculos e paletó (roupa 'livreiro').
// Selva de verdade: palmeiras (yadrogames, CC BY) + plantas da selva (PerfectioNH3, CC BY); fuzil Arisaka (TastyTony, CC BY);
// vaca (kenchoo, CC BY). Fases (uma por cena 3D):
//   selva     · gancho: o Onoda no meio do mato, fuzil apontado; a câmera entra pelas folhas (b1: balão 29 ANOS).
//               eventos.loop = 1: a mesma entrada vindo de mais longe (termina onde o gancho começa)
//   patrulha  · ele anda pela selva com o fuzil, a câmera acompanha de lado com as palmeiras passando (b1: FILIPINAS)
//   panfleto  · panfletos caindo do céu; no b1 ele pega um (A GUERRA ACABOU); no b2 rasga em dois (balão TRUQUE!)
//   marcas    · o tronco com os risquinhos dos dias se enchendo, o ano correndo 1945 → 1974
//   livraria  · o chefe grisalho na livraria, pilhas de livros (b1: balão O CHEFE)
//   chefe     · o chefe atravessa a selva com os livros debaixo do braço e a ordem na mão (b1: LIVREIRO, b2: 1974)
//   encontro  · o chefe mostra a ordem; no b1 o Onoda bate continência e o fuzil cai no chão (balão PODE PARAR)
//   fazenda   · o Onoda fazendeiro no pasto do Mato Grosso do Sul, com o gado; no b1 ele dá de ombros (balão 29 ANOS?)
//   teste     · pose/câmera por eventos (centésimos)
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z);
const ALT = 1.6;
const MADEIRA = [8];   // malhas de madeira do Arisaka (o resto é metal)

// papel com texto (panfleto e ordem)
const papelTex = (linhas: string[], fundo = '#f4efe2', cor = '#1a1a1a', destaque = '#c8231c') => {
  const c = document.createElement('canvas'); c.width = 512; c.height = 680;
  const x = c.getContext('2d')!;
  x.fillStyle = fundo; x.fillRect(0, 0, 512, 680);
  x.strokeStyle = '#b9ab88'; x.lineWidth = 10; x.strokeRect(14, 14, 484, 652);
  x.textAlign = 'center'; x.textBaseline = 'middle';
  linhas.forEach((l, i) => {
    x.fillStyle = i === 0 ? destaque : cor;
    x.font = `bold ${i === 0 ? 118 : 96}px Anton, Impact, sans-serif`;
    x.fillText(l, 256, 150 + i * 150);
  });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return t;
};

// SELVA: palmeiras + plantas espalhadas em volta, deixando livre o corredor da câmera (z > 0, perto do eixo x = 0)
const useSelva = (palm: THREE.Group | null, plantas: THREE.Group | null, semente: string, raio = 22) => useMemo(() => {
  if (!palm || !plantas) return null;
  const g = new THREE.Group();
  // peças do pacote de plantas: cada filho do RootNode, com o pé no chão e o tamanho medido
  const pecas: {obj: THREE.Object3D; h: number; arvore: boolean}[] = [];
  const raiz = plantas.getObjectByName('RootNode');
  const tPacote = (plantas.userData.tamanho as THREE.Vector3);
  (raiz?.children ?? []).forEach((k) => {
    const mats = new Set<string>();
    k.traverse((o: any) => { if (o.isMesh) mats.add(o.material.name); });
    if ([...mats].some((m) => m.startsWith('rock'))) return;
    if (![...mats].some((m) => m.startsWith('leaves'))) return;              // sem folha (tronco morto) fica de fora
    const b = new THREE.Box3().setFromObject(k);
    const s = b.getSize(V(0, 0, 0)), c = b.getCenter(V(0, 0, 0));
    const piv = new THREE.Group();
    const cl2 = k.clone(true); cl2.position.sub(V(c.x, b.min.y, c.z)); piv.add(cl2);
    pecas.push({obj: piv, h: s.y, arvore: s.y > tPacote.y * 0.45});
  });
  const arv = pecas.filter((p) => p.arvore), moita = pecas.filter((p) => !p.arvore);
  // palmeiras: o modelo traz 4 lado a lado → separa cada uma (tronco + folhas) com o pé na origem
  const palmas: {obj: THREE.Object3D; h: number}[] = [];
  for (let i = 1; i <= 4; i++) {
    const tr = palm.getObjectByName(`Bark_${i}`), fo = palm.getObjectByName(`Leaf_${i}`);
    if (!tr || !fo) continue;
    const piv = new THREE.Group(), dentro = new THREE.Group();
    [tr, fo].forEach((o) => { const c2 = o.clone(true); o.updateWorldMatrix(true, false); c2.applyMatrix4(o.parent!.matrixWorld); dentro.add(c2); });
    const b = new THREE.Box3().setFromObject(dentro); const c = b.getCenter(V(0, 0, 0));
    dentro.position.set(-c.x, -b.min.y, -c.z); piv.add(dentro);
    palmas.push({obj: piv, h: b.getSize(V(0, 0, 0)).y});
  }
  const livre = (x: number, z: number) => (z > -1.5 && Math.abs(x) < 2.0 + Math.max(0, z) * 0.55) || Math.hypot(x, z) < 3.2;
  let n = 0;
  for (let i = 0; i < 260 && n < 150; i++) {
    const a = random(`${semente}a${i}`) * Math.PI * 2, r = 2.2 + Math.pow(random(`${semente}r${i}`), 0.7) * raio;
    const x = Math.cos(a) * r, z = Math.sin(a) * r;
    if (livre(x, z)) continue;
    const tipo = random(`${semente}t${i}`);
    let m: THREE.Object3D, alvoH: number;
    if (tipo < 0.3 && palmas.length) { const p = palmas[i % palmas.length]; m = p.obj.clone(true); alvoH = 6 + random(`${semente}h${i}`) * 4; m.scale.setScalar(alvoH / p.h); m.position.set(x, 0, z); }
    else if (tipo < 0.5 && arv.length) { const p = arv[Math.floor(random(`${semente}p${i}`) * arv.length)]; m = p.obj.clone(true); alvoH = 5 + random(`${semente}h${i}`) * 5; m.scale.setScalar(alvoH / p.h); m.position.set(x, 0, z); }
    else if (moita.length) { const p = moita[Math.floor(random(`${semente}p${i}`) * moita.length)]; m = p.obj.clone(true); alvoH = 0.7 + random(`${semente}h${i}`) * 1.3; m.scale.setScalar(alvoH / p.h); m.position.set(x, 0, z); }
    else continue;
    m.rotation.y = random(`${semente}y${i}`) * Math.PI * 2;
    g.add(m); n++;
  }
  return {g, moita, arv, palmas};
}, [palm, plantas]);

// moita de primeiro plano (a câmera passa por ela)
const useMoitas = (selva: ReturnType<typeof useSelva>, lista: {p: [number, number, number]; h: number; k: number}[]) => useMemo(() => {
  if (!selva) return null;
  const g = new THREE.Group();
  lista.forEach(({p, h, k}) => {
    const src = selva.moita[k % Math.max(1, selva.moita.length)];
    if (!src) return;
    const m = src.obj.clone(true); m.scale.setScalar(h / src.h); m.position.set(...p); m.rotation.y = k * 1.7;
    g.add(m);
  });
  return g;
}, [selva]);

export const OnodaToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const fazenda = fase === 'fazenda', livraria = fase === 'livraria';
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri', 'brown_mud_02_diff', 'grass_path_2_diff']);
  const palm = useModelo(livraria ? '' : 'palmeiras.glb');
  const plantas = useModelo(livraria || fazenda ? '' : 'plantas.glb');
  const fuzilM = useModelo(fazenda || livraria ? '' : 'arisaka.glb');
  const vacaM = useModelo(fazenda ? 'vaca_a.glb' : '');
  const temChefe = ['livraria', 'chefe', 'encontro'].includes(fase);
  const temOnoda = !['livraria', 'chefe', 'fuzil'].includes(fase);
  const onoda = usePersonagem(temOnoda ? 'pers_chibi.glb' : '', ALT, true, fazenda ? 'fazendeiro' : 'japones');
  const chefe = usePersonagem(temChefe ? 'pers_chibi.glb' : '', ALT, true, 'livreiro');
  const selva = useSelva(palm, fazenda ? null : plantas, `selva_${fase === 'patrulha' ? 'p' : 'a'}`);
  // fazenda: só umas palmeiras (buritis) lá no fundo do pasto
  const selvaF = useMemo(() => {
    if (!fazenda || !palm) return null;
    const g = new THREE.Group();
    [[-9, -16, 9], [7, -20, 11], [14, -12, 8], [-16, -24, 10]].forEach(([x, z, h], i) => {
      const tr = palm.getObjectByName(`Bark_${(i % 4) + 1}`), fo = palm.getObjectByName(`Leaf_${(i % 4) + 1}`);
      if (!tr || !fo) return;
      const d = new THREE.Group();
      [tr, fo].forEach((o) => { const c2 = o.clone(true); o.updateWorldMatrix(true, false); c2.applyMatrix4(o.parent!.matrixWorld); d.add(c2); });
      const b = new THREE.Box3().setFromObject(d); const c = b.getCenter(V(0, 0, 0)); d.position.set(-c.x, -b.min.y, -c.z);
      const p = new THREE.Group(); p.add(d); p.scale.setScalar(h / b.getSize(V(0, 0, 0)).y); p.position.set(x, 0, z); g.add(p);
    });
    return g;
  }, [palm, fazenda]);
  const moitas = useMoitas(selva, [
    {p: [-0.9, 0, 4.2], h: 1.3, k: 0}, {p: [0.8, 0, 4.6], h: 1.5, k: 3}, {p: [0.1, 0, 5.3], h: 1.0, k: 5},
    {p: [-0.6, 0, 1.4], h: 0.9, k: 2}, {p: [0.9, 0, 1.0], h: 1.0, k: 4}, {p: [-1.4, 0, 2.6], h: 1.2, k: 1},
  ]);
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const T = f / fps;

  // fuzil Arisaka: madeira + metal escuro, comprimento de brinquedo (cabe na mão do boneco)
  const fuzil = useMemo(() => {
    if (!fuzilM) return null;
    const r = cloneEsqueleto(fuzilM) as THREE.Group;      // malha com esqueleto: clone comum quebra a malha
    const t = fuzilM.userData.tamanho as THREE.Vector3;
    r.scale.setScalar(1.05 / Math.max(t.x, t.y, t.z));
    const ARCO = ['#ff0000', '#ff9900', '#ffee00', '#33dd33', '#00ccff', '#3355ff', '#aa33ff', '#ff33aa', '#ffffff'];
    r.traverse((o: any) => { if (o.isMesh) { o.frustumCulled = false; const i = Number((o.name.match(/_(\d+)$/) ?? [0, 0])[1]); o.material = new THREE.MeshStandardMaterial({color: eventos.arco ? ARCO[i] : (MADEIRA.includes(i) ? '#8a5428' : '#2e2c2a'), roughness: MADEIRA.includes(i) ? 0.6 : 0.35, metalness: MADEIRA.includes(i) ? 0 : 0.6}); } });
    const g = new THREE.Group(); g.add(r);
    return g;
  }, [fuzilM]);
  // gado: algumas vacas (só na fazenda)
  const vacas = useMemo(() => {
    if (!vacaM) return null;
    const g = new THREE.Group();
    const t = vacaM.userData.tamanho as THREE.Vector3;
    [[-1.9, -2.6, 0.6], [2.0, -3.4, -0.9], [-3.6, -6, 1.9], [3.4, -7.5, 2.6], [0.4, -9.5, -0.4]].forEach(([x, z, a], i) => {
      const v = vacaM.clone(true); const s = 1.9 / Math.max(t.x, t.z); v.scale.setScalar(s);
      v.position.set(x, (t.y * s) / 2, z); v.rotation.y = a; v.userData.i = i; g.add(v);
    });
    return g;
  }, [vacaM]);
  const panfletoTex = useMemo(() => papelTex(['A GUERRA', 'ACABOU', '1945']), []);
  const ordemTex = useMemo(() => papelTex(['ORDEM', 'PODE', 'PARAR'], '#fbf7ea', '#1a1a1a', '#c8231c'), []);

  // ---- estado por fase ----------------------------------------------------------------------------------------------
  const baloes: Balao[] = [];
  let cam: [number, number, number] = [0, 1.4, 5], alvo: [number, number, number] = [0, 1.1, 0];
  let fov = 40;
  let oPos: [number, number, number] = [0, 0, 0], oRot = 0, oPose: Pose = {};
  let cPos: [number, number, number] = [0, 0, 0], cRot = 0, cPose: Pose = {};
  let fz: null | {p: [number, number, number]; r: [number, number, number]} = null;    // fuzil solto no mundo
  let rif: null | {p: [number, number, number]; r: [number, number, number]} = null;   // fuzil nas mãos (coordenadas do corpo do Onoda)
  const RIF_MIRA = {p: [-0.1, 0.5, 0.32] as [number, number, number], r: [0, -Math.PI / 2, 0] as [number, number, number]};
  const RIF_PORTA = {p: [0, 0.45, 0.3] as [number, number, number], r: [0, 0, 0.75] as [number, number, number]};
  let papel: null | {p: [number, number, number]; r: [number, number, number]; s: number; rasga: number; tex: THREE.Texture} = null;
  let chuvaPapel = 0;
  let marcas = 0, ano = 0;
  let livros = false, livrosMao = false;
  const MIRA: Pose = {'RightArm': [-1.3, 0.55, -0.15], 'RightForeArm': [0, -0.9, 0], 'LeftArm': [-1.35, -0.25, 0.2], 'LeftForeArm': [0, 0.2, 0], 'Head': [0.05, 0.25, 0]};
  const PORTA: Pose = {'RightArm': [-0.6, 0.2, -0.9], 'RightForeArm': [-0.2, -1.3, 0], 'LeftArm': [-0.8, -0.3, 0.7], 'LeftForeArm': [0, 1.2, 0]};
  const passo = (vel: number, amp = 0.45): Pose => {
    const s = Math.sin(T * vel);
    return {'LeftUpLeg': [s * amp, 0, 0], 'RightUpLeg': [-s * amp, 0, 0], 'LeftLeg ': [Math.max(0, -s) * amp * 0.9, 0, 0], 'RightLeg ': [Math.max(0, s) * amp * 0.9, 0, 0]};
  };
  const balanco = Math.sin(T * 1.7) * 0.012;           // câmera na mão (leve)

  if (fase === 'selva') {
    // gancho: a câmera atravessa as moitas e chega no Onoda apontando o fuzil (de 3/4, nunca na cara de quem assiste)
    const loop = !!eventos.loop;
    const z0 = loop ? 10.5 : 7.6, z1 = loop ? 7.6 : 4.6;
    const kk = interpolate(f, [0, dur], [0, 1], {...cl, easing: loop ? Easing.in(Easing.quad) : Easing.out(Easing.cubic)});
    const z = z0 + (z1 - z0) * kk;
    cam = [0.45 + balanco * 8, 1.15 + balanco * 3, z]; alvo = [0.05, 1.35, 0];
    oRot = 0.6; rif = RIF_MIRA; oPose = {...MIRA, 'Spine': [0.12, 0, 0], 'LeftUpLeg': [-0.35, 0, 0.05], 'LeftLeg ': [0.55, 0, 0], 'RightUpLeg': [0.15, 0, -0.05]};
    if (!loop && eventos.b1 !== undefined) baloes.push({txt: '29 ANOS', f0: e('b1', 30), w: V(-0.7, 2.1, 0), cor: 'v', tam: 1.55});
  } else if (fase === 'patrulha') {
    // ele anda pela selva (da esquerda pra direita), câmera de lado acompanhando; palmeiras passam na frente
    const x = -1.5 + T * 0.85, zp = -1.0 + T * 0.75;
    oPos = [x, 0, zp]; oRot = 0.8;
    oPose = {...PORTA, ...passo(9.5), 'Head': [0, -0.2, 0]}; rif = RIF_PORTA;
    cam = [x + 0.7 + balanco * 6, 1.15, zp + 5.6]; alvo = [x + 0.1, 0.9, zp];
    baloes.push({txt: 'FILIPINAS', f0: e('b1', 25), w: V(x, 2.15, zp), cor: 'a', tam: 1.35});
  } else if (fase === 'panfleto') {
    // panfletos caindo entre as palmeiras; ele olha pra cima, pega um no b1 e rasga no b2
    const fP = e('b1', 18), fR = e('b2', 38);
    chuvaPapel = 1;
    oRot = 0.25;
    const pega = interpolate(f, [fP - 6, fP], [0, 1], {...cl, easing: Easing.out(Easing.quad)});
    const rasga = interpolate(f, [fR, fR + 8], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
    fz = {p: [0.75, 0.42, -0.3], r: [0.1, 0.3, 1.25]};    // fuzil encostado na palmeira
    oPose = {
      'Head': [-0.55 * (1 - pega) + 0.15 * pega, 0, 0],
      'LeftArm': [-1.6 * pega - 0.2, -0.3 * pega, 0.6 - 0.5 * pega], 'LeftForeArm': [0, 0.9 * pega, 0],
      'RightArm': [-1.4 * pega - 0.1, 0.3 * pega, -0.6 + 0.5 * pega], 'RightForeArm': [0, -0.9 * pega, 0],
    };
    // o panfleto que ele pega: desce até as mãos e fica na frente do peito; rasga em dois
    const yP = interpolate(f, [0, fP], [3.2, 0.5], {...cl, easing: Easing.in(Easing.quad)});
    papel = {p: [0.05 + Math.sin(f * 0.25) * 0.15 * (1 - pega), yP, 0.55], r: [-0.1 + Math.sin(f * 0.3) * 0.5 * (1 - pega), 0.25, Math.sin(f * 0.2) * 0.4 * (1 - pega)], s: 0.42, rasga, tex: panfletoTex};
    const zc = interpolate(f, [0, fP, dur], [5.4, 4.5, 4.1], suave);
    cam = [0.5 + balanco * 5, interpolate(f, [0, fP], [1.35, 1.15], suave), zc]; alvo = [0.05, interpolate(f, [0, fP], [1.35, 1.05], suave), 0];
    baloes.push({txt: 'TRUQUE!', f0: fR + 1, w: V(-0.55, 1.9, 0.2), cor: 'v', tam: 1.6});
  } else if (fase === 'marcas') {
    // o tronco com os risquinhos: 29 anos de dias contados; o ano corre na placa
    marcas = interpolate(f, [0, dur], [0.15, 1], cl);
    ano = Math.round(interpolate(f, [0, dur * 0.85], [1945, 1974], cl));
    fz = {p: [1.2, 0.42, 0.0], r: [0.1, 0.4, 1.25]};
    oPos = [0.6, 0, 0.55]; oRot = -0.9;
    oPose = {'RightArm': [-1.25, -0.25, -0.2], 'RightForeArm': [0, -0.6 + Math.sin(T * 18) * 0.25, 0], 'LeftArm': [-0.1, 0, 0.9], 'Head': [0.1, -0.2, 0]};
    cam = [0.1 + k * 0.2, 1.25, 7.2 - k * 0.6]; alvo = [0.15, 1.1, 0];
    baloes.push({txt: String(ano), f0: 2, w: V(-0.25, 2.25, 0.6), cor: 'a', tam: 1.6});
  } else if (fase === 'livraria') {
    livros = true;
    cPos = [0.55, 0, 0.5]; cRot = -0.25;
    cPose = {'LeftArm': [-0.9, 0, 0.75], 'LeftForeArm': [0, 1.1, 0], 'RightArm': [-0.5, 0, -1.0], 'Head': [0.08, 0.15 * Math.sin(T * 1.3), 0]};
    cam = [0.1, 1.3, 5.2 - k * 0.8]; alvo = [0.2, 1.0, 0];
    baloes.push({txt: 'O CHEFE', f0: e('b1', 20), w: V(1.25, 1.95, 0.5), cor: 'a', tam: 1.4});
  } else if (fase === 'chefe') {
    // o chefe livreiro atravessa a selva vindo na direção da câmera: livros debaixo do braço, a ordem na mão
    livrosMao = true;
    const z = 2.0 - T * 1.0;
    cPos = [0, 0, z]; cRot = 0;
    cPose = {...passo(8.5, 0.4), 'LeftArm': [-0.15, 0.1, 0.9], 'LeftForeArm': [0, 1.2, 0], 'RightArm': [-1.2, 0.2, -0.5], 'RightForeArm': [0, -0.4, 0]};
    papel = {p: [-0.36, 0.72, z + 0.36], r: [-0.25, 0, 0], s: 0.3, rasga: 0, tex: ordemTex};
    cam = [0.35 + balanco * 6, 1.15, z + 4.6]; alvo = [0, 0.95, z];
    baloes.push({txt: 'LIVREIRO', f0: e('b1', 12), f1: e('b2', 40) - 1, w: V(0.75, 1.95, z), cor: 'a', tam: 1.35});
    baloes.push({txt: '1974', f0: e('b2', 40), w: V(0.75, 1.95, z), cor: 'v', tam: 1.6});
  } else if (fase === 'encontro') {
    // o chefe mostra a ordem; no b1 o Onoda bate continência e o fuzil cai
    const fC = e('b1', 14);
    const ct = interpolate(f, [fC, fC + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    cPos = [-0.55, 0, 0]; cRot = 0.95;
    cPose = {'RightArm': [-1.45, 0.3, -0.3], 'RightForeArm': [0, -0.3, 0], 'LeftArm': [-0.1, 0, 0.9]};
    papel = {p: [-0.12, 0.6, 0.36], r: [0, 0.75, 0], s: 0.34, rasga: 0, tex: ordemTex};
    oPos = [0.6, 0, 0]; oRot = -0.95;
    oPose = {'RightArm': [-1.0 * ct - 0.1, -0.6 * ct, -0.4 - 0.4 * ct], 'RightForeArm': [0, -2.1 * ct, 0], 'LeftArm': [-0.1, 0, 0.9], 'Head': [0.05, 0, 0]};
    const cai = interpolate(f, [fC, fC + 10], [0, 1], {...cl, easing: Easing.in(Easing.quad)});
    if (f < fC) rif = RIF_PORTA; else fz = {p: [0.85 + cai * 0.35, 0.5 - cai * 0.44, 0.35], r: [0, 0.4, 0.75 - cai * 0.75]};
    cam = [0.05, 1.1, 6.9 - k * 0.5]; alvo = [0.05, 1.2, 0];
    baloes.push({txt: 'PODE PARAR', f0: fC + 1, w: V(-0.45, 1.55, 0.3), cor: 'g', tam: 1.3});
  } else if (fazenda) {
    // pasto do Mato Grosso do Sul: o Onoda fazendeiro na cerca, gado pastando; no b1 dá de ombros
    const fO = e('b1', 30);
    const om = interpolate(f, [fO, fO + 6], [0, 1], {...cl, easing: Easing.out(Easing.back(2))});
    oPos = [0, 0, 0.3]; oRot = 0.15;
    oPose = {'LeftArm': [-0.2 - 0.3 * om, 0.2, 1.0 - 0.75 * om], 'LeftForeArm': [0, 1.2 * om, 0], 'RightArm': [-0.2 - 0.3 * om, -0.2, -1.0 + 0.75 * om], 'RightForeArm': [0, -1.2 * om, 0], 'Head': [0.05, 0, 0.2 * om]};
    cam = [0.9 - k * 0.3, 1.35, 6.2 - k * 0.9]; alvo = [-0.2, 0.9, -2];
    baloes.push({txt: '29 ANOS?', f0: fO + 1, w: V(0.85, 2.0, 0.3), cor: 'a', tam: 1.4});
  } else if (fase === 'fuzil') {
    fz = {p: [0, 1, 3], r: [0, 0, 0]}; cam = [0, 1.15, 4.3]; alvo = [0, 1, 3];
  } else if (fase === 'teste') {
    const q = (n: string, d = 0) => (eventos[n] ?? d) / 100;
    oRot = q('rot'); rif = {p: [q('px', -12), q('py', 74), q('pz', 22)], r: [q('rx'), q('ry', -157), q('rz')]};
    oPose = {'RightArm': [q('ax'), q('ay'), q('az')], 'RightForeArm': [q('bx'), q('by'), q('bz')], 'LeftArm': [q('cx'), q('cy'), q('cz')], 'LeftForeArm': [q('dx'), q('dy'), q('dz')]};
    cam = [q('kx', 150), q('ky', 130), q('kz', 300)]; alvo = [0, 1.0, 0];
  }

  if (onoda && temOnoda) posar(onoda, oPose);
  if (chefe && temChefe) posar(chefe, cPose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(fov, width / height, 0.05, 600);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && (!temOnoda || !!onoda) && (!temChefe || !!chefe) && (livraria || !!palm) && (livraria || fazenda || !!plantas) && (!fazenda || !!vacas);
  const chaoTex = fazenda ? rep(tex.grass_path_2_diff, 18, 18) : rep(tex.brown_mud_02_diff, 22, 22);
  const corNevoa = fazenda ? '#cfe3f2' : livraria ? '#2a1d14' : '#7f9c6c';

  return (
    <div style={{position: 'absolute', inset: 0, background: fazenda ? 'linear-gradient(180deg,#6fb6ec 0%,#cfe3f2 70%)' : livraria ? '#2a1d14' : 'linear-gradient(180deg,#a9c98f 0%,#7f9c6c 70%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={livraria ? 0.35 : 0.8} />
        {!fazenda && <fog attach="fog" args={[corNevoa, livraria ? 6 : 9, livraria ? 18 : 34]} />}
        <hemisphereLight args={[livraria ? '#ffd9a8' : '#fff8e6', livraria ? '#3a2a1c' : '#4b5a32', livraria ? 1.0 : 1.4]} />
        <directionalLight position={[4, 9, 5]} intensity={livraria ? 1.4 : 2.3} color={livraria ? '#ffcf96' : '#fff4d6'} />
        {!livraria && <mesh rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[200, 200]} /><meshStandardMaterial map={chaoTex} color={fazenda ? '#c9d88a' : '#8a7a5a'} roughness={1} /></mesh>}
        {!fazenda && !livraria && selva && <primitive object={selva.g} />}
        {fase === 'selva' && moitas && <primitive object={moitas} />}
        {fazenda && selvaF && <primitive object={selvaF} />}
        {fazenda && (
          <group>
            {/* cerca de madeira atrás dele */}
            {Array.from({length: 9}, (_, i) => <mesh key={i} position={[-4 + i, 0.55, -0.6]}><boxGeometry args={[0.12, 1.1, 0.12]} /><meshStandardMaterial color="#7a5a3a" roughness={0.9} /></mesh>)}
            {[0.45, 0.85].map((y) => <mesh key={y} position={[0, y, -0.6]}><boxGeometry args={[8.2, 0.09, 0.06]} /><meshStandardMaterial color="#8a6a48" roughness={0.9} /></mesh>)}
            {vacas && <primitive object={vacas} />}
          </group>
        )}
        {fase === 'marcas' && (
          <group position={[-0.25, 0, -0.2]}>
            <mesh position={[0, 2.5, 0]}><cylinderGeometry args={[0.4, 0.5, 5, 18]} /><meshStandardMaterial color="#6b4a2e" roughness={1} /></mesh>
            {Array.from({length: 120}, (_, i) => {
              if (i / 120 > marcas) return null;
              const grupo = Math.floor(i / 5), dentro = i % 5;
              const col = grupo % 6, lin = Math.floor(grupo / 6);
              const a = -0.7 + col * 0.24, y = 1.75 - lin * 0.17;
              const diag = dentro === 4;
              return <mesh key={i} position={[Math.sin(a) * 0.5, y, Math.cos(a) * 0.5]} rotation={[0, a, diag ? 1.1 : 0]}><boxGeometry args={[0.025, diag ? 0.2 : 0.13, 0.02]} /><meshStandardMaterial color="#f1e2c4" emissive="#f1e2c4" emissiveIntensity={0.15} /></mesh>;
            })}
            {/* risquinhos girados pra frente (de frente pra câmera) */}
          </group>
        )}
        {livraria && (
          <group>
            {/* parede e estantes cheias de livros, balcão com pilhas */}
            <mesh position={[0, 2, -1.6]}><boxGeometry args={[8, 4, 0.1]} /><meshStandardMaterial color="#5a3d26" roughness={0.9} /></mesh>
            {[0.5, 1.15, 1.8, 2.45].map((y, li) => (
              <group key={y}>
                <mesh position={[0, y - 0.04, -1.38]}><boxGeometry args={[6, 0.06, 0.4]} /><meshStandardMaterial color="#7a5232" /></mesh>
                {Array.from({length: 34}, (_, i) => {
                  const hh = 0.42 + random(`l${li}${i}`) * 0.18;
                  const cores = ['#a8322a', '#2f5d8a', '#e0b84a', '#3f7a4a', '#7b3f8a', '#d9d2c0', '#c0602a'];
                  return <mesh key={i} position={[-2.9 + i * 0.172, y + hh / 2, -1.36]}><boxGeometry args={[0.15, hh, 0.32]} /><meshStandardMaterial color={cores[Math.floor(random(`c${li}${i}`) * cores.length)]} roughness={0.7} /></mesh>;
                })}
              </group>
            ))}
            <mesh position={[-0.85, 0.35, 0.3]}><boxGeometry args={[1.6, 0.7, 0.7]} /><meshStandardMaterial color="#6e4a2c" roughness={0.8} /></mesh>
            {[[-1.25, 0.32], [-0.5, 0.28]].map(([x, z], i) => Array.from({length: 6}, (_, j) => <mesh key={`${i}${j}`} position={[x, 0.74 + j * 0.075, z]} rotation={[0, (random(`r${i}${j}`) - 0.5) * 0.3, 0]}><boxGeometry args={[0.5, 0.07, 0.36]} /><meshStandardMaterial color={['#a8322a', '#2f5d8a', '#e0b84a', '#3f7a4a', '#d9d2c0', '#7b3f8a'][j]} /></mesh>))}
            <pointLight position={[0, 3, 1.5]} intensity={6} color="#ffcf8a" distance={8} />
          </group>
        )}
        {onoda && temOnoda && (
          <group position={oPos} rotation={[0, oRot, 0]}>
            <group position={[0, onoda.alt / 2, 0]}><primitive object={onoda.cena} /></group>
            {fuzil && rif && <group position={rif.p} rotation={rif.r} scale={eventos.fs ? eventos.fs / 100 : 1.25}><primitive object={fuzil} /></group>}
          </group>
        )}
        {chefe && temChefe && (
          <group position={cPos} rotation={[0, cRot, 0]}>
            <group position={[0, chefe.alt / 2, livraria ? -0.2 : 0]}><primitive object={chefe.cena} /></group>
            {livrosMao && Array.from({length: 4}, (_, j) => <mesh key={j} position={[0.4, 0.5 + j * 0.07, 0.08]} rotation={[0, 0.2 * j, 0.05]}><boxGeometry args={[0.32, 0.07, 0.24]} /><meshStandardMaterial color={['#a8322a', '#2f5d8a', '#e0b84a', '#3f7a4a'][j]} /></mesh>)}
          </group>
        )}
        {fuzil && fz && !rif && <group position={fz.p} rotation={fz.r} scale={1.25}><primitive object={fuzil} /></group>}
        {papel && (() => {
          const {p, r, s, rasga, tex: tx} = papel;
          if (rasga <= 0) return <mesh position={p} rotation={r} scale={s}><planeGeometry args={[0.75, 1.0]} /><meshStandardMaterial map={tx} side={THREE.DoubleSide} roughness={0.8} /></mesh>;
          // rasgado: duas metades se afastando e girando
          return [-1, 1].map((sd) => {
            const m = new THREE.Mesh(new THREE.PlaneGeometry(0.375, 1.0), new THREE.MeshStandardMaterial({map: tx.clone(), side: THREE.DoubleSide}));
            const t2 = (m.material as THREE.MeshStandardMaterial).map!; t2.needsUpdate = true; t2.repeat.set(0.5, 1); t2.offset.set(sd < 0 ? 0 : 0.5, 0);
            return <primitive key={sd} object={m} position={[p[0] + sd * (0.1 + rasga * 0.45) * s, p[1] - rasga * 0.35 * s, p[2]]} rotation={[r[0], r[1], r[2] + sd * rasga * 0.9]} scale={s} />;
          });
        })()}
        {chuvaPapel > 0 && Array.from({length: 26}, (_, i) => {
          const x0 = (random(`px${i}`) - 0.5) * 7, z0 = -3 + random(`pz${i}`) * 4.5;
          const vel = 0.6 + random(`pv${i}`) * 0.5;
          const y = 6.5 - ((T * vel + random(`py${i}`) * 6) % 6.8);
          return <mesh key={i} position={[x0 + Math.sin(T * 2 + i) * 0.3, y, z0]} rotation={[T * 2.2 + i, T * 1.3 + i * 0.5, Math.sin(T * 3 + i) * 0.8]}><planeGeometry args={[0.24, 0.32]} /><meshStandardMaterial map={panfletoTex} side={THREE.DoubleSide} /></mesh>;
        })}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
