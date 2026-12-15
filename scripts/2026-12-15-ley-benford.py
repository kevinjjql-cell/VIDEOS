# Ley de Benford: en muchos datos reales el primer dígito es 1 un 30,1 % de las veces (no un 11 %).
# Cálculo exacto: P(d) = log10(1 + 1/d) → 1: 30,1 %; 2: 17,6 %; 9: 4,6 % (30,1/4,6 = 6,5 veces). Intuición: 1/9 = 11,1 %.
# Comprobación en código: primeras cifras de 2^1..2^1000 → 301 empiezan por 1, 45 por 9 (la primera, 2^53).
# Uso en auditoría: Hill (1995), Statistical Science; Durtschi, Hillison y Pacini (2004), Journal of Forensic Accounting.
NARR = [
    "Coge una factura, la población de un pueblo o la altura de un edificio. ¿Por qué número empieza?",
    "Lo lógico sería pensar que cualquier cifra del uno al nueve sale igual: un once por ciento cada una. Error.",
    "El uno aparece como primera cifra casi un treinta por ciento de las veces. Es la ley de Benford.",
    "El dos, un dieciocho por ciento. Y el nueve, menos de un cinco por ciento: el uno sale más de seis veces más.",
    "Compruébalo: de las mil primeras potencias de dos, trescientas una empiezan por uno y solo cuarenta y cinco por nueve.",
    "Por eso los auditores la usan para cazar cuentas inventadas: quien se inventa números reparte las cifras demasiado igual. ¿Lo sabías?",
]
SCENES = [
    hook("LA LEY DEL 1", ["Facturas, poblaciones, alturas…", [("¿Por qué cifra", INK)], [("empiezan", CORAL), (" los números?", INK)]], col=YEL),
    intuition("PARECE QUE…", "11 %", "(cada cifra del 1 al 9)"),
    bignum("EMPIEZAN POR 1", "30 %", below="LEY DE BENFORD", below_col=CORAL),
    bars("PRIMERA CIFRA", [("Empieza por 1", TEAL, 0.301, "30 %"),
                           ("Empieza por 2", BLUE, 0.176, "18 %"),
                           ("Empieza por 9", CORAL, 0.046, "5 %")], footer="Muchos más 1 que 9"),
    cards("1.000 POTENCIAS DE 2", [("1", TEAL, "Empiezan por 1:", "2, 16, 128, 1.024…", "301", TEAL),
                                    ("9", CORAL, "Empiezan por 9:", "La primera: 2⁵³", "45", CORAL)],
          footer="¡LA LEY SE CUMPLE!", footer_col=TEAL),
    cta("CAZA-TRAMPOSOS", [("1 primero: 30 %", TEAL), ("9 primero: 5 %", CORAL)], "¿Lo sabías?", "¡Cuéntamelo en comentarios!",
        "Cálculo: P(d) = log₁₀(1 + 1/d) · 2¹…2¹⁰⁰⁰: 301 empiezan por 1",
        "Hill (1995), Statistical Science · Durtschi et al. (2004), J. Forensic Accounting"),
]
