# Problema de los dos hijos (paradoja niño o niña, Martin Gardner 1959).
# Suposición: cada hijo es niño o niña con probabilidad 1/2, independientes.
# Familias posibles (mayor, pequeño): NN, NA, AN, AA, igual de probables (1/4 cada una).
# "Al menos uno es niño" descarta AA → quedan 3 casos, solo NN tiene dos niños → 1/3 ≈ 33,3 %.
# "El mayor es niño" deja NN y NA → 1/2 = 50 %.
# Simulación propia (random.seed(1), 100.000 familias): 75.035 con algún niño, 25.097 con dos → 33,4 %.
# Cálculo exacto (fracciones) + simulación en código.
NARR = [
    "Una familia tiene dos hijos y sabes que al menos uno es niño. ¿Qué probabilidad hay de que los dos sean niños?",
    "Casi todo el mundo dice cincuenta por ciento. El otro hijo será niño o niña, ¿no?",
    "Pues mira las cuatro familias posibles, contando quién es el mayor: niño y niño, niño y niña, niña y niño, niña y niña. Saber que hay un niño solo descarta la última.",
    "Quedan tres casos igual de probables y solo uno tiene dos niños. Una entre tres: treinta y tres por ciento.",
    "Lo simulé con cien mil familias y sale treinta y tres coma cuatro. Pero ojo: si sabes que el mayor es niño, vuelve a ser la mitad.",
    "Cambia la pregunta y cambia la respuesta. ¿Tú qué habrías dicho?",
]
SCENES = [
    hook("DOS HIJOS", [[("Una familia con ", INK), ("2 hijos", BLUE)], [("Al menos uno es ", INK), ("niño", TEAL)], [("¿Los ", INK), ("dos", CORAL), (" son niños?", INK)]], col=YEL),
    intuition("TODOS DICEN…", "50 %", "(el otro es niño o niña)"),
    cards("4 FAMILIAS POSIBLES", [("1", TEAL, "Niño + niño", "mayor + pequeño", "SÍ", TEAL),
                                  ("2", BLUE, "Niño + niña", "mayor + pequeña", "SÍ", BLUE),
                                  ("3", BLUE, "Niña + niño", "mayor + pequeño", "SÍ", BLUE),
                                  ("4", GREY, "Niña + niña", "no hay ningún niño", "FUERA", CORAL)],
          footer="Solo cae la última", footer_col=YEL),
    bignum("1 DE CADA 3", "33 %", below="NO 50 %", below_col=CORAL, extra="Solo 1 de 3 casos: niño + niño", extra_col=TEAL),
    bars("100.000 FAMILIAS", [("Al menos uno es niño", TEAL, 0.3345, "33,4 %"),
                              ("Cálculo exacto (1/3)", BLUE, 1/3, "33,3 %"),
                              ("Si el mayor es niño", CORAL, 0.5, "50 %")], footer="¡La pregunta importa!", footer_col=YEL),
    cta("NIÑO O NIÑA", [("Al menos uno niño → 1/3", TEAL), ("El mayor es niño → 1/2", CORAL)], "¿Qué habrías dicho?", "¡Dímelo en comentarios!",
        "Cálculo exacto (4 casos) + simulación de 100.000 familias",
        "Supone 50 % niño / 50 % niña · problema clásico de Martin Gardner (1959)"),
]
