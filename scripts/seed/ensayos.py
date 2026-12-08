#!/usr/bin/env python3
"""Genera los ensayos de La Inmortal."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "src", "content", "ensayos")
os.makedirs(OUT, exist_ok=True)

def write(slug, fm, body):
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

ESSAYS = [
    dict(
        slug="el-motor-como-herramienta",
        fm=dict(
            titulo="El motor es una herramienta, no el fin",
            subtitulo="Sobre calcular y comprender",
            fecha="2026-12-01",
            descripcion="Una defensa del ajedrez como forma de comprensión frente a la tiranía del número.",
            tema="Filosofía",
            lectura=5,
            destacado=True,
            orden=1,
        ),
        body="""
Hay una escena que se repite en todos los clubes del mundo: alguien muestra una posición, alguien abre el motor, la barra se mueve y la conversación termina. La evaluación dice +0,3 y todos asienten como si hubieran entendido. Pero no han entendido nada. Han recibido un veredicto.

El motor es una de las herramientas más extraordinarias que ha tenido el ajedrez. Nos enseñó a defender posiciones que creíamos perdidas, a encontrar recursos en finales imposibles, a desconfiar de nuestros dogmas. Sería absurdo renunciar a él. Pero confundir la herramienta con el fin es el error de nuestra época.

## Lo que el número no dice

Una evaluación es una fotografía, no una historia. No explica por qué una posición es mejor, ni qué plan seguir, ni qué pieza está triste, ni qué casilla duele. Para eso hace falta algo que ningún motor tiene: la capacidad de construir una narración. El ajedrez humano es una conversación con intenciones, miedos y deseos. El motor solo ve el tablero.

Por eso los grandes jugadores siguen estudiando con libros. No porque los libros sean más exactos —no lo son—, sino porque enseñan a pensar en términos de planes. Un buen comentario no dice «esto es mejor»: dice «esto es mejor porque el caballo queda fuera de juego y la torre no tiene columnas».

## La belleza como criterio

Hay una segunda razón para no rendirse al número: la belleza. Una combinación no es valiosa solo porque gana; es valiosa porque organiza el caos de una manera que podemos reconocer. El sacrificio de Anderssen en la Inmortal no es óptimo, pero es necesario. Nos dice algo sobre el coraje, sobre la generosidad, sobre el placer de arriesgar.

El motor nunca sacrificará una dama por una idea si existe una línea más segura. Nosotros sí. Esa diferencia no es un defecto técnico: es una forma de humanidad.

## Cómo usar la máquina

La herramienta bien usada tiene tres funciones. Primero, verificar: comprobar si nuestra idea resiste. Segundo, explorar: preguntar qué pasaría si movemos esa pieza, si cambiamos el orden, si aceptamos el sacrificio. Tercero, corregir: descubrir que nuestra evaluación era prejuicio.

Lo que no puede hacer es decidir por nosotros qué partida queremos jugar. Esa decisión sigue siendo nuestra, y es la única que importa.

El ajedrez no necesita menos motores. Necesita jugadores que sepan cuándo apagarlos.
""",
    ),
    dict(
        slug="jugar-bonito",
        fm=dict(
            titulo="Jugar bonito",
            subtitulo="El sacrificio como forma de conocimiento",
            fecha="2026-11-18",
            descripcion="Por qué el ajedrez romántico sigue siendo una escuela de mirada, no solo de ataque.",
            tema="Estética",
            lectura=4,
            destacado=True,
            orden=2,
        ),
        body="""
«Jugar bonito» es una expresión que los entrenadores dicen con ironía. Significa arriesgar de más, elegir la jugada espectacular en lugar de la correcta, preferir el aplauso al punto. Y sin embargo, en esa expresión hay una verdad que el ajedrez profesional suele olvidar: la belleza también es una forma de conocimiento.

Una combinación no es un adorno. Es una hipótesis sobre la posición: si sacrifico aquí, si abro esta columna, si dejo que el rey camine, entonces la estructura entera se revela. El sacrificio es un experimento. A veces falla; a veces descubre una ley.

## El riesgo como lectura

Los románticos no jugaban mal por ignorancia. Jugaban así porque creían que la partida debía decir algo. Anderssen sacrificaba piezas como quien escribe una frase larga: para ver hasta dónde llegaba la idea. Morphy, en cambio, sacrificaba poco y ganaba mucho, pero su claridad también era una estética: la belleza de lo inevitable.

Tal llevó esa tradición al siglo XX. Sus sacrificios no siempre eran correctos, pero siempre eran significativos. Obligaban al rival a entrar en un territorio donde las reglas conocidas no servían. En ese sentido, jugar bonito es una forma de hospitalidad: invitas al otro a un lugar peligroso y le das la ilusión de que puede elegir.

## La belleza no se calcula

Los motores nos enseñaron que muchas jugadas brillantes son en realidad errores. Eso es cierto y no importa. La belleza de una partida no depende de su corrección, sino de su coherencia interna. Una obra maestra puede tener un error y seguir siendo una obra maestra, igual que un poema puede tener una métrica imperfecta.

Lo que sí importa es la intención. Una jugada bonita es una jugada que quiere decir algo. Si además gana, mejor. Si no, queda como testimonio de una manera de estar en el tablero.

## Una ética del juego

Jugar bonito también es una ética. Es negarse a ganar por aburrimiento, a repetir jugadas sin convicción, a convertir cada partida en un trámite. Es aceptar que el rival merece una idea, no solo una resistencia.

No propongo volver al siglo XIX. Propongo recordar que el ajedrez es un arte antes que un deporte, y que el arte exige riesgo. La próxima vez que tengas una jugada segura y una jugada hermosa, pregúntate qué partida quieres haber jugado. La respuesta no siempre será la misma. Pero la pregunta vale la pena.
""",
    ),
    dict(
        slug="la-hemeroteca-como-novela",
        fm=dict(
            titulo="La hemeroteca como novela",
            subtitulo="Leer revistas de ajedrez del siglo XIX",
            fecha="2026-11-05",
            descripcion="Las revistas antiguas no son archivos muertos: son conversaciones que continúan.",
            tema="Hemeroteca",
            lectura=4,
            destacado=True,
            orden=3,
        ),
        body="""
Hay una diferencia entre leer un libro de ajedrez y leer una revista de ajedrez. El libro te habla desde una autoridad; la revista te habla desde el presente. Está llena de noticias que ya no son noticias, de polémicas que ya se resolvieron, de partidas que en su momento fueron urgentes. Leerla es entrar en una conversación que ocurrió sin nosotros.

*Le Palamède* es el mejor ejemplo. Fundada en París en 1836, es una de las primeras revistas dedicadas al ajedrez y todavía conserva la frescura de lo improvisado. Sus páginas mezclan partidas, problemas, comentarios y digresiones. No hay un plan editorial rígido; hay una curiosidad compartida.

## El ritmo de la revista

Una revista impone un ritmo. No se lee de corrido, como una novela, sino por entregas, saltando de una sección a otra, volviendo sobre un problema que quedó sin resolver. Ese ritmo se parece al del ajedrez mismo: una partida por vez, una idea por vez, con tiempo para rumiar.

Las revistas del XIX también nos recuerdan que el ajedrez fue, antes que nada, una práctica social. Los clubes, los cafés, las cartas entre jugadores, los anuncios de torneos: todo eso está ahí, en letra pequeña, y es tan valioso como las partidas.

## Los errores como documentos

A diferencia de los manuales, las revistas se equivocan. Publican análisis incorrectos, atribuyen mal una partida, discuten con exceso. Esos errores son documentos: muestran cómo se pensaba una época, qué se sabía y qué no.

Leer una revista antigua es aceptar la imperfección. No buscamos la verdad definitiva; buscamos la textura de una conversación. Y a veces, en una nota al pie, encontramos una idea que ningún libro recogió.

## Una biblioteca que respira

Por eso la hemeroteca es, para mí, la sección más romántica de cualquier biblioteca de ajedrez. Los libros son monumentos; las revistas son diarios. Nos permiten ver el juego en movimiento, antes de que la historia lo ordene.

La próxima vez que abras un número de 1889, no busques solo la partida famosa. Lee los anuncios, las cartas, las quejas. Ahí está el ajedrez de verdad: gente con prisa, con entusiasmo, con ganas de contarle a otro lo que acaba de descubrir.
""",
    ),
    dict(
        slug="gukesh-y-la-nueva-calma",
        fm=dict(
            titulo="Gukesh y la nueva calma",
            subtitulo="El campeón más joven y una manera distinta de habitar el tablero",
            fecha="2026-10-22",
            descripcion="Qué nos dice el ajedrez de Gukesh sobre el romanticismo posible del siglo XXI.",
            tema="Contemporáneo",
            lectura=5,
            orden=4,
        ),
        body="""
Cuando Gukesh ganó el campeonato del mundo en 2024, la prensa habló de precocidad, de cálculo, de una generación criada con motores. Todo eso es cierto. Pero hay algo menos evidente: su manera de estar en el tablero tiene una calma que recuerda a los viejos maestros, aunque no comparta su estilo.

Gukesh no es un romántico del sacrificio. Juega posiciones sólidas, acepta finales largos, defiende con paciencia. Su ajedrez no busca el golpe; busca la acumulación. Y sin embargo, en esa paciencia hay una forma de belleza que el siglo XIX habría reconocido: la belleza de la precisión sin ruido.

## La escuela de la información

Su generación creció con una biblioteca infinita en la pantalla. Cada partida que juegan queda registrada; cada idea, analizada por una máquina. Esa saturación podría volverlos conservadores, y a veces lo hace. Pero también les dio una confianza nueva: saben que ninguna posición es completamente desconocida, y por eso pueden permitirse jugar con más libertad.

Gukesh representa ese equilibrio. No tiene miedo al tablero vacío ni a la repetición. Juega como si el tiempo fuera un aliado, no una amenaza. En un deporte dominado por la velocidad, su calma es casi una provocación.

## El romanticismo posible

¿Se puede ser romántico sin sacrificar piezas? Creo que sí. El romanticismo no es solo un estilo de ataque; es una actitud ante el riesgo y la belleza. Gukesh arriesga a su manera: acepta posiciones difíciles, confía en su cálculo, juega para ganar sin especular.

Su partida decisiva contra Ding Liren en 2024 no fue una combinación brillante, sino una demostración de resistencia y precisión. Y sin embargo, tuvo algo de epifanía: el momento en que la presión se vuelve estructura, y la estructura se vuelve victoria.

## Una nueva tradición

La tradición no se hereda: se reinventa. Gukesh no juega como Anderssen ni como Capablanca. Juega como alguien que ha leído a todos y ha decidido quedarse con lo esencial: la confianza en la posición.

Esa es la lección para los que amamos el ajedrez como arte. No hay que imitar el pasado para ser romántico. Hay que encontrar la propia manera de jugar con amor. La calma también puede ser una forma de fuego.
""",
    ),
    dict(
        slug="morphy-en-el-cafe",
        fm=dict(
            titulo="Morphy en el café",
            subtitulo="La partida como conversación",
            fecha="2026-10-08",
            descripcion="El genio de Nueva Orleans y el mundo social que lo vio ganar.",
            tema="Historia",
            lectura=5,
            orden=5,
        ),
        body="""
En 1858, Paul Morphy llegó a París y se instaló en el café de la Régence, el mismo lugar donde Philidor había jugado un siglo antes. Allí, entre mesas de mármol y humo, derrotó a casi todos los maestros de Europa. No lo hizo con teorías secretas, sino con una claridad que debía parecer insultante.

El café de la Régence era algo más que un club: era un teatro. La gente iba a mirar, a comentar, a apostar. Las partidas se jugaban en público, con público, y el estilo de los jugadores estaba hecho para ser visto. El sacrificio no era solo una técnica: era una forma de generosidad escénica.

## El silencio del genio

Morphy no era un showman. Jugaba rápido, hablaba poco y ganaba con una economía que desconcertaba. Sus contemporáneos lo describían como ausente, casi aburrido. Pero esa frialdad era una máscara: detrás había un cálculo implacable y una memoria prodigiosa.

Su paso por Europa duró poco más de un año. Después volvió a Estados Unidos, intentó ejercer como abogado y se retiró del ajedrez. Nunca explicó del todo por qué. La historia ha llenado ese silencio con leyendas: la locura, el desprecio, la decepción.

## La partida como conversación

Lo que queda es la obra. Las partidas de Morphy se leen como conversaciones perfectas: cada jugada responde a la anterior, cada pieza tiene una razón. No hay adornos. Esa es su belleza y su límite.

El café, mientras tanto, siguió existiendo. Otros jugadores ocuparon las mesas, otras polémicas llenaron las tardes. Pero algo de Morphy quedó en el aire: la idea de que el ajedrez podía ser, a la vez, un espectáculo y una forma de verdad.

Cuando hoy jugamos en línea, con el cursor parpadeando, quizá perdemos algo de ese café. Pero también ganamos algo: la posibilidad de jugar con todo el mundo. La conversación continúa, aunque cambie de mesa.
""",
    ),
    dict(
        slug="leer-ajedrez",
        fm=dict(
            titulo="Leer ajedrez",
            subtitulo="Por qué los libros siguen ganando",
            fecha="2026-09-24",
            descripcion="Una defensa de la lectura lenta en una época de análisis instantáneo.",
            tema="Lectura",
            lectura=4,
            orden=6,
        ),
        body="""
Un libro de ajedrez no es una base de datos. Es una voz. Alguien eligió unas partidas, las ordenó, las comentó y decidió qué callar. Leerlo es aceptar esa selección, entrar en una conversación con un autor que tiene sus obsesiones y sus cegueras.

Esa es la diferencia con el análisis instantáneo. El motor nos da todas las variantes; el libro nos da una interpretación. Y a veces la interpretación vale más que la variante, porque nos enseña a mirar.

## La lentitud como método

Leer ajedrez exige lentitud. Hay que mover las piezas, volver atrás, cubrir la página con la mano. No es una lectura pasiva: es un entrenamiento de la atención. En un mundo que premia la respuesta rápida, esa lentitud es casi subversiva.

Los grandes autores lo sabían. Capablanca escribe con una claridad que obliga a detenerse; Nimzowitsch, con una vehemencia que invita a discutir; Alekhine, con una minuciosidad que a veces agota. Cada uno tiene un tempo propio.

## Los libros que no enseñan

No todos los libros de ajedrez sirven para mejorar. Algunos sirven para algo más importante: para recordar por qué jugamos. *The Art of Chess*, de Mason, no te hará ganar más partidas; te hará mirarlas de otra manera. *Poems and Chess Problems* no tiene ninguna utilidad práctica; tiene belleza.

Una biblioteca de ajedrez debería tener de todo: manuales, biografías, revistas, poemas. No para acumular información, sino para construir una sensibilidad.

## Una invitación

Este sitio nació de esa idea. No queremos reemplazar a los libros ni a las revistas: queremos que se puedan encontrar, leer y compartir. Queremos que alguien que nunca vio un número de *Le Palamède* descubra que el ajedrez del siglo XIX era tan apasionante como el de hoy.

Leer ajedrez es una forma de jugar sin reloj. Es una forma de conversar con los muertos y con los vivos. Es, quizá, la manera más romántica de seguir mejorando.
""",
    ),
]

for essay in ESSAYS:
    write(essay["slug"], essay["fm"], essay["body"])

print(f"{len(ESSAYS)} ensayos escritos")
