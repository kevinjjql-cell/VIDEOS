# Salario medio vs mediano vs más frecuente. INE, Encuesta Anual de Estructura Salarial 2024
fmt = lambda v: f"{int(round(v)):,}".replace(",", ".") + " €"
NARR = [
    "En España el salario medio es de casi treinta mil euros al año. ¿Significa eso que la mayoría cobra esa cantidad?",
    "Es lo que parece. Si es la media, será lo normal, ¿no? Error.",
    "Según el INE, en dos mil veinticuatro el salario medio fue de veintinueve mil quinientos cuarenta euros brutos al año.",
    "Pero el salario mediano, el que deja a la mitad por encima y a la mitad por debajo, fue de veinticuatro mil cuatrocientos noventa y siete. Y el más frecuente, dieciséis mil quinientos veinte.",
    "La media se dispara porque unos pocos sueldos muy altos tiran de ella hacia arriba. Por eso, la mayoría cobra menos que la media.",
    "¿Te esperabas esta diferencia? Cuéntamelo en comentarios.",
]
SCENES = [
    hook("EL SALARIO MEDIO", [[("Salario medio: ", INK), ("casi 30.000 €", CORAL)], "¿Significa que", [("la ", INK), ("mayoría", BLUE), (" cobra eso?", INK)]]),
    intuition("PARECE QUE…", "LO NORMAL", "(si es la media…)"),
    bignum("SALARIO MEDIO 2024", "29.540 €", count=29540, fmt=fmt, below="BRUTOS AL AÑO", extra="Fuente: INE"),
    bars("NO ES LO MISMO", [("Medio", BLUE, 1.0, "29.540 €"), ("Mediano", TEAL, 24497 / 29540, "24.497 €"), ("Más frecuente", CORAL, 16520 / 29540, "16.520 €")]),
    cards("¿POR QUÉ?", [
        ("€€€", CORAL, "Unos pocos sueldos muy altos", "suben la media", None, None),
        ("50 %", TEAL, "La mitad cobra menos", "de 24.497 €", None, None)], footer="La mayoría cobra menos que la media"),
    cta("MEDIA ≠ LO NORMAL", [("Mediano: 24.497 €", TEAL)], "¿Te lo esperabas?", "¡Cuéntamelo en comentarios!",
        "Fuente: INE, Encuesta Anual de Estructura Salarial 2024 (datos definitivos)", "Ganancia bruta anual por trabajador: media 29.540 €, mediana 24.497 €, más frecuente 16.520 €"),
]
