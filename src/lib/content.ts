import { getCollection, type CollectionEntry } from 'astro:content';
import { withBase } from './url';

export type Libro = CollectionEntry<'libros'>;
export type Revista = CollectionEntry<'revistas'>;
export type Numero = CollectionEntry<'numeros'>;
export type Maestro = CollectionEntry<'maestros'>;
export type Partida = CollectionEntry<'partidas'>;
export type EscuelaEntry = CollectionEntry<'escuelas'>;
export type Ensayo = CollectionEntry<'ensayos'>;
export type Ruta = CollectionEntry<'rutas'>;

const byOrder = <T extends { data: { orden?: number } }>(a: T, b: T) =>
  (a.data.orden ?? 100) - (b.data.orden ?? 100);

export async function getLibros(): Promise<Libro[]> {
  return (await getCollection('libros')).sort(byOrder);
}

export async function getRevistas(): Promise<Revista[]> {
  return (await getCollection('revistas')).sort(byOrder);
}

export async function getNumeros(): Promise<Numero[]> {
  return (await getCollection('numeros')).sort(
    (a, b) => a.data.coleccion.localeCompare(b.data.coleccion) || b.data.anio - a.data.anio,
  );
}

export async function getMaestros(): Promise<Maestro[]> {
  return (await getCollection('maestros')).sort(byOrder);
}

export async function getPartidas(): Promise<Partida[]> {
  return (await getCollection('partidas')).sort(byOrder);
}

export async function getEscuelas(): Promise<EscuelaEntry[]> {
  return (await getCollection('escuelas')).sort(byOrder);
}

export async function getEnsayos(): Promise<Ensayo[]> {
  return (await getCollection('ensayos')).sort((a, b) => b.data.fecha.valueOf() - a.data.fecha.valueOf());
}

export async function getRutas(): Promise<Ruta[]> {
  return (await getCollection('rutas')).sort(byOrder);
}

export const urlLibro = (libro: Libro) => withBase(`/biblioteca/${libro.id}/`);
export const urlRevista = (revista: Revista) => withBase(`/revistas/${revista.id}/`);
export const urlNumero = (numero: Numero) =>
  withBase(`/revistas/${numero.data.coleccion}/${numero.id}/`);
export const urlMaestro = (maestro: Maestro) => withBase(`/maestros/${maestro.id}/`);
export const urlPartida = (partida: Partida) => withBase(`/clasicos/${partida.id}/`);
export const urlEscuela = (escuela: EscuelaEntry) => withBase(`/escuelas/${escuela.id}/`);
export const urlEnsayo = (ensayo: Ensayo) => withBase(`/ensayos/${ensayo.id}/`);
export const urlRuta = (ruta: Ruta) => withBase(`/rutas/${ruta.id}/`);

export function autoria(autores: string[]): string {
  if (autores.length === 0) return 'Anónimo';
  if (autores.length === 1) return autores[0];
  return `${autores.slice(0, -1).join(', ')} y ${autores.at(-1)}`;
}

export function iniciales(nombre: string): string {
  return nombre
    .split(/\s+/)
    .filter((p) => /^[A-Za-zÀ-ÿ]/.test(p))
    .slice(0, 2)
    .map((p) => p[0]?.toUpperCase() ?? '')
    .join('');
}

export function fechaLarga(fecha: Date): string {
  return new Intl.DateTimeFormat('es-AR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    timeZone: 'UTC',
  }).format(fecha);
}

export function fechaCorta(fecha: Date): string {
  return new Intl.DateTimeFormat('es-AR', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    timeZone: 'UTC',
  }).format(fecha);
}

export function minutosLectura(texto: string): number {
  const palabras = texto.trim().split(/\s+/).length;
  return Math.max(1, Math.round(palabras / 210));
}

export const numerosRomanos = [
  '',
  'I',
  'II',
  'III',
  'IV',
  'V',
  'VI',
  'VII',
  'VIII',
  'IX',
  'X',
  'XI',
  'XII',
];

export function romano(n: number): string {
  return numerosRomanos[n] ?? String(n);
}

export function nombreColeccion(revista: Revista | undefined, fallback: string): string {
  return revista?.data.titulo ?? fallback;
}

export function ordenarPorAnio<T extends { data: { anio: number } }>(items: T[]): T[] {
  return [...items].sort((a, b) => b.data.anio - a.data.anio);
}

export function unicos<T>(items: T[]): T[] {
  return [...new Set(items)];
}
