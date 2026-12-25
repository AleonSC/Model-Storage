// Render a contact sheet per pack into previews/<pack>.jpg
//   cd tools && npm install && node previews.mjs [pack ...]
//   node previews.mjs --only sword_iron,chest   -> previews/_only.jpg (bigger cells)
//   node previews.mjs --anim hero_knight        -> previews/_only_anim.jpg (8 frames of every clip)
//   node previews.mjs --gallery                 -> export/gallery/ (searchable web page of every model)
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
let pw;
try { pw = createRequire(import.meta.url)('playwright'); }
catch { pw = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright'); }

const types = { '.js': 'text/javascript', '.html': 'text/html', '.glb': 'model/gltf-binary' };
const server = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
}).listen(0);
const base = `http://127.0.0.1:${server.address().port}`;

const models = JSON.parse(fs.readFileSync(root + '/catalog.json')).models;
const args = process.argv.slice(2);
const jobs = [];
if (args[0] === '--only') jobs.push(['_only', args[1].split(','), 320]);
else for (const p of [...new Set(Object.values(models).map(m => m.pack))])
  if (!args.length || args.includes(p)) {
    const all = Object.keys(models).filter(n => models[n].pack === p), n = Math.ceil(all.length / 110), step = Math.ceil(all.length / n / 8) * 8;
    for (let i = 0; i < n; i++) jobs.push([n > 1 ? `${p}_${i + 1}` : p, all.slice(i * step, (i + 1) * step), 190]);
  }

const browser = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage();
page.on('pageerror', e => console.error('page error:', e.message));
await page.goto(base + '/tools/sheet.html');
await page.waitForFunction('window.ready');
fs.mkdirSync(root + '/previews', { recursive: true });
if (args[0] === '--anim') {
  jobs.length = 0;
  const n = args[1], url = await page.evaluate(([u, c]) => window.frames8(u, c), [`/packs/${models[n].pack}/${n}.glb`, 190]);
  fs.writeFileSync(`${root}/previews/_only_anim.jpg`, Buffer.from(url.split(',')[1], 'base64'));
}
if (args[0] === '--gallery') {
  jobs.length = 0;
  const out = root + '/export/gallery', side = 8, per = side * side, names = Object.keys(models), url = n => `/packs/${models[n].pack}/${n}.glb`;
  fs.rmSync(out, { recursive: true, force: true });
  fs.mkdirSync(out + '/img', { recursive: true });
  const save = (f, d) => fs.writeFileSync(`${out}/img/${f}.webp`, Buffer.from(d.split(',')[1], 'base64'));
  const hero = [['ride_ferris_wheel', .94], ['tree_oak_blossom', .62], ['castle_keep', 1], ['hero_knight', .54], ['dragon_red', .73], ['treasure_chest_big', .31], ['robot_retro', .52], ['car_sports', .35], ['pirate_ship_galleon', .88]];
  save('hero', await page.evaluate(l => window.strip(l, 560), hero.map(([n, k]) => [url(n), k])));
  let next = 0;
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await browser.newPage();
    await p.goto(base + '/tools/sheet.html');
    await p.waitForFunction('window.ready');
    for (let i; (i = next++) * per < names.length;)
      save(i, await p.evaluate(([u, s]) => window.sprite(u, 192, s), [names.slice(i * per, (i + 1) * per).map(url), side]));
  }));
  // one record per line: name, pack, size, triangles, animations, moving parts, tags
  const rows = names.map(n => { const m = models[n]; return JSON.stringify([n, m.pack, m.size, m.tris, m.anims || [], (m.parts || []).length, m.tags]); });
  fs.writeFileSync(out + '/models.json', `[\n${rows.join(',\n')}\n]\n`);
  fs.copyFileSync(root + '/tools/gallery.html', out + '/index.html');
  console.log(names.length, 'models in export/gallery');
}
for (const [name, list, cell] of jobs) {
  const url = await page.evaluate(([l, c]) => window.sheet(l, c), [list.map(n => [n, `/packs/${models[n].pack}/${n}.glb`]), cell]);
  fs.writeFileSync(`${root}/previews/${name}.jpg`, Buffer.from(url.split(',')[1], 'base64'));
  console.log(name, list.length);
}
await browser.close();
server.close();
