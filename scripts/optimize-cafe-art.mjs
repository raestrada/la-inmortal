import sharp from 'sharp';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
const input = path.join(root, 'art-source', 'chess-cafe-engraving.png');

await sharp(input)
  .resize({ width: 1376, kernel: 'lanczos3' })
  .webp({ quality: 88, effort: 6 })
  .toFile(path.join(root, 'public', 'art', 'chess-cafe-engraving.webp'));

await sharp(input)
  .resize({ width: 960, kernel: 'lanczos3' })
  .webp({ quality: 84, effort: 6 })
  .toFile(path.join(root, 'public', 'art', 'chess-cafe-engraving-960.webp'));

console.log('chess-cafe-engraving.webp and -960 generated');
