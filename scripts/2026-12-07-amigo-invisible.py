# Amigo invisible: P(alguien se saca a sí mismo) = 1 − D(n)/n! ≈ 1 − 1/e ≈ 63,2 % (n=10: 63,21 %); sorteos medios hasta uno válido ≈ e ≈ 2,72
NARR = [
    "Amigo invisible con diez personas. ¿Qué probabilidad hay de que a alguien le toque su propio nombre?",
    "Parece poca: cada uno solo tiene una entre diez de sacarse a sí mismo. Error.",
    "Al menos uno se saca a sí mismo el sesenta y tres por ciento de las veces. Casi dos de cada tres sorteos salen mal.",
    "Y da igual cuántos seáis: con seis, con diez o con cien personas, siempre ronda el sesenta y tres por ciento.",
    "De media hay que sortear casi tres veces hasta que salga bien. Es el famoso número e: dos coma siete dos.",
    "Así que si os salió bien a la primera, tuvisteis suerte. ¿Alguna vez te ha tocado tu propio nombre?",
]
SCENES = [
    hook("EL AMIGO INVISIBLE", ["10 personas, 10 papeles", "¿Qué probabilidad hay de", [("que alguien se saque", INK)], [("a sí mismo?", CORAL)]], col=CORAL),
    intuition("PARECE QUE…", "POCA", "(cada uno: solo 1 entre 10)"),
    bignum("ALGUIEN SE SACA A SÍ MISMO", "63 %", below="CASI 2 DE CADA 3 SORTEOS", below_col=CORAL),
    bars("DA IGUAL CUÁNTOS SEÁIS", [("6 personas", TEAL, 0.632, "63,2 %"), ("10 personas", BLUE, 0.632, "63,2 %"), ("100 personas", CORAL, 0.632, "63,2 %")], footer="Siempre ≈ 63 %"),
    bignum("SORTEOS HASTA QUE SALGA BIEN", "2,72", below="DE MEDIA", extra="El número e = 2,718…", below_col=BLUE),
    cta("¿OS SALIÓ A LA PRIMERA?", [("¡Entonces tuvisteis suerte!", TEAL)], "¿Te ha tocado tu nombre?", "¡Cuéntamelo en comentarios!",
        "Cálculo exacto (desarreglos): 1 − D(n)/n! ≈ 1 − 1/e = 63,2 %", "10 personas: 1 − 1.334.961/3.628.800 = 63,2 %"),
]
