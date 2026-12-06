# Probabilidad de acertar la Primitiva: C(49,6) = 13.983.816
fmt = lambda v: f"{int(round(v)):,}".replace(",", ".")
NARR = [
    "¿Qué probabilidad tienes de acertar los seis números de la Primitiva con una sola apuesta?",
    "Parece que alguien tiene que ganar, así que no será para tanto, ¿no? Error.",
    "Hay trece millones novecientas ochenta y tres mil ochocientas dieciséis combinaciones posibles. Y solo una es la tuya.",
    "Es como acertar un segundo concreto, elegido al azar, entre todos los segundos de más de cinco meses.",
    "Si jugaras una apuesta cada semana, de media tendrías que esperar unos doscientos sesenta y ocho mil años para que te tocara.",
    "¿Sigues jugando? Dímelo en comentarios.",
]
SCENES = [
    hook("LA PRIMITIVA", ["¿Qué probabilidad tienes", [("de acertar los ", INK), ("6 números", CORAL)], [("con ", INK), ("una sola apuesta", BLUE), ("?", INK)]]),
    intuition("PARECE QUE…", "¡ME TOCA!", "(alguien tiene que ganar)"),
    bignum("COMBINACIONES POSIBLES", "13.983.816", count=13983816, fmt=fmt, below="SOLO 1 ES LA TUYA", below_col=CORAL),
    bignum("ES COMO ACERTAR…", "1 segundo", below="ENTRE MÁS DE 5 MESES", extra="elegido totalmente al azar"),
    bignum("UNA APUESTA POR SEMANA", "268.000", count=268000, fmt=fmt, below="AÑOS DE ESPERA MEDIA", below_col=CORAL),
    cta("¿SIGUES JUGANDO?", [("1 entre 13.983.816", CORAL)], "¿Sigues jugando?", "¡Dímelo en comentarios!",
        "Cálculo exacto: combinaciones de 49 números tomados de 6 en 6 = 13.983.816", "13.983.816 segundos ≈ 162 días · 13.983.816 semanas ≈ 268.000 años"),
]
