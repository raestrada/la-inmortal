import sharp from 'sharp';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');

const variants = [
  { input: 'chess-cafe-engraving.png', output: 'chess-cafe-engraving', width: 1376, quality: 88 },
  { input: 'chess-cafe-engraving-v2.png', output: 'chess-cafe-engraving-v2', width: 1376, quality: 88 },
];

for (const variant of variants) {
  const input = path.join(root, 'art-source', variant.input);
  await sharp(input)
    .resize({ width: variant.width, kernel: 'lanczos3' })
    .webp({ quality: variant.quality, effort: 6 })
    .toFile(path.join(root, 'public', 'art', `${variant.output}.webp`));

  await sharp(input)
    .resize({ width: 960, kernel: 'lanczos3' })
    .webp({ quality: 84, effort: 6 })
    .toFile(path.join(root, 'public', 'art', `${variant.output}-960.webp`));

  console.log(`${variant.output}.webp and -960 generated`);
}
