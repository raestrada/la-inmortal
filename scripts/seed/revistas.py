#!/usr/bin/env python3
"""Genera la hemeroteca de La Inmortal."""
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_R = os.path.join(ROOT, "src", "content", "revistas")
OUT_N = os.path.join(ROOT, "src", "content", "numeros")
os.makedirs(OUT_R, exist_ok=True)
os.makedirs(OUT_N, exist_ok=True)

def fuente(iid):
    return {"nombre": "Internet Archive", "url": f"https://archive.org/details/{iid}", "id": iid}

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

REVISTAS = [
    dict(
        slug="le-palamede",
        fm=dict(
            titulo="Le Palamède",
            tituloOriginal="Le Palamède, revue mensuelle des échecs et autres jeux",
            pais="Francia",
            idioma="fr",
            desde=1836,
            hasta=1847,
            editor="Louis-Charles Mahé de La Bourdonnais y Jules Méry",
            periodicidad="Mensual",
            descripcion="La primera gran revista de ajedrez: el café, la literatura y la política de las piezas, en francés del siglo XIX.",
            fuente=fuente("palamde04unkngoog"),
            destacada=True,
            orden=1,
        ),
        body="""
Hay revistas que fundan un género. *Le Palamède* es una de ellas: apareció en París en 1836, impulsada por La Bourdonnais, el mejor jugador de su tiempo, y por el escritor Jules Méry. Su nombre invoca a Palamedes, el héroe griego a quien la leyenda atribuía la invención del juego.

En sus páginas conviven partidas, problemas, noticias de clubes y digresiones literarias. Es el ajedrez de los cafés y los salones, antes de que existieran los torneos modernos. También es un documento de la vida cultural francesa: aquí el ajedrez se discute como se discute una novela.

Leer una revista así es aceptar otra velocidad. No hay teoría resumida ni índices de novedades: hay una conversación que se prolonga mes a mes durante más de una década.
""",
    ),
    dict(
        slug="chess-players-chronicle",
        fm=dict(
            titulo="The Chess Player's Chronicle",
            tituloOriginal="The Chess Player's Chronicle",
            pais="Inglaterra",
            idioma="en",
            desde=1841,
            hasta=1856,
            editor="Howard Staunton",
            periodicidad="Mensual",
            descripcion="El órgano del ajedrez victoriano, dirigido por Staunton: la voz de una época que se creía definitiva.",
            fuente=fuente("chessplayerschr03unkngoog"),
            destacada=True,
            orden=2,
        ),
        body="""
Fundada en 1841 y dirigida por Howard Staunton, *The Chess Player's Chronicle* fue la revista que le dio voz al ajedrez victoriano. Sus páginas recogen partidas, correspondencia, problemas y polémicas con una seguridad que hoy resulta encantadora.

Staunton era un polemista formidable. Discutía con los jugadores franceses, con los aficionados indisciplinados y consigo mismo. La revista es, en ese sentido, un retrato de su carácter: ordenada, ambiciosa, un poco impaciente con el mundo.

También es una fuente esencial para entender cómo se profesionalizó el ajedrez en Inglaterra: los clubes, los matches, las suscripciones, los anuncios. La historia del juego se escribe también en estas páginas menudas.
""",
    ),
    dict(
        slug="la-strategie",
        fm=dict(
            titulo="La Stratégie",
            tituloOriginal="La Stratégie, journal d'échecs",
            pais="Francia",
            idioma="fr",
            desde=1867,
            hasta=1940,
            editor="Jean Préti",
            periodicidad="Mensual",
            descripcion="La gran revista francesa de entreguerras: análisis, torneos y una elegancia que sobrevivió a dos siglos.",
            fuente=fuente("lastratgie00pretgoog"),
            destacada=True,
            orden=3,
        ),
        body="""
*La Stratégie* nació en 1867, en un París que todavía discutía el legado de Morphy. Fundada por Jean Préti, se convirtió en una de las revistas de ajedrez más longevas y respetadas del mundo: siguió publicándose, con interrupciones, hasta 1940.

Su estilo es reconocible: análisis serios, crónicas de torneo, problemas y una atención constante a la cultura ajedrecística. No buscaba el escándalo; buscaba la precisión y, cuando era posible, la belleza.

Leer sus primeros volúmenes es asomarse a la construcción del ajedrez moderno: las aperturas se sistematizan, los campeonatos se institucionalizan, los jugadores empiezan a viajar por Europa como profesionales.
""",
    ),
    dict(
        slug="deutsche-schachzeitung",
        fm=dict(
            titulo="Deutsche Schachzeitung",
            tituloOriginal="Deutsche Schachzeitung",
            pais="Alemania",
            idioma="de",
            desde=1846,
            hasta=1988,
            editor="Berliner Schachgesellschaft",
            periodicidad="Mensual",
            descripcion="La revista alemana por excelencia: erudición, teoría y la escuela que convirtió el ajedrez en ciencia.",
            fuente=fuente("deutscheschachz02unkngoog"),
            destacada=True,
            orden=4,
        ),
        body="""
Pocas publicaciones han acompañado tanto tiempo la historia del ajedrez. La *Deutsche Schachzeitung* nació en 1846 en Berlín y vivió, con distintos nombres y editores, hasta 1988. Fue el gran órgano de la escuela alemana: riguroso, teórico, a veces severo.

Sus páginas son una mina para entender la evolución de las aperturas y del pensamiento posicional. También son un testimonio de la vida ajedrecística centroeuropea: clubes, torneos, correspondencia, problemas.

Leerla hoy exige paciencia con la letra gótica y con el alemán del XIX, pero recompensa. Aquí se ve cómo una comunidad intelectual convierte un juego en una disciplina.
""",
    ),
    dict(
        slug="wiener-schachzeitung",
        fm=dict(
            titulo="Wiener Schachzeitung",
            tituloOriginal="Wiener Schachzeitung",
            pais="Austria",
            idioma="de",
            desde=1878,
            hasta=1918,
            editor="Varios editores",
            periodicidad="Mensual",
            descripcion="El ajedrez de Viena: café, bohemia y una de las escenas más fértiles de Europa central.",
            fuente=fuente("wienerschachzei00schagoog"),
            destacada=True,
            orden=5,
        ),
        body="""
Viena fue, entre finales del XIX y principios del XX, una de las capitales mundiales del ajedrez. La *Wiener Schachzeitung* recogió esa efervescencia con crónicas, partidas y problemas, en una ciudad donde el café era una institución y la conversación un deporte.

Sus volúmenes permiten seguir la formación de la escuela austríaca y el cruce de ideas entre Viena, Berlín y Budapest. También muestran el lado social del juego: los torneos de café, las simultáneas, los clubes de barrio.

Es una revista para hojear sin prisa, dejándose llevar por los nombres y las posiciones. El ajedrez centroeuropeo tiene aquí su banda sonora.
""",
    ),
    dict(
        slug="american-chess-magazine",
        fm=dict(
            titulo="American Chess Magazine",
            tituloOriginal="American Chess Magazine",
            pais="Estados Unidos",
            idioma="en",
            desde=1897,
            hasta=1899,
            editor="Varios editores",
            periodicidad="Mensual",
            descripcion="El fin de siglo neoyorquino: torneos, clubes y la ambición de un ajedrez americano propio.",
            fuente=fuente("americanchessma00unkngoog"),
            orden=6,
        ),
        body="""
A finales del siglo XIX, el ajedrez estadounidense buscaba su lugar en el mundo. La *American Chess Magazine* fue uno de sus intentos más serios: una publicación mensual que combinaba partidas, noticias y ensayos, con la mirada puesta en Europa pero con orgullo local.

Sus páginas reflejan la energía de los clubes de Nueva York, Boston y Filadelfia, y la circulación de ideas entre ambos lados del Atlántico. También muestran cómo se construyó la figura del maestro profesional americano.

Es una ventana breve —duró apenas unos años— pero intensa. Ideal para quien quiera entender el ajedrez de fin de siglo sin quedarse solo en Europa.
""",
    ),
    dict(
        slug="british-chess-magazine",
        fm=dict(
            titulo="British Chess Magazine",
            tituloOriginal="The British Chess Magazine",
            pais="Inglaterra",
            idioma="en",
            desde=1881,
            hasta=None,
            editor="Varios editores",
            periodicidad="Mensual",
            descripcion="La revista de ajedrez más antigua que sigue viva: más de un siglo de partidas, personas y opiniones.",
            fuente=fuente("britishchessmag02unkngoog"),
            destacada=True,
            orden=7,
        ),
        body="""
Fundada en 1881, la *British Chess Magazine* es la publicación de ajedrez más antigua que continúa editándose. Ha visto pasar a todos los campeones del mundo y ha sobrevivido a guerras, modas y cambios de formato sin perder su carácter.

Sus primeros volúmenes son especialmente interesantes: el ajedrez victoriano tardío, la llegada de la escuela moderna, los debates sobre Steinitz y Lasker. Hay partidas comentadas con una minuciosidad que hoy resulta conmovedora.

Leer una revista centenaria es una forma de entender la continuidad del juego. Las piezas cambian de manos, pero las preguntas siguen siendo las mismas.
""",
    ),
    dict(
        slug="westminster-papers",
        fm=dict(
            titulo="Westminster Papers",
            tituloOriginal="Westminster Papers: A Monthly Journal of Chess, Whist, Games of Skill and the Drama",
            pais="Inglaterra",
            idioma="en",
            desde=1871,
            hasta=1879,
            editor="Westminster Chess Club",
            periodicidad="Mensual",
            descripcion="Ajedrez, whist, teatro y vida de club: una revista victoriana que entendía los juegos como cultura.",
            fuente=fuente("westminsterpape05londgoog"),
            orden=8,
        ),
        body="""
El título completo lo dice todo: *A Monthly Journal of Chess, Whist, Games of Skill and the Drama*. Los *Westminster Papers* no separaban el ajedrez de las otras artes de la mesa y del escenario. Era una publicación de club, hecha por socios para socios, con una mezcla deliciosa de partidas, chismes y crítica teatral.

Para el historiador, es una fuente valiosa sobre la sociabilidad victoriana. Para el lector curioso, es una máquina del tiempo: anuncios, cartas, problemas y discusiones que revelan cómo se vivía el juego.

Si te interesa el ajedrez como práctica cultural, esta revista es un hallazgo. Aquí no hay solo campeones: hay tardes, amigos y una idea amplia de lo que significa jugar.
""",
    ),
    dict(
        slug="brentanos-chess-monthly",
        fm=dict(
            titulo="Brentano's Chess Monthly",
            tituloOriginal="Brentano's Chess Monthly",
            pais="Estados Unidos",
            idioma="en",
            desde=1881,
            hasta=1881,
            editor="Brentano's",
            periodicidad="Mensual",
            descripcion="Un mensuario neoyorquino de 1881: el ajedrez elegante de las librerías y los salones.",
            fuente=fuente("brentanoschessmo01unse"),
            orden=9,
        ),
        body="""
Brentano's era una librería y editorial neoyorquina conocida por difundir la cultura europea en Estados Unidos. Su *Chess Monthly* de 1881 es un objeto breve y encantador: partidas, problemas y noticias, con una tipografía cuidada y un tono de salón.

No tuvo la ambición enciclopédica de otras revistas, pero sí una elegancia propia. Es el ajedrez de las mesas de mármol y las vidrieras, a medio camino entre el club y la librería.

Para el coleccionista, es una joya menor. Para el lector, una puerta a un mundo donde el ajedrez se compraba junto a las novelas.
""",
    ),
    dict(
        slug="revista-de-ajedrez",
        fm=dict(
            titulo="Revista de Ajedrez",
            tituloOriginal="Revista de Ajedrez",
            pais="España",
            idioma="es",
            desde=1889,
            hasta=None,
            editor="Varios editores",
            periodicidad="Mensual",
            descripcion="Una de las pocas revistas españolas del XIX digitalizadas: el ajedrez en castellano, entre la tradición y la modernidad.",
            fuente=fuente("RevistaDeAjedrezVol.11889"),
            destacada=True,
            orden=10,
        ),
        body="""
La prensa ajedrecística en español del siglo XIX es escasa y dispersa. Por eso este primer volumen de la *Revista de Ajedrez*, publicado en 1889, tiene un valor especial: es una de las pocas colecciones digitalizadas que permiten escuchar el ajedrez de la época en nuestra lengua.

Sus páginas combinan partidas, problemas y comentarios, con un tono didáctico y cierta solemnidad decimonónica. También muestran la relación entre el ajedrez español y las corrientes europeas: Francia, Alemania, Inglaterra.

Leerla es recuperar una parte olvidada de nuestra historia cultural. El ajedrez hispanohablante tiene raíces antiguas; esta revista es una de ellas.
""",
    ),
    dict(
        slug="deutsches-wochenschach",
        fm=dict(
            titulo="Deutsches Wochenschach",
            tituloOriginal="Deutsches Wochenschach und Berliner Schachzeitung",
            pais="Alemania",
            idioma="de",
            desde=1885,
            hasta=1925,
            editor="Varios editores",
            periodicidad="Semanal",
            descripcion="El semanario alemán: la actualidad del ajedrez a la velocidad de la prensa de fin de siglo.",
            fuente=fuente("deutscheswochen00ranngoog"),
            orden=11,
        ),
        body="""
El *Deutsches Wochenschach* fue el intento de llevar el ajedrez al ritmo de la prensa semanal: noticias breves, partidas recientes, problemas y comentarios. Nació en 1885 y se fusionó con la *Berliner Schachzeitung*, convertida en una de las publicaciones más completas de su tiempo.

Su formato semanal lo hace especialmente vivo. Aquí se ve el ajedrez como acontecimiento: un match que empieza, una polémica que estalla, un problema que se discute durante días.

Para el lector actual, es una fuente magnífica para reconstruir la vida cotidiana del ajedrez alemán. Menos monumental que la *Deutsche Schachzeitung*, más inmediata.
""",
    ),
    dict(
        slug="shakhmatny-listok",
        fm=dict(
            titulo="Shakhmatny Listok",
            tituloOriginal="Шахматный листок",
            pais="Unión Soviética",
            idioma="ru",
            desde=1926,
            hasta=None,
            editor="Varios editores",
            periodicidad="Mensual",
            descripcion="El ajedrez soviético de los años veinte: la escuela que convertiría el juego en un proyecto colectivo.",
            fuente=fuente("shakhmatnyi_listok_1926"),
            orden=12,
        ),
        body="""
En 1926, el ajedrez soviético empezaba a organizarse como una empresa del Estado. *Shakhmatny Listok* —la hoja de ajedrez— es un testimonio de ese momento: partidas, instrucción, propaganda y una fe casi religiosa en el poder formativo del juego.

Sus páginas son sobrias, funcionales, llenas de diagramas y consignas. También son una ventana a la creación de la escuela que dominaría el ajedrez mundial durante décadas: Botvinnik, la preparación sistemática, el estudio de los finales.

Leerla hoy requiere distancia crítica, pero también curiosidad. Pocas historias muestran tan bien cómo un juego puede convertirse en institución.
""",
    ),
]

NUMEROS = [
    # Le Palamède
    dict(slug="palamde-1836", iid="palamde04unkngoog", pdf="palamde04unkngoog.pdf", coleccion="le-palamede", anio=1836,
         numero="Tomo I", editor="La Bourdonnais y Méry", nota="El volumen fundacional: la revista que inventó la conversación mensual sobre ajedrez.",
         gemas=["La primera entrega de una idea nueva: una revista hecha por jugadores, para jugadores.", "El tono de salón del París de 1836, entre la partida y la conversación."]),
    dict(slug="palamde-1838", iid="palamde01unkngoog", pdf="palamde01unkngoog.pdf", coleccion="le-palamede", anio=1838,
         numero="Tomo III", editor="La Bourdonnais y Méry", nota="La revista se asienta: partidas, problemas y la vida de los cafés parisinos.",
         gemas=["El ajedrez como práctica social, antes de la era de los torneos.", "Una ventana a la Francia de la monarquía de Julio."]),
    dict(slug="palamde-1842", iid="palamde03unkngoog", pdf="palamde03unkngoog.pdf", coleccion="le-palamede", anio=1842,
         numero="Tomo VI", editor="Jules Méry", nota="La década de 1840: el ajedrez francés busca su lugar frente al empuje inglés.",
         gemas=["La rivalidad Francia-Inglaterra contada mes a mes.", "Problemas y partidas en la notación de la época."]),
    dict(slug="palamde-1847", iid="bub_gb_gzICAAAAYAAJ", pdf="bub_gb_gzICAAAAYAAJ.pdf", coleccion="le-palamede", anio=1847,
         numero="Tomo XI", editor="Jules Méry", nota="El último tramo de la revista: el mundo de La Bourdonnais se apaga y otro empieza.",
         gemas=["El final de una era editorial y ajedrecística.", "La transición hacia la generación de Morphy."]),
    # Chess Player's Chronicle
    dict(slug="chronicle-1841", iid="chessplayerschr03unkngoog", pdf="chessplayerschr03unkngoog.pdf", coleccion="chess-players-chronicle", anio=1841,
         numero="Volumen I", editor="Howard Staunton", nota="El arranque de la revista de Staunton: orden, ambición y polémica victoriana.",
         gemas=["La voz de un ajedrez que se cree definitivo.", "El nacimiento de una prensa ajedrecística profesional."]),
    dict(slug="chronicle-1854", iid="chessplayerschr07unkngoog", pdf="chessplayerschr07unkngoog.pdf", coleccion="chess-players-chronicle", anio=1854,
         numero="Volumen XIV", editor="Howard Staunton", nota="Trece años después, la revista sigue discutiendo el presente y el pasado del juego.",
         gemas=["La madurez del proyecto de Staunton.", "Un retrato de la Inglaterra ajedrecística antes de Morphy."]),
    # La Stratégie
    dict(slug="strategie-1867", iid="lastratgie00pretgoog", pdf="lastratgie00pretgoog.pdf", coleccion="la-strategie", anio=1867,
         numero="Volumen I", editor="Jean Préti", nota="El primer volumen de la gran revista francesa: análisis, torneos y elegancia.",
         gemas=["La fundación de una publicación que duraría hasta 1940.", "El ajedrez europeo en el año de la Exposición de París."]),
    # Deutsche Schachzeitung
    dict(slug="dsz-1872", iid="deutscheschachz02unkngoog", pdf="deutscheschachz02unkngoog.pdf", coleccion="deutsche-schachzeitung", anio=1872,
         numero="Volumen XXVII", editor="Berliner Schachgesellschaft", nota="La escuela alemana en su madurez: teoría, problemas y erudición.",
         gemas=["El rigor alemán aplicado a las aperturas.", "Una revista que piensa el ajedrez como ciencia."]),
    dict(slug="dsz-1889", iid="deutscheschachz01unkngoog", pdf="deutscheschachz01unkngoog_text.pdf", coleccion="deutsche-schachzeitung", anio=1889,
         numero="Volúmenes XLIV–XLV", editor="Berliner Schachgesellschaft", nota="El año de Steinitz y Chigorin: la revista sigue el nacimiento del ajedrez moderno.",
         gemas=["La consolidación de la escuela posicional.", "Partidas y debates de una década decisiva."]),
    dict(slug="dsz-1901", iid="deutscheschachz00unkngoog", pdf="deutscheschachz00unkngoog_text.pdf", coleccion="deutsche-schachzeitung", anio=1901,
         numero="Volúmenes LVI–LVII", editor="Berliner Schachgesellschaft", nota="En el cambio de siglo, la revista mira hacia atrás y hacia adelante.",
         gemas=["El ajedrez de entreguerras empieza a asomarse.", "La erudición alemana en estado puro."]),
    # Wiener Schachzeitung
    dict(slug="wsz-1878", iid="wienerschachzei00schagoog", pdf="wienerschachzei00schagoog.pdf", coleccion="wiener-schachzeitung", anio=1878,
         numero=None, editor="Varios", nota="El nacimiento de la revista vienesa: café, problemas y vida de club.",
         gemas=["El ajedrez de Viena antes de la gran generación.", "Una ciudad que convierte el juego en conversación."]),
    dict(slug="wsz-1900", iid="wienerschachzei03vergoog", pdf="wienerschachzei03vergoog_text.pdf", coleccion="wiener-schachzeitung", anio=1900,
         numero=None, editor="Varios", nota="En 1900, Viena es una capital del ajedrez europeo. La revista lo sabe.",
         gemas=["La escena austríaca en su esplendor.", "Partidas y polémicas de fin de siglo."]),
    dict(slug="wsz-1904", iid="wienerschachzei02vergoog", pdf="wienerschachzei02vergoog.pdf", coleccion="wiener-schachzeitung", anio=1904,
         numero=None, editor="Varios", nota="La revista sigue el ritmo de los torneos y de la nueva generación.",
         gemas=["El ajedrez centroeuropeo en transición.", "Problemas y crónicas de una escena vibrante."]),
    dict(slug="wsz-1908", iid="wienerschachzei01vergoog", pdf="wienerschachzei01vergoog.pdf", coleccion="wiener-schachzeitung", anio=1908,
         numero=None, editor="Varios", nota="Un volumen de madurez: Viena mira a Europa y Europa mira a Viena.",
         gemas=["La década de 1900 a través de una revista de café.", "La cultura ajedrecística como forma de vida."]),
    # American Chess Magazine
    dict(slug="acm-1897", iid="americanchessma00unkngoog", pdf="americanchessma00unkngoog_text.pdf", coleccion="american-chess-magazine", anio=1897,
         numero="Volumen I", editor="Varios", nota="El fin de siglo americano: la ambición de una prensa ajedrecística propia.",
         gemas=["La escena neoyorquina de 1897.", "El ajedrez americano busca su voz."]),
    # British Chess Magazine
    dict(slug="bcm-1882", iid="britishchessmag02unkngoog", pdf="britishchessmag02unkngoog.pdf", coleccion="british-chess-magazine", anio=1882,
         numero="Volumen II", editor="Varios", nota="El segundo año de la revista más antigua que sigue viva.",
         gemas=["Los comienzos de una publicación centenaria.", "La Inglaterra ajedrecística de 1882."]),
    dict(slug="bcm-1884", iid="britishchessmag01unkngoog", pdf="britishchessmag01unkngoog.pdf", coleccion="british-chess-magazine", anio=1884,
         numero="Volumen IV", editor="Varios", nota="La revista se consolida y encuentra su tono: sobrio, curioso, humano.",
         gemas=["Crónicas de club y partidas de campeonato.", "Una ventana a la vida cotidiana del ajedrez victoriano."]),
    dict(slug="bcm-1885", iid="britishchessmag04unkngoog", pdf="britishchessmag04unkngoog.pdf", coleccion="british-chess-magazine", anio=1885,
         numero="Volumen V", editor="Varios", nota="Un año de transición: Steinitz, Chigorin y la nueva escuela.",
         gemas=["El debate entre romanticismo y posición.", "La prensa como espacio de crítica."]),
    # Westminster
    dict(slug="westminster-1876", iid="westminsterpape05londgoog", pdf="westminsterpape05londgoog.pdf", coleccion="westminster-papers", anio=1876,
         numero="Volumen V", editor="Westminster Chess Club", nota="Ajedrez, whist y teatro: una revista que entendía los juegos como cultura.",
         gemas=["La vida de club victoriana en primer plano.", "Una mezcla de partidas, problemas y crítica teatral."]),
    # Brentano's
    dict(slug="brentano-1881", iid="brentanoschessmo01unse", pdf="brentanoschessmo01unse.pdf", coleccion="brentanos-chess-monthly", anio=1881,
         numero="Volumen I", editor="Brentano's", nota="El ajedrez elegante de una librería neoyorquina: breve, cuidado, delicioso.",
         gemas=["Una joya menor de la prensa ajedrecística.", "El cruce entre librería, salón y club."]),
    # Revista de Ajedrez
    dict(slug="revista-1889", iid="RevistaDeAjedrezVol.11889", pdf="Revista-de-Ajedrez-vol.1-1889.pdf", coleccion="revista-de-ajedrez", anio=1889,
         numero="Volumen I", editor="Varios", nota="El ajedrez en español a finales del XIX: una rareza valiosa.",
         gemas=["Una de las pocas revistas españolas del siglo XIX digitalizadas.", "La conversación entre España y la teoría europea."]),
    # Deutsches Wochenschach
    dict(slug="dwochen-1889", iid="deutscheswochen01ranngoog", pdf="deutscheswochen01ranngoog.pdf", coleccion="deutsches-wochenschach", anio=1889,
         numero=None, editor="Varios", nota="El semanario alemán: la actualidad del ajedrez a ritmo de prensa.",
         gemas=["Noticias, partidas y problemas de 1889.", "El ajedrez como acontecimiento semanal."]),
    dict(slug="dwochen-1890", iid="deutscheswochen00ranngoog", pdf="deutscheswochen00ranngoog.pdf", coleccion="deutsches-wochenschach", anio=1890,
         numero=None, editor="Varios", nota="Un año después, la revista sigue construyendo la memoria del ajedrez alemán.",
         gemas=["La vida ajedrecística alemana en primer plano.", "Un formato ágil para una época que se acelera."]),
    # Shakhmatny Listok
    dict(slug="shakhmatny-1926", iid="shakhmatnyi_listok_1926", pdf="shakhmatnyi_listok_1926_no_01_text.pdf", coleccion="shakhmatny-listok", anio=1926,
         numero="N.º 1", editor="Varios", nota="El ajedrez soviético de los años veinte: organización, instrucción y proyecto colectivo.",
         gemas=["La escuela soviética antes de ser hegemonía.", "Una publicación que piensa el ajedrez como formación."]),
]

for rev in REVISTAS:
    write(os.path.join(OUT_R, f"{rev['slug']}.mdx"), rev["fm"], rev["body"])

for numero in NUMEROS:
    fm = dict(
        titulo=f"{next(r['fm']['titulo'] for r in REVISTAS if r['slug'] == numero['coleccion'])} — {numero['anio']}",
        coleccion=numero["coleccion"],
        anio=numero["anio"],
        numero=numero.get("numero"),
        pais=next(r["fm"]["pais"] for r in REVISTAS if r["slug"] == numero["coleccion"]),
        idioma=next(r["fm"]["idioma"] for r in REVISTAS if r["slug"] == numero["coleccion"]),
        editor=numero.get("editor"),
        notaEditorial=numero["nota"],
        gemas=numero["gemas"],
        fuente=fuente(numero["iid"]),
        enlaces={
            "leer": f"https://archive.org/details/{numero['iid']}",
            "pdf": f"https://archive.org/download/{numero['iid']}/{quote(numero['pdf'])}",
        },
        orden=numero["anio"],
    )
    write(os.path.join(OUT_N, f"{numero['slug']}.mdx"), fm)

print(f"{len(REVISTAS)} revistas y {len(NUMEROS)} números escritos")
