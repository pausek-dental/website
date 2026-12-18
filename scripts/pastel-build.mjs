// Pastelna kopija weba za usporedbu (prijedlog ordinacije, prosinac 2026.): ista stranica s public/pastel.css,
// objavljena u podmapi /pastel/ (npr. https://pausek-dental.github.io/website/pastel/), uvijek noindex.
// Isključivanje: PASTEL=0. Kad se ordinacija odluči, ovu skriptu i korak u package.json "build" ukloniti.
import { spawnSync } from 'node:child_process';
import { cpSync, rmSync, existsSync } from 'node:fs';

if (process.env.PASTEL === '0') { console.log('Pastelna kopija preskočena (PASTEL=0).'); process.exit(0); }

const base = (process.env.BASE_PATH ?? '').trim().replace(/^\/+|\/+$/g, '');
const pastelBase = base ? `${base}/pastel` : 'pastel';
const env = { ...process.env, PALETA: 'pastel', BASE_PATH: pastelBase, IZVORNI_BASE_PATH: base, OUT_DIR: 'dist-pastel' };
const run = (cmd) => {
  const r = spawnSync(cmd, { stdio: 'inherit', shell: true, env });
  if (r.status !== 0) process.exit(r.status ?? 1);
};

rmSync('dist-pastel', { recursive: true, force: true });
run('astro build --outDir dist-pastel');
run('node scripts/prefix-base-path.mjs');
// u kopiji nema datoteka koje vrijede za cijelo mjesto
for (const f of ['.well-known', '_headers', 'robots.txt', 'sitemap.xml', 'admin', '404.html', 'CNAME']) {
  rmSync(`dist-pastel/${f}`, { recursive: true, force: true });
}
if (!existsSync('dist')) { console.error('Nema mape dist/.'); process.exit(1); }
rmSync('dist/pastel', { recursive: true, force: true });
cpSync('dist-pastel', 'dist/pastel', { recursive: true });
rmSync('dist-pastel', { recursive: true, force: true });
console.log(`Pastelna kopija: dist/pastel/ (BASE_PATH ${pastelBase}).`);
