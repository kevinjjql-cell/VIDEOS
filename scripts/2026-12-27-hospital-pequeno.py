# Problema del hospital (Tversky y Kahneman, "Judgment under Uncertainty: Heuristics and Biases", Science, 1974).
# Suposición: cada bebé es niño con probabilidad 1/2, independientes. "Más del 60 % de niños":
#   hospital pequeño (15/día): X >= 10 → P = 0,1509 (15,1 %) → ≈ 55 días al año
#   hospital grande (45/día):  X >= 28 → P = 0,0676 (6,8 %)  → ≈ 25 días al año
# Cálculo exacto con la binomial + simulación propia (random.seed(1), 36.500 días por hospital): 54,9 y 24,3 días/año.
NARR = [
    "Hay dos hospitales: en el grande nacen unos cuarenta y cinco bebés al día y en el pequeño, unos quince. ¿Cuál tendrá más días con más del sesenta por ciento de niños?",
    "Mucha gente responde que los dos igual, porque nacer niño siempre es un cincuenta por ciento.",
    "Pero gana el pequeño, y de calle: un quince por ciento de los días, frente a menos del siete en el grande.",
    "En un año, unos cincuenta y cinco días frente a unos veinticinco. Más del doble.",
    "Con pocos bebés, el azar se nota mucho más. Por eso las muestras pequeñas dan los resultados más extremos.",
    "¿Tú qué habrías dicho? Te leo en comentarios.",
]
SCENES = [
    hook("DOS HOSPITALES", [[("Grande: ", INK), ("45 bebés/día", BLUE)], [("Pequeño: ", INK), ("15 bebés/día", CORAL)], [("¿Más días con ", INK), ("+60 % niños", TEAL), ("?", INK)]], col=YEL),
    intuition("TODOS DICEN…", "IGUAL", "(nacer niño siempre es 50 %)"),
    cards("DÍAS CON +60 % NIÑOS", [("15", CORAL, "Hospital pequeño", "15 bebés al día", "15,1 %", CORAL),
                                   ("45", BLUE, "Hospital grande", "45 bebés al día", "6,8 %", BLUE)],
          footer="¡Gana el pequeño!", footer_col=YEL),
    bignum("EN UN AÑO", "55", below="DÍAS EN EL PEQUEÑO", below_col=CORAL, extra="Grande: unos 25 días", extra_col=BLUE),
    cards("¿POR QUÉ?", [("15", CORAL, "Pocos bebés", "el azar pesa mucho", "EXTREMO", CORAL),
                        ("45", BLUE, "Más bebés", "se acerca al 50 %", "ESTABLE", BLUE)],
          footer="Muestra pequeña = más extremos", footer_col=YEL),
    cta("HOSPITAL PEQUEÑO", [("15/día → 55 días al año", CORAL), ("45/día → 25 días al año", BLUE)], "¿Qué habrías dicho?", "¡Dímelo en comentarios!",
        "Cálculo exacto (binomial) + simulación de 36.500 días",
        "Supone 50 % niño · problema de Tversky y Kahneman (Science, 1974)"),
]
