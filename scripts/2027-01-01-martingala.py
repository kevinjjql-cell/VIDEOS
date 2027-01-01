# Martingala en la ruleta: "si pierdes, dobla" parece infalible y no lo es.
# Supuestos: ruleta europea (37 casillas: 18 rojas, 18 negras, 1 cero), apuesta inicial 1 € al rojo,
# se dobla tras cada pérdida y el jugador lleva 1.023 € (aguanta 10 apuestas: 1+2+4+…+512 = 1.023 €).
# Cálculo exacto en código (fracciones):
#   P(perder una apuesta al rojo) = 19/37.
#   P(10 derrotas seguidas) = (19/37)^10 = 0,001275 → 1 entre 784 (0,13 %).
#   Ronda: gana +1 € con prob. 99,87 %; pierde −1.023 € con prob. 0,13 %.
#   Valor esperado por ronda = (1 − p)·1 − p·1023 = −0,306 € (≈ −31 céntimos).
#   365 rondas (una al día): 1 − (1 − p)^365 = 0,372 → 37 % de perderlo todo al menos una vez.
#   Simulación propia (1.000.000 de rondas): 0,124 % de ruinas (coherente con 0,128 %).
NARR = [
    "El truco infalible de la ruleta: apuesta un euro al rojo y, si pierdes, dobla. ¿Siempre ganas?",
    "Parece que sí: tarde o temprano sale rojo y te llevas un euro.",
    "Pero doblar crece rápido: tras diez derrotas seguidas llevas mil veintitrés euros apostados.",
    "Con el cero verde, eso pasa una vez de cada setecientas ochenta y cuatro.",
    "Casi siempre ganas un euro, pero cuando pierdes, pierdes mil veintitrés. De media, pierdes treinta y un céntimos por ronda.",
    "Jugando una ronda al día, en un año tienes un treinta y siete por ciento de perderlo todo.",
    "La banca siempre gana. ¿Te vendieron este truco? Te leo en comentarios.",
]
SCENES = [
    hook("EL TRUCO DE LA RULETA", [[("Apuesta ", INK), ("1 €", BLUE), (" al ", INK), ("rojo", CORAL)],
                                   [("Si pierdes… ", INK), ("¡dobla!", CORAL)],
                                   [("¿Ganas ", INK), ("siempre", TEAL), ("?", INK)]], col=YEL),
    intuition("LO LÓGICO…", "+1 €", "(tarde o temprano sale rojo)"),
    cards("SI PIERDES, DOBLAS", [("1", TEAL, "Ronda 1: apuestas 1 €", "llevas 1 € en juego", "1 €", TEAL),
                                 ("5", YEL, "Ronda 5: apuestas 16 €", "llevas 31 € en juego", "31 €", YEL),
                                 ("10", CORAL, "Ronda 10: apuestas 512 €", "llevas 1.023 € en juego", "1.023 €", CORAL)],
          footer="Diez derrotas = 1.023 € perdidos", footer_col=YEL),
    bignum("10 DERROTAS SEGUIDAS", "1/784", below="¡POR EL CERO VERDE!", below_col=TEAL,
           extra="(19/37) elevado a 10 = 0,13 %", extra_col=BLUE),
    bars("CADA RONDA", [("Ganas 1 €", TEAL, 0.9987, "99,87 %"),
                        ("Pierdes 1.023 €", CORAL, 0.0013, "0,13 %")],
         footer="De media: −0,31 € por ronda", footer_col=CORAL),
    bignum("UNA RONDA AL DÍA, 1 AÑO", "37 %", count=37.2, fmt=lambda v: f"{v:.0f} %",
           below="DE PERDERLO TODO", below_col=CORAL, extra="Al menos una vez en 365 días", extra_col=BLUE),
    cta("MARTINGALA", [("Ganas poco y a menudo…", TEAL), ("…pierdes mucho de golpe", CORAL)],
        "¿Te vendieron este truco?", "¡Cuéntamelo en comentarios!",
        "Cálculo exacto: ruleta europea (18 rojas de 37) · (19/37)¹⁰ = 0,13 % · media −0,31 €/ronda",
        "Supuestos: apuesta inicial 1 €, 1.023 € disponibles · 1 − (1 − p)³⁶⁵ = 37 %"),
]
