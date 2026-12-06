import {useEffect, useState} from 'react';
import * as THREE from 'three';
import {continueRender, delayRender, staticFile} from 'remotion';

// ASSINATURA DO CANAL no personagem 3D (dono 06/12, conselho aprovou): "VIITU SHORTS" na FRENTE do capacete/boné, letra preta com contorno AZUL (escolha do dono), em TODO 3D com o personagem.
// useAssinatura() desenha o nome (fonte Anton) numa textura; assinar() cola uma faixa curva na frente da cúpula do capacete.
export const NOME_CANAL = 'VIITU SHORTS';

export const useAssinatura = (cor = '#111111', contorno = '#2f8fff') => {
  const [tex, setTex] = useState<THREE.CanvasTexture | null>(null);
  const [h] = useState(() => delayRender('assinatura'));
  useEffect(() => {
    const desenhar = (fonte: string) => {
      const c = document.createElement('canvas');
      c.width = 1024; c.height = 160;
      const g = c.getContext('2d')!;
      g.font = `120px ${fonte}`;
      g.textAlign = 'center'; g.textBaseline = 'middle';
      g.lineJoin = 'round'; g.lineWidth = 14; g.strokeStyle = contorno;
      g.strokeText(NOME_CANAL, 512, 84);
      g.fillStyle = cor; g.fillText(NOME_CANAL, 512, 84);
      const t = new THREE.CanvasTexture(c);
      t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
      setTex(t);
    };
    const ff = new FontFace('AntonAssinatura', `url(${staticFile('Anton-Regular.ttf')})`);
    ff.load().then((f) => { (document.fonts as unknown as {add: (x: FontFace) => void}).add(f); desenhar('AntonAssinatura'); })
      .catch(() => desenhar('Impact, sans-serif'));
  }, []);
  useEffect(() => { if (tex) { const t = setTimeout(() => continueRender(h), 50); return () => clearTimeout(t); } }, [tex]);
  return tex;
};

// faixa na frente de uma cúpula elipsoide (mesmo centro e raios da cúpula, um pouco por fora). Frente = +z do personagem.
// alto/baixo = ângulo a partir do topo (rad) onde a faixa começa/termina; largura = quanto da volta ela cobre (rad).
export const faixaCapacete = (tex: THREE.Texture, raios: THREE.Vector3, centro: THREE.Vector3, alto = 0.95, baixo = 1.42, largura = 2.1) => {
  const geo = new THREE.SphereGeometry(1, 48, 10, Math.PI / 2 - largura / 2, largura, alto, baixo - alto);
  const mat = new THREE.MeshStandardMaterial({map: tex, transparent: true, roughness: 0.5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2});
  const m = new THREE.Mesh(geo, mat);
  m.scale.copy(raios).multiplyScalar(1.012);
  m.position.copy(centro);
  m.renderOrder = 2;
  return m;
};
