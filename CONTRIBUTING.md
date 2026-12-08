# Contribuir

Gracias por querer sumar material a La Inmortal.

## Principios

- **Solo obras libres.** No se alojan copias de obras protegidas. Si una obra
  no es de dominio público ni tiene licencia abierta, se registra como
  «solo referencia» con enlace a su fuente legítima.
- **Fuente verificable.** Toda ficha debe incluir `fuente.url` y, cuando
  exista, `fuente.id` (por ejemplo, el identificador de Internet Archive).
- **Una voz, no un catálogo.** Cada ficha lleva una guía de lectura breve,
  escrita para este archivo. Evitamos resúmenes genéricos y datos inventados.
- **Español.** La interfaz y los textos editoriales están en español; los
  títulos se conservan en su idioma original.

## Cómo proponer un libro

1. Verifica que la digitalización sea de dominio público o tenga licencia
   abierta.
2. Copia el identificador del ítem y comprueba título, autor, año e idioma.
3. Crea `src/content/libros/<slug>.mdx` siguiendo el esquema de
   `src/content.config.ts`.
4. Añade una guía de lectura de 120–180 palabras y, si corresponde, una cita.
5. Ejecuta `npm run check` y `npm run build`.

## Cómo proponer una revista

1. Crea la colección en `src/content/revistas/<slug>.mdx` con período, país,
   editor y una introducción.
2. Añade cada número en `src/content/numeros/<slug>.mdx` con `coleccion`
   apuntando al `id` de la revista, una nota editorial y dos o tres «gemas».
3. Comprueba que el PDF enlazado exista en la fuente.

## Partidas

El campo `pgn` debe contener una partida completa y legal. El visor la valida
con `chess.js`; si el PGN falla, la página muestra un error. Incluye el
comentario en el cuerpo y un `momentoClave` con la jugada decisiva.

## Estilo

- Frases claras, sin grandilocuencia.
- Nada de «el mejor de todos los tiempos» sin contexto.
- Las citas atribuidas se marcan como tales.
- Las fechas y los datos históricos se contrastan con la fuente.

## Pull requests

- Un tema por PR.
- Ejecuta `npm run check` y `npm run build` antes de enviar.
- Describe la fuente y el criterio de selección.
- Si agregas imágenes, incluye autor, licencia y enlace.

## Retiradas

Si eres titular de derechos y crees que una ficha excede lo permitido, abre
un issue con la obra, la ficha y la base de la reclamación. Se revisará y, si
corresponde, se retirará el contenido.
