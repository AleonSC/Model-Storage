// Used by build.py: renders the sheets in <work>/jobs.json, and hero.webp for the top of the page
//   node render.mjs <repo root> <picture folder> <work folder>
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

let pw;
try { pw = createRequire(import.meta.url)('playwright'); }
catch { pw = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright'); }

const [root, out, work] = process.argv.slice(2).map(p => path.resolve(p));
const jobs = JSON.parse(fs.readFileSync(work + '/jobs.json'));
const types = { '.js': 'text/javascript', '.html': 'text/html' };
const server = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!f.startsWith(root + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(r);
});
await new Promise(ok => server.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${server.address().port}`;
const save = (f, url) => fs.writeFileSync(f, Buffer.from(url.split(',')[1], 'base64'));
const open = async (b, url) => {
  const p = await b.newPage();
  p.on('pageerror', e => console.error('page error:', e.message));
  await p.goto(base + url);
  await p.waitForFunction('window.ready');
  return p;
};

// One browser draws on about a core and a half, so run several, each with four pages that load models
const browsers = await Promise.all(Array.from({ length: Math.max(1, Math.floor(os.cpus().length / 2)) }, () =>
  pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })));
let next = 0, done = 0;
await Promise.all(browsers.flatMap(b => [0, 1, 2, 3].map(async () => {
  let page, n = 0;
  while (next < jobs.length) {
    const [id, key, items] = jobs[next++];
    if (n++ % 8 === 0) { await page?.close(); page = await open(b, '/tools/browser/render.html'); }   // frees memory
    const [url, models] = await page.evaluate(i => window.sprite(i), items);
    save(`${out}/${id}.webp`, url);
    fs.writeFileSync(`${work}/${id}.json`, JSON.stringify({ key, models }));
    if (++done % 20 === 0) console.log(`${done} of ${jobs.length} sheets`);
  }
})));

if (!fs.existsSync(out + '/hero.webp')) {
  // [model, share of the height]
  const line = [['scifi/robot_retro', .6], ['nature/tree_palm_coconut', .95], ['vehicles/car_sports', .3], ['creatures/dragon_green', .7], ['characters/hero_wizard', .55], ['village/castle_keep', 1], ['food/meal_pizza', .16], ['music/strung_guitar_strat_red', .6], ['scifi/space_rocket', .98], ['pirate/treasure_chest_big', .32], ['creatures/dino_trex', .72], ['characters/hero_knight', .55]];
  const page = await open(browsers[0], '/tools/sheet.html');
  save(out + '/hero.webp', await page.evaluate(l => window.strip(l, 300), line.map(([m, k]) => [`/packs/${m}.glb`, k])));
}
await Promise.all(browsers.map(b => b.close()));
server.close();
