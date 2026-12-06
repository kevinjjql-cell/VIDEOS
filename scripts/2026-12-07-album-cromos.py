# Problema del coleccionista: 600 × H(600) ≈ 4.185 cromos
fmt = lambda v: f"{int(round(v)):,}".replace(",", ".")
NARR = [
    "Tienes un álbum de seiscientos cromos y compras cromos al azar, sin cambiar repetidos con nadie. ¿Cuántos necesitas para completarlo?",
    "Lo lógico sería pensar que unos seiscientos, o poco más. Error.",
    "De media necesitarías unos cuatro mil ciento ochenta y cinco cromos. ¡Casi siete veces más!",
    "Al principio casi todos los cromos son nuevos. Pero cuando te faltan diez, solo uno de cada sesenta te sirve.",
    "Y el último es el peor: de media hay que comprar seiscientos cromos solo para conseguirlo.",
    "Por eso cambiar repetidos ahorra tanto. ¿Cuántos repes tenías tú? Cuéntamelo en comentarios.",
]
SCENES = [
    hook("EL ÁLBUM DE CROMOS", [[("Un álbum de ", INK), ("600 cromos", CORAL)], "sin cambiar repes", "¿Cuántos tienes", [("que ", INK), ("comprar", BLUE), ("?", INK)]]),
    intuition("LO LÓGICO SERÍA…", "600", "(o poco más)"),
    bignum("DE MEDIA NECESITAS", "4.185", count=4185, fmt=fmt, below="CROMOS", extra="¡casi 7 veces más!", extra_col=CORAL),
    cards("CADA VEZ MÁS DIFÍCIL", [
        ("1º", TEAL, "El primer cromo", "siempre es nuevo", "100 %", TEAL),
        ("-10", BLUE, "Te faltan 10", "1 de cada 60 sirve", "1,7 %", BLUE)], footer="Las repes se acumulan"),
    bignum("EL ÚLTIMO CROMO", "600", below="COMPRAS DE MEDIA", below_col=CORAL, col=CORAL),
    cta("¡CAMBIA REPES!", [("Ahorra muchísimos sobres", TEAL)], "¿Cuántos repes tenías?", "¡Cuéntamelo en comentarios!",
        "Problema del coleccionista: 600 × (1 + 1/2 + … + 1/600) ≈ 4.185 cromos", "Supuesto: cromos al azar e igual de probables, sin intercambios"),
]
