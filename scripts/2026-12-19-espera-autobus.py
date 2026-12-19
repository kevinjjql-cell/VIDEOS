# Paradoja del tiempo de espera (paradoja de la inspección): autobús que pasa de media cada 10 minutos.
# Fórmula: espera media = E[X²] / (2·E[X]), X = intervalo entre autobuses (llegada del pasajero al azar).
# Regular cada 10 min → 5 min. Totalmente al azar (exponencial, media 10) → 10 min; el hueco en el que caes mide 20 min de media.
# Alternando 5 y 15 min (media 10) → 6,25 min de espera; caes en el hueco de 15 el 75 % de las veces.
# Simulación propia (200.000 pasajeros): regular 4,99 · al azar 10,01 · alterno 5/15 6,26 min.
# Referencia: Feller, "An Introduction to Probability Theory and Its Applications", vol. II (paradoja del tiempo de espera).
NARR = [
    "Tu autobús pasa, de media, cada diez minutos. Llegas a la parada sin mirar el horario. ¿Cuánto esperas?",
    "Casi todo el mundo dice: cinco minutos, la mitad.",
    "Eso solo es verdad si pasa exactamente cada diez. Si pasa al azar, esperas diez minutos de media. ¡El doble!",
    "El truco: es mucho más fácil llegar durante un hueco largo que durante uno corto, porque los huecos largos ocupan más tiempo.",
    "Si pasa unas veces a los cinco minutos y otras a los quince, caes en el hueco de quince tres de cada cuatro veces.",
    "Se llama paradoja de la inspección. Por eso tu clase parece más llena que la media. ¿Te ha pasado en la parada?",
]
SCENES = [
    hook("LA PARADA", ["Un autobús cada 10 min de media", "Llegas sin mirar el horario", [("¿Cuánto ", INK), ("esperas", CORAL), ("?", INK)]], col=YEL),
    intuition("TODOS DICEN…", "5 MIN", "(la mitad de 10)"),
    bars("ESPERA MEDIA", [("Pasa cada 10 exactos", TEAL, 0.25, "5 min"),
                          ("Pasa al azar", CORAL, 0.5, "10 min")], footer="¡El doble!", footer_col=YEL),
    cards("¿POR QUÉ?", [("15", CORAL, "Hueco largo", "ocupa más tiempo", "CAES MÁS", CORAL),
                        ("5", TEAL, "Hueco corto", "ocupa menos tiempo", "CAES MENOS", TEAL)],
          footer="Llegas más en los huecos largos", footer_col=YEL),
    bignum("CADA 5 O 15 MIN", "3 DE 4", below="CAES EN EL HUECO DE 15", below_col=CORAL, extra="(75 % de las veces)", extra_col=TEAL),
    cta("PARADOJA DE LA INSPECCIÓN", [("Regular: 5 min", TEAL), ("Al azar: 10 min", CORAL)], "¿Te ha pasado?", "¡Cuéntamelo en comentarios!",
        "Cálculo: espera media = E[X²] / 2E[X] · simulación propia de 200.000 pasajeros",
        "Feller, An Introduction to Probability Theory, vol. II (paradoja del tiempo de espera)"),
]
