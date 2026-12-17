# Regla del 37 % (problema de la secretaria / parada óptima): elegir el mejor de N opciones vistas una a una sin vuelta atrás.
# Cálculo exacto en código: P(r) = (r/n) · Σ_{i=r+1..n} 1/(i−1). n = 100 → óptimo descartar r = 37, P = 37,10 %;
# n = 10 → descartar 3, P = 39,87 %; al azar 1/n (1 % con 100). Límite 1/e = 36,79 %. Simulación 100.000 búsquedas (n = 100, r = 37): 37,0 %.
# Referencia: Ferguson (1989), "Who Solved the Secretary Problem?", Statistical Science 4(3).
NARR = [
    "Buscas piso. Vas a ver cien, y si rechazas uno, ya no puedes volver atrás. ¿Cómo eliges el mejor?",
    "Si te quedas con uno al azar, aciertas con el mejor solo un uno por ciento de las veces.",
    "Las matemáticas tienen un truco: la regla del treinta y siete por ciento.",
    "Mira los primeros treinta y siete pisos sin quedarte ninguno. Después, quédate con el primero que supere a todos los anteriores.",
    "Así te quedas con el mejor de los cien un treinta y siete por ciento de las veces. ¡Treinta y siete veces más que al azar!",
    "Y si solo vas a ver diez pisos: descarta los tres primeros y aciertas casi un cuarenta por ciento.",
    "Sirve para pisos, para trabajos… y hasta para buscar pareja. ¿La conocías?",
]
SCENES = [
    hook("¿CUÁNDO DECIDIR?", ["Vas a ver 100 pisos, sin vuelta atrás", [("¿Cómo eliges", INK)], [("el mejor", CORAL), ("?", INK)]], col=YEL),
    intuition("AL AZAR…", "1 %", "(de quedarte con el mejor)", err="¡POCO!"),
    bignum("EL TRUCO", "37 %", below="REGLA DEL 37 %", below_col=CORAL),
    cards("LA REGLA", [("1", BLUE, "Mira los primeros 37", "sin quedarte ninguno", "NO", CORAL),
                       ("2", TEAL, "Quédate con el primero", "mejor que todos esos", "SÍ", TEAL)],
          footer="¡Y NO MIRES ATRÁS!", footer_col=YEL),
    bars("ACIERTAS CON EL MEJOR", [("Al azar", CORAL, 0.015, "1 %"),
                                   ("Regla del 37 %", TEAL, 0.371, "37 %")], footer="¡37 veces más!", footer_col=TEAL),
    bignum("CON 10 PISOS", "40 %", below="Descarta los 3 primeros", extra="(39,9 % exacto)", col=TEAL),
    cta("PARADA ÓPTIMA", [("100 pisos: descarta 37", TEAL), ("Aciertas el 37 %", CORAL)], "¿La conocías?", "¡Cuéntamelo en comentarios!",
        "Cálculo exacto: 100 pisos, descartar 37 = 37,1 % · límite 1/e = 36,8 %",
        "Ferguson (1989), Statistical Science · Simulación propia: 37,0 %"),
]
