# Descuentos que engañan: "día sin IVA", 20 % + 20 % y "segunda unidad al 70 %".
# IVA general en España: 21 % (Agencia Tributaria). Quitar el IVA de un precio final: 21/121 = 17,36 % de descuento.
#   Ejemplo: 121 € con IVA → 100 € sin IVA (ahorro 21 €); un 21 % de descuento dejaría 95,59 €.
# 20 % + 20 % encadenados: 1 − 0,8 × 0,8 = 36 % (100 € → 80 € → 64 €).
# Segunda unidad al 70 % (de descuento), dos productos de igual precio: 70/2 = 35 % del total.
# 3x2, productos de igual precio: 1/3 = 33,3 % del total.
NARR = [
    "Día sin IVA. ¿Te descuentan un veintiuno por ciento? No. Y no es el único descuento que engaña.",
    "Si el IVA es del veintiuno, parece lógico. Pero es un error.",
    "Algo que cuesta ciento veintiún euros se queda en cien. Ahorras veintiuno de ciento veintiuno: un diecisiete coma cuatro por ciento.",
    "Otro clásico: veinte por ciento, más un veinte extra. No es un cuarenta. El segundo se aplica al precio ya rebajado: es un treinta y seis.",
    "¿Y segunda unidad al setenta por ciento? Repartido entre las dos, es un treinta y cinco. Casi igual que un tres por dos.",
    "El truco: mira siempre cuánto pagas en total. ¿Con cuál te han pillado?",
]
SCENES = [
    hook("DESCUENTOS QUE ENGAÑAN", [[("¡Día ", INK), ("sin IVA", CORAL), ("!", INK)], "¿Te descuentan", [("un ", INK), ("21 %", BLUE), ("?", INK)]], col=YEL),
    intuition("PARECE LÓGICO…", "21 %", "(IVA del 21 %)"),
    bignum("DE 121 € A 100 €", "17,4 %", below="DESCUENTO REAL", below_col=CORAL, extra="21 € de 121 €, no de 100 €", extra_col=TEAL),
    cards("20 % + 20 % EXTRA", [("100", BLUE, "Precio inicial: 100 €", "", None, None),
                                ("80", TEAL, "Primer 20 %: quedan 80 €", "ahorras 20 €", "−20 €", TEAL),
                                ("64", CORAL, "Segundo 20 %: quedan 64 €", "20 % de 80 €", "−16 €", CORAL)],
          footer="Es un 36 %, no un 40 %", footer_col=YEL),
    bars("DESCUENTO TOTAL", [("2.ª unidad al 70 %", CORAL, 0.35, "35 %"),
                             ("3x2", TEAL, 1/3, "33,3 %")], footer="¡Casi iguales!", footer_col=YEL),
    cta("MIRA EL TOTAL", [("Sin IVA: 17,4 %", CORAL), ("20 % + 20 %: 36 %", TEAL), ("2.ª al 70 %: 35 %", YEL)], "¿Te han pillado?", "¡Dímelo en comentarios!",
        "Cálculo: 21/121 = 17,4 % · 1 − 0,8 × 0,8 = 36 % · 70/2 = 35 % · 1/3 = 33,3 %",
        "IVA general del 21 %: Agencia Tributaria. Unidades del mismo precio."),
]
