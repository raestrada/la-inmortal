#!/usr/bin/env python3
"""Genera las partidas clásicas y las rutas de lectura."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_P = os.path.join(ROOT, "src", "content", "partidas")
OUT_R = os.path.join(ROOT, "src", "content", "rutas")
os.makedirs(OUT_P, exist_ok=True)
os.makedirs(OUT_R, exist_ok=True)

def write(path, fm, body):
    lines = ["---"]
    for key, value in fm.items():
        if value is None:
            continue
        lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    lines.append("")
    lines.append(body.strip())
    lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

PARTIDAS = [
    dict(
        slug="la-inmortal",
        fm=dict(
            titulo="La Inmortal",
            subtitulo="Anderssen–Kieseritzky, Londres 1851",
            blanca="Adolf Anderssen",
            negra="Lionel Kieseritzky",
            evento="Partida informal",
            lugar="Londres",
            anio=1851,
            resultado="1–0",
            eco="C33",
            descripcion="El sacrificio de dama más famoso de la historia: tres piezas menores y una torre por una idea.",
            momentoClave="18.Bd6!! deja a la dama en prise y abre la diagonal que terminará en mate.",
            maestros=["anderssen"],
            libros=["staunton-handbook"],
            orden=1,
            destacada=True,
            pgn="""[Event "Londres"]
[Site "Londres"]
[Date "1851.??.??"]
[White "Adolf Anderssen"]
[Black "Lionel Kieseritzky"]
[Result "1-0"]

1.e4 e5 2.f4 exf4 3.Bc4 Qh4+ 4.Kf1 b5 5.Bxb5 Nf6 6.Nf3 Qh6 7.d3 Nh5
8.Nh4 Qg5 9.Nf5 c6 10.g4 Nf6 11.Rg1 cxb5 12.h4 Qg6 13.h5 Qg5 14.Qf3 Ng8
15.Bxf4 Qf6 16.Nc3 Bc5 17.Nd5 Qxb2 18.Bd6 Bxg1 19.e5 Qxa1+ 20.Ke2 Na6
21.Nxg7+ Kd8 22.Qf6+ Nxf6 23.Be7# 1-0""",
        ),
        body="""
Hay partidas que se recuerdan por una jugada y partidas que se recuerdan por una idea. La Inmortal pertenece a las dos categorías. Anderssen sacrifica primero un alfil, después una torre, después la dama, y lo hace con una naturalidad que todavía desconcierta. No parece un cálculo: parece una forma de cortesía.

Kieseritzky, uno de los mejores jugadores de su tiempo, acepta el regalo y se defiende con lógica. Pero la lógica no sirve cuando el rival juega con una geometría distinta. En la jugada 18, Anderssen deja la dama colgando y mueve el alfil a d6. La posición se llena de amenazas; el rey negro empieza a caminar sin destino.

El final es una lección de coordinación: el caballo, el alfil y los peones menores construyen una red que ni la dama ni la torre pueden romper. Cuando llega el mate, no hay sorpresa, solo la sensación de que todo estaba escrito.

Esta partida no es un modelo técnico. Es un manifiesto. Nos dice que el ajedrez puede ser generoso, excesivo y hermoso, y que a veces la mejor jugada es la que cuenta una historia.
""",
    ),
    dict(
        slug="la-siempreviva",
        fm=dict(
            titulo="La Siempreviva",
            subtitulo="Anderssen–Dufresne, Berlín 1852",
            blanca="Adolf Anderssen",
            negra="Jean Dufresne",
            evento="Partida informal",
            lugar="Berlín",
            anio=1852,
            resultado="1–0",
            eco="C52",
            descripcion="El gambito Evans llevado al límite: una combinación de diez jugadas que termina en mate.",
            momentoClave="19.Rad1!! es la jugada que convierte una posición atractiva en una obra maestra.",
            maestros=["anderssen"],
            libros=["staunton-companion"],
            orden=2,
            destacada=True,
            pgn="""[Event "Berlín"]
[Site "Berlín"]
[Date "1852.??.??"]
[White "Adolf Anderssen"]
[Black "Jean Dufresne"]
[Result "1-0"]

1.e4 e5 2.Nf3 Nc6 3.Bc4 Bc5 4.b4 Bxb4 5.c3 Ba5 6.d4 exd4 7.O-O d3
8.Qb3 Qf6 9.e5 Qg6 10.Re1 Nge7 11.Ba3 b5 12.Qxb5 Rb8 13.Qa4 Bb6
14.Nbd2 Bb7 15.Ne4 Qf5 16.Bxd3 Qh5 17.Nf6+ gxf6 18.exf6 Rg8 19.Rad1 Qxf3
20.Rxe7+ Nxe7 21.Qxd7+ Kxd7 22.Bf5+ Ke8 23.Bd7+ Kf8 24.Bxe7# 1-0""",
        ),
        body="""
La Siempreviva es la hermana exuberante de la Inmortal. Anderssen vuelve a atacar, pero esta vez la combinación es más larga, más calculada y, si cabe, más teatral. El gambito Evans le da la iniciativa; Dufresne defiende con recursos; y en la jugada 19 aparece la chispa.

`19.Rad1!!` es una jugada de doble filo: ofrece la dama, abre la columna d y prepara una serie de sacrificios en cadena. La secuencia final —torre, dama, alfiles— es una de las más bellas de la historia del ajedrez. Cada pieza sacrificada cumple una función; ninguna sobra.

Lo notable es que Anderssen no juega contra un aficionado. Dufresne era un maestro competente, autor de libros y jugador de torneo. La combinación funciona porque es exacta, no porque el rival se equivoque.

Si la Inmortal es un poema, la Siempreviva es una ópera. Empieza con una disputa de apertura y termina con todos los actores en escena, incluido el rey, caminando hacia su destino.
""",
    ),
    dict(
        slug="la-partida-de-la-opera",
        fm=dict(
            titulo="La partida de la Ópera",
            subtitulo="Morphy–Duque de Brunswick y Conde Isouard, París 1858",
            blanca="Paul Morphy",
            negra="Duque de Brunswick y Conde Isouard",
            evento="Partida informal",
            lugar="París",
            anio=1858,
            resultado="1–0",
            eco="C41",
            descripcion="Diecisiete jugadas de claridad absoluta, jugadas durante una función de ópera.",
            momentoClave="16.Qb8+!! sacrifica la dama para desviar al caballo y rematar con Rd8#.",
            maestros=["morphy"],
            libros=["morphy-games", "morphy-exploits"],
            orden=3,
            destacada=True,
            pgn="""[Event "París"]
[Site "París"]
[Date "1858.??.??"]
[White "Paul Morphy"]
[Black "Duque de Brunswick y Conde Isouard"]
[Result "1-0"]

1.e4 e5 2.Nf3 d6 3.d4 Bg4 4.dxe5 Bxf3 5.Qxf3 dxe5 6.Bc4 Nf6 7.Qb3 Qe7
8.Nc3 c6 9.Bg5 b5 10.Nxb5 cxb5 11.Bxb5+ Nbd7 12.O-O-O Rd8 13.Rxd7 Rxd7
14.Rd1 Qe6 15.Bxd7+ Nxd7 16.Qb8+ Nxb8 17.Rd8# 1-0""",
        ),
        body="""
La leyenda dice que Morphy jugó esta partida en el palco del duque de Brunswick durante una representación de *Norma*, en la ópera de París. No sabemos si la música importaba; lo que sabemos es que la partida tiene la estructura de un aria: un tema, una variación, un final inevitable.

Morphy no hace nada extraordinario hasta la jugada 12. Desarrolla, cambia piezas, presiona. Sus rivales, dos aristócratas aficionados, se defienden con dignidad. Y entonces llega la secuencia: `13.Rxd7!`, `14.Rd1`, `15.Bxd7+`, `16.Qb8+!!`, `17.Rd8#`. Cuatro jugadas, cuatro sacrificios, un mate.

Lo que impresiona no es la dificultad, sino la limpieza. Cada pieza blanca participa; ninguna sobra. Es el ajedrez de Morphy en estado puro: la belleza como economía.

Esta partida es la mejor puerta de entrada para alguien que nunca ha visto ajedrez de alto nivel. Se puede explicar en cinco minutos y recordar toda la vida.
""",
    ),
    dict(
        slug="reti-tartakower-1910",
        fm=dict(
            titulo="El mate de Réti",
            subtitulo="Réti–Tartakower, Viena 1910",
            blanca="Richard Réti",
            negra="Savielly Tartakower",
            evento="Torneo de Viena",
            lugar="Viena",
            anio=1910,
            resultado="1–0",
            eco="B15",
            descripcion="Once jugadas, un sacrificio de dama y una lección de geometría.",
            momentoClave="9.Qd8+!! obliga al rey a capturar y abre la diagonal del alfil.",
            maestros=["reti"],
            libros=["nimzowitsch-system"],
            orden=4,
            pgn="""[Event "Viena"]
[Site "Viena"]
[Date "1910.??.??"]
[White "Richard Reti"]
[Black "Savielly Tartakower"]
[Result "1-0"]

1.e4 c6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Nf6 5.Qd3 e5 6.dxe5 Qa5+ 7.Bd2 Qxe5
8.O-O-O Nxe4 9.Qd8+ Kxd8 10.Bg5+ Kc7 11.Bd8# 1-0""",
        ),
        body="""
Réti tenía veintiún años cuando jugó esta partida en Viena. Tartakower, nueve años mayor, ya era un maestro conocido. La apertura es una Caro-Kann, una de esas defensas que parecen sólidas y tranquilas. En once jugadas, Réti la convierte en un mate de fantasía.

La clave es la jugada 9: `Qd8+!!`. La dama se entrega para atraer al rey a d8, donde quedará atrapado por los alfiles. Después de `10.Bg5+`, el rey debe ir a c7, y `11.Bd8#` cierra la red. Es un mate de geometría pura, sin piezas de más.

Lo que hace especial a esta partida no es solo la combinación, sino el contexto. Réti era un teórico de la escuela hipermoderna, un jugador que pensaba en estructuras y espacios. Verlo ganar con un mate de once jugadas recuerda que la estrategia y la táctica no son enemigas.

Es una miniatura perfecta: breve, elegante y sorprendente. Una de esas partidas que se aprenden de memoria sin proponérselo.
""",
    ),
]

RUTAS = [
    dict(
        slug="el-sacrificio-como-arte",
        fm=dict(
            titulo="El sacrificio como arte",
            descripcion="De Anderssen a Tal: un itinerario por la belleza de dar material por una idea.",
            epigrafe="Para los que creen que una partida puede ser generosa.",
            pasos=[
                dict(tipo="maestro", slug="anderssen", nota="El profesor de Breslau que convirtió el ataque en una forma de arte."),
                dict(tipo="partida", slug="la-inmortal", nota="El punto de partida: tres piezas por una idea."),
                dict(tipo="partida", slug="la-siempreviva", nota="La combinación como ópera, con todos los actores en escena."),
                dict(tipo="maestro", slug="morphy", nota="La otra cara: la claridad que gana sin necesidad de exagerar."),
                dict(tipo="libro", slug="morphy-games", nota="Sus partidas, comentadas por Löwenthal, siguen siendo una escuela."),
                dict(tipo="maestro", slug="tal", nota="El heredero del romanticismo en el siglo XX: riesgo, iniciativa, imaginación."),
                dict(tipo="ensayo", slug="jugar-bonito", nota="Una defensa del riesgo como forma de conocimiento."),
            ],
            orden=1,
        ),
        body="""
Este recorrido no es una historia cronológica del sacrificio, sino una conversación entre tres épocas. Anderssen representa el romanticismo puro; Morphy, su corrección clásica; Tal, la resurrección del riesgo en pleno ajedrez soviético.

Léelo en orden, pero no te preocupes por llegar al final. Cada paso es una puerta. Si una partida te detiene, quédate ahí. La ruta volverá a empezar cuando quieras.
""",
    ),
    dict(
        slug="la-revancha-de-las-piezas-pequenas",
        fm=dict(
            titulo="La revancha de las piezas pequeñas",
            descripcion="Los hipermodernos: cómo aprender a controlar el centro sin ocuparlo.",
            epigrafe="Para los que sospechan que las reglas tienen excepciones.",
            pasos=[
                dict(tipo="maestro", slug="nimzowitsch", nota="El hereje de Riga y su obsesión por la profilaxis."),
                dict(tipo="libro", slug="nimzowitsch-system", nota="El libro que cambió el vocabulario del ajedrez."),
                dict(tipo="maestro", slug="reti", nota="La flexibilidad como estilo de vida."),
                dict(tipo="partida", slug="reti-tartakower-1910", nota="Once jugadas para demostrar que la estrategia también puede ser espectacular."),
                dict(tipo="escuela", slug="hipermoderna", nota="El contexto: una revolución contra el dogma del centro."),
                dict(tipo="ensayo", slug="el-motor-como-herramienta", nota="Una reflexión sobre lo que las máquinas no pueden enseñar."),
            ],
            orden=2,
        ),
        body="""
La escuela hipermoderna es la gran revancha intelectual del ajedrez. Durante décadas, la regla parecía indiscutible: ocupa el centro con peones y desarrolla. Nimzowitsch y Réti demostraron que había otra manera: controlar a distancia, ceder espacio, esperar.

Esta ruta te lleva del manifiesto a la práctica. Empieza con el libro y termina con una partida de once jugadas. En el camino, descubrirás que muchas de las ideas que hoy usamos sin pensar nacieron de una discusión.
""",
    ),
    dict(
        slug="aprender-de-las-revistas-del-xix",
        fm=dict(
            titulo="Aprender de las revistas del XIX",
            descripcion="Un recorrido por la hemeroteca: el ajedrez contado mes a mes.",
            epigrafe="Para los que prefieren las conversaciones a los tratados.",
            pasos=[
                dict(tipo="revista", slug="le-palamede", nota="La primera gran revista de ajedrez, fundada en París en 1836."),
                dict(tipo="numero", slug="palamde-1836", nota="El volumen fundacional: una idea nueva, en papel."),
                dict(tipo="revista", slug="chess-players-chronicle", nota="La voz del ajedrez victoriano, dirigida por Staunton."),
                dict(tipo="revista", slug="la-strategie", nota="La elegancia francesa que sobrevivió hasta 1940."),
                dict(tipo="revista", slug="revista-de-ajedrez", nota="Una rareza hispanohablante de 1889."),
                dict(tipo="numero", slug="revista-1889", nota="El ajedrez en español a finales del siglo XIX."),
                dict(tipo="ensayo", slug="la-hemeroteca-como-novela", nota="Por qué leer revistas es leer una conversación."),
            ],
            orden=3,
        ),
        body="""
Las revistas no se leen como los libros. Se hojean, se saltan, se vuelven a abrir. Esta ruta propone un ritmo distinto: una colección por vez, un número por vez, sin la obligación de llegar al final.

Empieza en París, sigue en Londres, pasa por España y termina en una reflexión sobre la lectura. En el camino, verás cómo cambian las tipografías, los anuncios y las polémicas. El ajedrez se parece mucho a las revistas que lo contaron.
""",
    ),
    dict(
        slug="morphy-en-cinco-pasos",
        fm=dict(
            titulo="Morphy en cinco pasos",
            descripcion="El genio de Nueva Orleans: su vida, su obra y su silencio.",
            epigrafe="Para entrar al siglo XIX por la puerta más luminosa.",
            pasos=[
                dict(tipo="maestro", slug="morphy", nota="El jugador que ganó Europa y no supo qué hacer con la victoria."),
                dict(tipo="partida", slug="la-partida-de-la-opera", nota="Diecisiete jugadas de claridad absoluta."),
                dict(tipo="libro", slug="morphy-games", nota="Sus mejores partidas, reunidas por Löwenthal en 1860."),
                dict(tipo="libro", slug="morphy-exploits", nota="La crónica de su gira europea, escrita por un testigo."),
                dict(tipo="ensayo", slug="morphy-en-el-cafe", nota="El café de la Régence y la partida como conversación."),
            ],
            orden=4,
        ),
        body="""
Morphy es la puerta de entrada perfecta al ajedrez del siglo XIX. No necesitas conocer teoría, ni historia, ni aperturas. Solo necesitas mirar cómo se mueven sus piezas.

Esta ruta combina una biografía, una partida breve, una colección de partidas y una crónica de época. Al final, tendrás una idea bastante completa de quién fue y por qué sigue importando.
""",
    ),
    dict(
        slug="el-oficio-de-leer-posiciones",
        fm=dict(
            titulo="El oficio de leer posiciones",
            descripcion="Un plan de lectura para aprender a pensar antes de calcular.",
            epigrafe="Para los que quieren entender, no solo memorizar.",
            pasos=[
                dict(tipo="libro", slug="capablanca-fundamentals", nota="La técnica explicada con una claridad que no ha envejecido."),
                dict(tipo="libro", slug="znosko-middle", nota="El mapa del medio juego: orientarse antes de moverse."),
                dict(tipo="libro", slug="lasker-manual", nota="La filosofía de la lucha, escrita por un campeón del mundo."),
                dict(tipo="ensayo", slug="leer-ajedrez", nota="Una defensa de la lectura lenta."),
            ],
            orden=5,
        ),
        body="""
No todo el ajedrez es ataque. Hay una belleza más silenciosa: la de entender una posición, reconocer sus tensiones y elegir un plan. Esta ruta está pensada para quien quiere desarrollar esa mirada.

Los tres libros se complementan: Capablanca te da los fundamentos, Znosko-Borovsky te enseña a orientarte y Lasker te recuerda que el ajedrez es una lucha entre personas. El ensayo final propone una manera de leerlos.
""",
    ),
]

for p in PARTIDAS:
    write(os.path.join(OUT_P, f"{p['slug']}.mdx"), p["fm"], p["body"])
for r in RUTAS:
    write(os.path.join(OUT_R, f"{r['slug']}.mdx"), r["fm"], r["body"])

print(f"{len(PARTIDAS)} partidas y {len(RUTAS)} rutas escritas")
