import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { absoluteUrl } from '@/lib/url';

export const GET: APIRoute = async () => {
  const [libros, revistas, numeros, maestros, partidas, escuelas, ensayos, rutas] =
    await Promise.all([
      getCollection('libros'),
      getCollection('revistas'),
      getCollection('numeros'),
      getCollection('maestros'),
      getCollection('partidas'),
      getCollection('escuelas'),
      getCollection('ensayos'),
      getCollection('rutas'),
    ]);

  const staticPaths = [
    '/',
    '/biblioteca/',
    '/revistas/',
    '/clasicos/',
    '/maestros/',
    '/escuelas/',
    '/ensayos/',
    '/rutas/',
    '/citas/',
    '/historia/',
    '/manifiesto/',
    '/fuentes/',
    '/licencias/',
  ];

  const entries: { url: string; lastmod?: string }[] = staticPaths.map((path) => ({ url: absoluteUrl(path) }));

  for (const libro of libros) entries.push({ url: absoluteUrl(`/biblioteca/${libro.id}/`) });
  for (const revista of revistas) entries.push({ url: absoluteUrl(`/revistas/${revista.id}/`) });
  for (const numero of numeros)
    entries.push({ url: absoluteUrl(`/revistas/${numero.data.coleccion}/${numero.id}/`) });
  for (const maestro of maestros) entries.push({ url: absoluteUrl(`/maestros/${maestro.id}/`) });
  for (const partida of partidas) entries.push({ url: absoluteUrl(`/clasicos/${partida.id}/`) });
  for (const escuela of escuelas) entries.push({ url: absoluteUrl(`/escuelas/${escuela.id}/`) });
  for (const ensayo of ensayos)
    entries.push({
      url: absoluteUrl(`/ensayos/${ensayo.id}/`),
      lastmod: ensayo.data.fecha.toISOString(),
    });
  for (const ruta of rutas) entries.push({ url: absoluteUrl(`/rutas/${ruta.id}/`) });

  const body = entries
    .map(
      (entry) =>
        `  <url><loc>${entry.url}</loc>${entry.lastmod ? `<lastmod>${entry.lastmod}</lastmod>` : ''}</url>`,
    )
    .join('\n');

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${body}
</urlset>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/xml; charset=utf-8',
      'Cache-Control': 'public, max-age=3600',
    },
  });
};
