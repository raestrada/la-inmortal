import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const escuelas = [
  'preclasica',
  'romantica',
  'clasica',
  'hipermoderna',
  'universal',
  'sovietica',
  'contemporanea',
] as const;

const estilos = [
  'tactico',
  'posicional',
  'estrategico',
  'aperturas',
  'finales',
  'biografia',
  'historia',
  'filosofia',
  'problemas',
  'poesia',
  'partidas-comentadas',
  'manual',
  'psicologia',
] as const;

const tipos = [
  'manual',
  'monografia',
  'biografia',
  'historia',
  'filosofia',
  'antologia',
  'poesia',
  'coleccion',
  'torneo',
] as const;

const niveles = ['iniciacion', 'aficionado', 'estudio', 'fuente'] as const;
const licencias = ['dominio-publico', 'licencia-abierta', 'solo-referencia'] as const;
const idiomas = ['es', 'en', 'fr', 'de', 'it', 'ru', 'la'] as const;

const fuente = z.object({
  nombre: z.string(),
  url: z.string().url(),
  id: z.string().optional(),
});

const enlaces = z.object({
  leer: z.string().url().optional(),
  pdf: z.string().url().optional(),
  texto: z.string().url().optional(),
  comprar: z.string().url().optional(),
});

const libros = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/libros' }),
  schema: z.object({
    titulo: z.string(),
    subtitulo: z.string().optional(),
    autor: z.array(z.string()),
    anio: z.number().int(),
    idioma: z.enum(idiomas),
    idiomaOriginal: z.string(),
    traduccion: z.string().optional(),
    editorial: z.string().optional(),
    edicion: z.string().optional(),
    escuela: z.enum(escuelas),
    estilos: z.array(z.enum(estilos)).default([]),
    tipo: z.enum(tipos),
    nivel: z.enum(niveles),
    maestros: z.array(z.string()).default([]),
    licencia: z.enum(licencias),
    fuente,
    enlaces: enlaces.optional(),
    portada: z.string().optional(),
    destacado: z.boolean().default(false),
    orden: z.number().default(100),
    citas: z
      .array(z.object({ texto: z.string(), ref: z.string().optional() }))
      .default([]),
    verificado: z.string().optional(),
  }),
});

const revistas = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/revistas' }),
  schema: z.object({
    titulo: z.string(),
    tituloOriginal: z.string().optional(),
    pais: z.string(),
    idioma: z.enum(idiomas),
    desde: z.number().int(),
    hasta: z.number().int().optional(),
    editor: z.string().optional(),
    periodicidad: z.string().optional(),
    descripcion: z.string(),
    portada: z.string().optional(),
    fuente,
    destacada: z.boolean().default(false),
    orden: z.number().default(100),
  }),
});

const numeros = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/numeros' }),
  schema: z.object({
    titulo: z.string(),
    coleccion: z.string(),
    anio: z.number().int(),
    mes: z.string().optional(),
    numero: z.string().optional(),
    pais: z.string().optional(),
    idioma: z.enum(idiomas),
    editor: z.string().optional(),
    notaEditorial: z.string(),
    gemas: z.array(z.string()).default([]),
    fuente,
    enlaces: enlaces.optional(),
    portada: z.string().optional(),
    orden: z.number().default(100),
  }),
});

const maestros = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/maestros' }),
  schema: z.object({
    nombre: z.string(),
    completo: z.string(),
    nacimiento: z.number().int(),
    muerte: z.number().int().optional(),
    pais: z.string(),
    escuela: z.enum(escuelas),
    estilo: z.string(),
    epigrafe: z.string(),
    descripcion: z.string(),
    orden: z.number().default(100),
  }),
});

const partidas = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/partidas' }),
  schema: z.object({
    titulo: z.string(),
    subtitulo: z.string().optional(),
    blanca: z.string(),
    negra: z.string(),
    evento: z.string(),
    lugar: z.string(),
    anio: z.number().int(),
    resultado: z.string(),
    eco: z.string().optional(),
    pgn: z.string(),
    descripcion: z.string(),
    momentoClave: z.string(),
    maestros: z.array(z.string()).default([]),
    libros: z.array(z.string()).default([]),
    orden: z.number().default(100),
    destacada: z.boolean().default(false),
  }),
});

const escuelasCol = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/escuelas' }),
  schema: z.object({
    nombre: z.string(),
    epigrafe: z.string(),
    periodo: z.string(),
    ideas: z.array(z.string()).default([]),
    descripcion: z.string(),
    color: z.string().optional(),
    orden: z.number().default(100),
  }),
});

const ensayos = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/ensayos' }),
  schema: z.object({
    titulo: z.string(),
    subtitulo: z.string().optional(),
    fecha: z.coerce.date(),
    descripcion: z.string(),
    tema: z.string(),
    lectura: z.number().int().optional(),
    destacado: z.boolean().default(false),
    orden: z.number().default(100),
  }),
});

const rutas = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/rutas' }),
  schema: z.object({
    titulo: z.string(),
    descripcion: z.string(),
    epigrafe: z.string().optional(),
    pasos: z
      .array(
        z.object({
          tipo: z.enum(['libro', 'revista', 'numero', 'partida', 'maestro', 'ensayo', 'escuela']),
          slug: z.string(),
          nota: z.string(),
        }),
      )
      .default([]),
    orden: z.number().default(100),
  }),
});

export const collections = {
  libros,
  revistas,
  numeros,
  maestros,
  partidas,
  escuelas: escuelasCol,
  ensayos,
  rutas,
};
