#!/usr/bin/env python3
"""Genera las fichas de la biblioteca de La Inmortal."""
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "src", "content", "libros")
os.makedirs(OUT, exist_ok=True)

def enlaces(iid, pdf):
    return {
        "leer": f"https://archive.org/details/{iid}",
        "pdf": f"https://archive.org/download/{iid}/{quote(pdf)}",
    }

def fuente(iid):
    return {"nombre": "Internet Archive", "url": f"https://archive.org/details/{iid}", "id": iid}

def write(slug, fm, body):
    fm = dict(fm)
    fm.setdefault("verificado", "2026-12-07")
    lines = ["---"]
    for key, value in fm.items():
        if value is None:
            continue
        lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    lines.append("")
    lines.append(body.strip())
    lines.append("")
    with open(os.path.join(OUT, f"{slug}.mdx"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

BOOKS = [
    # ---------------------------------------------------------------- preclásica
    dict(
        slug="greco",
        iid="gioachinogrecoo00lewigoog",
        pdf="gioachinogrecoo00lewigoog.pdf",
        fm=dict(
            titulo="Gioachino Greco on the Game of Chess",
            subtitulo="El primer libro de combinaciones",
            autor=["Gioachino Greco", "William Lewis"],
            anio=1819,
            idioma="en",
            idiomaOriginal="Italiano",
            traduccion="Edición de William Lewis, 1819",
            editorial="Longman, Hurst, Rees, Orme and Brown",
            edicion="Primera edición inglesa",
            escuela="preclasica",
            estilos=["tactico", "partidas-comentadas"],
            tipo="antologia",
            nivel="iniciacion",
            maestros=["greco"],
            licencia="dominio-publico",
            fuente=fuente("gioachinogrecoo00lewigoog"),
            enlaces=enlaces("gioachinogrecoo00lewigoog", "gioachinogrecoo00lewigoog.pdf"),
            destacado=True,
            orden=1,
            citas=[dict(texto="Greco no enseña a ganar: enseña a mirar.", ref="La Inmortal")],
        ),
        body="""
Hay un momento en que el ajedrez deja de ser un pasatiempo y se convierte en teatro. Los manuscritos de Gioachino Greco, escritos en Italia en las primeras décadas del siglo XVII, son ese momento. Sus partidas no se leen como lecciones: se leen como números de una compañía de fuegos artificiales, donde cada sacrificio enciende el siguiente.

Esta edición de 1819, preparada por William Lewis, conserva el perfume de aquellos cuadernos: aperturas italianas, mates de fantasía y una fe absoluta en que la belleza puede ser una forma de verdad. Greco juega con las piezas como un poeta juega con las palabras, antes de que existiera la palabra «teoría».

Léelo despacio, sin motor al lado. Deja que las combinaciones te sorprendan. Es la puerta más antigua y más alegre que conozco para entrar al ajedrez.
""",
    ),
    dict(
        slug="philidor",
        iid="bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1",
        pdf="bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1.pdf",
        fm=dict(
            titulo="Analysis of the Game of Chess",
            subtitulo="Los peones son el alma del ajedrez",
            autor=["François-André Danican Philidor"],
            anio=1749,
            idioma="en",
            idiomaOriginal="Francés",
            traduccion="Edición inglesa de 1790",
            escuela="preclasica",
            estilos=["estrategico", "posicional", "manual"],
            tipo="manual",
            nivel="aficionado",
            maestros=["philidor"],
            licencia="dominio-publico",
            fuente=fuente("bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1"),
            enlaces=enlaces(
                "bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1",
                "bim_eighteenth-century_analysis-of-the-game-of-_philidor-f-d-franco_1790_1.pdf",
            ),
            destacado=True,
            orden=2,
            citas=[dict(texto="Los peones son el alma del ajedrez.", ref="Philidor, 1749")],
        ),
        body="""
Philidor fue músico de la corte, compositor de ópera y el ajedrecista más famoso del siglo XVIII. También fue la primera persona que entendió que una partida no se gana con golpes aislados, sino con una estructura que respira. Su frase —los peones son el alma del ajedrez— sigue siendo una de las más citadas y una de las menos practicadas.

El *Analysis* es un libro de estrategia avant la lettre: habla de cadenas de peones, de casillas débiles y de la paciencia necesaria para que una ventaja madure. Leerlo hoy es descubrir que muchas ideas que atribuimos a los modernos ya estaban aquí, dichas con una claridad de salón.

Esta edición inglesa de 1790 incluye además las partidas a la ciega que Philidor jugaba contra tres adversarios a la vez. Un recordatorio de que la memoria y la imaginación también son formas de ver.
""",
    ),
    dict(
        slug="sarratt",
        iid="atreatiseongame01sarrgoog",
        pdf="atreatiseongame01sarrgoog.pdf",
        fm=dict(
            titulo="A Treatise on the Game of Chess",
            subtitulo="El ajedrez como ciencia inglesa",
            autor=["Jacob Henry Sarratt"],
            anio=1808,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="preclasica",
            estilos=["manual", "estrategico"],
            tipo="manual",
            nivel="aficionado",
            maestros=["sarratt"],
            licencia="dominio-publico",
            fuente=fuente("atreatiseongame01sarrgoog"),
            enlaces=enlaces("atreatiseongame01sarrgoog", "atreatiseongame01sarrgoog.pdf"),
            orden=3,
        ),
        body="""
Jacob Henry Sarratt se presentaba como profesor de ajedrez y traductor de los italianos. En 1808 publicó un tratado que quería ser sistemático: reglas, aperturas, finales y una idea del juego como disciplina mental. Es el ajedrez inglés de la época napoleónica, con peluca y abrupta confianza.

Su valor hoy no está en la teoría —muchas líneas han envejecido— sino en el tono. Sarratt escribe para formar jugadores, no para lucirse. Sus explicaciones tienen la claridad de un buen profesor de provincia y la terquedad de quien cree que el ajedrez puede enseñarse.

Leerlo es asomarse a una época en la que los clubes londinenses empezaban a convertir el juego en una institución. La modernidad también se construye con manuales como este.
""",
    ),
    dict(
        slug="studies-of-chess",
        iid="studiesofchessco01pratiala",
        pdf="studiesofchessco01pratiala.pdf",
        fm=dict(
            titulo="Studies of Chess",
            subtitulo="Caïssa, la musa del ajedrez",
            autor=["Peter Pratt", "William Jones", "François-André Danican Philidor"],
            anio=1814,
            idioma="en",
            idiomaOriginal="Inglés",
            edicion="Edición de 1814",
            escuela="preclasica",
            estilos=["poesia", "filosofia", "manual"],
            tipo="antologia",
            nivel="aficionado",
            maestros=["philidor"],
            licencia="dominio-publico",
            fuente=fuente("studiesofchessco01pratiala"),
            enlaces=enlaces("studiesofchessco01pratiala", "studiesofchessco01pratiala.pdf"),
            destacado=True,
            orden=4,
            citas=[dict(texto="Caïssa, ninfa del ajedrez, juega con nosotros desde el papel.", ref="La Inmortal")],
        ),
        body="""
Antes de que el ajedrez tuviera campeones, tuvo una musa. *Caïssa* es un poema de Sir William Jones, escrito en 1763, que inventa una mitología para el juego: una ninfa, un dios celoso, un tablero como campo de batalla. Este volumen de 1814 lo recoge junto a estudios de Philidor y un tratado de Peter Pratt.

El resultado es un objeto raro y encantador: mitad manual, mitad libro de poemas. Aquí el ajedrez no se justifica por su utilidad, sino por su belleza. Las piezas son personajes; el tablero, un escenario; la partida, una historia que se cuenta en voz alta.

Si alguna vez te han dicho que el ajedrez es solo cálculo, abre este libro por cualquier página. Te recordará que también es mito, memoria y deseo.
""",
    ),
    # ---------------------------------------------------------------- romántica
    dict(
        slug="staunton-handbook",
        iid="chessplayershand00stau",
        pdf="chessplayershand00stau.pdf",
        fm=dict(
            titulo="The Chess-Player's Handbook",
            subtitulo="La biblia victoriana del ajedrez",
            autor=["Howard Staunton"],
            anio=1847,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="Henry G. Bohn",
            escuela="romantica",
            estilos=["manual", "aperturas"],
            tipo="manual",
            nivel="aficionado",
            maestros=["staunton"],
            licencia="dominio-publico",
            fuente=fuente("chessplayershand00stau"),
            enlaces=enlaces("chessplayershand00stau", "chessplayershand00stau.pdf"),
            destacado=True,
            orden=10,
            citas=[dict(texto="El ajedrez es el más noble de los juegos y el más exigente de los estudios.", ref="Howard Staunton")],
        ),
        body="""
Durante medio siglo, este fue el libro que un aficionado compraba al aprender a mover las piezas. Staunton lo escribió en 1847, cuatro años después de vencer a Saint-Amant en París, y le puso su nombre a una época: el ajedrez romántico inglés, seguro de sí mismo, elegante y algo pomposo.

El *Handbook* es muchas cosas a la vez: un curso de aperturas, una colección de partidas comentadas, un manual de finales y una declaración de estilo. Sus páginas están llenas de diagramas y de una prosa que trata al lector como un caballero. No siempre es exacto, pero casi siempre es generoso.

Léelo como se lee un tratado de esgrima: no para memorizar, sino para adquirir postura. Y si te encuentras discutiendo con Staunton en silencio, mejor: los libros vivos también discuten.
""",
    ),
    dict(
        slug="staunton-companion",
        iid="chessplayerscom00staugoog",
        pdf="chessplayerscom00staugoog_text.pdf",
        fm=dict(
            titulo="The Chess-Player's Companion",
            subtitulo="Partidas con ventaja y el arte de la conversación",
            autor=["Howard Staunton"],
            anio=1849,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="Henry G. Bohn",
            escuela="romantica",
            estilos=["partidas-comentadas", "manual"],
            tipo="manual",
            nivel="aficionado",
            maestros=["staunton"],
            licencia="dominio-publico",
            fuente=fuente("chessplayerscom00staugoog"),
            enlaces=enlaces("chessplayerscom00staugoog", "chessplayerscom00staugoog_text.pdf"),
            orden=11,
        ),
        body="""
El compañero del manual es un libro más humano. Staunton reúne aquí partidas con ventaja —ese invento social que permitía jugar a personas de distinta fuerza— y las conversaciones que las rodean. Es el ajedrez de los salones y los clubes, donde ganar importaba menos que jugar bien.

También contiene el relato del gran match contra Saint-Amant en 1843, uno de los primeros acontecimientos deportivos de la era moderna. Leerlo es ver nacer la figura del profesional: alguien que vive de enseñar, escribir y competir.

Si te interesa el ajedrez como práctica cultural, este volumen es una mina. Aquí están las reglas no escritas del juego: la cortesía, la ventaja, la conversación después de la partida.
""",
    ),
    dict(
        slug="staunton-praxis",
        iid="chesspraxisasup00staugoog",
        pdf="chesspraxisasup00staugoog_text.pdf",
        fm=dict(
            titulo="Chess Praxis",
            subtitulo="Morphy llega a Inglaterra",
            autor=["Howard Staunton"],
            anio=1860,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="Henry G. Bohn",
            escuela="romantica",
            estilos=["aperturas", "partidas-comentadas"],
            tipo="manual",
            nivel="estudio",
            maestros=["staunton", "morphy"],
            licencia="dominio-publico",
            fuente=fuente("chesspraxisasup00staugoog"),
            enlaces=enlaces("chesspraxisasup00staugoog", "chesspraxisasup00staugoog_text.pdf"),
            orden=12,
        ),
        body="""
*Chess Praxis* es el suplemento del *Handbook*, pero también es un documento de época: el momento en que el ajedrez europeo se topa con Paul Morphy. Staunton actualiza aperturas, revisa las leyes del juego y comenta los matches del americano en Inglaterra y Francia.

Hay una tensión deliciosa en estas páginas. Staunton fue el gran organizador del ajedrez victoriano y, a la vez, el rival que evitó jugar con Morphy. Sus comentarios oscilan entre la admiración y la incomodidad. El libro no lo dice, pero se lee entre líneas.

Como manual de aperturas ha quedado atrás. Como crónica de una transición —del café al torneo, del gentleman al profesional— sigue siendo fascinante.
""",
    ),
    dict(
        slug="morphy-games",
        iid="morphysgamesase00lwgoog",
        pdf="morphysgamesase00lwgoog.pdf",
        fm=dict(
            titulo="Morphy's Games of Chess",
            subtitulo="La elegancia de no explicar demasiado",
            autor=["Paul Morphy", "Johann Löwenthal"],
            anio=1860,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="D. Appleton and Co.",
            escuela="romantica",
            estilos=["partidas-comentadas", "tactico"],
            tipo="antologia",
            nivel="iniciacion",
            maestros=["morphy"],
            licencia="dominio-publico",
            fuente=fuente("morphysgamesase00lwgoog"),
            enlaces=enlaces("morphysgamesase00lwgoog", "morphysgamesase00lwgoog.pdf"),
            destacado=True,
            orden=13,
            citas=[dict(texto="Morphy jugaba como si las piezas ya supieran adónde ir.", ref="La Inmortal")],
        ),
        body="""
Pocas colecciones de partidas envejecen tan bien. Morphy no jugaba con ideas complicadas: jugaba con una claridad que hoy llamaríamos clásica, pero que en 1858 debía parecer magia. Sus piezas llegan al ataque antes de que el rival termine de desarrollar las suyas.

Esta selección, publicada en 1860 con notas de Johann Löwenthal, reúne lo esencial de su carrera europea y americana: la Ópera, las partidas contra Anderssen, los mates de sillón. No busques aquí teoría moderna. Busca ritmo, iniciativa y la sensación de que el tablero se inclina.

El mejor homenaje que se le puede hacer a Morphy es jugar sus partidas sin mirar las soluciones. Deja que el mate te sorprenda. Después vuelve atrás y descubre que todo estaba anunciado desde la jugada cinco.
""",
    ),
    dict(
        slug="morphy-exploits",
        iid="exploitsandtriu00edgegoog",
        pdf="exploitsandtriu00edgegoog_text.pdf",
        fm=dict(
            titulo="The Exploits and Triumphs, in Europe, of Paul Morphy",
            subtitulo="El genio, el café y la melancolía",
            autor=["Frederick Milnes Edge"],
            anio=1859,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="D. Appleton & Company",
            escuela="romantica",
            estilos=["biografia", "historia"],
            tipo="biografia",
            nivel="aficionado",
            maestros=["morphy"],
            licencia="dominio-publico",
            fuente=fuente("exploitsandtriu00edgegoog"),
            enlaces=enlaces("exploitsandtriu00edgegoog", "exploitsandtriu00edgegoog_text.pdf"),
            destacado=True,
            orden=14,
            citas=[dict(texto="Morphy ganó Europa y después no supo qué hacer con su victoria.", ref="La Inmortal")],
        ),
        body="""
Frederick Edge acompañó a Morphy por Europa y escribió este relato casi en caliente, en 1859. Es periodismo de época: entusiasta, parcial, lleno de anécdotas y de esa admiración un poco ingenua que convierte a un joven de veintiún años en leyenda.

Aquí están el café de la Régence, los salones parisinos, la ópera interrumpida por una partida, los duelos contra Anderssen y Harrwitz. También está el reverso: la fatiga, la incomodidad social, la imposibilidad de vivir de un juego que todavía no sabía pagar a sus genios.

Es el libro que convierte a Morphy en personaje literario. Si quieres entender por qué el ajedrez romántico sigue teniendo algo de novela, empieza por aquí.
""",
    ),
    # ---------------------------------------------------------------- clásica
    dict(
        slug="steinitz-modern",
        iid="modernchessinstr00steirich",
        pdf="modernchessinstr00steirich.pdf",
        fm=dict(
            titulo="The Modern Chess Instructor",
            subtitulo="El nacimiento de la escuela científica",
            autor=["Wilhelm Steinitz"],
            anio=1889,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="G. P. Putnam's Sons",
            escuela="clasica",
            estilos=["manual", "posicional", "estrategico"],
            tipo="manual",
            nivel="estudio",
            maestros=["steinitz"],
            licencia="dominio-publico",
            fuente=fuente("modernchessinstr00steirich"),
            enlaces=enlaces("modernchessinstr00steirich", "modernchessinstr00steirich.pdf"),
            destacado=True,
            orden=20,
            citas=[dict(texto="El rey es una pieza de combate.", ref="Wilhelm Steinitz")],
        ),
        body="""
Steinitz no inventó el ajedrez posicional, pero le dio un método. Este manual de 1889 es la primera gran defensa de una idea incómoda: que la inspiración no basta, que hay leyes detrás de las posiciones y que el jugador debe acumular ventajas pequeñas antes de atacar.

Su prosa es densa, a veces áspera, y sus ejemplos tienen la fuerza de quien discute con toda una época. Steinitz había derrotado a los románticos y ahora quería explicarles por qué. El resultado es un libro de transición: todavía se ven combinaciones brillantes, pero ya se habla de peones débiles, de casillas y de iniciativa duradera.

Leerlo es asistir al momento en que el ajedrez se vuelve ciencia sin dejar de ser arte. Una lectura exigente, pero decisiva.
""",
    ),
    dict(
        slug="lasker-common-sense",
        iid="commonsenseinche00laskrich",
        pdf="commonsenseinche00laskrich.pdf",
        fm=dict(
            titulo="Common Sense in Chess",
            subtitulo="Lecciones de Londres, 1895",
            autor=["Emanuel Lasker"],
            anio=1896,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="J. S. Ogilvie",
            escuela="clasica",
            estilos=["manual", "estrategico", "psicologia"],
            tipo="manual",
            nivel="aficionado",
            maestros=["lasker-emanuel"],
            licencia="dominio-publico",
            fuente=fuente("commonsenseinche00laskrich"),
            enlaces=enlaces("commonsenseinche00laskrich", "commonsenseinche00laskrich.pdf"),
            destacado=True,
            orden=21,
            citas=[dict(texto="Cuando veas una buena jugada, busca otra mejor.", ref="Atribuida a Emanuel Lasker")],
        ),
        body="""
En 1895, recién llegado a Londres, Emanuel Lasker dio una serie de conferencias que se convirtieron en este libro. No era todavía el campeón mundial que sería durante veintisiete años, pero ya tenía una idea propia del juego: el ajedrez es una lucha entre voluntades, no un teorema.

*Common Sense in Chess* es breve, directo y sorprendentemente moderno. Habla de desarrollo, de iniciativa y de la importancia de entender al rival. Sus consejos no siempre son técnicamente exactos, pero casi siempre son psicológicamente verdaderos.

Es el mejor libro para empezar a pensar como Lasker: con desconfianza hacia las reglas absolutas y con respeto por la posición concreta. Un clásico que se relee en una tarde y se recuerda durante años.
""",
    ),
    dict(
        slug="lasker-manual",
        iid="lasker-s-manual-of-chess",
        pdf="-_Lasker_s_Manual_of_Chess_text.pdf",
        fm=dict(
            titulo="Lasker's Manual of Chess",
            subtitulo="El ajedrez como filosofía de la lucha",
            autor=["Emanuel Lasker"],
            anio=1925,
            idioma="en",
            idiomaOriginal="Alemán",
            traduccion="Edición inglesa de 1925",
            escuela="universal",
            estilos=["manual", "filosofia", "estrategico"],
            tipo="manual",
            nivel="estudio",
            maestros=["lasker-emanuel"],
            licencia="dominio-publico",
            fuente=fuente("lasker-s-manual-of-chess"),
            enlaces=enlaces("lasker-s-manual-of-chess", "-_Lasker_s_Manual_of_Chess_text.pdf"),
            destacado=True,
            orden=22,
            citas=[dict(texto="El ajedrez es una lucha; toda lucha tiene sus leyes.", ref="Emanuel Lasker")],
        ),
        body="""
Este no es un manual al uso. Es el intento de un campeón del mundo —y doctor en matemáticas— de explicar el ajedrez desde sus fundamentos: qué significa tener ventaja, por qué existe la iniciativa, cómo se relacionan la táctica y la estrategia. Lasker escribe como piensa: con largas excavaciones y golpes de sentido común.

El libro contiene teoría, partidas y reflexiones que rozan la filosofía. A veces se pierde en digresiones; a veces ilumina una posición con una sola frase. Esa irregularidad es parte de su encanto. No estás leyendo un curso, estás escuchando a un hombre inteligente pensar en voz alta.

Si tuvieras que llevar un solo libro de ajedrez a una isla, este sería una elección defendible. No porque tenga todas las respuestas, sino porque enseña a formular mejores preguntas.
""",
    ),
    dict(
        slug="edward-lasker-strategy",
        iid="chessstrategy00lask",
        pdf="chessstrategy00lask.pdf",
        fm=dict(
            titulo="Chess Strategy",
            subtitulo="Un manual claro para jugadores de club",
            autor=["Edward Lasker"],
            anio=1915,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="David McKay",
            escuela="universal",
            estilos=["estrategico", "manual"],
            tipo="manual",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("chessstrategy00lask"),
            enlaces=enlaces("chessstrategy00lask", "chessstrategy00lask.pdf"),
            orden=23,
        ),
        body="""
Cuidado con la confusión: este Edward Lasker no es Emanuel Lasker, aunque compartan apellido y pasión. Nacido en Alemania en 1885 y emigrado a Estados Unidos, Edward fue un fuerte maestro, ingeniero y autor de varios manuales que se leyeron muchísimo en el siglo XX.

*Chess Strategy* es exactamente lo que promete: un curso ordenado de estrategia para quien ya sabe mover las piezas y quiere entender por qué se elige una jugada. Sus explicaciones sobre el centro, las columnas abiertas y el ataque al rey son sencillas y eficaces.

No tiene la profundidad filosófica de Emanuel ni la originalidad de Nimzowitsch, pero tiene una virtud rara: se entiende. Para muchos aficionados fue el primer libro que convirtió el ajedrez en algo predecible.
""",
    ),
    # ---------------------------------------------------------------- hipermoderna
    dict(
        slug="nimzowitsch-system",
        iid="nimzowitsch-my-system",
        pdf="nimzowitsch - my system_text.pdf",
        fm=dict(
            titulo="My System",
            subtitulo="La revolución hipermoderna",
            autor=["Aron Nimzowitsch"],
            anio=1925,
            idioma="en",
            idiomaOriginal="Alemán",
            traduccion="Edición inglesa",
            escuela="hipermoderna",
            estilos=["estrategico", "posicional", "manual"],
            tipo="manual",
            nivel="estudio",
            maestros=["nimzowitsch"],
            licencia="dominio-publico",
            fuente=fuente("nimzowitsch-my-system"),
            enlaces=enlaces("nimzowitsch-my-system", "nimzowitsch - my system_text.pdf"),
            destacado=True,
            orden=30,
            citas=[dict(texto="La profilaxis es el arte de impedir que el rival juegue.", ref="Aron Nimzowitsch")],
        ),
        body="""
Nimzowitsch escribió este libro como quien funda una religión. *My System* es apasionado, polémico y absolutamente convencido de que el ajedrez clásico se equivocaba. Su gran idea: el centro no hay que ocuparlo siempre; a veces conviene controlarlo desde lejos y dejar que el rival lo llene para luego atacarlo.

De aquí salen conceptos que hoy usamos sin pensar: profilaxis, bloqueo, peón colgante, sobreprotección, la casilla fuerte. Nimzowitsch los explica con ejemplos y con una prosa exuberante, llena de metáforas y de pequeños desprecios hacia sus contemporáneos.

Es un libro para discutir. No todo es cierto; algunas ideas están llevadas al extremo. Pero leerlo es entrar en una de las conversaciones más fértiles del ajedrez moderno.
""",
    ),
    # ---------------------------------------------------------------- universal
    dict(
        slug="capablanca-fundamentals",
        iid="chessfundamental00capa",
        pdf="chessfundamental00capa.pdf",
        fm=dict(
            titulo="Chess Fundamentals",
            subtitulo="La técnica como forma de elegancia",
            autor=["José Raúl Capablanca"],
            anio=1921,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="Harcourt, Brace and Company",
            escuela="universal",
            estilos=["manual", "finales", "posicional"],
            tipo="manual",
            nivel="iniciacion",
            maestros=["capablanca"],
            licencia="dominio-publico",
            fuente=fuente("chessfundamental00capa"),
            enlaces=enlaces("chessfundamental00capa", "chessfundamental00capa.pdf"),
            destacado=True,
            orden=40,
            citas=[dict(texto="Aprende los finales primero; el resto llegará solo.", ref="José Raúl Capablanca")],
        ),
        body="""
Capablanca ganaba partidas como quien ordena una casa: sin ruido, sin gestos innecesarios. *Chess Fundamentals* es la mejor introducción a esa manera de jugar. Publicado en 1921, el año en que se convirtió en campeón del mundo, enseña lo esencial con una claridad que todavía no ha sido superada.

El libro empieza por el final, y esa es su gran lección. Antes de atacar, aprende a convertir una ventaja; antes de combinar, aprende a no estropear una posición. Los ejemplos son sencillos, pero cada uno deja una idea que reaparece en partidas más complejas.

Si solo pudieras leer un manual en tu vida, este sería una excelente elección. No promete magia. Promete entender.
""",
    ),
    dict(
        slug="capablanca-career",
        iid="15748865AJoseRaulMyChessCareer",
        pdf="15748865-a-Jose-Raul-My-Chess-Career_text.pdf",
        fm=dict(
            titulo="My Chess Career",
            subtitulo="La Habana, el tablero y la serenidad",
            autor=["José Raúl Capablanca"],
            anio=1920,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="universal",
            estilos=["biografia", "partidas-comentadas"],
            tipo="biografia",
            nivel="aficionado",
            maestros=["capablanca"],
            licencia="dominio-publico",
            fuente=fuente("15748865AJoseRaulMyChessCareer"),
            enlaces=enlaces("15748865AJoseRaulMyChessCareer", "15748865-a-Jose-Raul-My-Chess-Career_text.pdf"),
            destacado=True,
            orden=41,
        ),
        body="""
Capablanca cuenta su vida como jugaba: sin exagerar, sin justificarse, con una memoria prodigiosa para las posiciones y una modestia que a veces parece ironía. *My Chess Career* recorre su formación en Cuba, sus primeros torneos y su ascenso hasta la cima.

Lo más valioso son sus comentarios. Capablanca explica las partidas desde dentro, señalando la jugada natural que todos vieron y la que había que ver. Su prosa es sobria, pero deja entrever una inteligencia que se divertía con la sencillez.

Es también un retrato de época: el ajedrez de entreguerras, los viajes, los clubes, la fama. Un libro para leer con una partida al lado, moviendo las piezas despacio.
""",
    ),
    dict(
        slug="alekhine-best-games",
        iid="mybestgamesofche0000alex_f6z2",
        pdf="mybestgamesofche0000alex_f6z2.pdf",
        fm=dict(
            titulo="My Best Games of Chess 1908–1923",
            subtitulo="La imaginación como método",
            autor=["Alexander Alekhine"],
            anio=1927,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="universal",
            estilos=["partidas-comentadas", "tactico", "estrategico"],
            tipo="antologia",
            nivel="estudio",
            maestros=["alekhine"],
            licencia="dominio-publico",
            fuente=fuente("mybestgamesofche0000alex_f6z2"),
            enlaces=enlaces("mybestgamesofche0000alex_f6z2", "mybestgamesofche0000alex_f6z2.pdf"),
            destacado=True,
            orden=42,
            citas=[dict(texto="La combinación no es un accidente: es la consecuencia lógica de una posición superior.", ref="Alexander Alekhine")],
        ),
        body="""
Alekhine comentaba sus propias partidas con una mezcla de orgullo y precisión que resulta adictiva. Esta primera entrega, publicada en 1927, cubre sus años de formación y su ascenso: las combinaciones de juventud, los torneos europeos, la construcción de un estilo que parecía capaz de cualquier cosa.

Sus análisis son famosos por encontrar recursos donde otros veían posiciones muertas. También son famosos por sus silencios: a veces Alekhine omite una defensa mejor del rival para que la historia sea más limpia. Esa imperfección es parte del placer.

Lee este libro como se lee un cuaderno de taller: con las piezas a mano y la disposición a detenerse en cada diagrama. Es la mejor escuela de cálculo imaginativo que conozco.
""",
    ),
    dict(
        slug="znosko-middle",
        iid="middlegameinches00znos",
        pdf="middlegameinches00znos.pdf",
        fm=dict(
            titulo="The Middle Game in Chess",
            subtitulo="El país del medio juego",
            autor=["Eugene Znosko-Borovsky"],
            anio=1922,
            idioma="en",
            idiomaOriginal="Inglés",
            edicion="Edición de 1922",
            escuela="universal",
            estilos=["estrategico", "posicional"],
            tipo="monografia",
            nivel="aficionado",
            maestros=["znosko-borovsky"],
            licencia="dominio-publico",
            fuente=fuente("middlegameinches00znos"),
            enlaces=enlaces("middlegameinches00znos", "middlegameinches00znos.pdf"),
            orden=43,
        ),
        body="""
Znosko-Borovsky fue maestro, crítico y exiliado ruso, y escribió algunos de los libros más lúcidos del ajedrez de entreguerras. *The Middle Game in Chess* se ocupa del territorio que los manuales solían saltarse: ese momento en que la apertura termina y todavía no hay un plan claro.

Su idea central es que el medio juego no es un caos, sino un país con regiones: el centro, las alas, las columnas abiertas, las debilidades. Enseña a orientarse antes que a calcular. Sus ejemplos son modestos y por eso mismo útiles.

No es un libro de moda, y quizá por eso sigue funcionando. Si alguna vez te has quedado mirando una posición sin saber qué hacer, este libro te dará un mapa.
""",
    ),
    # ---------------------------------------------------------------- historia / filosofía
    dict(
        slug="murray-history",
        iid="AHistoryOfChessHJRMurray",
        pdf="A_History_of_Chess_HJR_Murray.pdf",
        fm=dict(
            titulo="A History of Chess",
            subtitulo="La obra monumental de H. J. R. Murray",
            autor=["Harold James Ruthven Murray"],
            anio=1913,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="Clarendon Press",
            escuela="clasica",
            estilos=["historia"],
            tipo="historia",
            nivel="fuente",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("AHistoryOfChessHJRMurray"),
            enlaces=enlaces("AHistoryOfChessHJRMurray", "A_History_of_Chess_HJR_Murray.pdf"),
            destacado=True,
            orden=50,
        ),
        body="""
Durante casi un siglo, este ha sido el libro de referencia sobre la historia del ajedrez. Murray reunió manuscritos, traducciones, leyendas y documentos de tres continentes para reconstruir el viaje del juego desde la India hasta Europa. El resultado es enorme, erudito y a veces agotador; también es una obra de amor.

No hace falta leerlo de principio a fin. Conviene usarlo como una biblioteca: buscar un capítulo, seguir una nota, dejarse llevar por una digresión. Murray discute con sus fuentes y a veces se equivoca, pero siempre deja el rastro para que otro pueda continuar.

Si alguna vez te preguntas de dónde viene una regla, una pieza o una leyenda, empieza aquí. Es el libro que convierte la curiosidad en investigación.
""",
    ),
    dict(
        slug="forbes-history",
        iid="B-001-002-862",
        pdf="content1_text.pdf",
        fm=dict(
            titulo="The History of Chess",
            subtitulo="La historia romántica del origen indio",
            autor=["Duncan Forbes"],
            anio=1860,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="clasica",
            estilos=["historia"],
            tipo="historia",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("B-001-002-862"),
            enlaces=enlaces("B-001-002-862", "content1_text.pdf"),
            orden=51,
        ),
        body="""
Duncan Forbes escribió esta historia en 1860, cuando el ajedrez victoriano buscaba un pasado noble. Su relato lleva el juego desde la India hasta Europa central, con paradas en Persia, el mundo árabe y la España medieval. Es una obra de erudición y también de imaginación romántica.

Comparada con Murray, es más narrativa y menos rigurosa. Forbes disfruta con las leyendas, los reyes y las etimologías. Esa mezcla la hace valiosa: muestra cómo el siglo XIX quiso verse a sí mismo a través del ajedrez.

Léela como una novela de origen, no como un manual académico. Y disfruta de sus grabados: en ellos, el ajedrez aparece como una herencia antigua y compartida.
""",
    ),
    dict(
        slug="mason-art",
        iid="artofchess00maso",
        pdf="artofchess00maso.pdf",
        fm=dict(
            titulo="The Art of Chess",
            subtitulo="El juego como forma de belleza",
            autor=["James Mason"],
            anio=1895,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="David McKay",
            edicion="Edición revisada de 1913",
            escuela="universal",
            estilos=["filosofia", "partidas-comentadas"],
            tipo="filosofia",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("artofchess00maso"),
            enlaces=enlaces("artofchess00maso", "artofchess00maso.pdf"),
            destacado=True,
            orden=52,
            citas=[dict(texto="El ajedrez no es solo un juego de cálculo: es una forma de composición.", ref="James Mason")],
        ),
        body="""
James Mason fue un maestro irlandés-estadounidense de estilo sólido y pluma elegante. *The Art of Chess* no pretende enseñar aperturas: quiere mostrar por qué una partida puede ser hermosa. Sus capítulos sobre el ataque, el sacrificio y el estilo son pequeños ensayos de estética.

Mason escribe en la tradición de los grandes divulgadores victorianos: claro, culto, con una leve nostalgia por el ajedrez de café. Sus ejemplos están elegidos por su valor expresivo, no por su corrección técnica. A veces prefiere una jugada brillante a una buena.

Es el libro perfecto para regalar a alguien que juega bien pero ha olvidado por qué empezó. Le recordará que la belleza no es un adorno del ajedrez: es una de sus razones.
""",
    ),
    dict(
        slug="freeborough-openings",
        iid="chessopeningsanc00freerich",
        pdf="chessopeningsanc00freerich.pdf",
        fm=dict(
            titulo="Chess Openings: Ancient and Modern",
            subtitulo="La arqueología de las aperturas",
            autor=["E. Freeborough", "C. E. Ranken"],
            anio=1889,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="David McKay",
            edicion="Edición de 1905",
            escuela="clasica",
            estilos=["aperturas", "historia"],
            tipo="monografia",
            nivel="estudio",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("chessopeningsanc00freerich"),
            enlaces=enlaces("chessopeningsanc00freerich", "chessopeningsanc00freerich.pdf"),
            orden=53,
        ),
        body="""
Antes de las bases de datos, las aperturas se transmitían en libros como este: ordenados, ambiciosos, llenos de líneas que hoy parecen fósiles. Freeborough y Ranken reunieron en 1889 lo que sabía la tradición y lo actualizaron en 1905, cuando el ajedrez moderno empezaba a cambiar.

Leerlo no te hará mejor en la apertura. Te hará mejor historiador. Aquí se ven las ideas antes de que se convirtieran en teoría: el gambito como apuesta moral, el desarrollo como obligación, el centro como campo de batalla.

Es un libro para hojear y comparar. Toma una línea actual y busca sus antepasados. Descubrirás que muchas novedades tienen más de un siglo.
""",
    ),
    dict(
        slug="chess-gems",
        iid="cu31924029919663",
        pdf="cu31924029919663.pdf",
        fm=dict(
            titulo="Chess Gems",
            subtitulo="Las joyas del mate",
            autor=["John Augustus Miles"],
            anio=1878,
            idioma="en",
            idiomaOriginal="Inglés",
            editorial="E. W. Southwood",
            escuela="romantica",
            estilos=["problemas", "tactico"],
            tipo="antologia",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("cu31924029919663"),
            enlaces=enlaces("cu31924029919663", "cu31924029919663.pdf"),
            orden=54,
        ),
        body="""
Los problemas de ajedrez son la poesía breve del juego. *Chess Gems* reúne composiciones de maestros antiguos y modernos, elegidas por su elegancia más que por su dificultad. Cada una es una pequeña máquina de sorpresa: una posición imposible, una solución que parece sencilla y no lo es.

John Augustus Miles fue un entusiasta victoriano que dedicó su vida a coleccionar estas miniaturas. Su selección tiene un criterio romántico: prefiere la idea bella al tour de force técnico.

Abre el libro al azar, tapa la solución y date un minuto. Es un ejercicio de atención y de humildad. A veces el mate está en la jugada más callada.
""",
    ),
    dict(
        slug="poems-chess",
        iid="poemsandchesspr00milegoog",
        pdf="poemsandchesspr00milegoog.pdf",
        fm=dict(
            titulo="Poems and Chess Problems",
            subtitulo="Dos maneras de la misma imaginación",
            autor=["John Augustus Miles"],
            anio=1882,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="romantica",
            estilos=["poesia", "problemas"],
            tipo="poesia",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("poemsandchesspr00milegoog"),
            enlaces=enlaces("poemsandchesspr00milegoog", "poemsandchesspr00milegoog.pdf"),
            orden=55,
        ),
        body="""
Hay libros que existen en los márgenes y por eso mismo son valiosos. Este volumen de 1882 reúne poemas de John Augustus Miles y una selección de sus problemas de ajedrez. Dos formas de la misma imaginación: la que condensa una historia en unos versos y la que condensa una partida en un mate.

Los poemas no son obras maestras, pero tienen encanto: hablan de piezas, de café, de amigos y de la melancolía de las tardes de juego. Los problemas, en cambio, están llenos de ingenio.

Es un libro pequeño para leer en voz alta. En una época que separa el arte del juego, este volumen se atreve a juntarlos.
""",
    ),
    dict(
        slug="el-ajedrez-origen",
        iid="elajedrezinvest00bellgoog",
        pdf="elajedrezinvest00bellgoog.pdf",
        fm=dict(
            titulo="El ajedrez: investigaciones sobre su origen",
            subtitulo="La historia del juego en español",
            autor=["José Brunet y Bellet"],
            anio=1890,
            idioma="es",
            idiomaOriginal="Español",
            editorial="L'Avens",
            escuela="clasica",
            estilos=["historia"],
            tipo="historia",
            nivel="aficionado",
            maestros=[],
            licencia="dominio-publico",
            fuente=fuente("elajedrezinvest00bellgoog"),
            enlaces=enlaces("elajedrezinvest00bellgoog", "elajedrezinvest00bellgoog.pdf"),
            destacado=True,
            orden=56,
        ),
        body="""
En 1890, el bibliófilo catalán José Brunet y Bellet publicó en Barcelona esta investigación sobre los orígenes del ajedrez. Es una de las primeras obras modernas en español que trata el juego como objeto de estudio histórico, y conserva el placer del anticuario: documentos, hipótesis, discusiones con eruditos.

Brunet se interesa por el viaje del juego desde Oriente, por las piezas y por las leyendas. Su prosa es decimonónica y a veces prolija, pero está llena de hallazgos. Leerlo es escuchar una conversación de biblioteca en una tarde de Barcelona.

Para el lector hispanohablante, este libro es una puerta doble: a la historia del ajedrez y a la historia de cómo lo pensamos en nuestra lengua.
""",
    ),
    dict(
        slug="tarrasch-ostende",
        iid="daschampionturn00tarrgoog",
        pdf="daschampionturn00tarrgoog.pdf",
        fm=dict(
            titulo="Das Champion-Turnier zu Ostende 1907",
            subtitulo="El torneo como obra de Tarrasch",
            autor=["Siegbert Tarrasch"],
            anio=1907,
            idioma="de",
            idiomaOriginal="Alemán",
            editorial="Veit",
            escuela="clasica",
            estilos=["partidas-comentadas", "estrategico"],
            tipo="torneo",
            nivel="estudio",
            maestros=["tarrasch"],
            licencia="dominio-publico",
            fuente=fuente("daschampionturn00tarrgoog"),
            enlaces=enlaces("daschampionturn00tarrgoog", "daschampionturn00tarrgoog.pdf"),
            orden=24,
        ),
        body="""
Tarrasch fue el gran pedagogo del ajedrez clásico y, en 1907, el organizador y comentarista del torneo de Ostende. Este libro reúne todas las partidas del campeonato con sus análisis, y es a la vez un documento deportivo y una lección de estilo.

Sus comentarios son dogmáticos, brillantes y a veces injustos. Tarrasch creía en el centro, en el desarrollo y en la claridad; desconfiaba de todo lo que oliera a hipermodernismo. Esa seguridad hace que sus explicaciones sean fáciles de seguir y difíciles de olvidar.

Para el lector actual, el libro tiene un valor doble: muestra cómo jugaban los maestros de 1907 y cómo pensaba uno de los grandes dogmáticos de la historia. Una ventana al ajedrez de entreguerras.
""",
    ),
    dict(
        slug="mi-sistema",
        iid="MISISTEMA",
        pdf="MI SISTEMA.pdf",
        fm=dict(
            titulo="Mi Sistema",
            subtitulo="Nimzowitsch en español",
            autor=["Aron Nimzowitsch"],
            anio=1925,
            idioma="es",
            idiomaOriginal="Alemán",
            traduccion="Traducción española, sin fecha",
            escuela="hipermoderna",
            estilos=["estrategico", "posicional", "manual"],
            tipo="manual",
            nivel="estudio",
            maestros=["nimzowitsch"],
            licencia="solo-referencia",
            fuente=fuente("MISISTEMA"),
            enlaces={"leer": "https://archive.org/details/MISISTEMA"},
            orden=31,
        ),
        body="""
Esta es una traducción española de *Mi Sistema*, el libro que cambió la manera de entender el centro, el bloqueo y la profilaxis. La edición no indica traductor ni fecha, y por eso la dejamos como referencia: no podemos afirmar que el texto esté en dominio público.

Aun así, la ficha tiene sentido. Para muchos lectores hispanohablantes, esta fue la puerta de entrada a Nimzowitsch. Su lenguaje —«sobreprotección», «peón colgante», «casilla fuerte»— llegó antes que los manuales modernos.

Si puedes, compara esta versión con una edición contemporánea. Las traducciones del ajedrez son también una historia de interpretaciones.
""",
    ),
]

for entry in BOOKS:
    write(entry["slug"], entry["fm"], entry["body"])

print(f"{len(BOOKS)} libros escritos en {OUT}")
