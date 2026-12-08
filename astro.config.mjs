import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

const isProd = process.env.NODE_ENV === 'production';
const repo = process.env.GITHUB_REPOSITORY?.split('/')[1];
const base = process.env.BASE_PATH ?? (isProd ? (repo ? `/${repo}` : '/la-inmortal') : '/');

export default defineConfig({
  site: 'https://raestrada.github.io',
  base,
  trailingSlash: 'always',
  compressHTML: true,
  i18n: {
    defaultLocale: 'es',
    locales: ['es', 'en'],
    routing: {
      prefixDefaultLocale: false,
    },
  },
  integrations: [mdx()],
  markdown: {
    shikiConfig: {
      theme: 'rose-pine-dawn',
      wrap: true,
    },
  },
  vite: {
    build: {
      assetsInlineLimit: 2048,
    },
  },
});
