# Rachas al lanzar una moneda (100 lanzamientos): racha de 5+ iguales 97,2 %; 6+ 80,7 %; 7+ 54,2 %
# Cálculo exacto por programación dinámica (moneda justa) + simulación de 200.000 series (80,7 % para 6+)
NARR = [
    "Lanza una moneda cien veces. ¿Qué probabilidad hay de que salgan seis caras o seis cruces seguidas?",
    "Parece rarísimo: seis iguales seguidas suena a moneda trucada. Error.",
    "Pasa el ochenta y uno por ciento de las veces. En cien lanzamientos, lo normal es ver una racha así.",
    "Una racha de cinco aparece el noventa y siete por ciento de las veces. Y una de siete, más de la mitad.",
    "Por eso, cuando alguien se inventa una serie al azar, se delata: alterna demasiado y casi nunca repite.",
    "El azar de verdad tiene rachas, y muchas más de las que crees. ¿Tú habrías puesto seis caras seguidas?",
]
SCENES = [
    hook("RACHAS DE MONEDA", ["Lanzas una moneda 100 veces", "¿Qué probabilidad hay de", [("6 caras o 6 cruces", CORAL)], [("seguidas", BLUE), ("?", INK)]], col=YEL),
    intuition("PARECE QUE…", "RARÍSIMO", "(¿moneda trucada?)"),
    bignum("6 IGUALES SEGUIDAS", "81 %", below="EN 100 LANZAMIENTOS", below_col=CORAL),
    bars("RACHA EN 100 LANZAMIENTOS", [("5 o más seguidas", TEAL, 0.972, "97 %"), ("6 o más seguidas", BLUE, 0.807, "81 %"), ("7 o más seguidas", CORAL, 0.542, "54 %")], footer="Lo raro es NO verlas"),
    chips("SERIE INVENTADA", [("C", TEAL), ("X", CORAL), ("C", TEAL), ("X", CORAL), ("X", CORAL), ("C", TEAL)],
          caption="Alterna demasiado: ¡se nota!"),
    cta("EL AZAR TIENE RACHAS", [("6 seguidas: 81 %", TEAL)], "¿Las habrías puesto?", "¡Dímelo en comentarios!",
        "Cálculo exacto (moneda justa, 100 lanzamientos): 5+ 97,2 % · 6+ 80,7 % · 7+ 54,2 %", "Comprobado con 200.000 series simuladas (6+: 80,7 %)"),
]
