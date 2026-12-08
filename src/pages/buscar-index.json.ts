import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { withBase } from '@/lib/url';
import { autoria } from '@/lib/content';

function clean(value: string | undefined): string {
  if (!value) return '';
  return value
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/[#>*_`|-]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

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

  const revistaMap = new Map(revistas.map((revista) => [revista.id, revista]));

  const items = [
    ...libros.map((libro) => ({
      type: 'libro',
      titulo: libro.data.titulo,
      subtitulo: `${autoria(libro.data.autor)} · ${libro.data.anio}`,
      url: withBase(`/biblioteca/${libro.id}/`),
      anio: libro.data.anio,
      texto: clean(libro.body).slice(0, 560),
      meta: libro.data.escuela,
    })),
    ...revistas.map((revista) => ({
      type: 'revista',
      titulo: revista.data.titulo,
      subtitulo: `${revista.data.pais} · ${revista.data.desde}`,
      url: withBase(`/revistas/${revista.id}/`),
      anio: revista.data.desde,
      texto: clean(`${revista.data.descripcion} ${revista.body ?? ''}`).slice(0, 560),
      meta: revista.data.idioma,
    })),
    ...numeros.map((numero) => ({
      type: 'numero',
      titulo: `${revistaMap.get(numero.data.coleccion)?.data.titulo ?? numero.data.coleccion} · ${numero.data.anio}`,
      subtitulo: `${numero.data.numero ?? 'Número'} · ${numero.data.pais ?? ''}`,
      url: withBase(`/revistas/${numero.data.coleccion}/${numero.id}/`),
      anio: numero.data.anio,
      texto: clean(`${numero.data.notaEditorial} ${numero.data.gemas.join(' ')}`).slice(0, 560),
      meta: numero.data.idioma,
    })),
    ...maestros.map((maestro) => ({
      type: 'maestro',
      titulo: maestro.data.nombre,
      subtitulo: `${maestro.data.completo} · ${maestro.data.pais}`,
      url: withBase(`/maestros/${maestro.id}/`),
      anio: maestro.data.nacimiento,
      texto: clean(`${maestro.data.epigrafe} ${maestro.data.descripcion} ${maestro.body ?? ''}`).slice(0, 560),
      meta: maestro.data.escuela,
    })),
    ...partidas.map((partida) => ({
      type: 'partida',
      titulo: partida.data.titulo,
      subtitulo: `${partida.data.blanca} – ${partida.data.negra} · ${partida.data.anio}`,
      url: withBase(`/clasicos/${partida.id}/`),
      anio: partida.data.anio,
      texto: clean(`${partida.data.descripcion} ${partida.body ?? ''}`).slice(0, 560),
      meta: partida.data.lugar,
    })),
    ...escuelas.map((escuela) => ({
      type: 'escuela',
      titulo: escuela.data.nombre,
      subtitulo: `${escuela.data.periodo} · ${escuela.data.epigrafe}`,
      url: withBase(`/escuelas/${escuela.id}/`),
      texto: clean(`${escuela.data.descripcion} ${escuela.data.ideas.join(' ')} ${escuela.body ?? ''}`).slice(0, 560),
      meta: escuela.data.periodo,
    })),
    ...ensayos.map((ensayo) => ({
      type: 'ensayo',
      titulo: ensayo.data.titulo,
      subtitulo: `${ensayo.data.tema} · ${ensayo.data.descripcion}`,
      url: withBase(`/ensayos/${ensayo.id}/`),
      anio: ensayo.data.fecha.getUTCFullYear(),
      texto: clean(`${ensayo.data.descripcion} ${ensayo.body ?? ''}`).slice(0, 560),
      meta: ensayo.data.tema,
    })),
    ...rutas.map((ruta) => ({
      type: 'ruta',
      titulo: ruta.data.titulo,
      subtitulo: ruta.data.descripcion,
      url: withBase(`/rutas/${ruta.id}/`),
      texto: clean(`${ruta.data.descripcion} ${ruta.body ?? ''}`).slice(0, 560),
      meta: `${ruta.data.pasos.length} pasos`,
    })),
  ];

  return new Response(JSON.stringify(items), {
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'public, max-age=3600',
    },
  });
};
