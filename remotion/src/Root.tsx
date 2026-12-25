import React from 'react';
import {Composition, staticFile} from 'remotion';
import {Short, Plano} from './Short';
import {Reabastece3D} from './animacoes/Reabastece3D';
import {Abrams3D} from './animacoes/Abrams3D';
import {Bola3D} from './animacoes/Bola3D';
import {Prensa3D} from './animacoes/Prensa3D';
import {Gude3D} from './animacoes/Gude3D';
import {Bulbo3D} from './animacoes/Bulbo3D';
import {Porta3D} from './animacoes/Porta3D';
import {Porca3D} from './animacoes/Porca3D';
import {Caminhao3D} from './animacoes/Caminhao3D';
import {Vertedouro3D} from './animacoes/Vertedouro3D';
import {Estrada3D} from './animacoes/Estrada3D';
import {BanheiroTrem3D} from './animacoes/BanheiroTrem3D';
import {Canhao3D} from './animacoes/Canhao3D';
import {Stuka3D} from './animacoes/Stuka3D';
import {TanqueExplode3D} from './animacoes/TanqueExplode3D';
import {Porco3D} from './animacoes/Porco3D';
import {Transito3D} from './animacoes/Transito3D';
import {TransitoToy3D} from './animacoes/TransitoToy3D';
import {TerraToy3D} from './animacoes/TerraToy3D';
import {BombeiroToy3D} from './animacoes/BombeiroToy3D';
import {MigToy3D} from './animacoes/MigToy3D';
import {TrenaToy3D} from './animacoes/TrenaToy3D';
import {MarchaToy3D} from './animacoes/MarchaToy3D';
import {GuindasteToy3D} from './animacoes/GuindasteToy3D';
import {SealToy3D} from './animacoes/SealToy3D';
import {SoroToy3D} from './animacoes/SoroToy3D';
import {SubmarinoToy3D} from './animacoes/SubmarinoToy3D';
import {MicroondasToy3D} from './animacoes/MicroondasToy3D';
import {TrincheiraToy3D} from './animacoes/TrincheiraToy3D';
import {AviaoToy3D} from './animacoes/AviaoToy3D';
import {CelaToy3D} from './animacoes/CelaToy3D';
import {TravesseiroToy3D} from './animacoes/TravesseiroToy3D';
import {OleoToy3D} from './animacoes/OleoToy3D';
import {PonteToy3D} from './animacoes/PonteToy3D';
import {EjetorToy3D} from './animacoes/EjetorToy3D';
import {FrioToy3D} from './animacoes/FrioToy3D';
import {VerModelo3D} from './animacoes/VerModelo3D';
import {OnodaToy3D} from './animacoes/OnodaToy3D';
import {YamaguchiToy3D} from './animacoes/YamaguchiToy3D';
import {BotijaoToy3D} from './animacoes/BotijaoToy3D';
import {CordaToy3D} from './animacoes/CordaToy3D';
import {ElevadorToy3D} from './animacoes/ElevadorToy3D';
import {Personagem3D} from './animacoes/Personagem3D';
import {Galeria3D} from './animacoes/Galeria3D';
import {JatoTeste3D} from './animacoes/JatoTeste3D';

// Teste3D: confere quadros soltos de uma animação sem montar o Short inteiro
// npx remotion still src/index.ts Teste3D x.png --frame=N --props='{"fase":"completo","dur":180,"eventos":{"tanque":60,"lanca":110}}'
const Teste3D: React.FC<{nome?: string; fase: string; dur: number; eventos: Record<string, number>; debug?: boolean}> = (p) =>
  p.nome === 'abrams3d' ? <Abrams3D {...p} /> : p.nome === 'bola3d' ? <Bola3D {...p} /> : p.nome === 'prensa3d' ? <Prensa3D {...p} /> : p.nome === 'gude3d' ? <Gude3D {...p} /> : p.nome === 'bulbo3d' ? <Bulbo3D {...p} /> : p.nome === 'porta3d' ? <Porta3D {...p} /> : p.nome === 'porca3d' ? <Porca3D {...p} /> : p.nome === 'caminhao3d' ? <Caminhao3D {...p} /> : p.nome === 'vertedouro3d' ? <Vertedouro3D {...p} /> : p.nome === 'estrada3d' ? <Estrada3D {...p} /> : p.nome === 'banheiro3d' ? <BanheiroTrem3D {...p} /> : p.nome === 'canhao3d' ? <Canhao3D {...p} /> : p.nome === 'stuka3d' ? <Stuka3D {...p} /> : p.nome === 'tanque3d_v25' ? <TanqueExplode3D {...p} /> : p.nome === 'porco3d' ? <Porco3D {...p} /> : p.nome === 'transito3d' ? <Transito3D {...p} /> : p.nome === 'transitotoy3d' ? <TransitoToy3D {...p} /> : p.nome === 'terratoy3d' ? <TerraToy3D {...p} /> : p.nome === 'friotoy3d' ? <FrioToy3D {...p} /> : p.nome === 'bombeirotoy3d' ? <BombeiroToy3D {...p} /> : p.nome === 'migtoy3d' ? <MigToy3D {...p} /> : p.nome === 'trenatoy3d' ? <TrenaToy3D {...p} /> : p.nome === 'marchatoy3d' ? <MarchaToy3D {...p} /> : p.nome === 'guindastetoy3d' ? <GuindasteToy3D {...p} /> : p.nome === 'sealtoy3d' ? <SealToy3D {...p} /> : p.nome === 'sorotoy3d' ? <SoroToy3D {...p} /> : p.nome === 'submarinotoy3d' ? <SubmarinoToy3D {...p} /> : p.nome === 'microondastoy3d' ? <MicroondasToy3D {...p} /> : p.nome === 'trincheiratoy3d' ? <TrincheiraToy3D {...p} /> : p.nome === 'aviaotoy3d' ? <AviaoToy3D {...p} /> : p.nome === 'ejetortoy3d' ? <EjetorToy3D {...p} /> : p.nome === 'celatoy3d' ? <CelaToy3D {...p} /> : p.nome === 'travesseirotoy3d' ? <TravesseiroToy3D {...p} /> : p.nome === 'oleotoy3d' ? <OleoToy3D {...p} /> : p.nome === 'pontetoy3d' ? <PonteToy3D {...p} /> : p.nome === 'personagem3d' ? <Personagem3D {...p} /> : p.nome === 'galeria3d' ? <Galeria3D {...p} /> : p.nome === 'jatoteste3d' ? <JatoTeste3D {...p} /> : p.nome === 'vermodelo3d' ? <VerModelo3D {...p} /> : p.nome === 'onodatoy3d' ? <OnodaToy3D {...p} /> : p.nome === 'yamaguchitoy3d' ? <YamaguchiToy3D {...p} /> : p.nome === 'botijaotoy3d' ? <BotijaoToy3D {...p} /> : p.nome === 'cordatoy3d' ? <CordaToy3D {...p} /> : p.nome === 'elevadortoy3d' ? <ElevadorToy3D {...p} /> : <Reabastece3D {...p} />;

export const RemotionRoot: React.FC = () => (
  <>
  <Composition id="Teste3D" component={Teste3D} width={1080} height={1920} fps={30} durationInFrames={300}
    defaultProps={{fase: 'completo', dur: 180, eventos: {tanque: 60, lanca: 110}}} />
  <Composition
    id="Short"
    component={Short}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={300}
    defaultProps={{plano: null as unknown as Plano}}
    calculateMetadata={async () => {
      const plano: Plano = await fetch(staticFile('plano.json')).then((r) => r.json());
      return {durationInFrames: plano.duracao_frames, fps: plano.fps, props: {plano}};
    }}
  />
  </>
);
