# Falacia del jugador (ruleta europea: 18 rojas, 18 negras, 1 cero)
NARR = [
    "En la ruleta ha salido rojo cinco veces seguidas. ¿Apostarías ahora al negro?",
    "Mucha gente piensa que al negro le toca, que ya va siendo hora. Error.",
    "La ruleta no tiene memoria. En cada tirada, el rojo sigue teniendo dieciocho casillas de treinta y siete.",
    "Es decir, un cuarenta y ocho coma seis por ciento. Antes de la racha, durante la racha y después de la racha.",
    "Cada tirada es independiente: lo que salió antes no cambia lo que saldrá ahora. Esto se llama la falacia del jugador.",
    "¿Te ha pasado alguna vez apostando? Cuéntamelo en comentarios.",
]
SCENES = [
    chips("¿ROJO O NEGRO?", [("ROJO", CORAL)] * 5, caption="¿Apuestas al negro?", question="?"),
    intuition("LA INTUICIÓN DICE…", "¡NEGRO!", "(ya le toca, ¿no?)"),
    bignum("CADA TIRADA", "18/37", below="CASILLAS ROJAS", extra="La ruleta no tiene memoria"),
    bignum("PROBABILIDAD DE ROJO", "48,6 %", below="SIEMPRE", below_col=TEAL, extra="antes, durante y después", extra_col=CORAL),
    cards("LA FALACIA DEL JUGADOR", [
        ("1ª", CORAL, "Tirada 1: rojo", "18 de 37", "48,6 %", CORAL),
        ("5ª", CORAL, "Tirada 5: rojo", "18 de 37", "48,6 %", CORAL),
        ("6ª", BLUE, "Tirada 6: ¿?", "18 de 37", "48,6 %", BLUE)], footer="Lo anterior no cuenta"),
    cta("¿TE HA PASADO?", [("Rojo: 48,6 % en cada tirada", CORAL)], "¿Te ha pasado?", "¡Cuéntamelo en comentarios!",
        "Ruleta europea: 18 casillas rojas, 18 negras y 1 cero (37 en total)", "P(rojo) = 18/37 ≈ 48,6 % en cada tirada, independiente de las anteriores"),
]
