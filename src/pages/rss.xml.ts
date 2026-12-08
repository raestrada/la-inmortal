import type { APIRoute } from 'astro';
import { getEnsayos } from '@/lib/content';
import { absoluteUrl } from '@/lib/url';

const escape = (value: string) =>
  value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');

export const GET: APIRoute = async () => {
  const ensayos = await getEnsayos();
  const items = ensayos
    .map(
      (ensayo) => `
    <item>
      <title>${escape(ensayo.data.titulo)}</title>
      <link>${absoluteUrl(`/ensayos/${ensayo.id}/`)}</link>
      <guid isPermaLink="true">${absoluteUrl(`/ensayos/${ensayo.id}/`)}</guid>
      <pubDate>${new Date(ensayo.data.fecha).toUTCString()}</pubDate>
      <description>${escape(ensayo.data.descripcion)}</description>
      <category>${escape(ensayo.data.tema)}</category>
    </item>`,
    )
    .join('');

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>La Inmortal — cuaderno</title>
    <link>${absoluteUrl('/')}</link>
    <description>Ensayos y novedades de La Inmortal, biblioteca romántica del ajedrez.</description>
    <language>es-AR</language>
    <lastBuildDate>${new Date().toUTCString()}</lastBuildDate>
    <atom:link href="${absoluteUrl('/rss.xml')}" rel="self" type="application/rss+xml" />
    ${items}
  </channel>
</rss>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/rss+xml; charset=utf-8',
      'Cache-Control': 'public, max-age=3600',
    },
  });
};
