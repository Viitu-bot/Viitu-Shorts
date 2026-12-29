// node filmar.js <pasta_glb> <saida> [ss] [lista de tempos "1,2.5" | faixa "i:n"]
const {chromium} = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [glb, saida, ss = '1.5', sel = '0:1'] = process.argv.slice(2), aqui = __dirname, raiz = path.join(aqui, '../../..');
const rota = u => u.startsWith('/three/') ? path.join(raiz, 'remotion/node_modules', u) : u.startsWith('/glb/') ? path.join(glb, u.slice(5)) : u.startsWith('/fontes/') ? path.join(raiz, 'cinema3d', u) : path.join(aqui, u);
const T = {js: 'text/javascript', html: 'text/html', png: 'image/png'};
(async () => {
  const srv = http.createServer((q, r) => { const f = rota(decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, {'content-type': T[f.split('.').pop()] || 'application/octet-stream'}); r.end(d); }); }).listen(0);
  const b = await chromium.launch({args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  p.on('console', m => { if (m.type() === 'error') console.log('!', m.text().slice(0, 400)); }); p.on('pageerror', e => console.log('!!', String(e).slice(0, 400)));
  await p.goto(`http://127.0.0.1:${srv.address().port}/cena.html?ss=${ss}`); await p.waitForFunction('window.pronto', null, {timeout: 25000});
  fs.mkdirSync(saida, {recursive: true}); if (process.env.INFO) console.log(JSON.stringify(await p.evaluate('window.info')).slice(0, 1500));
  let L; if (sel.includes(':')) { const [i, n] = sel.split(':').map(Number); L = []; for (let f = i; f < 300; f += n) L.push([f / 30, String(f).padStart(4, '0')]); } else L = sel.split(',').map(t => [+t, 't' + (+t).toFixed(2)]);
  for (const [t, n] of L) { const f = path.join(saida, n + '.jpg'); if (sel.includes(':') && fs.existsSync(f)) continue; const t0 = Date.now(); const d = await p.evaluate(t => { window.quadro(t); return document.querySelector('canvas').toDataURL('image/jpeg', .96); }, t); const av = await p.evaluate('window.aviso'); if (av) { console.log('❌', n, av); if (sel.includes(':')) process.exit(1); } fs.writeFileSync(f, Buffer.from(d.split(',')[1], 'base64')); if (!sel.includes(':')) console.log(n, Date.now() - t0, 'ms'); }
  await b.close(); srv.close();
})();
