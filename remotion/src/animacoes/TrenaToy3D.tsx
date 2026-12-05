import React, {useMemo} from 'react';
import * as THREE from 'three';
import {interpolate, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {Ambiente, Camera, Liberar, useModelo, useTexturas} from './comum3d';
import {posar, usePersonagem} from './Personagem3D';
import {Cinema} from './Porco3D';
import {Baloes, Balao} from './Baloes';

// vd032 — A ponta (gancho) da trena é frouxa de propósito. Estilo BRINQUEDO + BALÕES.
// Fases: folga (corte lateral do gancho: a folga = a grossura da chapa) · casos (POR FORA na quina: o gancho agarra e abre; POR DENTRO na parede: o gancho recua)
//        zero (câmera sai e mostra a trena REAL — trena.glb "Tape Measure" by Exact, CC BY — e o ✓ do zero) · teste (debug).
// O corte lateral é um desenho do mecanismo (a chapa do gancho é exagerada pra caber na tela, como um diagrama), o personagem do canal reage em todas as fases.
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const suave = {...cl, easing: Easing.inOut(Easing.cubic)};
const VERM = '#ff3b30';
const ESC = 0.075;                                             // escala da trena real (só na fase zero)
const TH = 0.42;                                               // grossura da chapa do gancho = folga (corte lateral, exagerada)
const YB = -0.07;                                              // topo da base (a lâmina fica em cima)

const Caixa: React.FC<{p: [number, number, number]; s: [number, number, number]; c: string; op?: number; emis?: number}> = ({p, s, c, op = 1, emis = 0}) => (
  <mesh position={p}><boxGeometry args={s} /><meshStandardMaterial color={c} transparent={op < 1} opacity={op} depthWrite={op >= 1} roughness={0.85} emissive={c} emissiveIntensity={emis} /></mesh>
);

export const TrenaToy3D: React.FC<{fase: string; dur: number; eventos: Record<string, number>}> = ({fase, dur, eventos}) => {
  const f = useCurrentFrame();
  const {width, height, fps} = useVideoConfig();
  const {tex, pronto, h} = useTexturas(['ceu_nuvens_hdri']);
  const real = fase === 'zero' || (fase === 'teste' && !!eventos.real);
  const mod = useModelo(real ? 'trena.glb' : '');
  const pers = usePersonagem('pers_chibi.glb', 1.0, true, 'padrao');
  const e = (k: string, d: number) => eventos[k] ?? d;
  const k = interpolate(f, [0, dur], [0, 1], suave);
  const sh = Math.sin(f * 0.25);

  const trena = useMemo(() => {
    if (!mod) return null;
    const raiz = mod.clone(true) as THREE.Group;
    const pivo = new THREE.Group(); pivo.add(raiz); pivo.scale.setScalar(ESC); pivo.updateMatrixWorld(true);
    const caixa = new THREE.Box3().setFromObject(pivo);
    return {pivo, caixa};
  }, [mod]);

  // estado do mecanismo
  let gap = 0;                       // folga entre a ponta da lâmina e a chapa (0..TH)
  let cena: 'livre' | 'quina' | 'dentro' = 'livre';
  let bx = 0;                        // x da ponta da lâmina (mundo)
  let mostraFolga = 0, zeroOk = 0;
  let cam: [number, number, number] = [0.3, 0.1, 9], alvo: [number, number, number] = [0.3, 0.1, 0];
  let persX = 1.55, persRy = -0.35;
  let pose: Record<string, [number, number, number]> = {};
  const baloes: Balao[] = [];
  const XE = 0.0;                    // face da quina (quina) / x da ponta da lâmina de referência
  const XW = 0.0;

  if (fase === 'folga') {
    const u = f / dur;
    gap = u < 0.28 ? interpolate(u, [0, 0.28], [0, 1], suave) * TH : u < 0.5 ? TH : interpolate(u, [0.5, 0.65, 0.8], [TH, 0, TH], suave);
    mostraFolga = interpolate(u, [0.4, 0.62], [0, 1], cl);
    bx = 0; cam = [0.35, 0.2, interpolate(k, [0, 1], [8.8, 7.6])]; alvo = [0.35, 0.1, 0];
    persX = 1.2; pose = {'RightArm': [-2.3 + sh * 0.1, 0, -0.5], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
    baloes.push({txt: 'FOLGA = GROSSURA', f0: e('b1', Math.round(dur * 0.5)), s: [0.5, 0.17], cor: 'v', tam: 1.2});
  } else if (fase === 'casos') {
    const meio = e('b2', Math.round(dur * 0.5));
    if (f < meio) {
      cena = 'quina';                // gancho agarra na quina (parado), a lâmina vai pra esquerda: a folga abre
      const p = interpolate(f, [Math.round(meio * 0.28), Math.round(meio * 0.82)], [0, 1], suave);
      gap = p * TH; mostraFolga = interpolate(f, [Math.round(meio * 0.7), meio - 2], [0, 1], cl);
      bx = XE - gap; cam = [0.2, 0.2, interpolate(f, [0, meio], [8.4, 7.4])]; alvo = [0.2, 0.0, 0];
      zeroOk = interpolate(f, [Math.round(meio * 0.85), meio - 2], [0, 1], cl);
      persX = 1.05; pose = {'RightArm': [-2.2 + sh * 0.1, 0, -0.5], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
      baloes.push({txt: 'POR FORA', f0: e('b1', 6), s: [0.5, 0.17], cor: 'a', tam: 1.2});
    } else {
      cena = 'dentro';               // chapa encosta na parede (parada), a lâmina vai pra direita: a folga fecha
      const p = interpolate(f, [meio + Math.round((dur - meio) * 0.2), meio + Math.round((dur - meio) * 0.75)], [0, 1], suave);
      gap = (1 - p) * TH; zeroOk = interpolate(f, [meio + Math.round((dur - meio) * 0.75), dur - 2], [0, 1], cl);
      bx = XW - TH - gap; cam = [0.0, 0.2, interpolate(f, [meio, dur], [8.4, 7.4])]; alvo = [0.0, 0.0, 0];
      persX = -1.25; persRy = 0.35; pose = {'RightArm': [-2.2 + sh * 0.1, 0, 0.5], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
      baloes.push({txt: 'POR DENTRO', f0: meio + 6, s: [0.5, 0.17], cor: 'b', tam: 1.2});
    }
  } else if (fase === 'zero') {
    zeroOk = interpolate(f / dur, [0.2, 0.45], [0, 1], cl);
    pose = {'RightArm': [-2.6 + sh * 0.1, 0, -0.1], 'RightForeArm': [-0.4, 0, 0], 'LeftArm': [-0.2, 0, 0.1]};
    baloes.push({txt: 'ZERO CERTO ✓', f0: e('b1', Math.round(dur * 0.35)), s: [0.5, 0.3], cor: 'g', tam: 1.2});
  } else if (fase === 'teste') {
    gap = (eventos.gap ?? 0) / 100 * TH; cena = eventos.cena === 1 ? 'quina' : eventos.cena === 2 ? 'dentro' : 'livre';
    bx = cena === 'quina' ? XE - gap : cena === 'dentro' ? XW - TH - gap : 0; mostraFolga = (eventos.folga ?? 0) / 100; zeroOk = (eventos.zero ?? 0) / 100;
    cam = [(eventos.cx ?? 0) / 100, (eventos.cy ?? 20) / 100, (eventos.cz ?? 800) / 100]; alvo = [(eventos.ax ?? 0) / 100, (eventos.ay ?? 0) / 100, 0];
  }
  const hx = bx + gap;               // face de dentro da chapa do gancho (mundo)
  const zeroX = bx + TH;             // o ZERO impresso na lâmina
  const BANCA = -1.7;

  // fase zero: câmera passa de perto da trena real para uma vista aberta com o personagem
  const zc = fase === 'zero' ? interpolate(k, [0, 1], [0, 1]) : 0;
  if (fase === 'zero' && trena) {
    const ctr = trena.caixa.getCenter(new THREE.Vector3());
    cam = [ctr.x + interpolate(zc, [0, 1], [0.8, 1.0]), ctr.y + interpolate(zc, [0, 1], [3.4, 3.0]), ctr.z + interpolate(zc, [0, 1], [5.2, 7.2])]; alvo = [ctr.x + 0.55, ctr.y + 0.2, ctr.z + 0.4];
  }
  if (pers) posar(pers, pose);
  const projeta = (v: THREE.Vector3): [number, number] => {
    const c = new THREE.PerspectiveCamera(40, width / height, 0.05, 400);
    c.position.set(...cam); c.lookAt(...alvo); c.updateMatrixWorld(true);
    const p = v.clone().project(c);
    return [p.x * 0.5 + 0.5, -p.y * 0.5 + 0.5];
  };
  const pronta = pronto && !!pers && (!real || !!trena);
  const ticks = Array.from({length: 22}, (_, i) => i);
  void persRy;

  return (
    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(180deg,#f2e3c8 0%,#e8d2ab 100%)'}}>
      <ThreeCanvas width={width} height={height} gl={{alpha: true}} camera={{fov: 40, position: cam, near: 0.05, far: 400}}>
        <Camera pos={cam} alvo={alvo} />
        <Liberar pronto={pronta} h={h} />
        <Ambiente tex={tex.ceu_nuvens_hdri} fundo={false} forca={0.55} />
        <hemisphereLight args={['#ffffff', '#b9b2a0', 1.6]} />
        <directionalLight position={[3, 8, 12]} intensity={2.2} color="#ffffff" />
        {!real && (
          <group>
            {/* bancada e parede de fundo */}
            <Caixa p={[0, BANCA - 0.1, 0]} s={[16, 0.2, 3]} c="#c79a62" />
            <Caixa p={[0, 1.2, -1.6]} s={[16, 6, 0.2]} c="#efe0bf" />
            {/* base (em cima dela a lâmina fica) */}
            {cena === 'quina' && <Caixa p={[XE - 3.0, (BANCA + YB) / 2, 0]} s={[6, YB - BANCA, 1.2]} c="#b9722f" />}
            {cena === 'dentro' && <Caixa p={[XW - 3.5, (BANCA + YB) / 2, 0]} s={[7, YB - BANCA, 1.2]} c="#b9722f" />}
            {cena === 'dentro' && <Caixa p={[XW + 1.0, (BANCA + 1.1) / 2, 0]} s={[2, 1.1 - BANCA, 1.2]} c="#5d7da8" />}
            {/* lâmina (amarela, com marcações) */}
            <group position={[bx, 0, 0]}>
              <Caixa p={[-3.5, 0, 0]} s={[7, 0.14, 1.0]} c="#f2d230" />
              {ticks.map((i) => <Caixa key={i} p={[-0.25 - i * 0.3, 0.075, 0.2]} s={[0.025, 0.012, i % 5 === 0 ? 0.5 : 0.28]} c="#222" />)}
              {/* linha do ZERO, fixa na lâmina */}
              <Caixa p={[TH, 0.04, 0.55]} s={[0.04, 0.8, 0.04]} c={zeroOk > 0.5 ? '#2ecc71' : VERM} emis={0.9} />
            </group>
            {/* gancho: chapa vertical + aba por cima da lâmina */}
            <Caixa p={[hx + TH / 2, -0.35, 0]} s={[TH, 1.5, 1.0]} c="#aab4c0" />
            <Caixa p={[hx - 0.45, 0.13, 0]} s={[0.9, 0.12, 1.0]} c="#aab4c0" />
            {/* rebite (fica na lâmina, a aba desliza) */}
            <Caixa p={[bx - 0.38, 0.12, 0]} s={[0.14, 0.34, 0.5]} c="#6b7480" />
            {mostraFolga > 0 && (
              <group>
                <Caixa p={[hx + TH / 2, 0.62, 0.7]} s={[TH, 0.05, 0.05]} c={VERM} emis={0.7} op={mostraFolga} />
                <Caixa p={[bx + gap / 2, 0.5, 0.7]} s={[Math.max(gap, 0.002), 0.05, 0.05]} c="#ffd23f" emis={0.7} op={mostraFolga} />
              </group>
            )}
            {pers && (
              <group position={[persX, BANCA + 0.5, 1.5]} rotation={[0, persX > 0 ? -0.35 : 0.35, 0]}>
                <primitive object={pers.cena} />
              </group>
            )}
          </group>
        )}
        {real && trena && (
          <group>
            <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, trena.caixa.min.y - 0.01, 0]}><planeGeometry args={[14, 10]} /><meshStandardMaterial color="#c79a62" flatShading /></mesh>
            <primitive object={trena.pivo} />
            {pers && (
              <group position={[trena.caixa.max.x + 0.2, trena.caixa.min.y + 0.5, trena.caixa.max.z + 0.3]} rotation={[0, -0.4, 0]}>
                <primitive object={pers.cena} />
              </group>
            )}
          </group>
        )}
      </ThreeCanvas>
      <Baloes lista={baloes} f={f} fps={fps} projeta={projeta} />
      <Cinema />
    </div>
  );
};
