// TRAÇO DE DESENHO: cor chapada + contorno escuro tirado de 3 mapas (dono do objeto, direção da superfície e distância)
import * as THREE from 'three';
export const TINTA = new THREE.Color('#2a1a17');
let idN = 1;
export function cor(hex, o = {}) {                        // material chapado de 2 tons
  const m = new THREE.MeshToonMaterial({color: hex, gradientMap: degrau(), ...o});
  return m;
}
let _g; function degrau() {
  if (!_g) { _g = new THREE.DataTexture(new Uint8Array([205, 205, 255, 255]), 4, 1, THREE.RedFormat); _g.minFilter = _g.magFilter = THREE.NearestFilter; _g.needsUpdate = true; }
  return _g;
}
export function numerar(raiz) {                           // cada peça tem o seu número: o contorno nasce onde o número muda
  raiz.traverse(o => { if (o.isMesh && !o.userData.id) { let p = o; while (p && !p.userData.junto) p = p.parent; o.userData.id = p ? (p.userData.junto === true ? (p.userData.junto = idN++) : p.userData.junto) : idN++; } });
}
export class Desenho {
  constructor(r, w, h, ss) {
    this.r = r; this.w = w * ss | 0; this.h = h * ss | 0; this.ss = ss;
    const T = (o = {}) => new THREE.WebGLRenderTarget(this.w, this.h, {type: THREE.UnsignedByteType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, ...o});
    this.cor = T({samples: 0, type: THREE.HalfFloatType}); this.guia = T({minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter});
    this.guia.depthTexture = new THREE.DepthTexture(this.w, this.h); this.ids = T({minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter});
    this.alta = T(); this.cam2 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    this.mat = new THREE.ShaderMaterial({
      uniforms: {tc: {value: this.cor.texture}, tn: {value: this.guia.texture}, tz: {value: this.guia.depthTexture}, ti: {value: this.ids.texture},
        px: {value: new THREE.Vector2(1 / this.w, 1 / this.h)}, near: {value: .1}, far: {value: 50}, esp: {value: 2.5 * ss}, tinta: {value: TINTA}},
      vertexShader: 'varying vec2 u; void main(){u=uv; gl_Position=vec4(position.xy,0.,1.);}',
      fragmentShader: `varying vec2 u; uniform sampler2D tc,tn,tz,ti; uniform vec2 px; uniform float near,far,esp; uniform vec3 tinta;
      float Z(vec2 p){float d=texture2D(tz,p).x*2.-1.; return 2.*near*far/(far+near-d*(far-near));}
      void main(){ vec3 c=texture2D(tc,u).rgb; float z=Z(u); float k=clamp(3.4/z,.55,1.35); vec2 e=px*esp*k;
        float bi=0.,bn=0.; vec3 n=texture2D(tn,u).xyz*2.-1.; vec3 i0=texture2D(ti,u).xyz; float lz=0.;
        for(int a=0;a<8;a++){ float t=float(a)*.7853982; vec2 q=u+vec2(cos(t),sin(t))*e;
          vec3 ii=texture2D(ti,q).xyz; if(distance(ii,i0)>.004) bi=1.;
          vec3 m=texture2D(tn,u+vec2(cos(t),sin(t))*e*.62).xyz*2.-1.; bn=max(bn,1.-dot(normalize(n),normalize(m)));
          lz=max(lz,abs(Z(q)-z)/z); }
        float liso=texture2D(ti,u).a;                       // 1 = peça de quina (mesa); 0 = pelo e pano, sem risco por dentro
        float t=max(bi,max(smoothstep(.22,.5,bn)*.95*step(.5,liso),smoothstep(.10,.16,lz)*step(.5,liso)));
        c=mix(c,tinta,t); gl_FragColor=vec4(pow(c,vec3(1./2.2)),1.); }`});
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat); this.cena2 = new THREE.Scene(); this.cena2.add(this.quad);
    this.copia = new THREE.ShaderMaterial({uniforms: {t: {value: this.alta.texture}}, vertexShader: this.mat.vertexShader, fragmentShader: 'varying vec2 u; uniform sampler2D t; void main(){gl_FragColor=texture2D(t,u);}'});
    this.normal = new THREE.MeshNormalMaterial({side: THREE.DoubleSide});
    this.idm = new Map();
  }
  mId(o) {
    const k = o.userData.id; if (!this.idm.has(k)) {
      const m = new THREE.ShaderMaterial({side: THREE.DoubleSide, uniforms: {c: {value: new THREE.Vector4((k * 73 % 251 + 2) / 255, (k * 151 % 241 + 5) / 255, (k * 37 % 239 + 7) / 255, o.userData.macio ? 0 : 1)}},
        vertexShader: `#include <common>\n#include <skinning_pars_vertex>\nvoid main(){\n#include <skinbase_vertex>\n#include <begin_vertex>\n#include <skinning_vertex>\n#include <project_vertex>\n}`,
        fragmentShader: 'uniform vec4 c; void main(){gl_FragColor=c;}'});
      this.idm.set(k, m);
    } return this.idm.get(k);
  }
  desenhar(cena, cam) {
    const r = this.r, troca = [];
    r.shadowMap.autoUpdate = true; r.setRenderTarget(this.cor); r.render(cena, cam); r.shadowMap.autoUpdate = false;
    const fundo = cena.background; cena.background = null; const cc = r.getClearColor(new THREE.Color()), ca = r.getClearAlpha();
    const some = []; cena.traverse(o => { if (o.isMesh && o.userData.semTraco && o.visible) { o.visible = false; some.push(o); } });
    cena.overrideMaterial = this.normal; r.setClearColor(0x8080ff, 1); r.setRenderTarget(this.guia); r.render(cena, cam); cena.overrideMaterial = null;
    cena.traverse(o => { if (o.isMesh) { troca.push([o, o.material]); o.material = this.mId(o); } });
    r.setClearColor(0, 1); r.setRenderTarget(this.ids); r.render(cena, cam);
    troca.forEach(([o, m]) => o.material = m); some.forEach(o => o.visible = true); cena.background = fundo; r.setClearColor(cc, ca);
    this.mat.uniforms.near.value = cam.near; this.mat.uniforms.far.value = cam.far;
    this.quad.material = this.mat; r.setRenderTarget(this.alta); r.render(this.cena2, this.cam2); this.quad.material = this.copia; r.setRenderTarget(null); r.render(this.cena2, this.cam2);
    if (this.frente) { r.autoClear = false; r.clearDepth(); r.render(this.frente, cam); r.autoClear = true; }          // quadrinho por cima de tudo, sem risco
  }
}
