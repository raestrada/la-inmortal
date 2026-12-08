#!/usr/bin/env python3
"""Genera maestros y escuelas de La Inmortal."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_M = os.path.join(ROOT, "src", "content", "maestros")
OUT_E = os.path.join(ROOT, "src", "content", "escuelas")
os.makedirs(OUT_M, exist_ok=True)
os.makedirs(OUT_E, exist_ok=True)

def write(path, fm, body=None):
    lines = ["---"]
    for key, value in fm.items():
        if value is None:
            continue
        lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    if body:
        lines.append("")
        lines.append(body.strip())
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

MAESTROS = [
    dict(slug="greco", fm=dict(nombre="Gioachino Greco", completo="Gioachino Greco", nacimiento=1600, muerte=1634, pais="Italia", escuela="preclasica", estilo="Táctico y teatral", epigrafe="El primer poeta de las combinaciones.", descripcion="Maestro italiano del siglo XVII, autor de los manuscritos que convirtieron el ajedrez en una forma de espectáculo.", orden=1), body="""
Greco nació en Calabria hacia 1600 y pasó su vida viajando por Italia, Francia e Inglaterra, jugando contra nobles y escribiendo manuscritos que se copiaron durante generaciones. Sus partidas no eran tratados: eran demostraciones de que el tablero podía ser un escenario.

Su legado es la combinación como forma de conocimiento. Antes de Greco, el ajedrez se explicaba por reglas; después de él, también por imágenes. Los románticos lo adoptaron como antepasado y los manuales lo citan cuando quieren recordar que la táctica puede ser bella.
"""),
    dict(slug="philidor", fm=dict(nombre="Philidor", completo="François-André Danican Philidor", nacimiento=1726, muerte=1795, pais="Francia", escuela="preclasica", estilo="Estratégico y posicional", epigrafe="Los peones son el alma del ajedrez.", descripcion="Músico, compositor y el ajedrecista más famoso del siglo XVIII; el primero en pensar en estructuras.", orden=2), body="""
Philidor fue una figura del Siglo de las Luces: compositor de ópera, músico de la corte y jugador de ajedrez profesional cuando esa profesión apenas existía. Su *Analyse du jeu des échecs* (1749) fue el libro más influyente del siglo y sigue citándose por una sola frase: los peones son el alma del ajedrez.

También fue famoso por sus exhibiciones a la ciega, jugando varias partidas a la vez sin ver los tableros. En él conviven la ilustración y el espectáculo, la razón y el asombro. Es el puente entre el ajedrez antiguo y el moderno.
"""),
    dict(slug="sarratt", fm=dict(nombre="J. H. Sarratt", completo="Jacob Henry Sarratt", nacimiento=1772, muerte=1819, pais="Inglaterra", escuela="preclasica", estilo="Sistemático y didáctico", epigrafe="El ajedrez es una ciencia que se enseña.", descripcion="Profesor y traductor inglés, divulgador del ajedrez italiano y autor de un tratado que formó a una generación.", orden=3), body="""
Sarratt se llamaba a sí mismo profesor de ajedrez y vivía de enseñar, traducir y jugar. Su *Treatise on the Game of Chess* (1808) quiso ordenar el juego en reglas y sistemas, en una época en que los manuales empezaban a sustituir la tradición oral.

Su importancia es menos brillante que la de Philidor, pero igual de decisiva: ayudó a convertir el ajedrez en una materia enseñable. Sus traducciones de Greco y de los italianos circularon por toda Inglaterra y alimentaron a los románticos.
"""),
    dict(slug="staunton", fm=dict(nombre="Howard Staunton", completo="Howard Staunton", nacimiento=1810, muerte=1874, pais="Inglaterra", escuela="romantica", estilo="Clásico, sólido, polémico", epigrafe="El organizador de una época.", descripcion="El jugador inglés más fuerte de la década de 1840, autor del manual victoriano y organizador del gran torneo de Londres de 1851.", orden=10), body="""
Staunton fue mucho más que un jugador: fue editor, columnista, organizador y árbitro de modas. En 1843 venció a Saint-Amant en un match que se siguió como un acontecimiento nacional; en 1847 publicó el *Chess-Player's Handbook*, durante medio siglo el libro de cabecera de los aficionados.

Su relación con Morphy está entre las más incómodas de la historia del ajedrez. Staunton evitó el enfrentamiento y la leyenda lo castigó. Pero su obra como divulgador y su papel en la profesionalización del juego son indiscutibles.
"""),
    dict(slug="anderssen", fm=dict(nombre="Adolf Anderssen", completo="Karl Ernst Adolf Anderssen", nacimiento=1818, muerte=1879, pais="Alemania", escuela="romantica", estilo="Ataque puro, sacrificio", epigrafe="El hombre que jugó dos partidas inmortales.", descripcion="Maestro alemán, profesor de matemáticas y autor de la Inmortal y la Siempreviva, las dos partidas emblemáticas del romanticismo.", orden=11), body="""
Anderssen era profesor de matemáticas en Breslau y jugaba al ajedrez como quien resuelve un problema con fuego. En 1851, durante el primer gran torneo internacional de Londres, jugó la partida que la historia llamaría la Inmortal. Un año después, en Berlín, compuso la Siempreviva.

No fue un profesional ni un teórico sistemático. Fue un artista del ataque, capaz de sacrificar piezas por una idea. Su derrota ante Morphy en 1858 marcó el fin de una era, pero sus partidas siguen siendo la puerta de entrada al ajedrez romántico.
"""),
    dict(slug="morphy", fm=dict(nombre="Paul Morphy", completo="Paul Charles Morphy", nacimiento=1837, muerte=1884, pais="Estados Unidos", escuela="romantica", estilo="Claridad, iniciativa, precisión", epigrafe="El genio que jugaba como si el tablero fuera transparente.", descripcion="Abogado y ajedrecista de Nueva Orleans, campeón informal del mundo tras su gira europea de 1858.", orden=12), body="""
Morphy aprendió a jugar mirando partidas y se convirtió, antes de los veintiún años, en el mejor jugador del mundo. En 1857 ganó el Primer Congreso Americano de Ajedrez; en 1858 viajó a Europa y derrotó a todos los grandes, incluido Anderssen, con una superioridad que parecía de otro planeta.

Su estilo no era complicado: era inevitable. Desarrollaba con rapidez, abría columnas y castigaba cada imprecisión. Después de 1859 abandonó la competición, frustrado por no poder vivir del juego y por un mundo que no sabía qué hacer con su genio. Murió en 1884, en Nueva Orleans, a los cuarenta y siete años.
"""),
    dict(slug="steinitz", fm=dict(nombre="Wilhelm Steinitz", completo="Wilhelm Steinitz", nacimiento=1836, muerte=1900, pais="Austria/Estados Unidos", escuela="clasica", estilo="Posicional y científico", epigrafe="El primer campeón del mundo y el primer hereje del romanticismo.", descripcion="Teórico austríaco nacionalizado estadounidense, campeón mundial entre 1886 y 1894 y fundador de la escuela moderna.", orden=20), body="""
Steinitz llegó a Londres en 1862 y se enfrentó a la generación romántica con una idea nueva: la posición importa más que la combinación. Durante años fue ridiculizado por sus teorías; después, sus victorias lo convirtieron en el primer campeón mundial oficial, en 1886.

Su *Modern Chess Instructor* (1889) es la carta fundacional de la escuela clásica. Enseñó a acumular ventajas, a defender con precisión y a desconfiar de los ataques sin base. Murió en la pobreza, pero su sombra está en todos los manuales del siglo XX.
"""),
    dict(slug="lasker-emanuel", fm=dict(nombre="Emanuel Lasker", completo="Emanuel Lasker", nacimiento=1868, muerte=1941, pais="Alemania", escuela="clasica", estilo="Práctico, psicológico, universal", epigrafe="El campeón que jugaba contra el rival, no solo contra las piezas.", descripcion="Campeón mundial durante veintisiete años, matemático y filósofo, autor de una obra que piensa el ajedrez como lucha.", orden=21), body="""
Lasker fue campeón del mundo desde 1894 hasta 1921, el reinado más largo de la historia. No fue el más brillante de su generación, pero sí el más difícil de vencer: adaptaba su juego al rival, aceptaba posiciones incómodas y encontraba recursos donde otros abandonaban.

Doctor en matemáticas y filósofo aficionado, escribió sobre el ajedrez como una forma de conflicto humano. Su *Manual of Chess* (1925) es menos un curso que una meditación. Su influencia se extiende a la psicología deportiva y a la idea de que el estilo también es una arma.
"""),
    dict(slug="tarrasch", fm=dict(nombre="Siegbert Tarrasch", completo="Siegbert Tarrasch", nacimiento=1862, muerte=1934, pais="Alemania", escuela="clasica", estilo="Dogmático y pedagógico", epigrafe="El gran maestro del centro y de la claridad.", descripcion="Médico y ajedrecista alemán, uno de los mejores jugadores del cambio de siglo y el pedagogo más influyente de la escuela clásica.", orden=22), body="""
Tarrasch fue el gran divulgador de Steinitz. Convirtió las ideas posicionales en reglas claras —ocupa el centro, desarrolla las piezas, no muevas dos veces la misma pieza— y las enseñó con una seguridad que rozaba la fe. Fue uno de los mejores jugadores del mundo, aunque perdió el match por el título ante Lasker en 1908.

Su dogmatismo lo volvió vulnerable al hipermodernismo, que ridiculizó sus certezas. Pero sus libros siguen siendo modelos de pedagogía: claros, ordenados, apasionados. Enseñó a generaciones a pensar antes de calcular.
"""),
    dict(slug="capablanca", fm=dict(nombre="José Raúl Capablanca", completo="José Raúl Capablanca y Graupera", nacimiento=1888, muerte=1942, pais="Cuba", escuela="universal", estilo="Sencillo, técnico, elegante", epigrafe="Ganaba sin que el rival supiera cuándo había perdido.", descripcion="Campeón mundial cubano, símbolo de la técnica natural y autor de los manuales más claros del siglo XX.", orden=30), body="""
Capablanca aprendió a jugar a los cuatro años y se convirtió en campeón del mundo en 1921, tras derrotar a Lasker. Su estilo parecía sencillo porque eliminaba lo superfluo: cambiaba piezas cuando convenía, simplificaba posiciones y ganaba finales con una precisión de relojero.

Su fama de invencible se rompió ante Alekhine en 1927, en un match que lo sorprendió mal preparado. Pero su obra —*Chess Fundamentals*, *My Chess Career*— sigue siendo la mejor puerta de entrada a la técnica. Enseñó que la elegancia consiste en no hacer de más.
"""),
    dict(slug="alekhine", fm=dict(nombre="Alexander Alekhine", completo="Alexander Alexandrovich Alekhine", nacimiento=1892, muerte=1946, pais="Rusia/Francia", escuela="universal", estilo="Imaginativo, combinativo, profundo", epigrafe="La combinación como consecuencia lógica.", descripcion="Campeón mundial ruso-francés, famoso por sus análisis y por su capacidad de encontrar recursos imposibles.", orden=31), body="""
Alekhine fue el único campeón del mundo que murió con el título en posesión. Nacido en Moscú, emigró tras la revolución y construyó una carrera europea hecha de torneos brillantes y preparación obsesiva. En 1927 venció a Capablanca contra todo pronóstico; recuperó el título en 1937.

Su ajedrez es una mezcla de cálculo y fantasía. Sus comentarios, llenos de hallazgos y de pequeñas trampas narrativas, son una de las grandes obras literarias del juego. Leer a Alekhine es aprender a mirar una posición varias veces.
"""),
    dict(slug="nimzowitsch", fm=dict(nombre="Aron Nimzowitsch", completo="Aron Nimzowitsch", nacimiento=1886, muerte=1935, pais="Letonia/Dinamarca", escuela="hipermoderna", estilo="Profiláctico, original, polémico", epigrafe="Impedir que el rival juegue también es jugar.", descripcion="Teórico letón-danés, fundador de la escuela hipermoderna y autor de Mi Sistema, uno de los libros más influyentes del siglo XX.", orden=40), body="""
Nimzowitsch nació en Riga, vivió en Copenhague y pasó la vida discutiendo con la escuela clásica. Su idea central era que el centro no debía ocuparse siempre: a veces era mejor controlarlo a distancia y dejar que el rival se sobreextendiera.

*My System* (1925) convirtió esa intuición en un edificio teórico: profilaxis, bloqueo, sobreprotección, peones colgantes. Su estilo era irregular y genial, capaz de perder partidas absurdas y ganar obras maestras. Fue un polemista formidable y un maestro de la explicación metafórica.
"""),
    dict(slug="reti", fm=dict(nombre="Richard Réti", completo="Richard Réti", nacimiento=1889, muerte=1929, pais="Checoslovaquia", escuela="hipermoderna", estilo="Estratégico, flexible, moderno", epigrafe="El centro se conquista desde lejos.", descripcion="Maestro checoslovaco, divulgador de las ideas hipermodernas y autor de una de las partidas más elegantes del siglo.", orden=41), body="""
Réti nació en Pezinok, entonces Hungría y hoy Eslovaquia, y desarrolló su carrera en Viena y Praga. Fue uno de los primeros en explicar al gran público las ideas hipermodernas: controlar el centro con piezas y peones laterales, en lugar de ocuparlo de inmediato.

Su partida contra Tartakower en Viena 1910 es una miniatura perfecta: un sacrificio de dama que termina en mate en once jugadas. Murió a los cuarenta años, dejando una obra breve pero decisiva. Su nombre sigue unido a la apertura que popularizó y a una manera flexible de entender el espacio.
"""),
    dict(slug="znosko-borovsky", fm=dict(nombre="Eugene Znosko-Borovsky", completo="Evgeny Aleksandrovich Znosko-Borovsky", nacimiento=1884, muerte=1954, pais="Rusia/Francia", escuela="universal", estilo="Claro, pedagógico, crítico", epigrafe="El ajedrez también se piensa con palabras.", descripcion="Maestro ruso emigrado a Francia, crítico y autor de libros que enseñaron a planificar a generaciones.", orden=32), body="""
Znosko-Borovsky fue un maestro fuerte, pero su verdadera vocación era explicar. Tras dejar Rusia, se instaló en París y escribió una serie de libros —sobre el medio juego, las aperturas, los finales— que se leyeron en toda Europa por su claridad y su elegancia.

Su idea central era que el ajedrez exige orientación antes que cálculo: saber qué tipo de posición tienes, qué piezas valen más, dónde está el verdadero conflicto. Sus libros son una escuela de criterio, no de memorización.
"""),
    dict(slug="tal", fm=dict(nombre="Mikhail Tal", completo="Mikhail Nekhemyevich Tal", nacimiento=1936, muerte=1992, pais="Unión Soviética/Letonia", escuela="sovietica", estilo="Sacrificio, iniciativa, riesgo", epigrafe="El mago de Riga.", descripcion="Campeón mundial soviético-letón, el jugador más creativo de su generación y símbolo del ajedrez como aventura.", orden=50), body="""
Tal se convirtió en campeón del mundo en 1960, a los veintitrés años, derrotando a Botvinnik con un estilo que parecía incompatible con el ajedrez profesional: sacrificios especulativos, ataques sin cálculo completo, una confianza absoluta en la iniciativa.

Su salud frágil y su juego irregular le impidieron dominar durante décadas, pero su influencia fue enorme. Mostró que el ajedrez podía ser una experiencia emocional sin dejar de ser competitivo. Sus partidas siguen leyéndose como novelas de aventuras.
"""),
    dict(slug="fischer", fm=dict(nombre="Robert J. Fischer", completo="Robert James Fischer", nacimiento=1943, muerte=2008, pais="Estados Unidos", escuela="universal", estilo="Precisión, preparación, voluntad", epigrafe="El jugador que convirtió el ajedrez en un duelo total.", descripcion="Campeón mundial estadounidense, dominador absoluto del ciclo 1970-1972 y figura central de la Guerra Fría ajedrecística.", orden=60), body="""
Fischer aprendió a jugar solo, leyendo manuales, y se convirtió en el mejor jugador del mundo con una mezcla de memoria, preparación y una voluntad feroz. En 1972 venció a Boris Spassky en Reikiavik, en el match más famoso de la historia, y se retiró poco después.

Su ajedrez era exacto y sin concesiones. Sus libros y sus partidas —comentadas con una franqueza brutal— siguen siendo material de estudio. Su vida posterior, marcada por el aislamiento y la polémica, añadió una sombra trágica a una de las carreras más brillantes del siglo.
"""),
    dict(slug="gukesh", fm=dict(nombre="Gukesh D", completo="Dommaraju Gukesh", nacimiento=2006, pais="India", escuela="contemporanea", estilo="Sereno, profundo, contemporáneo", epigrafe="La calma como forma de ataque.", descripcion="Ajedrecista indio, el campeón del mundo más joven de la historia tras vencer a Ding Liren en 2024.", orden=70), body="""
Gukesh nació en Chennai en 2006, en la misma ciudad que Viswanathan Anand, y creció en la generación de los motores y las bases de datos. A los dieciocho años ganó el Torneo de Candidatos y después venció a Ding Liren en el campeonato del mundo de 2024, convirtiéndose en el campeón más joven de la historia.

Su estilo no es el de un romántico del sacrificio, pero tiene algo que sí emparenta con esa tradición: una serenidad que desarma. Juega posiciones largas, acepta el riesgo cuando hace falta y rara vez parece tener prisa. En un ajedrez saturado de información, su calma es una forma de estilo.
"""),
]

ESCUELAS = [
    dict(slug="preclasica", fm=dict(nombre="Preclásica", epigrafe="Del manuscrito al café.", periodo="1475–1830", ideas=["El ajedrez como espejo del mundo", "La combinación como espectáculo", "Los manuales y la memoria", "La partida como conversación"], descripcion="La larga infancia del ajedrez moderno: tratados, cafés, jugadores itinerantes y una fe absoluta en la belleza.", orden=1), body="""
Antes de los campeonatos, antes de los relojes y de las bases de datos, el ajedrez se transmitía en manuscritos y se jugaba en cafés. La escuela preclásica no es un estilo cerrado, sino un periodo: el de Philidor, Greco, Sarratt y los primeros teóricos, cuando el juego todavía se pensaba como una combinación de ciencia y conversación.

En esta época nacen los grandes temas: el valor del peón, la importancia del centro, la diferencia entre ataque y posición. También nacen los mitos: Caïssa, los reyes orientales, el ajedrez como regalo de los dioses.

Leer a los preclásicos es entender que la modernidad no empieza de cero. Muchas de nuestras ideas más queridas ya estaban ahí, esperando a que alguien las dijera con claridad.
"""),
    dict(slug="romantica", fm=dict(nombre="Romántica", epigrafe="El sacrificio como argumento.", periodo="1830–1880", ideas=["El ataque como moral", "La iniciativa por encima del material", "La belleza como prueba de verdad", "El café y el club como escenarios"], descripcion="La época de Anderssen y Morphy: el ajedrez como arte del riesgo y la combinación.", orden=2), body="""
El romanticismo ajedrecístico no fue una escuela con manifiesto, sino una sensibilidad. En el siglo XIX, los mejores jugadores compartían una fe: la partida debía ser una obra de arte, y el sacrificio era su forma más alta. Anderssen y Morphy son sus dos caras: el primero, el artista del fuego; el segundo, el genio de la claridad.

Esta época produjo las partidas más citadas de la historia: la Inmortal, la Siempreviva, la Ópera. También produjo una prensa vibrante, clubes, cafés y una idea del jugador como personaje público.

El romanticismo fue criticado por los clásicos por imprudente. Pero su legado sigue vivo cada vez que alguien sacrifica una pieza por una idea. No es nostalgia: es una manera de entender el juego.
"""),
    dict(slug="clasica", fm=dict(nombre="Clásica", epigrafe="La posición como ciencia.", periodo="1880–1910", ideas=["La acumulación de ventajas", "El centro y las casillas débiles", "La defensa como arte", "El método antes que la inspiración"], descripcion="Steinitz, Lasker y Tarrasch: el nacimiento del ajedrez posicional y de la figura del profesional.", orden=3), body="""
Steinitz fue el hereje que cambió el juego. Frente a la fe romántica en el ataque, propuso una idea menos espectacular y más profunda: las posiciones tienen leyes, y el jugador debe acumular pequeñas ventajas antes de arriesgar. La escuela clásica convirtió esa intuición en método.

Lasker y Tarrasch desarrollaron el programa: el primero con una flexibilidad psicológica, el segundo con un dogmatismo pedagógico. Juntos enseñaron a defender, a simplificar, a valorar el peón y a desconfiar de las combinaciones sin base.

El clasicismo no eliminó la belleza: la hizo más difícil. Sus mejores partidas no brillan por un golpe, sino por la sensación de que todo encaja.
"""),
    dict(slug="hipermoderna", fm=dict(nombre="Hipermoderna", epigrafe="El centro se conquista desde lejos.", periodo="1910–1930", ideas=["Controlar sin ocupar", "La profilaxis", "El bloqueo", "La iniciativa como activo duradero"], descripcion="Nimzowitsch y Réti: la revolución que desplazó el centro y cambió el vocabulario del ajedrez.", orden=4), body="""
A principios del siglo XX, un grupo de jóvenes maestros —Nimzowitsch, Réti, Grünfeld, Bogoljubow— empezó a cuestionar el dogma central de la escuela clásica: que había que ocupar el centro con peones. Su propuesta era más sutil: controlarlo a distancia y dejar que el rival se sobreextendiera.

De esa idea nacieron conceptos que hoy usamos sin pensar: profilaxis, bloqueo, sobreprotección, peón colgante, casilla fuerte. También nació un nuevo placer: el de las posiciones flexibles, llenas de tensión y de planes ocultos.

La escuela hipermoderna fue polémica, pero transformó el ajedrez para siempre. Sin ella no se entienden las aperturas modernas ni la sensibilidad contemporánea.
"""),
    dict(slug="universal", fm=dict(nombre="Universal", epigrafe="La técnica sin dogma.", periodo="1920–1950", ideas=["La sencillez como virtud", "El final como fundamento", "La técnica al servicio de la belleza", "El estilo personal por encima de la escuela"], descripcion="Capablanca, Alekhine y los grandes técnicos: el ajedrez como oficio y como arte sin etiquetas.", orden=5), body="""
La escuela universal es menos una doctrina que una actitud: tomar lo mejor de cada tradición y ponerlo al servicio de la posición concreta. Capablanca la encarna en su forma más pura: sencillez, técnica, finales impecables. Alekhine, en su forma más imaginativa: cálculo profundo y combinaciones inesperadas.

Después de la Primera Guerra Mundial, el ajedrez se profesionalizó y se globalizó. Los jugadores viajaban, escribían, enseñaban. La técnica se refinó hasta extremos asombrosos, pero la belleza siguió siendo un criterio de valor.

Esta escuela nos enseñó que no hay una única manera correcta de jugar. Hay posiciones, y hay jugadores. La maestría consiste en escuchar a ambas.
"""),
    dict(slug="sovietica", fm=dict(nombre="Soviética", epigrafe="El laboratorio colectivo.", periodo="1930–1990", ideas=["La preparación sistemática", "El entrenamiento como ciencia", "La escuela como institución", "El ataque como expresión"], descripcion="La escuela que dominó el ajedrez mundial durante décadas, mezclando método científico y creatividad individual.", orden=6), body="""
Después de la Revolución, el ajedrez soviético se convirtió en un proyecto de Estado: escuelas, torneos, entrenadores, becas. El resultado fue una hegemonía que duró desde los años treinta hasta la caída de la URSS, con nombres como Botvinnik, Smyslov, Tal, Petrosian, Spassky y Kasparov.

La escuela soviética combinó el rigor clásico con una preparación colectiva sin precedentes. Sus jugadores estudiaban aperturas en equipo, analizaban finales con métodos científicos y se entrenaban como atletas. Pero también produjo a Tal, el artista del sacrificio, y a una generación de jugadores con estilos irrepetibles.

Su legado es ambivalente: método y burocracia, creatividad y control. Pero su influencia en el ajedrez moderno es indiscutible.
"""),
    dict(slug="contemporanea", fm=dict(nombre="Contemporánea", epigrafe="La calma del motor.", periodo="1990–hoy", ideas=["La preparación con máquinas", "La defensa precisa", "El juego posicional de largo aliento", "La juventud como nueva escuela"], descripcion="La era de los motores, la información total y una nueva generación que juega con serenidad y profundidad.", orden=7), body="""
El ajedrez contemporáneo vive dentro de una contradicción fértil: nunca hubo tanta información disponible y nunca fue tan difícil sorprender. Los motores lo calculan todo, las bases de datos lo recuerdan todo, y sin embargo las partidas siguen decidiéndose por ideas, nervios y estilo.

La generación actual —Carlsen, Ding, Gukesh, Firouzja, Abdusattorov— creció con las máquinas y desarrolló una relación distinta con el riesgo: menos dogmatismo, más flexibilidad, una confianza tranquila en que la posición siempre tiene recursos.

Gukesh, el campeón más joven de la historia, encarna esa calma. No juega como un romántico del sacrificio, pero su serenidad tiene algo de la vieja idea: el ajedrez es una conversación larga, y hay que saber escuchar.
"""),
]

for m in MAESTROS:
    write(os.path.join(OUT_M, f"{m['slug']}.mdx"), m["fm"], m["body"])
for e in ESCUELAS:
    write(os.path.join(OUT_E, f"{e['slug']}.mdx"), e["fm"], e["body"])

print(f"{len(MAESTROS)} maestros y {len(ESCUELAS)} escuelas escritos")
