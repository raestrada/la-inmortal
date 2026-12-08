# La Inmortal

**Biblioteca romántica del ajedrez.**

Un archivo editorial estático para quienes entienden el ajedrez como arte: libros, revistas antiguas, partidas inmortales y ensayos sobre el juego jugado con amor. Sin base de datos, sin cuentas, sin servidor.

> El motor calcula. Nosotros leemos.

- Sitio: <https://raestrada.github.io/la-inmortal/>
- Repositorio: <https://github.com/raestrada/la-inmortal>

![La Inmortal](public/art/hero-eakins.webp)

## Qué hay aquí

| Sección | Contenido |
| --- | --- |
| **Biblioteca** | 31 libros de ajedrez, ordenados por escuela, maestro y estilo, con guía de lectura, licencia y enlace a la fuente. |
| **Hemeroteca** | 12 colecciones y 24 números de revistas de los siglos XIX y XX: *Le Palamède*, *La Stratégie*, *Deutsche Schachzeitung*, *Revista de Ajedrez*, entre otras. |
| **Clásicos** | Partidas con tablero interactivo, lista de jugadas y comentario: la Inmortal, la Siempreviva, la Ópera, el mate de Réti. |
| **Maestros** | 17 retratos, de Greco y Philidor a Morphy, Capablanca, Tal y Gukesh. |
| **Escuelas** | Siete maneras de entender el juego, de la preclásica a la contemporánea. |
| **Rutas** | Itinerarios curados que combinan libros, revistas, partidas y ensayos. |
| **Ensayos** | Cuaderno editorial sobre belleza, riesgo, lectura y el lugar del motor. |
| **Citas** | Gabinete de frases con fuente, incluidas las atribuidas y las editoriales. |
| **Historia** | Cronología sentimental del ajedrez en catorce momentos. |
| **Buscar** | Índice completo del archivo, con filtros por tipo. |

## Filosofía

1. **El motor es una herramienta, no el fin.** Verifica; no comprende.
2. **Jugar bonito es pensar mejor.** La belleza es una hipótesis sobre la posición.
3. **Leer es entrenar la mirada.** Cada libro es una conversación que continúa.
4. **El archivo es un bien común.** Solo alojamos obras libres; el resto se referencia.
5. **La lentitud es una forma de respeto.** Sin feed infinito ni notificaciones.

El manifiesto completo está en [`/manifiesto/`](https://raestrada.github.io/la-inmortal/manifiesto/).

## Stack

- **Astro 5** con colecciones de contenido tipadas (Zod) y MDX.
- **Búsqueda estática**: índice JSON generado en el build; Pagefind deja además un índice de texto completo preparado para futuras interfaces.
- **Tablero**: `cm-chessboard` + `chess.js`, cargado solo en las páginas de partidas.
- **Tipografías**: Fraunces, Source Serif 4, Manrope y JetBrains Mono, autoalojadas.
- **Cero JavaScript de framework**: islas mínimas para búsqueda, filtros y tablero.
- **GitHub Pages** mediante GitHub Actions.

## Desarrollo

Requisitos: Node.js 22 o superior.

```bash
npm ci
npm run dev
```

El sitio queda en `http://localhost:4321/`.

```bash
npm run check   # Astro + TypeScript
npm run build   # astro check + astro build + índice Pagefind
npm run preview # sirve dist/
```

En desarrollo la base es `/`. En producción se calcula desde `GITHUB_REPOSITORY` (por defecto `/la-inmortal`); puedes forzarla con `BASE_PATH`.

## Estructura

```text
art-source/                Original generado (PNG) y prompt
public/art/                Arte publicado (WebP/JPG)
src/
├─ content.config.ts        Esquemas de las colecciones
├─ content/
│  ├─ libros/*.mdx          31 fichas con cuerpo editorial
│  ├─ revistas/*.mdx        12 colecciones
│  ├─ numeros/*.mdx         24 números
│  ├─ maestros/*.mdx        17 retratos
│  ├─ escuelas/*.mdx        7 escuelas
│  ├─ partidas/*.mdx        4 partidas con PGN
│  ├─ ensayos/*.mdx         6 ensayos
│  └─ rutas/*.mdx           5 itinerarios
├─ components/              Header, Cover, Cards, ChessViewer, QuickSearch…
├─ layouts/BaseLayout.astro
├─ lib/                     URLs, taxonomías, consultas de contenido
├─ pages/                   Rutas, endpoints JSON/RSS/sitemap
├─ styles/global.css        Sistema de diseño completo
└─ i18n/ui.ts               Diccionarios ES/EN (ES activo)
scripts/
├─ fetch-art.mjs            Descarga y optimiza arte y metadatos visuales
├─ make-icons.mjs           Favicon e iconos
└─ seed/                    Generadores de contenido inicial
```

## Añadir contenido

### Un libro

Crea `src/content/libros/mi-libro.mdx`:

```yaml
---
titulo: "Título"
subtitulo: "Una línea de contexto"
autor: ["Autor"]
anio: 1925
idioma: "de"
idiomaOriginal: "Alemán"
escuela: "hipermoderna"      # preclasica | romantica | clasica | hipermoderna | universal | sovietica | contemporanea
estilos: ["estrategico"]
tipo: "manual"
nivel: "estudio"
maestros: ["nimzowitsch"]
licencia: "dominio-publico"  # dominio-publico | licencia-abierta | solo-referencia
fuente:
  nombre: "Internet Archive"
  url: "https://archive.org/details/IDENTIFICADOR"
  id: "IDENTIFICADOR"
enlaces:
  leer: "https://archive.org/details/IDENTIFICADOR"
  pdf: "https://archive.org/download/IDENTIFICADOR/archivo.pdf"
orden: 100
---

Texto de la guía de lectura…
```

El esquema completo está en `src/content.config.ts`.

### Un número de revista

Crea `src/content/numeros/mi-numero.mdx` con `coleccion` apuntando al `id` de una revista existente. La ruta se genera como `/revistas/<coleccion>/<slug>/`.

### Una partida

Añade el PGN completo en el frontmatter (`pgn: |`) y el comentario en el cuerpo. El visor valida el PGN con `chess.js` y construye la lista de posiciones.

## Licencias

- **Código**: MIT (ver `LICENSE`).
- **Textos editoriales**: CC BY-SA 4.0.
- **Obras digitalizadas**: dominio público o licencia de la fuente. Cada ficha lo indica.
- **Obras no libres**: solo referencia, sin alojamiento.
- **Arte**: Eakins (CC0), Marlet (dominio público); piezas de ajedrez CC BY-SA 3.0.

Detalles y procedimiento de retirada en [`/licencias/`](https://raestrada.github.io/la-inmortal/licencias/).

## Créditos

- Digitalizaciones: [Internet Archive](https://archive.org/).
- Pintura de portada: Thomas Eakins, *The Chess Players* (1876), Met, CC0.
- Grabados de café (2026): generados con [Antigravity](https://antigravity.google/) (Gemini) para La Inmortal.
- Grabado: Jean-Henri Marlet, *Staunton–Saint-Amant* (c. 1843), dominio público.
- Tablero: [cm-chessboard](https://github.com/shaack/cm-chessboard) y [chess.js](https://github.com/jhlywa/chess.js).
- Tipografías: [Fontsource](https://fontsource.org/).

## Estado

Edición primera, diciembre de 2026. El catálogo crece por tandas; cada ficha se verifica contra su fuente antes de publicarse.
