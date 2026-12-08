export type Escuela =
  | 'preclasica'
  | 'romantica'
  | 'clasica'
  | 'hipermoderna'
  | 'universal'
  | 'sovietica'
  | 'contemporanea';

export const escuelas: Record<
  Escuela,
  { label: string; short: string; accent: string; descripcion: string }
> = {
  preclasica: {
    label: 'Preclásica',
    short: 'Preclásica',
    accent: '#7a6750',
    descripcion: 'Philidor, Greco, los manuales de salón y la poesía de Caïssa.',
  },
  romantica: {
    label: 'Romántica',
    short: 'Romántica',
    accent: '#6b1f2a',
    descripcion: 'El ataque como moral, el sacrificio como argumento.',
  },
  clasica: {
    label: 'Clásica',
    short: 'Clásica',
    accent: '#4b3d2c',
    descripcion: 'Steinitz y Lasker: la posición antes que la inspiración.',
  },
  hipermoderna: {
    label: 'Hipermoderna',
    short: 'Hipermoderna',
    accent: '#1f3a2e',
    descripcion: 'Nimzowitsch y Réti: dejar que el centro se derrumbe solo.',
  },
  universal: {
    label: 'Universal',
    short: 'Universal',
    accent: '#8a5a2b',
    descripcion: 'Capablanca, Alekhine: técnica sin dogma, belleza sin excusa.',
  },
  sovietica: {
    label: 'Soviética',
    short: 'Soviética',
    accent: '#7a2f2f',
    descripcion: 'La escuela como laboratorio colectivo, del bloqueo a Tal.',
  },
  contemporanea: {
    label: 'Contemporánea',
    short: 'Contemporánea',
    accent: '#3f4a5a',
    descripcion: 'Motores, preparación y la calma de Gukesh.',
  },
};

export type Estilo =
  | 'tactico'
  | 'posicional'
  | 'estrategico'
  | 'aperturas'
  | 'finales'
  | 'biografia'
  | 'historia'
  | 'filosofia'
  | 'problemas'
  | 'poesia'
  | 'partidas-comentadas'
  | 'manual'
  | 'psicologia';

export const estilos: Record<Estilo, string> = {
  tactico: 'Táctico',
  posicional: 'Posicional',
  estrategico: 'Estratégico',
  aperturas: 'Aperturas',
  finales: 'Finales',
  biografia: 'Biografía',
  historia: 'Historia',
  filosofia: 'Filosofía',
  problemas: 'Problemas',
  poesia: 'Poesía',
  'partidas-comentadas': 'Partidas comentadas',
  manual: 'Manual',
  psicologia: 'Psicología',
};

export type Tipo =
  | 'manual'
  | 'monografia'
  | 'biografia'
  | 'historia'
  | 'filosofia'
  | 'antologia'
  | 'poesia'
  | 'coleccion'
  | 'torneo';

export const tipos: Record<Tipo, string> = {
  manual: 'Manual',
  monografia: 'Monografía',
  biografia: 'Biografía',
  historia: 'Historia',
  filosofia: 'Filosofía',
  antologia: 'Antología',
  poesia: 'Poesía',
  coleccion: 'Colección',
  torneo: 'Torneo',
};

export type Nivel = 'iniciacion' | 'aficionado' | 'estudio' | 'fuente';

export const niveles: Record<Nivel, string> = {
  iniciacion: 'Iniciación',
  aficionado: 'Aficionado',
  estudio: 'Estudio',
  fuente: 'Fuente',
};

export type Licencia = 'dominio-publico' | 'licencia-abierta' | 'solo-referencia';

export const licencias: Record<Licencia, { label: string; className: string; tip: string }> = {
  'dominio-publico': {
    label: 'Dominio público',
    className: 'badge--pd',
    tip: 'Obra en dominio público. Se puede leer y descargar libremente desde su fuente.',
  },
  'licencia-abierta': {
    label: 'Licencia abierta',
    className: 'badge--open',
    tip: 'Obra publicada con una licencia que permite su lectura y difusión.',
  },
  'solo-referencia': {
    label: 'Solo referencia',
    className: 'badge--ref',
    tip: 'No alojamos esta obra. La ficha es una referencia bibliográfica y enlaza a su fuente legítima.',
  },
};

export const idiomas: Record<string, string> = {
  es: 'Español',
  en: 'Inglés',
  fr: 'Francés',
  de: 'Alemán',
  it: 'Italiano',
  ru: 'Ruso',
  la: 'Latín',
};

export function escuelaLabel(key: string): string {
  return escuelas[key as Escuela]?.label ?? key;
}

export function escuelaAccent(key?: string): string {
  return escuelas[key as Escuela]?.accent ?? '#6b1f2a';
}

export function estiloLabel(key: string): string {
  return estilos[key as Estilo] ?? key;
}

export function tipoLabel(key: string): string {
  return tipos[key as Tipo] ?? key;
}

export function nivelLabel(key: string): string {
  return niveles[key as Nivel] ?? key;
}

export function idiomaLabel(key: string): string {
  return idiomas[key] ?? key;
}
