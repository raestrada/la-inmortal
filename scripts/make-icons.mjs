import sharp from 'sharp';
import path from 'node:path';

const rook = 'M5 21.5h14v-1.8H5v1.8Zm1.2-3h11.6l-1.1-5.2h-2.1l-.7-3.6h-4.8l-.7 3.6H6.3l-1.1 5.2Zm1.4-9.1h8.8l-.6-2.9h-2.4V4.1h2.4V2.3H8.2v1.8h2.4v2.4H8.2l-.6 2.9Z';

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="180" height="180" viewBox="0 0 180 180">
  <rect width="180" height="180" fill="#f7f2e8"/>
  <rect x="8" y="8" width="164" height="164" fill="none" stroke="#6b1f2a" stroke-width="3"/>
  <g transform="translate(30 30) scale(5)" fill="#17130f">
    <path d="${rook}"/>
  </g>
</svg>`;

const root = path.resolve(import.meta.dirname, '..');
await sharp(Buffer.from(svg)).png().toFile(path.join(root, 'public', 'apple-touch-icon.png'));
console.log('apple-touch-icon.png generated');
