export interface Cita {
  texto: string;
  autor: string;
  ref?: string;
  tipo: 'documentada' | 'atribuida' | 'editorial';
}

export const citas: Cita[] = [
  {
    texto: 'Los peones son el alma del ajedrez.',
    autor: 'François-André Danican Philidor',
    ref: 'Analyse du jeu des échecs, 1749',
    tipo: 'documentada',
  },
  {
    texto: 'El rey es una pieza de combate.',
    autor: 'Wilhelm Steinitz',
    ref: 'Principio de la escuela clásica',
    tipo: 'documentada',
  },
  {
    texto: 'Cuando veas una buena jugada, busca otra mejor.',
    autor: 'Emanuel Lasker',
    ref: 'Atribuida',
    tipo: 'atribuida',
  },
  {
    texto: 'Los errores están ahí para ser cometidos.',
    autor: 'Savielly Tartakower',
    ref: 'Atribuida',
    tipo: 'atribuida',
  },
  {
    texto:
      'La táctica es saber qué hacer cuando hay algo que hacer; la estrategia, saber qué hacer cuando no hay nada que hacer.',
    autor: 'Savielly Tartakower',
    ref: 'Atribuida',
    tipo: 'atribuida',
  },
  {
    texto: 'El ajedrez es un lago en el que un mosquito puede bañarse y un elefante ahogarse.',
    autor: 'Proverbio indio',
    ref: 'Tradición oral',
    tipo: 'documentada',
  },
  {
    texto: 'Cada partida es una conversación que termina en silencio.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'El motor calcula; el jugador recuerda.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Jugar bonito no es jugar mal: es elegir la belleza cuando la victoria ya está asegurada.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Una revista es una partida que se juega una vez por mes.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto:
      'El sacrificio es una forma de cortesía: le das al rival la ilusión de que puede ganar.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'La técnica es el arte de no estropear lo que la imaginación construyó.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'No hay finales aburridos, hay lectores apurados.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'El ajedrez romántico no murió: espera en la jugada 23.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Gukesh juega como si el tablero fuera un lugar tranquilo.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Morphy no explicaba: demostraba.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Nimzowitsch nos enseñó a desconfiar del centro.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Capablanca ganaba sin que el rival supiera cuándo había perdido.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'La belleza es la única ventaja que no se puede calcular.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
  {
    texto: 'Leer es la forma más lenta de entrenar la mirada.',
    autor: 'La Inmortal',
    ref: 'Cuaderno editorial',
    tipo: 'editorial',
  },
];

export const citasDestacadas = citas.filter((c) => c.tipo !== 'editorial').slice(0, 4);
