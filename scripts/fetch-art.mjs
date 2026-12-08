import { mkdir, writeFile, access, cp, unlink } from 'node:fs/promises';
import { createWriteStream } from 'node:fs';
import { Readable } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import path from 'node:path';
import sharp from 'sharp';

const root = path.resolve(import.meta.dirname, '..');
const coversDir = path.join(root, 'public', 'covers');
const artDir = path.join(root, 'public', 'art');
await mkdir(coversDir, { recursive: true });
await mkdir(artDir, { recursive: true });

const UA = 'LaInmortal/0.1 (+https://github.com/raestrada/la-inmortal)';

async function download(url, destination) {
  const response = await fetch(url, { headers: { 'User-Agent': UA }, redirect: 'follow' });
  if (!response.ok) throw new Error(`${response.status} ${url}`);
  await pipeline(Readable.fromWeb(response.body), createWriteStream(destination));
}

async function optimize(input, output, width, { quality = 82, fit = 'cover', height } = {}) {
  let image = sharp(input).rotate();
  const meta = await image.metadata();
  image = image.resize({ width, height, fit, withoutEnlargement: false, kernel: 'lanczos3' });
  await image.webp({ quality, effort: 5 }).toFile(output);
  return meta;
}

const books = {
  'staunton-handbook': 'chessplayershand00stau',
  'staunton-companion': 'chessplayerscom00staugoog',
  'staunton-praxis': 'chesspraxisasup00staugoog',
  'morphy-games': 'morphysgamesase00lwgoog',
  'morphy-exploits': 'exploitsandtriu00edgegoog',
  greco: 'gioachinogrecoo00lewigoog',
  philidor: 'bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1',
  sarratt: 'atreatiseongame01sarrgoog',
  'studies-of-chess': 'studiesofchessco01pratiala',
  'steinitz-modern': 'modernchessinstr00steirich',
  'lasker-common-sense': 'commonsenseinche00laskrich',
  'lasker-manual': 'lasker-s-manual-of-chess',
  'lasker-strategy': 'chessstrategy00lask',
  'nimzowitsch-system': 'nimzowitsch-my-system',
  'capablanca-fundamentals': 'chessfundamental00capa',
  'capablanca-career': '15748865AJoseRaulMyChessCareer',
  'alekhine-best-games': 'mybestgamesofche0000alex_f6z2',
  'znosko-middle': 'middlegameinches00znos',
  'murray-history': 'AHistoryOfChessHJRMurray',
  'forbes-history': 'B-001-002-862',
  'mason-art': 'artofchess00maso',
  'freeborough-openings': 'chessopeningsanc00freerich',
  'chess-gems': 'cu31924029919663',
  'poems-chess': 'poemsandchesspr00milegoog',
  'el-ajedrez-origen': 'elajedrezinvest00bellgoog',
  'mi-sistema': 'MISISTEMA',
  'tarrasch-ostende': 'daschampionturn00tarrgoog',
};

const issues = {
  'palamde-1836': 'palamde04unkngoog',
  'palamde-1838': 'palamde01unkngoog',
  'palamde-1842': 'palamde03unkngoog',
  'palamde-1847': 'bub_gb_gzICAAAAYAAJ',
  'chronicle-1841': 'chessplayerschr03unkngoog',
  'chronicle-1841b': 'chessplayerschr05unkngoog',
  'chronicle-1854': 'chessplayerschr07unkngoog',
  'strategie-1867': 'lastratgie00pretgoog',
  'dsz-1872': 'deutscheschachz02unkngoog',
  'dsz-1889': 'deutscheschachz01unkngoog',
  'dsz-1901': 'deutscheschachz00unkngoog',
  'wsz-1878': 'wienerschachzei00schagoog',
  'wsz-1900': 'wienerschachzei03vergoog',
  'wsz-1904': 'wienerschachzei02vergoog',
  'wsz-1908': 'wienerschachzei01vergoog',
  'acm-1897': 'americanchessma00unkngoog',
  'bcm-1882': 'britishchessmag02unkngoog',
  'bcm-1884': 'britishchessmag01unkngoog',
  'bcm-1885': 'britishchessmag04unkngoog',
  'westminster-1876': 'westminsterpape05londgoog',
  'brentano-1881': 'brentanoschessmo01unse',
  'revista-1889': 'RevistaDeAjedrezVol.11889',
  'shakhmatny-1926': 'shakhmatnyi_listok_1926',
  'dwochen-1889': 'deutscheswochen01ranngoog',
  'dwochen-1890': 'deutscheswochen00ranngoog',
};

const report = { books: [], issues: [], art: [] };

async function fetchCover(id, destination) {
  const candidates = [
    `https://archive.org/download/${id}/page/cover_w800.jpg`,
    `https://archive.org/download/${id}/page/n0_w800.jpg`,
    `https://archive.org/services/img/${id}`,
  ];
  let lastError;
  for (const url of candidates) {
    try {
      await download(url, destination);
      const meta = await sharp(destination).metadata();
      if (meta.width && meta.width >= 300 && !(meta.width === 160 && meta.height === 110)) {
        return meta;
      }
      lastError = new Error(`placeholder ${meta.width}x${meta.height}`);
    } catch (error) {
      lastError = error;
    }
  }
  throw lastError ?? new Error('no cover');
}

async function handleCovers(manifest, kind, targetWidth) {
  for (const [slug, id] of Object.entries(manifest)) {
    const tmp = path.join(coversDir, `.tmp-${slug}.jpg`);
    const out = path.join(coversDir, `${slug}.webp`);
    try {
      const meta = await fetchCover(id, tmp);
      await optimize(tmp, out, targetWidth, { quality: 84 });
      report[kind].push({ slug, id, width: meta.width, height: meta.height, status: 'ok' });
    } catch (error) {
      report[kind].push({ slug, id, status: 'failed', error: String(error.message ?? error) });
    } finally {
      try {
        await unlink(tmp);
      } catch {}
    }
  }
}

await handleCovers(books, 'books', 520);
await handleCovers(issues, 'issues', 480);

const art = [
  {
    name: 'hero-eakins',
    url: 'https://upload.wikimedia.org/wikipedia/commons/6/6d/The_Chess_Players_MET_DT1506.jpg',
    width: 1600,
    height: 1175,
  },
  {
    name: 'staunton-saint-amant',
    url: 'https://upload.wikimedia.org/wikipedia/commons/5/50/Jean_Henri_Marlet_Das_ber%C3%BChmte_Schachspiel_zwischen_Howard_Staunton_und_Pierre_Charles_Fourrier_Saint-Amant_1843.jpg',
    width: 1400,
    height: 1096,
  },
];

for (const item of art) {
  const tmp = path.join(artDir, `.tmp-${item.name}.jpg`);
  try {
    await download(item.url, tmp);
    await optimize(tmp, path.join(artDir, `${item.name}.webp`), item.width, {
      quality: 86,
      fit: 'inside',
      height: item.height,
    });
    report.art.push({ name: item.name, status: 'ok' });
  } catch (error) {
    report.art.push({ name: item.name, status: 'failed', error: String(error.message ?? error) });
  } finally {
    try {
      await unlink(tmp);
    } catch {}
  }
}

// OG image
try {
  const source = path.join(artDir, 'hero-eakins.webp');
  await access(source);
  const base = await sharp(source).resize(1200, 630, { fit: 'cover', position: 'left' }).toBuffer();
  const overlay = Buffer.from(`
    <svg width="1200" height="630" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stop-color="#14110d" stop-opacity="0.92"/>
          <stop offset="0.55" stop-color="#14110d" stop-opacity="0.72"/>
          <stop offset="1" stop-color="#14110d" stop-opacity="0.25"/>
        </linearGradient>
      </defs>
      <rect width="1200" height="630" fill="url(#g)"/>
      <rect x="56" y="52" width="1088" height="526" fill="none" stroke="#c7a468" stroke-opacity="0.55"/>
      <text x="96" y="190" font-family="DejaVu Serif, Georgia, serif" font-size="26" letter-spacing="9" fill="#c7a468">BIBLIOTECA ROMÁNTICA DEL AJEDREZ</text>
      <text x="92" y="330" font-family="DejaVu Serif, Georgia, serif" font-size="104" fill="#f6f1e7">La Inmortal</text>
      <text x="98" y="404" font-family="DejaVu Serif, Georgia, serif" font-style="italic" font-size="38" fill="#d9c9ab">El ajedrez como arte de vivir</text>
      <text x="98" y="500" font-family="DejaVu Sans, sans-serif" font-size="22" letter-spacing="3" fill="#b9ab93">LIBROS · REVISTAS · PARTIDAS · ENSAYOS</text>
    </svg>`);
  await sharp(base)
    .composite([{ input: overlay, top: 0, left: 0 }])
    .jpeg({ quality: 88, mozjpeg: true })
    .toFile(path.join(artDir, 'og-la-inmortal.jpg'));
  report.art.push({ name: 'og-la-inmortal', status: 'ok' });
} catch (error) {
  report.art.push({ name: 'og-la-inmortal', status: 'failed', error: String(error.message ?? error) });
}

// cm-chessboard standard pieces
try {
  const dest = path.join(root, 'public', 'chessboard', 'pieces');
  await mkdir(dest, { recursive: true });
  await cp(
    path.join(root, 'node_modules', 'cm-chessboard', 'assets', 'pieces', 'standard.svg'),
    path.join(dest, 'standard.svg'),
  );
  report.art.push({ name: 'chessboard-standard-pieces', status: 'ok' });
} catch (error) {
  report.art.push({ name: 'chessboard-standard-pieces', status: 'failed', error: String(error.message ?? error) });
}

await writeFile(path.join(root, 'scripts', 'art-report.json'), JSON.stringify(report, null, 2));
const okBooks = report.books.filter((x) => x.status === 'ok').length;
const okIssues = report.issues.filter((x) => x.status === 'ok').length;
console.log(`Covers: ${okBooks}/${report.books.length} books, ${okIssues}/${report.issues.length} issues. Art: ${report.art.filter((x) => x.status === 'ok').length}/${report.art.length}`);
for (const item of [...report.books, ...report.issues, ...report.art]) {
  if (item.status !== 'ok') console.log('FAILED', item.slug ?? item.name, item.error);
}
