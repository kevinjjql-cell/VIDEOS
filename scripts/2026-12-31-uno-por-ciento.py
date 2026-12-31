# "Mejorar un 1 % cada día": crecimiento compuesto frente a la intuición de sumar.
# Cálculo exacto en código (fracciones):
#   Sumando: 1 % × 365 = +365 % → ×4,65.
#   Compuesto: 1,01^365 = 37,783… → ×37,8 (casi 38 veces).
#   Al revés: 0,99^365 = 0,02552… → queda el 2,6 % (menos de un 3 %).
#   Sube 1 % y baja 1 %: 1,01 × 0,99 = 0,9999; 100 → 101 → 99,99. Repetido 100 veces: 0,9999^100 = 0,99005 → 99,0 (−1 %).
NARR = [
    "Propósito para dos mil veintisiete: mejorar solo un uno por ciento cada día. ¿Cuánto mejorarás en un año?",
    "Lo lógico es sumar: un uno por ciento cada día del año. Un trescientos sesenta y cinco por ciento más.",
    "Pero cada mejora se aplica sobre la anterior. Uno coma cero uno elevado a trescientos sesenta y cinco: casi treinta y ocho veces.",
    "Al revés, asusta: empeorar un uno por ciento al día te deja con menos de un tres por ciento de lo que tenías.",
    "Y ojo: subir un uno por ciento y bajar un uno no te deja igual. Repítelo cien veces y pierdes un uno por ciento.",
    "Es el interés compuesto, el que hace crecer ahorros y deudas. ¿Cuál es tu propósito? Te leo en comentarios.",
]
SCENES = [
    hook("PROPÓSITO 2027", [[("Mejorar ", INK), ("solo un 1 %", BLUE)], [("cada ", INK), ("día", CORAL)], [("¿Cuánto en ", INK), ("un año", TEAL), ("?", INK)]], col=YEL),
    intuition("LO LÓGICO…", "×4,65", "(1 % × 365 días = +365 %)"),
    bignum("1,01 ELEVADO A 365", "×37,8", count=37.78, fmt=lambda v: "×" + f"{v:.1f}".replace(".", ","),
           below="¡CASI 38 VECES!", below_col=CORAL, extra="Cada mejora se suma a la anterior", extra_col=BLUE),
    bars("UN AÑO DESPUÉS", [("Mejorando 1 % al día", TEAL, 1.0, "×37,8"),
                            ("Sin cambios", BLUE, 1 / 37.78, "×1"),
                            ("Empeorando 1 % al día", CORAL, 0.0255 / 37.78, "2,6 %")],
         footer="Te queda menos del 3 %", footer_col=CORAL),
    cards("SUBE Y BAJA", [("+", TEAL, "Día 1: sube un 1 %", "100 → 101", "101", TEAL),
                          ("-", CORAL, "Día 2: baja un 1 %", "101 → 99,99", "99,99", CORAL),
                          ("×", INK, "Repetido 100 veces", "100 → 99,0", "−1 %", CORAL)],
          footer="No vuelves al punto de partida", footer_col=YEL),
    cta("INTERÉS COMPUESTO", [("+1 % al día → ×37,8 en un año", BLUE), ("−1 % al día → te queda el 2,6 %", CORAL)],
        "¿Cuál es tu propósito?", "¡Dímelo en comentarios!",
        "Cálculo exacto: 1,01^365 = 37,78 · 0,99^365 = 0,0255 · (1,01 × 0,99)^100 = 0,990",
        "Interés compuesto: valor final = inicial × (1 + r)^n"),
]
