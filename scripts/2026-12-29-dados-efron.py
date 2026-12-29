# Dados de Efron (dados no transitivos de Bradley Efron, divulgados por Martin Gardner en Scientific American, 1970).
# Caras: A = 4 4 4 4 0 0 · B = 3 3 3 3 3 3 · C = 6 6 2 2 2 2 · D = 5 5 5 1 1 1
# Cálculo exacto (36 combinaciones por pareja): A>B, B>C, C>D y D>A, cada una 24/36 = 2/3 (66,7 %).
# Simulación propia (random.seed(1), 100.000 partidas por pareja): 66,7 / 66,5 / 66,5 / 66,6 %.
NARR = [
    "Te propongo un juego con cuatro dados raros. Tú eliges primero el que quieras, yo elijo después, y gana quien saque el número más alto.",
    "Lo lógico es pensar que habrá un dado mejor que los demás, y que te basta con escogerlo.",
    "Pues no existe. El dado A gana al B dos de cada tres veces. El B gana al C. Y el C gana al D.",
    "Y el D... le gana al A. También dos de cada tres veces. Es como piedra, papel o tijera.",
    "Así que elijas el que elijas, siempre hay otro dado que te gana el sesenta y siete por ciento de las partidas.",
    "Son los dados de Efron. ¿Jugarías contra mí? Te leo en comentarios.",
]
SCENES = [
    hook("CUATRO DADOS RAROS", [[("Tú eliges ", INK), ("primero", BLUE)], [("Yo elijo ", INK), ("después", CORAL)], [("Gana el ", INK), ("número más alto", TEAL)]], col=YEL),
    intuition("LO LÓGICO…", "EL MEJOR", "(hay un dado mejor: elígelo)"),
    cards("¿QUIÉN GANA?", [("A", BLUE, "Dado A: 4 4 4 4 0 0", "le gana al B", "2 DE 3", BLUE),
                           ("B", TEAL, "Dado B: 3 3 3 3 3 3", "le gana al C", "2 DE 3", TEAL),
                           ("C", CORAL, "Dado C: 6 6 2 2 2 2", "le gana al D", "2 DE 3", CORAL)]),
    cards("¿Y EL ÚLTIMO?", [("D", INK, "Dado D: 5 5 5 1 1 1", "¡le gana al A!", "2 DE 3", CORAL)],
          footer="Piedra, papel o tijera", footer_col=YEL),
    bignum("ELIJAS EL QUE ELIJAS", "67 %", below="OTRO DADO TE GANA", below_col=CORAL, extra="2 de cada 3 partidas", extra_col=BLUE),
    cta("DADOS DE EFRON", [("A > B > C > D > A", BLUE), ("Cada duelo: 2 de cada 3", CORAL)], "¿Jugarías contra mí?", "¡Dímelo en comentarios!",
        "Cálculo exacto (36 combinaciones por duelo) + simulación de 100.000 partidas",
        "Dados no transitivos de Bradley Efron (Martin Gardner, Scientific American, 1970)"),
]
