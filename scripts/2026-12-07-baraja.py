# Ordenaciones de una baraja española de 40 cartas: 40! ≈ 8,16 × 10^47
NARR = [
    "Cada vez que barajas una baraja española, casi seguro que creas un orden de cartas que nunca ha existido en la historia.",
    "Suena exagerado. Con tantas partidas jugadas, alguien habrá repetido el orden, ¿no? Error.",
    "Cuarenta cartas se pueden ordenar de unas ocho por diez elevado a cuarenta y siete maneras. Un ocho seguido de cuarenta y siete cifras.",
    "Si ocho mil millones de personas barajaran una vez por segundo desde el Big Bang, no habrían probado ni una de cada cien trillones de ordenaciones.",
    "Así que tu próxima baraja tendrá, casi con total seguridad, un orden único en toda la historia.",
    "¿A qué juegas tú con la baraja española? Dímelo en comentarios.",
]
_base = bignum("40 CARTAS SE ORDENAN DE", "8·10", below="MANERAS DISTINTAS", extra="un 8 seguido de 47 cifras")
def sup47(c, t, tk):
    _base(c, t, tk)
    k = popt(t, 0.3, 0.5)
    if k > 0:
        fb = fit_font("title", 300, "8·10", 820)
        x = W / 2 + c.tw("8·10", fb) * k / 2 + 6
        c.text(x, 600, "47", font("title", int(120 * k) if k > 0.05 else 6), WHITE, stroke=8, shadow=10)
SCENES = [
    hook("TU BARAJA ES ÚNICA", ["Cada vez que barajas", [("una ", INK), ("baraja española", CORAL), ("…", INK)], "creas un orden", [("que ", INK), ("nunca ha existido", BLUE)]]),
    intuition("SUENA EXAGERADO…", "SE REPITE", "(con tantas partidas…)"),
    sup47,
    cards("NI EN TODA LA HISTORIA", [
        ("8.000M", BLUE, "8.000 millones de personas", "", None, None),
        ("1/s", TEAL, "Barajando 1 vez por segundo", "", None, None),
        ("BIG", CORAL, "Desde el Big Bang", "13.800 millones de años", None, None)], footer="< 1 de cada 100 trillones"),
    bignum("TU PRÓXIMA BARAJA", "ÚNICA", below="EN TODA LA HISTORIA", below_col=CORAL, big_col=WHITE),
    cta("¿A QUÉ JUEGAS?", [("40! ≈ 8 · 10⁴⁷ órdenes", BLUE)], "¿A qué juegas tú?", "¡Dímelo en comentarios!",
        "Cálculo: 40! ≈ 8,16 × 10⁴⁷ ordenaciones posibles", "8.000 millones de personas × 1 barajada/s × 13.800 millones de años ≈ 3,5 × 10²⁷"),
]
