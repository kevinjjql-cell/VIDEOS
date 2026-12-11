# Paradoja de Simpson con el estudio de cálculos renales (Charig et al., BMJ 1986):
# A (cirugía abierta) pequeñas 81/87 = 93,1 %, grandes 192/263 = 73,0 %, total 273/350 = 78,0 %
# B (nefrolitotomía percutánea) pequeñas 234/270 = 86,7 %, grandes 55/80 = 68,8 %, total 289/350 = 82,6 %
# A gana en ambos grupos pero pierde en total: el A se usó sobre todo en piedras grandes (263 de 350 = 75 %; B: 80 de 350 = 23 %)
NARR = [
    "Dos tratamientos para las piedras en el riñón, con trescientos cincuenta pacientes cada uno. ¿Cuál funciona mejor?",
    "En total parece claro: el B cura al ochenta y tres por ciento, y el A solo al setenta y ocho.",
    "Pero separa por tamaño. Con piedras pequeñas, el A cura al noventa y tres por ciento y el B, al ochenta y siete.",
    "Con piedras grandes, el A, setenta y tres; el B, sesenta y nueve. El A gana en los dos grupos.",
    "¿Cómo pierde en total? Porque el A se usó sobre todo con piedras grandes, los casos más difíciles. Es la paradoja de Simpson.",
    "Antes de fiarte de un promedio, pregunta qué mezcla. ¿Conocías esta paradoja?",
]
SCENES = [
    hook("PIEDRAS EN EL RIÑÓN", ["Dos tratamientos: A y B", "350 pacientes cada uno", [("¿Cuál funciona", INK)], [("mejor", CORAL), ("?", INK)]], col=YEL),
    intuition("EN TOTAL…", "GANA B", "(83 % frente a 78 %)", err="¿SEGURO?"),
    bars("PIEDRAS PEQUEÑAS", [("Tratamiento A", TEAL, 0.931, "93 %"), ("Tratamiento B", BLUE, 0.867, "87 %")], footer="Gana A"),
    bars("PIEDRAS GRANDES", [("Tratamiento A", TEAL, 0.730, "73 %"), ("Tratamiento B", BLUE, 0.688, "69 %")], footer="Gana A… ¡otra vez!", footer_col=CORAL),
    cards("¿CÓMO PIERDE A?", [("A", TEAL, "Piedras grandes:", "263 de 350", "75 %", TEAL),
                             ("B", BLUE, "Piedras grandes:", "80 de 350", "23 %", BLUE)],
          footer="PARADOJA DE SIMPSON", footer_col=CORAL),
    cta("OJO CON LOS PROMEDIOS", [("A gana en cada grupo", TEAL), ("…y pierde en total", CORAL)], "¿La conocías?", "¡Cuéntamelo en comentarios!",
        "Charig et al., BMJ 1986 · A (cirugía abierta): 81/87 y 192/263",
        "B (percutánea): 234/270 y 55/80 · Revisión: J Clin Med 2023"),
]
