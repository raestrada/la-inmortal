import sharp from 'sharp';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
await sharp(path.join(root, 'public/art/hero-eakins.webp'))
  .resize({ width: 960, kernel: 'lanczos3' })
  .webp({ quality: 82, effort: 6 })
  .toFile(path.join(root, 'public/art/hero-eakins-960.webp'));
console.log('hero-eakins-960.webp generated');
