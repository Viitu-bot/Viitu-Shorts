// Teste de desenho (dono 29/12): 10 s sem voz. Shiba sai do banho → encharca a sala → vira "cachorro-sushi".
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {TTFLoader} from 'three/addons/loaders/TTFLoader.js';
import {FontLoader} from 'three/addons/loaders/FontLoader.js';
import {TextGeometry} from 'three/addons/geometries/TextGeometry.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {Desenho, cor, numerar} from './traco.js';
const Q = new URLSearchParams(location.search), SS = +(Q.get('ss') || 2), W = 1080, H = 1920;
const r = new THREE.WebGLRenderer({antialias: false, preserveDrawingBuffer: true}); r.setSize(W, H); document.body.append(r.domElement);
r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.outputColorSpace = THREE.LinearSRGBColorSpace;
const des = new Desenho(r, W, H, SS), cena = new THREE.Scene(); cena.background = new THREE.Color('#bfe3f2');
const cam = new THREE.PerspectiveCamera(34, W / H, .1, 40);
const sol = new THREE.DirectionalLight('#fff6e6', 2.2); sol.position.set(3.2, 6, 3.5); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048);
Object.assign(sol.shadow.camera, {left: -4, right: 4, top: 4, bottom: -4, far: 14}); sol.shadow.radius = 3; sol.shadow.bias = -.0006; sol.shadow.normalBias = .02;
cena.add(sol, new THREE.AmbientLight('#ffffff', 1.55));
const CIMA = new THREE.Vector3(0, 1, 0), PI = Math.PI, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t;
const suave = (t, a, b) => { t = clamp((t - a) / (b - a)); return t * t * (3 - 2 * t); };
const pula = (t, a, d = .35) => { t = clamp((t - a) / d); return t <= 0 ? 0 : 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2; };      // entra passando do ponto e volta
let nPap = 0, sem = 7; const acaso = () => (sem = (sem * 16807) % 2147483647) / 2147483647;

// ---------- peças ----------
const grupo = (pai = cena) => { const g = new THREE.Group(); pai.add(g); return g; };
function caixa(pai, w, h, d, c, x, y, z, raio = .02, o = {}) {
  const m = new THREE.Mesh(raio ? new RoundedBoxGeometry(w, h, d, 3, Math.min(raio, w / 2.01, h / 2.01, d / 2.01)) : new THREE.BoxGeometry(w, h, d), cor(c, o));
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; pai.add(m); return m;
}
function tubo(pai, r1, r2, h, c, x, y, z, seg = 32, o = {}) { const m = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg, 1, o.aberto || false), cor(c, o.m || {})); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; pai.add(m); return m; }
function pintura(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.anisotropy = 8; t.colorSpace = THREE.SRGBColorSpace; return t; }
const lin = h => { const c = new THREE.Color(h); return c; };

const casa = grupo();
// laje de madeira na frente (casa aberta em corte)
caixa(casa, 5.3, .34, 4.7, '#c98f55', 0, -.2, 0, .02); caixa(casa, 5.36, .08, 4.76, '#a8713f', 0, -.40, 0, .02);
// tatames
const palha = v => pintura(512, 1024, (g, w, h) => { g.fillStyle = v; g.fillRect(0, 0, w, h); g.lineWidth = 2; for (let y = 6; y < h; y += 13) { g.strokeStyle = `rgba(110,125,60,${.13 + .1 * acaso()})`; g.beginPath(); g.moveTo(0, y); g.lineTo(w, y + (acaso() - .5) * 3); g.stroke(); } });
const T1 = palha('#d9dc9f'), T2 = palha('#cfd593');
[[-1.7, -1.2, 0], [0, -1.2, 1], [1.7, -1.2, 0], [-1.7, 1.15, 1], [0, 1.15, 0], [1.7, 1.15, 1]].forEach(([x, z, k]) => {
  const m = caixa(casa, 1.69, .06, 2.32, '#ffffff', x, .0, z, 0, {map: k ? T1 : T2}); m.castShadow = false;
  [-1, 1].forEach(s => { const b = caixa(casa, .1, .068, 2.31, '#4f7f63', x + s * .79, .002, z, 0); b.castShadow = false; });
});
// paredes
caixa(casa, 5.2, 3.1, .1, '#f7e6c4', 0, 1.55, -2.38, 0); caixa(casa, .1, 3.1, 4.6, '#efdcb4', -2.62, 1.55, 0, 0);
caixa(casa, 5.2, .16, .16, '#8c5a35', 0, 2.55, -2.3, .02); caixa(casa, .16, .16, 4.6, '#8c5a35', -2.55, 2.55, 0, .02);
[-2.55, 2.55].forEach(x => caixa(casa, .17, 3.1, .17, '#8c5a35', x, 1.55, -2.3, .02)); caixa(casa, 5.2, .16, .1, '#8c5a35', 0, .08, -2.31, .01);
// portas de papel (shoji)
const papel = pintura(512, 900, (g, w, h) => { g.fillStyle = '#fffaf0'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, 'rgba(255,226,160,.55)'); gr.addColorStop(.6, 'rgba(255,240,210,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
function shoji(x, z, w = 1.12, h = 2.3) {
  const g = grupo(casa); g.position.set(x, .16, z); g.userData.junto = true;
  const p = caixa(g, w - .06, h - .06, .02, '#ffffff', 0, h / 2, 0, 0, {map: papel}); p.castShadow = false; p.userData.papel = 1;
  const M = '#a9713f'; [-1, 1].forEach(s => caixa(g, .07, h, .06, M, s * (w / 2 - .035), h / 2, .01, .01)); [0, 1].forEach(k => caixa(g, w, .07, .06, M, 0, k ? h - .035 : .035, .01, .01));
  for (let k = 1; k < 6; k++) caixa(g, w - .1, .022, .03, M, 0, h * (.22 + .78 * k / 6), .015, 0); [-1, 1].forEach(s => caixa(g, .022, h * .78, .03, M, s * w / 6, h * .61, .015, 0));
  caixa(g, w - .12, h * .2, .03, '#d8a566', 0, h * .115, .012, 0); return g;
}
shoji(-.95, -2.28); shoji(.12, -2.24);
// nicho com quadro do monte
const quadro = pintura(360, 640, (g, w, h) => { g.fillStyle = '#fdf6e3'; g.fillRect(0, 0, w, h); g.fillStyle = '#e5604d'; g.beginPath(); g.arc(w * .62, h * .3, 62, 0, 7); g.fill(); g.fillStyle = '#6f9fc4'; g.beginPath(); g.moveTo(10, h * .72); g.lineTo(w * .45, h * .36); g.lineTo(w * .55, h * .36); g.lineTo(w - 10, h * .72); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(w * .36, h * .455); g.lineTo(w * .45, h * .36); g.lineTo(w * .55, h * .36); g.lineTo(w * .66, h * .455); g.lineTo(w * .57, h * .43); g.lineTo(w * .5, h * .475); g.lineTo(w * .43, h * .43); g.fill(); g.fillStyle = '#8fbf7f'; g.fillRect(10, h * .72, w - 20, 46); });
const q = grupo(casa); caixa(q, .72, 1.3, .03, '#ffffff', 1.55, 1.68, -2.3, 0, {map: quadro}); caixa(q, .84, .06, .06, '#5e3b26', 1.55, 2.34, -2.29, .02); caixa(q, .84, .06, .06, '#5e3b26', 1.55, 1.02, -2.29, .02);
// cômoda, vaso, livros, luminária
const mov = grupo(casa); mov.position.set(1.72, 0, -1.98); caixa(mov, 1.15, .52, .46, '#b9774a', 0, .29, 0, .03); [-1, 1].forEach(s => { caixa(mov, .5, .36, .03, '#cf8d5b', s * .27, .3, .23, .02); tubo(mov, .025, .025, .05, '#4a2f20', s * .27, .3, .26).rotation.x = PI / 2; });
const vaso = tubo(mov, .1, .075, .24, '#4c8fa6', -.32, .67, 0); [0, 1, 2, 3, 4, 5, 6].forEach(k => { const a = k / 7 * PI * 2, f = new THREE.Mesh(new THREE.SphereGeometry(.12, 12, 8), cor(k % 2 ? '#6fae6a' : '#5a9b5c')); f.scale.set(.34, 1.5, .2); f.position.set(-.32 + Math.cos(a) * .1, .93, Math.sin(a) * .08); f.rotation.set(Math.sin(a) * .5, 0, -Math.cos(a) * .55); f.castShadow = true; mov.add(f); });
['#d9574a', '#f2c14e', '#5b8fb9'].forEach((c, k) => caixa(mov, .3 - k * .03, .055, .2, c, .28, .58 + k * .056, 0, .01).rotation.y = k * .16);
const lum = grupo(casa); lum.position.set(-2.12, .03, -1.75); caixa(lum, .4, .06, .4, '#5e3b26', 0, .03, 0, .01); caixa(lum, .34, .62, .34, '#fff2c9', 0, .38, 0, .02); [-1, 1].forEach(a => [-1, 1].forEach(b => caixa(lum, .035, .7, .035, '#5e3b26', a * .18, .38, b * .18, .005))); caixa(lum, .4, .05, .4, '#5e3b26', 0, .72, 0, .01);
// mesa baixa, xícara, almofadas (boiam na enchente)
const mesa = grupo(casa); caixa(mesa, 1.0, .07, .68, '#b06f3e', 0, .3, 0, .03); [-1, 1].forEach(a => [-1, 1].forEach(b => caixa(mesa, .07, .28, .07, '#8c5a35', a * .4, .14, b * .25, .01)));
const xic = tubo(mesa, .055, .045, .1, '#e9f0ea', .2, .385, .05); const bule = grupo(mesa); bule.position.set(-.15, .335, 0); { const b = new THREE.Mesh(new THREE.SphereGeometry(.11, 24, 16), cor('#5f8d7a')); b.scale.y = .82; b.position.y = .085; b.castShadow = true; bule.add(b); tubo(bule, .02, .035, .13, '#5f8d7a', .13, .1, 0, 16).rotation.z = -.9; tubo(bule, .035, .05, .03, '#4c7565', 0, .175, 0); }
const alm = [['#e0705d', -1.35, .95], ['#5a88b8', 1.6, .45]].map(([c, x, z]) => { const m = caixa(casa, .62, .14, .62, c, x, .1, z, .068); m.userData.base = [x, .1, z]; const b = caixa(m, .06, .02, .06, '#fff3df', 0, .07, 0, .01); return m; });
// ofurô de madeira
const ofu = grupo(casa); { const M = '#d6a165'; for (let k = 0; k < 20; k++) { const a = k / 20 * PI * 2, t = caixa(ofu, .175, .5, .04, k % 2 ? M : '#c99257', Math.sin(a) * .5, .25, Math.cos(a) * .5, .012); t.rotation.y = a; }
  [.12, .4].forEach(y => { const a = new THREE.Mesh(new THREE.TorusGeometry(.525, .017, 10, 60), cor('#7d5a3a')); a.rotation.x = PI / 2; a.position.y = y; ofu.add(a); }); const ag = tubo(ofu, .47, .47, .02, '#9fdcf0', 0, .4, 0, 40); ag.castShadow = false; }
// patinho
const pato = grupo(casa); pato.scale.setScalar(.85); { const s = (r_, c, x, y, z, e = [1, 1, 1]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r_, 24, 16), cor(c)); m.position.set(x, y, z); m.scale.set(...e); m.castShadow = true; pato.add(m); return m; }; s(.12, '#ffd23f', 0, .07, 0, [1.25, .8, 1]); s(.082, '#ffd23f', .09, .2, 0); s(.035, '#f28b30', .175, .19, 0, [1.3, .5, 1.2]); s(.014, '#2a1a17', .14, .225, .055); s(.014, '#2a1a17', .14, .225, -.055); }
// água da enchente
const aguaT = pintura(1024, 1024, (g, w, h) => { g.fillStyle = '#9adcf2'; g.fillRect(0, 0, w, h); g.lineCap = 'round'; for (let k = 0; k < 90; k++) { g.strokeStyle = `rgba(255,255,255,${.35 + .4 * acaso()})`; g.lineWidth = 3 + 4 * acaso(); const x = acaso() * w, y = acaso() * h, l = 30 + 80 * acaso(); g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + l / 2, y - 10, x + l, y); g.stroke(); } });
aguaT.wrapS = aguaT.wrapT = THREE.RepeatWrapping;
const agua = new THREE.Mesh(new THREE.BoxGeometry(5.12, 1, 4.6), cor('#ffffff', {map: aguaT, transparent: true, opacity: .86})); agua.receiveShadow = true; casa.add(agua);
// gotas
const NG = 220, gotas = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 14, 10), cor('#c4ebfb'), NG); gotas.castShadow = false; gotas.frustumCulled = false; cena.add(gotas);
const G = [...Array(NG)].map(() => { const a = acaso() * PI * 2, v = 1.6 + 2.6 * acaso(); return {t0: -.15 + 3.0 * acaso(), v: [Math.cos(a) * v, 1.4 + 3.1 * acaso(), Math.sin(a) * v * .8], o: (acaso() - .5) * .5, s: .018 + .045 * acaso() ** 2, y: .35 + .3 * acaso()}; });

// ---------- shiba ----------
const pos = n => { const v = new THREE.Vector3(); ossos[n].getWorldPosition(v); return v; };
const carga = new GLTFLoader(), cao = grupo(); let mis, acoes = {}, ossos = {};
const g3 = await carga.loadAsync('/glb/shiba.glb'); {
  const tex = await new THREE.TextureLoader().loadAsync('/glb/chapada.png'); tex.flipY = false; tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  g3.scene.traverse(o => { if (o.isMesh) { o.material = cor('#ffffff', {map: tex, side: THREE.DoubleSide}); o.castShadow = o.receiveShadow = true; o.receiveShadow = false; o.frustumCulled = false; o.userData.macio = true; } if (o.isBone) ossos[o.name.replace(/_?jnt.*/, '').replace(/\..*/, '')] = o; });
  const cx = new THREE.Box3().setFromObject(g3.scene), t = cx.getSize(new THREE.Vector3()), e = 1.02 / Math.max(t.x, t.y, t.z); g3.scene.scale.multiplyScalar(e); cao.add(g3.scene);
  ['L', 'R'].forEach(k => { ossos[k + '_whisker_base'].scale.setScalar(.001); });
  g3.scene.updateMatrixWorld(true); const hd = ossos.head, hp = pos('head'), nz = pos('nose'); const fr = nz.clone().sub(hp).normalize();
  ['L', 'R'].forEach(k => { const e = pos(k + '_eye'), m = new THREE.Mesh(new THREE.SphereGeometry(.0255, 24, 18), cor('#2a1a17')), b = new THREE.Mesh(new THREE.SphereGeometry(.0078, 12, 10), new THREE.MeshBasicMaterial({color: '#ffffff'}));
    const lado = pos('L_eye').sub(pos('R_eye')).normalize().multiplyScalar(k === 'L' ? 1 : -1); e.addScaledVector(fr, .012).addScaledVector(lado, .006); m.position.copy(e); m.scale.set(1, 1.18, 1); b.position.copy(e).addScaledVector(fr, .0205).addScaledVector(CIMA, .012); m.userData.macio = b.userData.macio = true; g3.scene.parent.add(m, b); cao.updateMatrixWorld(true); hd.attach(m); hd.attach(b); });
  mis = new THREE.AnimationMixer(g3.scene); g3.animations.forEach(a => acoes[a.name.split('|')[1].replace('_0', '')] = mis.clipAction(a));
  window.info = {tam: t.toArray(), ossos: Object.keys(ossos), dur: g3.animations.map(a => [a.name, a.duration])};
}
function pose(nome, s) { for (const k in acoes) { const a = acoes[k]; a.enabled = k === nome; a.setEffectiveWeight(k === nome ? 1 : 0); if (k === nome) { a.play(); a.time = s % a.getClip().duration; } else a.stop(); } mis.update(0); }
function torcer(n, eixo, ang) { const o = ossos[n]; o.parent.getWorldQuaternion(qa); qb.setFromAxisAngle(eixo, ang); o.quaternion.premultiply(qa.clone().invert().multiply(qb).multiply(qa)); o.updateMatrixWorld(true); }   // gira um osso em volta de um eixo do mundo

// ---------- toalha-sushi ----------
const sushi = grupo(); { const a = tubo(sushi, .25, .25, .62, '#fffdf6', 0, 0, 0, 40); a.userData.macio = true;
  for (let k = 0; k < 170; k++) { const g = new THREE.Mesh(new THREE.SphereGeometry(.026, 8, 6), cor('#fffdf6')); const t = acaso() * PI * 2, y = (acaso() - .5) * .6; if (Math.abs(y - .02) < .1) continue; g.position.set(Math.cos(t) * .251, y, Math.sin(t) * .251); g.scale.set(.55, 1.2, .8); g.rotation.set(acaso() * 3, acaso() * 3, 0); sushi.add(g); }
  const almofada = (w, h, d, r_) => { const g = new THREE.BoxGeometry(w, h, d, 22, 30, 6), p = g.attributes.position, a = new THREE.Vector3(), b = new THREE.Vector3(), L = [w / 2 - r_, h / 2 - r_, d / 2 - r_]; for (let k = 0; k < p.count; k++) { a.fromBufferAttribute(p, k); b.set(clamp(a.x, -L[0], L[0]), clamp(a.y, -L[1], L[1]), clamp(a.z, -L[2], L[2])); a.sub(b).normalize().multiplyScalar(r_).add(b); p.setXYZ(k, a.x, a.y, a.z); } return g; };
  const dobra = g => { const p = g.attributes.position; for (let k = 0; k < p.count; k++) p.setZ(k, p.getZ(k) - 1.55 * p.getX(k) ** 2 - .25 * p.getY(k) ** 2); g.computeVertexNormals(); return g; };
  const sal = new THREE.Mesh(dobra(almofada(.37, .84, .11, .05)), cor('#ff8f5c')); sal.position.set(0, 0, .275); sal.castShadow = true; sal.userData.macio = true; sushi.add(sal);
  for (let k = -4; k <= 4; k++) { const g = new THREE.BoxGeometry(.27, .024, .012, 14, 1, 1); g.rotateZ(.35); g.translate(0, k * .088, .054); const l = new THREE.Mesh(dobra(g), cor('#ffd6bd')); l.userData.macio = true; l.position.copy(sal.position); sushi.add(l); }
  const alga = tubo(sushi, .36, .36, .16, '#2f5d46', 0, .02, .05, 40, {aberto: true, m: {side: THREE.DoubleSide}}); alga.scale.set(.775, 1, .85); alga.userData.macio = true; }
const taboa = grupo(casa); caixa(taboa, 1.5, .09, .82, '#d9a566', 0, .2, 0, .02); [-1, 1].forEach(s => caixa(taboa, .12, .16, .7, '#c08a4c', s * .5, .09, 0, .01)); { const g = new THREE.Mesh(new THREE.SphereGeometry(.09, 16, 12), cor('#9ccf6a')); g.scale.set(1.2, .7, 1); g.position.set(-.6, .28, .22); g.castShadow = true; taboa.add(g); [0, 1, 2, 3].forEach(k => { const f = new THREE.Mesh(new THREE.SphereGeometry(.09, 16, 10), cor('#ffb3b3')); f.scale.set(1, .16, .8); f.position.set(-.62 + k * .045, .27 + k * .012, -.2 + k * .02); f.rotation.z = .5; f.castShadow = true; taboa.add(f); }); }
const TOMBO = 1.08, hashi = grupo(); const [H1, H2] = [1, -1].map(k => { const g = grupo(hashi), c = grupo(g); c.rotation.z = TOMBO; c.rotation.x = k * .05; tubo(c, .042, .022, 2.8, '#d9483b', 0, 1.4, 0, 20); tubo(c, .0275, .0235, .3, '#fff3df', 0, .15, 0, 20); tubo(c, .046, .044, .1, '#ffc928', 0, 2.0, 0, 20); return g; });
// ---------- letreiro ----------
const fonte = new FontLoader().parse(await new TTFLoader().loadAsync('/fontes/LilitaOne.ttf'));
function letreiro(txt, tam) { const g = grupo(), ge = new TextGeometry(txt, {font: fonte, size: tam, depth: tam * .42, curveSegments: 6, bevelEnabled: true, bevelSize: tam * .03, bevelThickness: tam * .03, bevelSegments: 2}); ge.center(); const m = new THREE.Mesh(ge, [cor('#ffc928'), cor('#e08a12')]); m.castShadow = true; g.add(m); return g; }
const L1 = letreiro('CACHORRO', .185), L2 = letreiro('SUSHI', .27);
// ---------- quadrinho: por que ele guarda tanta água ----------
const painel = document.createElement('canvas'); painel.width = 900; painel.height = 760; const pc = painel.getContext('2d'), pt = new THREE.CanvasTexture(painel); pt.colorSpace = THREE.SRGBColorSpace;
const placa = new THREE.Mesh(new THREE.PlaneGeometry(1, 760 / 900), new THREE.MeshBasicMaterial({map: pt, transparent: true, depthTest: false, depthWrite: false, toneMapped: false})); placa.renderOrder = 9; placa.userData.semTraco = true; placa.frustumCulled = false;
function redondo(g, x, y, w, h, r_) { g.beginPath(); g.roundRect(x, y, w, h, r_); }
function pintarPainel(t) {
  const g = pc, w = 900, h = 760, T = '#2a1a17'; g.clearRect(0, 0, w, h); g.lineJoin = g.lineCap = 'round';
  redondo(g, 12, 12, w - 24, h - 24, 46); g.fillStyle = '#eaf7fb'; g.fill(); g.lineWidth = 12; g.strokeStyle = T; g.stroke(); g.save(); g.clip();
  g.fillStyle = '#f6b7a4'; g.fillRect(0, 600, w, 200); g.fillStyle = '#ef9f8b'; g.fillRect(0, 668, w, 200); g.lineWidth = 8; g.beginPath(); g.moveTo(0, 600); g.lineTo(w, 600); g.stroke();
  let s = 3; const rr = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 70; k++) { const x = 20 + k * 12.6, c = 120 + 60 * rr(), i = (rr() - .5) * 34; g.strokeStyle = T; g.lineWidth = 15; g.beginPath(); g.moveTo(x, 604); g.quadraticCurveTo(x + i, 604 - c / 2, x + i * 2.2, 604 - c); g.stroke(); g.strokeStyle = '#fff1d8'; g.lineWidth = 8; g.stroke(); }
  for (let k = 0; k < 13; k++) { const x = 40 + k * 68, b = 34 * Math.sin(k * 1.7); g.strokeStyle = T; g.lineWidth = 27; g.beginPath(); g.moveTo(x, 604); g.quadraticCurveTo(x + 30, 420, x + 74, 268 + b); g.stroke(); g.strokeStyle = '#f0a04b'; g.lineWidth = 16; g.stroke(); }
  for (let k = 0; k < 26; k++) { const n = clamp(t * 3.2 - k * .085), x = 60 + (k * 137 % 800), y = mix(230, 452 + (k * 53 % 120), n * n); if (n <= 0) continue; const R = 17 + k % 3 * 5; g.beginPath(); g.moveTo(x, y - R * 1.7); g.bezierCurveTo(x + R * 1.5, y - R * .1, x + R, y + R, x, y + R); g.bezierCurveTo(x - R, y + R, x - R * 1.5, y - R * .1, x, y - R * 1.7); g.fillStyle = '#5cc3ee'; g.fill(); g.lineWidth = 6; g.strokeStyle = T; g.stroke(); g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x - R * .35, y, R * .2, R * .34, .4, 0, 7); g.fill(); }
  g.restore(); redondo(g, 150, 58, 600, 116, 30); g.fillStyle = '#fffaf0'; g.fill(); g.lineWidth = 9; g.strokeStyle = T; g.stroke(); g.font = '84px Lilita'; g.textAlign = 'center'; g.lineWidth = 16; g.strokeText('pelo DUPLO', 450, 146); g.fillStyle = '#ffc928'; g.fillText('pelo DUPLO', 450, 146); pt.needsUpdate = true;
}
await new FontFace('Lilita', 'url(/fontes/LilitaOne.ttf)').load().then(f => document.fonts.add(f));
const frente = new THREE.Scene(); frente.add(placa); des.frente = frente; pt.colorSpace = THREE.NoColorSpace; cena.traverse(o => { if (o.userData.papel) o.userData.id = 900 + (++nPap); }); numerar(cena);

// ---------- os 3 planos ----------
const qa = new THREE.Quaternion(), qb = new THREE.Quaternion();
const m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(), v3 = new THREE.Vector3();
const C1 = 3.5, C2 = 6.3; window.TOTAL = 10;
function olhar(px, py, pz, ax, ay, az, f) { cam.position.set(px, py, pz); cam.up.set(0, 1, 0); cam.fov = f; cam.updateProjectionMatrix(); cam.lookAt(ax, ay, az); cam.updateMatrixWorld(); }
window.quadro = t => {
  const A = t < C1, B = !A && t < C2, C = t >= C2; sushi.visible = hashi.visible = taboa.visible = L1.visible = L2.visible = C; placa.visible = B; gotas.visible = !C; mesa.visible = !C; ofu.visible = !C; alm.forEach(a => a.visible = true);
  // nível da água sobe durante a sacudida
  const nv = A ? .30 * suave(t, .3, 3.2) : B ? .30 : 0; agua.visible = nv > .01; agua.scale.y = Math.max(nv, .01); agua.position.set(0, .03 + nv / 2, 0); aguaT.offset.set(t * .02, t * .035);
  const boia = (o, x, z, h, f, afunda = .06) => { const y = Math.max(h, .03 + nv - afunda) + (nv > h ? .014 * Math.sin(t * 3 + f) : 0); o.position.set(x, y, z); const k = nv > h ? .05 : 0; o.rotation.z = k * Math.sin(t * 2.3 + f); o.rotation.x = k * Math.cos(t * 1.9 + f); };
  boia(mesa, -1.25 + .1 * t, -.75, .03, 1, .1); boia(alm[0], -1.3 + (nv > .1 ? .06 * t : 0), 1.0, .1, 2, .0); boia(alm[1], 1.65 - (nv > .1 ? .05 * t : 0), .6, .1, 4, .0); ofu.position.set(1.02, .03, -1.0); ofu.rotation.y = .3;
  pato.visible = !C; const dp = clamp((t - 1.2) / 5); pato.position.set(mix(1.02, .42, dp), A && t < 1.2 ? .42 : Math.max(.03 + nv, .45 - (t - 1.2) * 1.5), mix(-1.0, .75, dp)); pato.rotation.set(.08 * Math.sin(t * 4), -1.5 + .25 * Math.sin(t * 1.3), .1 * Math.sin(t * 3));
  cao.traverse(o => { if (o.isMesh && o.material.map) o.material.color.set(C ? '#ffffff' : '#ead9cf'); });
  if (A) {                                                   // 1. SACODE: corpo torce 4,5 vezes por segundo e a sala enche
    pose('standing', 1 + t * .4); cao.position.set(.02, .03, .3); cao.rotation.y = PI / 2 - .62; cao.updateMatrixWorld(true);
    const f = suave(t, -.25, .15) * (1 - suave(t, 2.95, 3.3)), ex = pos('chest').sub(pos('pelvis')).normalize(), w = 2 * PI * 4.5;
    torcer('pelvis', ex, .20 * f * Math.sin(w * t - 1.5)); torcer('spine_2', ex, .30 * f * Math.sin(w * t - .8)); torcer('neck_base', ex, .42 * f * Math.sin(w * t)); torcer('head', ex, .40 * f * Math.sin(w * t + .3)); ['L', 'R'].forEach(k => torcer(k + '_ear_base', ex, .7 * f * Math.sin(w * t - 1.1))); torcer('tail_1', ex, .5 * f * Math.sin(w * t - 2.1));
    const tr = f * .007; olhar(.75 - .2 * t / C1 + tr * Math.sin(t * 61), 1.65 + tr * Math.sin(t * 47), 4.45 - .35 * suave(t, 0, C1), -.02, .62, 0, 34);
  } else if (B) {                                            // 2. POR QUE TANTA ÁGUA: ele senta na enchente e o quadrinho explica
    const u = t - C1; pose('sitting', 3 + u * .8); cao.position.set(.0, .03, .35); cao.rotation.y = .12; cao.updateMatrixWorld(true); torcer('head', new THREE.Vector3(0, 0, 1), .16 * Math.sin(u * 1.7));
    olhar(.2, 1.25 + .02 * u, 4.5 - .16 * u, .0, .98, 0, 34); pintarPainel(clamp((u - .35) / 2)); const e = .84 * pula(u, .25); placa.scale.setScalar(Math.max(e, .001)); placa.visible = u > .25;
    placa.position.set(.03, 1.5, 1.0); placa.quaternion.copy(cam.quaternion); placa.rotateZ(.03 * Math.sin(u * 2) - .02);
  } else {                                                   // 3. CACHORRO-SUSHI: a toalha enrola, o letreiro sobe e o hashi leva
    const u = t - C2, ent = pula(u, .0, .45), sobe = suave(u, 2.6, 3.7) * .15; pose('standing', 2 + u * .8); cao.position.set(-.02, .275 + sobe, .2); cao.rotation.y = PI / 2 - .3; taboa.position.set(0, 0, .2); taboa.rotation.y = -.12;
    cao.updateMatrixWorld(true); const a = pos('pelvis'), b = pos('chest'); const ex = b.clone().sub(a).normalize(); const olha = suave(u, 1.0, 1.35);
    torcer('neck_base', CIMA, -.35 * olha); torcer('head', CIMA, -.55 * olha); if (sobe > 0) ['L_shoulder', 'R_shoulder', 'L_hip', 'R_hip'].forEach((n, k) => torcer(n, new THREE.Vector3(0, 0, 1), .5 * suave(u, 2.6, 2.9) * Math.sin(u * 15 + k * 1.6)));
    sushi.position.copy(a).lerp(b, .46); sushi.position.y -= .03; const cz = new THREE.Vector3(0, 1, 0).addScaledVector(ex, -ex.y).normalize(), cx = new THREE.Vector3().crossVectors(ex, cz); sushi.quaternion.setFromRotationMatrix(m4.makeBasis(cx, ex, cz)); sushi.rotateY((1 - suave(u, 0, .6)) * 9); const infl = Math.max(.001, ent); sushi.scale.set(infl * .94, .84, infl * .98);
    const desce = suave(u, 1.75, 2.3), fecha = suave(u, 2.25, 2.5), y0 = mix(2.4, .0, desce); hashi.position.set(sushi.position.x + .04 - Math.sin(TOMBO) * y0, sushi.position.y - .03 + Math.cos(TOMBO) * y0, sushi.position.z); hashi.rotation.set(0, 0, 0); H1.position.z = mix(.42, .27, fecha); H2.position.z = -mix(.42, .27, fecha);
    const p1 = pula(u, .5, .32), p2 = pula(u, .68, .32); L1.scale.setScalar(Math.max(.001, p1)); L2.scale.setScalar(Math.max(.001, p2)); const empurra = suave(u, 2.75, 3.7) * .13; L1.position.set(-.02, 1.82 + empurra, -.35); L2.position.set(-.02, 1.51 + empurra, -.3); L1.rotation.set(-.04, .06, .025 * Math.sin(t * 2.1)); L2.rotation.set(-.04, .06, -.02 * Math.sin(t * 2.4));
    olhar(.42 - .1 * u, 1.5, 5.0 - .13 * u, .05, .86, .1, 34);
  }
  // ÁREA LIVRE (dono 29/12: "ficaria na parte onde não daria para ler… por conta da descrição, nome do canal"):
  // tudo que tem LETRA fica entre 130 e 1340 de altura e longe das bordas; abaixo de 960 os botões ocupam a direita (x > 930).
  window.aviso = ''; cam.updateMatrixWorld();
  for (const [n, o] of [['CACHORRO', L1], ['SUSHI', L2], ['quadrinho', placa]]) { if (!o.visible || o.scale.x < .9) continue; o.updateMatrixWorld(true); const b = new THREE.Box3().setFromObject(o), c = [Infinity, -Infinity, Infinity, -Infinity];
    for (let k = 0; k < 8; k++) { v3.set(k & 1 ? b.max.x : b.min.x, k & 2 ? b.max.y : b.min.y, k & 4 ? b.max.z : b.min.z).project(cam); const x = (v3.x + 1) * 540, y = (1 - v3.y) * 960; c[0] = Math.min(c[0], x); c[1] = Math.max(c[1], x); c[2] = Math.min(c[2], y); c[3] = Math.max(c[3], y); }
    if (c[2] < 110 || c[3] > 1340 || c[0] < 25 || c[1] > (c[3] > 960 ? 930 : 1055)) window.aviso += `${n} fora da área livre: x ${c[0] | 0}–${c[1] | 0}, y ${c[2] | 0}–${c[3] | 0}. `; }
  // gotas
  for (let k = 0; k < NG; k++) { const o = G[k], u = t - o.t0; let s = 0; if (u > 0 && A) { const x = .02 + o.o + o.v[0] * u, y = .03 + o.y + o.v[1] * u - 4.6 * u * u, z = .3 + o.v[2] * u; if (y > nv && Math.abs(x) < 3.2) s = o.s * clamp(u * 12); qq.setFromUnitVectors(CIMA, new THREE.Vector3(o.v[0], o.v[1] - 9.2 * u, o.v[2]).normalize()); m4.compose(v3.set(x, y, z), qq, new THREE.Vector3(s * .72, s * 1.45, s * .72)); } else if (B) { const u2 = (t * 1.6 + k * .137) % 1.3, w = k < 16; if (w) { s = .018; m4.compose(v3.set(-.16 + (k * .061 % .34), .62 - 1.9 * u2 * u2 * .5, .62 + (k * .043 % .2)), qq.identity(), new THREE.Vector3(s, s * 1.4, s)); if (.62 - .95 * u2 * u2 < nv) s = 0; } } if (!s) m4.makeScale(0, 0, 0); gotas.setMatrixAt(k, m4); }
  gotas.instanceMatrix.needsUpdate = true;
  cao.updateMatrixWorld(true); des.desenhar(cena, cam);
};
const sushiAng = +(Q.get('ang') || 0);
window.pronto = true;
