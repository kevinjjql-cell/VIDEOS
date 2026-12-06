# Doblar un folio de 0,1 mm: grosor = 0,1 mm × 2^n
NARR = [
    "Coge un folio normal, de una décima de milímetro de grosor. ¿Cuántas veces tendrías que doblarlo para llegar a la Luna?",
    "Parece imposible: harían falta millones de dobleces. Error.",
    "Cada vez que lo doblas, el grosor se duplica. Con diez dobleces ya mide unos diez centímetros.",
    "Con veinte, más de cien metros. Y con treinta, más de cien kilómetros.",
    "Con solo cuarenta y dos dobleces llegarías a unos cuatrocientos cuarenta mil kilómetros: más que la distancia a la Luna.",
    "En la práctica nadie puede doblar un papel tantas veces, pero así de rápido crece lo exponencial. ¿Lo sabías? Dímelo en comentarios.",
]
SCENES = [
    hook("UN FOLIO Y LA LUNA", [[("Un folio de ", INK), ("0,1 mm", CORAL)], "¿Cuántas veces", "tendrías que doblarlo", [("para llegar a la ", INK), ("Luna", BLUE), ("?", INK)]]),
    intuition("PARECE QUE HARÍAN FALTA…", "MILLONES", "(de dobleces)"),
    bignum("CADA DOBLEZ: ×2", "10 cm", below="CON 10 DOBLECES"),
    cards("SIGUE DUPLICANDO", [
        ("20", BLUE, "20 dobleces", "0,1 mm × 2²⁰", "105 m", BLUE),
        ("30", CORAL, "30 dobleces", "0,1 mm × 2³⁰", "107 km", CORAL)], footer="¡Y no para!"),
    bars("42 DOBLECES", [("Distancia a la Luna", BLUE, 384400 / 439805, "384.400 km"), ("Folio doblado 42 veces", CORAL, 1.0, "439.805 km")], footer="¡Más allá de la Luna!"),
    cta("ASÍ CRECE LO EXPONENCIAL", [("42 dobleces → 439.805 km", CORAL)], "¿Lo sabías?", "¡Dímelo en comentarios!",
        "Cálculo: 0,1 mm × 2⁴² ≈ 439.805 km (en teoría; en la práctica no se puede doblar tanto)", "Distancia media Tierra-Luna: unos 384.400 km"),
]
