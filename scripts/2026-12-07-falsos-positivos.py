# Falsos positivos (teorema de Bayes)
NARR = [
    "Te haces un test que acierta el noventa y nueve por ciento de las veces, y das positivo. ¿Qué probabilidad hay de que estés enfermo de verdad?",
    "La mayoría diría noventa y nueve por ciento. Error.",
    "Si la enfermedad la tiene una de cada cien personas, la respuesta es solo el cincuenta por ciento.",
    "Imagina diez mil personas. Cien están enfermas y el test detecta a noventa y nueve. Pero de las nueve mil novecientas sanas, el uno por ciento también da positivo: otras noventa y nueve.",
    "Noventa y nueve positivos de verdad y noventa y nueve falsos. Por eso un positivo suele confirmarse con una segunda prueba.",
    "Y si la enfermedad es aún más rara, una de cada mil personas, un positivo solo significa un nueve por ciento. ¿Lo sabías? Cuéntamelo en comentarios.",
]
SCENES = [
    hook("EL TEST DEL 99 %", ["Das positivo en un test", [("que acierta el ", INK), ("99 %", CORAL)], "¿Qué probabilidad hay", [("de que estés ", INK), ("enfermo", BLUE), ("?", INK)]]),
    intuition("LA INTUICIÓN DICE…", "99 %", "(seguro que estoy enfermo)"),
    bignum("LA RESPUESTA REAL", "50 %", below="SI 1 DE CADA 100 LO TIENE"),
    cards("10.000 PERSONAS", [
        ("100", CORAL, "Enfermas", "el test detecta 99", "99 +", CORAL),
        ("9.900", TEAL, "Sanas", "el 1 % da positivo", "99 +", TEAL)], footer="Mitad y mitad"),
    bars("LOS POSITIVOS", [("De verdad", CORAL, 0.5, "99"), ("Falsos", TEAL, 0.5, "99")], footer="Se confirma con otra prueba"),
    cta("SI ES MÁS RARA…", [("1 de cada 1.000 → solo 9 %", CORAL)], "¿Lo sabías?", "¡Cuéntamelo en comentarios!",
        "Cálculo con el teorema de Bayes: test con 99 % de sensibilidad y 99 % de especificidad", "Prevalencia 1 %: P(enfermo | positivo) = 50 % · prevalencia 0,1 %: 9 %"),
]
