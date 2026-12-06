# Problema del caballero de Méré: 1-(5/6)^4 = 51,8 % vs 1-(35/36)^24 = 49,1 %
NARR = [
    "En el siglo diecisiete, un jugador francés se preguntaba qué apuesta era mejor: sacar al menos un seis en cuatro tiradas de un dado, o un doble seis en veinticuatro tiradas de dos dados.",
    "Parece que son iguales: cuatro de seis es lo mismo que veinticuatro de treinta y seis. Error.",
    "Sacar al menos un seis en cuatro tiradas ocurre el cincuenta y uno coma ocho por ciento de las veces.",
    "Pero el doble seis en veinticuatro tiradas, solo el cuarenta y nueve coma uno por ciento. Una apuesta gana a la larga, y la otra pierde.",
    "El truco es calcular lo contrario: la probabilidad de fallar en todas las tiradas, y restarla de uno.",
    "Este problema ayudó a que Pascal y Fermat sentaran las bases de la probabilidad. ¿Qué apuesta habrías elegido tú?",
]
SCENES = [
    hook("EL ACERTIJO DE LOS DADOS", ["¿Qué apuesta es mejor?", [("Un 6", CORAL), (" en 4 tiradas", INK)], "o", [("un doble 6", BLUE), (" en 24 tiradas", INK)]]),
    intuition("PARECE QUE…", "IGUALES", "(4/6 = 24/36)"),
    bignum("UN 6 EN 4 TIRADAS", "51,8 %", below="GANA A LA LARGA", below_col=TEAL),
    bars("¿CUÁL GANA?", [("Un 6 en 4 tiradas", TEAL, 0.518, "51,8 %"), ("Doble 6 en 24", CORAL, 0.491, "49,1 %")], footer="Una gana, la otra pierde"),
    cards("EL TRUCO", [
        ("4", TEAL, "Fallar las 4: 48,2 %", "→ ganar: 51,8 %", None, None),
        ("24", CORAL, "Fallar las 24: 50,9 %", "→ ganar: 49,1 %", None, None)], footer="1 − P(fallar siempre)"),
    cta("PASCAL Y FERMAT", [("Así nació la probabilidad", BLUE)], "¿Cuál elegirías?", "¡Dímelo en comentarios!",
        "Cálculo exacto: 1 − (5/6)⁴ = 51,8 % · 1 − (35/36)²⁴ = 49,1 %", "Problema del caballero de Méré (cartas entre Pascal y Fermat, 1654)"),
]
