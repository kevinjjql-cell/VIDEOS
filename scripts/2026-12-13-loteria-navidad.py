# Lotería de Navidad 2026 (sorteo 22-12-2026): ¿cuánto devuelve un décimo de 20 € de media?
# SELAE, Dossier Navidad 2026 + Ara (es.ara.cat): 205 series × 100.000 números, décimo 20 €,
# emisión 4.100 M€, premios 2.870 M€ = 70 %. Por serie: 15.304 premios, 14 M€ (9.999 son reintegros de 200 €/billete).
# Cálculo en código: Gordo 1/100.000 = 0,001 %; 15.304/100.000 = 15,3 %; reintegros 9.999 = 10,0 %;
# premios mayores que el reintegro 5.305 = 5,3 %; valor esperado 14 M€ / 100.000 billetes = 140 €/billete = 14 €/décimo.
NARR = [
    "Lotería de Navidad. Compras un décimo de veinte euros. ¿Cuánto te devuelve, de media?",
    "La probabilidad de que te toque el Gordo es de una entre cien mil. Un cero coma cero cero uno por ciento.",
    "Por cada cien mil números hay unos quince mil premios. Pero casi diez mil son el reintegro: solo recuperas lo que pagaste. Premios de verdad, poco más del cinco por ciento.",
    "En premios se reparte el setenta por ciento de lo que se vende. Así que tu décimo de veinte euros vale, de media, catorce euros.",
    "Este año se venden cuatro mil cien millones en décimos y vuelven dos mil ochocientos setenta. Mil doscientos treinta millones no vuelven.",
    "Juega por ilusión, no como inversión. ¿Tú cuántos décimos compras?",
]
SCENES = [
    hook("LOTERÍA DE NAVIDAD", ["Compras un décimo de 20 €", [("¿Cuánto te", INK)], [("devuelve", CORAL), (" de media?", INK)]], col=YEL),
    bignum("EL GORDO", "0,001 %", below="1 número entre 100.000", col=YEL),
    bars("POR CADA 100.000 NÚMEROS", [("Algún premio", TEAL, 0.153, "15 %"),
                                      ("Solo reintegro (20 €)", BLUE, 0.100, "10 %"),
                                      ("Premio de verdad", CORAL, 0.053, "5 %")], footer="El 85 % no cobra nada", footer_col=CORAL),
    bignum("DE MEDIA", "14 €", below="por cada décimo de 20 €", extra="Se reparte el 70 %", col=TEAL),
    cards("SORTEO 2026", [("€", YEL, "Se venden:", "4.100 millones", "100 %", INK),
                          ("+", TEAL, "Vuelven en premios:", "2.870 millones", "70 %", TEAL),
                          ("-", CORAL, "No vuelven:", "1.230 millones", "30 %", CORAL)],
          footer="LA BANCA SIEMPRE GANA", footer_col=CORAL),
    cta("ILUSIÓN, NO INVERSIÓN", [("20 € → 14 € de media", TEAL), ("Gordo: 1 entre 100.000", CORAL)], "¿Cuántos compras?", "¡Cuéntamelo en comentarios!",
        "SELAE, Dossier Navidad 2026: 205 series, 4.100 M€, premios 2.870 M€ (70 %)",
        "15.304 premios por serie (9.999 reintegros) · Cálculo propio"),
]
