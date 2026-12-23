# Velocidad media engañosa (media armónica): la media de dos velocidades en tramos iguales NO es la media aritmética.
# Ida 120 km a 60 km/h = 2 h; vuelta 120 km a 40 km/h = 3 h → 240 km / 5 h = 48 km/h (no 50).
#   Fórmula (tramos iguales): v = 2 / (1/v1 + 1/v2) = 2·60·40 / (60 + 40) = 48.
# Puzle: subes 1 km a 30 km/h (2 min). Para una media de 60 km/h en los 2 km tendrías que tardar 2 min en total:
#   ya los has gastado → imposible. Bajando a 60 → 40 km/h; a 120 → 48; a 1.000 → 58,3 km/h.
# Cálculo propio en código (definición de velocidad media = distancia total / tiempo total).
NARR = [
    "Vas a un pueblo a sesenta kilómetros por hora y vuelves a cuarenta. ¿Cuál ha sido tu velocidad media?",
    "Casi todo el mundo dice cincuenta. La mitad entre sesenta y cuarenta.",
    "Pues no: cuarenta y ocho. Si el pueblo está a ciento veinte kilómetros, a la ida tardas dos horas y a la vuelta tres.",
    "Doscientos cuarenta kilómetros en cinco horas son cuarenta y ocho por hora. Pasas más tiempo yendo despacio, y eso pesa más.",
    "Y ahora el reto: subes un kilómetro de cuesta a treinta. ¿A cuánto debes bajar para que la media sea sesenta? A ninguna: tendrías que hacer los dos kilómetros en dos minutos, y ya los gastaste subiendo.",
    "Ni bajando a mil por hora pasas de cincuenta y ocho. ¿Tú habrías dicho cincuenta?",
]
SCENES = [
    hook("VELOCIDAD MEDIA", [[("Ida a ", INK), ("60 km/h", TEAL)], [("Vuelta a ", INK), ("40 km/h", CORAL)], [("¿Cuál es tu ", INK), ("media", BLUE), ("?", INK)]], col=YEL),
    intuition("TODOS DICEN…", "50 KM/H", "(la mitad entre 60 y 40)"),
    cards("PUEBLO A 120 KM", [("60", TEAL, "Ida a 60 km/h", "120 km", "2 H", TEAL),
                              ("40", CORAL, "Vuelta a 40 km/h", "120 km", "3 H", CORAL)],
          footer="240 km en 5 horas", footer_col=YEL),
    bignum("240 KM ÷ 5 H", "48", below="KM/H, NO 50", below_col=CORAL, extra="Lo lento dura más y pesa más", extra_col=TEAL),
    bars("SUBES 1 KM A 30", [("Bajando a 60 km/h", TEAL, 40/60, "40 km/h"),
                             ("Bajando a 120 km/h", BLUE, 48/60, "48 km/h"),
                             ("Bajando a 1.000 km/h", CORAL, 58.25/60, "58,3 km/h")], footer="¡Nunca llegas a 60!", footer_col=YEL),
    cta("MEDIA ARMÓNICA", [("60 y 40 → 48 km/h", TEAL), ("Media de 60: imposible", CORAL)], "¿Habrías dicho 50?", "¡Dímelo en comentarios!",
        "Cálculo: velocidad media = distancia total / tiempo total = 2 / (1/60 + 1/40) = 48 km/h",
        "Tramos de igual distancia · cálculo propio en código"),
]
