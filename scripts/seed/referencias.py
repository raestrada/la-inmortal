#!/usr/bin/env python3
"""Fichas de referencia para obras no libres que completan las escuelas."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "src", "content", "libros")
os.makedirs(OUT, exist_ok=True)

def write(slug, fm, body):
    fm = dict(fm)
    fm.setdefault("verificado", "2026-12-08")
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

def openlibrary(q):
    from urllib.parse import quote_plus
    return {"nombre": "Open Library", "url": f"https://openlibrary.org/search?q={quote_plus(q)}"}

BOOKS = [
    dict(
        slug="kotov-think-like-a-grandmaster",
        fm=dict(
            titulo="Think Like a Grandmaster",
            subtitulo="El método de los candidatos",
            autor=["Alexander Kotov"],
            anio=1971,
            idioma="en",
            idiomaOriginal="Ruso",
            traduccion="Edición inglesa de 1971",
            escuela="sovietica",
            estilos=["estrategico", "manual"],
            tipo="manual",
            nivel="estudio",
            maestros=[],
            licencia="solo-referencia",
            fuente=openlibrary("Think Like a Grandmaster Kotov"),
            enlaces={"leer": "https://openlibrary.org/search?q=Think+Like+a+Grandmaster+Kotov"},
            orden=50,
        ),
        body="""
Kotov fue uno de los grandes entrenadores de la escuela soviética y este libro es su intento de explicar cómo piensa un maestro. Su idea central es el «árbol de análisis»: antes de calcular, hay que elegir un conjunto de jugadas candidatas y ordenarlas.

El método tiene fama de rígido, y en parte lo es. Pero también enseña una disciplina valiosa: no calcular cualquier cosa, sino las jugadas que merecen ser calculadas. Sus ejemplos vienen del ajedrez soviético de los años cuarenta y cincuenta, con posiciones densas y planes de largo plazo.

Esta ficha es una referencia: no alojamos la obra. Si te interesa el entrenamiento sistemático, es una lectura inevitable.
""",
    ),
    dict(
        slug="bronstein-zurich-1953",
        fm=dict(
            titulo="Zurich International Chess Tournament 1953",
            subtitulo="El torneo de los candidatos, comentado por Bronstein",
            autor=["David Bronstein"],
            anio=1956,
            idioma="en",
            idiomaOriginal="Ruso",
            traduccion="Edición inglesa",
            escuela="sovietica",
            estilos=["partidas-comentadas", "estrategico"],
            tipo="torneo",
            nivel="estudio",
            maestros=[],
            licencia="solo-referencia",
            fuente=openlibrary("Zurich International Chess Tournament 1953 Bronstein"),
            enlaces={"leer": "https://openlibrary.org/search?q=Zurich+International+Chess+Tournament+1953+Bronstein"},
            orden=51,
        ),
        body="""
El torneo de candidatos de Zúrich 1953 reunió a la élite del ajedrez soviético y a algunos de los mejores jugadores del mundo. Bronstein, que participó, escribió después uno de los libros de torneo más admirados de la historia: análisis profundos, digresiones filosóficas y una honestidad poco común.

Sus comentarios no siempre son objetivos, y eso los hace más interesantes. Bronstein piensa en voz alta, se equivoca, vuelve atrás, celebra una idea aunque no sea la mejor jugada. Es una lección de cómo se escribe el ajedrez, no solo de cómo se juega.

No alojamos esta edición. La ficha queda como referencia para quien quiera leer el torneo desde dentro.
""",
    ),
    dict(
        slug="kasparov-predecessors",
        fm=dict(
            titulo="My Great Predecessors",
            subtitulo="Historia y análisis de los campeones del mundo",
            autor=["Garry Kasparov"],
            anio=2003,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="contemporanea",
            estilos=["historia", "partidas-comentadas"],
            tipo="historia",
            nivel="estudio",
            maestros=[],
            licencia="solo-referencia",
            fuente=openlibrary("My Great Predecessors Kasparov"),
            enlaces={"leer": "https://openlibrary.org/search?q=My+Great+Predecessors+Kasparov"},
            orden=70,
        ),
        body="""
Kasparov escribió esta serie como una historia del campeonato del mundo y, a la vez, como una revisión crítica de la tradición. No se limita a narrar: analiza, discute y corrige. Su mirada combina la preparación del profesional y la ambición del historiador.

El resultado es una obra monumental, polémica y apasionada. Kasparov no oculta sus preferencias y a veces ajusta el relato a su propia interpretación. Eso la vuelve más interesante, no menos valiosa.

No alojamos la obra. Recomendamos esta ficha como puerta de entrada a la historia del ajedrez moderno; después, cada lector puede volver a Murray y a las fuentes originales.
""",
    ),
    dict(
        slug="silman-reassess",
        fm=dict(
            titulo="How to Reassess Your Chess",
            subtitulo="Los desequilibrios y el arte de planificar",
            autor=["Jeremy Silman"],
            anio=1993,
            idioma="en",
            idiomaOriginal="Inglés",
            escuela="contemporanea",
            estilos=["estrategico", "manual"],
            tipo="manual",
            nivel="aficionado",
            maestros=[],
            licencia="solo-referencia",
            fuente=openlibrary("How to Reassess Your Chess Silman"),
            enlaces={"leer": "https://openlibrary.org/search?q=How+to+Reassess+Your+Chess+Silman"},
            orden=71,
        ),
        body="""
Silman propone una manera de pensar el medio juego que ha formado a miles de jugadores de club: identificar los «desequilibrios» de una posición —estructura de peones, piezas menores, espacio, iniciativa— y construir un plan a partir de ellos.

El libro es claro, práctico y generoso con el lector. No promete cálculo prodigioso; promete criterio. Su insistencia en las preguntas —¿qué pieza es mala?, ¿qué casilla importa?, ¿qué quiere el rival?— lo emparenta con los grandes pedagogos del ajedrez.

Es una obra contemporánea y protegida: la ofrecemos solo como referencia. Para la biblioteca libre, el lector puede empezar por Capablanca y Znosko-Borovsky, que están aquí completos.
""",
    ),
]

for entry in BOOKS:
    write(entry["slug"], entry["fm"], entry["body"])

print(f"{len(BOOKS)} referencias escritas")
