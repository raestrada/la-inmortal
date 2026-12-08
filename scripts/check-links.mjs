import { readdir, readFile, stat } from 'node:fs/promises';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
const dist = path.join(root, 'dist');
const base = '/la-inmortal';
const origin = 'https://raestrada.github.io';

async function walk(dir) {
  const out = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...(await walk(full)));
    else if (entry.name.endsWith('.html')) out.push(full);
  }
  return out;
}

const files = await walk(dist);
const missing = new Map();

async function exists(rel) {
  let clean = rel.split('#')[0].split('?')[0];
  if (clean.startsWith(origin)) clean = clean.slice(origin.length);
  if (!clean.startsWith('/')) return true;
  if (clean.startsWith(base)) clean = clean.slice(base.length) || '/';
  if (clean.startsWith('/pagefind/')) return true;
  let file = path.join(dist, decodeURIComponent(clean));
  if (clean.endsWith('/')) file = path.join(file, 'index.html');
  else if (!path.extname(file)) file = path.join(file, 'index.html');
  try {
    await stat(file);
    return true;
  } catch {
    return false;
  }
}

for (const file of files) {
  const html = await readFile(file, 'utf8');
  const re = /(?:href|src)="([^"]+)"/g;
  let match;
  while ((match = re.exec(html))) {
    const url = match[1];
    if (!url || url.startsWith('#') || url.startsWith('mailto:') || url.startsWith('data:')) continue;
    if (/^https?:\/\//.test(url) && !url.startsWith(origin)) continue;
    if (url.startsWith('//')) continue;
    const ok = await exists(url);
    if (!ok) {
      const rel = path.relative(dist, file);
      if (!missing.has(url)) missing.set(url, []);
      missing.get(url).push(rel);
    }
  }
}

if (missing.size === 0) {
  console.log(`OK: ${files.length} páginas, sin enlaces internos roto.`);
} else {
  console.log(`Enlaces roto: ${missing.size}`);
  for (const [url, pages] of missing) {
    console.log(`  ${url}  ←  ${pages.slice(0, 3).join(', ')}${pages.length > 3 ? ` (+${pages.length - 3})` : ''}`);
  }
  process.exitCode = 1;
}
