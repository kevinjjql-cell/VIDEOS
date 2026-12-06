"""Datos que engañan — estilo cartoon. Problema de Monty Hall. 1080x1920, 30 fps."""
import math, os, random, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, S = 1080, 1920, 30, 2          # S = supersampling
GF = "/usr/share/fonts/truetype/google-fonts/ofl/"
ARCHIVO = GF + "archivoblack/" + [f for f in os.listdir(GF + "archivoblack") if f.endswith(".ttf")][0]
MONT = GF + "montserrat/" + [f for f in os.listdir(GF + "montserrat") if f.startswith("Montserrat[")][0]
_fc = {}
def font(kind, size):
    k = (kind, size)
    if k not in _fc:
        if kind == "title":
            _fc[k] = ImageFont.truetype(ARCHIVO, size * S)
        else:
            f = ImageFont.truetype(MONT, size * S)
            f.set_variation_by_axes([{"bold": 800, "black": 900, "semi": 650}[kind]])
            _fc[k] = f
        _fc[k]._kind = kind; _fc[k]._sz = size
    return _fc[k]

CREAM = (255, 244, 220); INK = (27, 27, 35); WHITE = (255, 255, 255)
YEL = (255, 206, 46); CORAL = (255, 107, 107); TEAL = (46, 196, 182)
BLUE = (77, 150, 255); PINK = (255, 160, 170); DOT = (247, 228, 190)
OUT = 7  # grosor de contorno (px a 1x)

# ---------- utilidades ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def pop(x):  # rebote al aparecer
    x = clamp(x)
    if x >= 1: return 1.0
    return 1 - math.cos(x * math.pi * 2.5) * math.exp(-5 * x)
def prog(t, a, b): return ease((t - a) / (b - a))
def popt(t, a, d=0.45): return pop((t - a) / d) if t >= a else 0.0

def p_bday(n):
    q = 1.0
    for i in range(n): q *= (365 - i) / 365
    return 1 - q

class C:
    """Dibujo en coordenadas 1x sobre lienzo S×."""
    def __init__(self, img): self.d = ImageDraw.Draw(img); self.img = img
    def s(self, v): return [x * S for x in v]
    def ellipse(self, box, fill, out=OUT):
        self.d.ellipse(self.s(box), fill=fill, outline=INK if out else None, width=int(out * S))
    def rrect(self, box, fill, r=30, out=OUT, shadow=10):
        if shadow:
            b = [box[0] + shadow, box[1] + shadow, box[2] + shadow, box[3] + shadow]
            self.d.rounded_rectangle(self.s(b), radius=r * S, fill=INK)
        self.d.rounded_rectangle(self.s(box), radius=r * S, fill=fill, outline=INK, width=int(out * S))
    def poly(self, pts, fill, out=OUT):
        p = [(x * S, y * S) for x, y in pts]
        self.d.polygon(p, fill=fill)
        if out: self.d.line(p + [p[0]], fill=INK, width=int(out * S), joint="curve")
    def line(self, pts, fill, w):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(w * S), joint="curve")
    def tw(self, s, f): return self.d.textlength(s, font=f) / S
    def text(self, x, y, s, f, fill, stroke=0, shadow=0):
        if shadow:
            self.d.text(((x + shadow) * S, (y + shadow) * S), s, font=f, fill=INK,
                        stroke_width=int(stroke * S), stroke_fill=INK)
        self.d.text((x * S, y * S), s, font=f, fill=fill, stroke_width=int(stroke * S), stroke_fill=INK)

def scaled_layer(t_scale, draw_fn, cx, cy):
    """Dibuja algo con escala (para 'pop') en capa aparte y la pega centrada en cx,cy."""
    pass

def text_c(c, y, s, f, fill, k=1.0, stroke=0, shadow=0, x_center=W / 2):
    """Texto centrado con aparición 'pop' (k = escala 0..~1.1)."""
    if k <= 0.01: return
    if abs(k - 1) < 0.01:
        c.text(x_center - c.tw(s, f) / 2, y, s, f, fill, stroke, shadow); return
    # escalar: renderizar en capa
    size = int(f._sz * k)
    if size < 4: return
    f2 = font(f._kind, size)
    hgt = f.size / S
    yoff = y + hgt * (1 - k) / 2
    c.text(x_center - c.tw(s, f2) / 2, yoff, s, f2, fill, stroke * k, shadow * k)

def rich_c(c, y, parts, f, k=1.0, stroke=0, shadow=0):
    if k <= 0.01: return
    total = sum(c.tw(s, f) for s, _ in parts)
    x = (W - total) / 2
    dy = (1 - min(k, 1)) * 40
    for s, col in parts:
        c.text(x, y + dy, s, f, col, stroke, shadow)
        x += c.tw(s, f)

def sticker(c, cx, y, s, f, bg, fg=INK, k=1.0, tilt=0, pad=(28, 14)):
    """Palabra en una 'pegatina' de color con contorno y sombra."""
    if k <= 0.01: return
    w = c.tw(s, f); h = f.size / S
    layer = Image.new("RGBA", (int((w + 2 * pad[0] + 40) * S), int((h * 1.35 + 2 * pad[1] + 40) * S)), (0, 0, 0, 0))
    lc = C(layer)
    lc.rrect([10, 10, 10 + w + 2 * pad[0], 10 + h * 1.25 + 2 * pad[1]], bg, r=22, shadow=9)
    lc.text(10 + pad[0], 10 + pad[1], s, f, fg)
    layer = layer.rotate(tilt, resample=Image.BICUBIC, expand=True)
    if abs(k - 1) > 0.01:
        layer = layer.resize((max(1, int(layer.width * k)), max(1, int(layer.height * k))), Image.BICUBIC)
    c.img.alpha_composite(layer, (int(cx * S - layer.width / 2), int(y * S - layer.height / 2)))

def starburst(c, cx, cy, r1, r2, n, rot, fill):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = rot + math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    c.poly(pts, fill)

# ---------- mascota "Dato" ----------
def mascot(c, cx, cy, r, t, talk=0.0, mood="happy", wave=0.0, color=BLUE):
    bob = math.sin(t * 3.2) * 8
    cy = cy + bob
    # brazos
    la = -0.6 + math.sin(t * 9) * 0.5 * wave
    c.line([(cx - r * 0.85, cy + r * 0.2), (cx - r * 1.35, cy + r * 0.55)], INK, 16)
    c.line([(cx + r * 0.85, cy + r * 0.2),
            (cx + r * 0.85 + r * 0.6 * math.cos(la), cy + r * 0.2 + r * 0.6 * math.sin(la))], INK, 16)
    # sombra suelo
    c.d.ellipse(c.s([cx - r * 0.8, cy + r * 1.05 - bob, cx + r * 0.8, cy + r * 1.2 - bob]), fill=(230, 214, 180))
    # cuerpo
    c.ellipse([cx - r + 8, cy - r + 8, cx + r + 8, cy + r + 8], INK, out=0)
    c.ellipse([cx - r, cy - r, cx + r, cy + r], color)
    # brillo
    c.d.ellipse(c.s([cx - r * 0.6, cy - r * 0.75, cx - r * 0.25, cy - r * 0.45]), fill=(170, 205, 255))
    # ojos
    blink = (t % 3.1) < 0.12
    for sx in (-1, 1):
        ex, ey, er = cx + sx * r * 0.33, cy - r * 0.15, r * 0.24
        if blink:
            c.line([(ex - er, ey), (ex + er, ey)], INK, 8)
        else:
            c.ellipse([ex - er, ey - er * 1.15, ex + er, ey + er * 1.15], WHITE, out=6)
            look = -0.25 if mood == "think" else 0.0
            px, py = ex + er * 0.25 * (1 if mood != "think" else -1), ey + er * (0.1 + look)
            c.d.ellipse(c.s([px - er * 0.5, py - er * 0.55, px + er * 0.5, py + er * 0.55]), fill=INK)
            c.d.ellipse(c.s([px - er * 0.1, py - er * 0.35, px + er * 0.15, py - er * 0.1]), fill=WHITE)
    # mejillas
    for sx in (-1, 1):
        mx = cx + sx * r * 0.62
        c.d.ellipse(c.s([mx - r * 0.13, cy + r * 0.12, mx + r * 0.13, cy + r * 0.27]), fill=PINK)
    # boca
    my = cy + r * 0.35
    if talk > 0.08:
        oh = r * 0.08 + r * 0.22 * talk
        c.ellipse([cx - r * 0.2, my - oh / 2, cx + r * 0.2, my + oh / 2], (190, 40, 60), out=6)
    elif mood == "think":
        c.line([(cx - r * 0.12, my), (cx + r * 0.15, my - 6)], INK, 7)
    else:
        c.d.arc(c.s([cx - r * 0.25, my - r * 0.2, cx + r * 0.25, my + r * 0.12]), 20, 160, fill=INK, width=7 * S)
    # gafas (toque "estadístico")
    for sx in (-1, 1):
        ex, ey, er = cx + sx * r * 0.33, cy - r * 0.15, r * 0.3
        c.d.ellipse(c.s([ex - er, ey - er, ex + er, ey + er]), outline=INK, width=6 * S)
    c.line([(cx - r * 0.03, cy - r * 0.17), (cx + r * 0.03, cy - r * 0.17)], INK, 6)

def bubble(c, box, tail, fill=WHITE):
    x0, y0, x1, y1 = box
    tx, ty = tail
    base = ((x0 + x1) / 2 - 40, y1 - 4), ((x0 + x1) / 2 + 40, y1 - 4)
    c.rrect(box, fill, r=40, shadow=10)
    c.poly([base[0], (tx, ty), base[1]], fill)
    c.d.line(c.s([base[0][0] + 6, y1 - OUT / 2, base[1][0] - 6, y1 - OUT / 2]), fill=fill, width=int(OUT * S + 2))

# ---------- narración (guion) ----------
NARR = [
    "Estás en un concurso con tres puertas. Detrás de una hay un coche, y detrás de las otras dos, cabras. Eliges una.",
    "El presentador, que sabe dónde está el coche, abre otra puerta, y aparece una cabra. Entonces te pregunta: ¿quieres cambiar de puerta?",
    "Casi todo el mundo piensa que da igual, que es un cincuenta, cincuenta. Error.",
    "Si cambias de puerta, ganas dos de cada tres veces. Si te quedas, solo una de cada tres.",
    "¿Por qué? Tu primera elección solo acierta una vez de cada tres. Las otras dos veces, el coche está en otra puerta, y el presentador te deja solo esa.",
    "Lo hemos simulado cien mil veces: cambiando se gana casi el sesenta y siete por ciento. ¿Tú cambiarías? Dímelo en comentarios.",
]
DUR = [6.8, 8.0, 5.0, 5.6, 9.0, 7.6]
ENV = None  # envolvente de audio por escena (para mover la boca); None = simulada

def talk_level(i, t):
    if ENV is not None:
        e = ENV[i]; k = int(t * FPS)
        return e[k] if k < len(e) else 0.0
    speak_end = DUR[i] - 0.6
    if t < 0.15 or t > speak_end: return 0.0
    return clamp(0.5 + 0.5 * math.sin(t * 17) * math.sin(t * 5.3 + 1))

# ---------- dibujos propios de este vídeo ----------
def goat(c, cx, cy, s=1.0):
    # cuernos
    for sx in (-1, 1):
        c.poly([(cx + sx * 22 * s, cy - 38 * s), (cx + sx * 52 * s, cy - 92 * s), (cx + sx * 44 * s, cy - 30 * s)], (200, 196, 186), out=5)
    # orejas
    for sx in (-1, 1):
        c.ellipse([cx + sx * 48 * s - 26 * s, cy - 22 * s, cx + sx * 48 * s + 26 * s, cy + 2 * s], (235, 230, 220), out=5)
    # cabeza
    c.ellipse([cx - 44 * s, cy - 50 * s, cx + 44 * s, cy + 58 * s], WHITE, out=6)
    # hocico
    c.ellipse([cx - 28 * s, cy + 14 * s, cx + 28 * s, cy + 52 * s], PINK, out=5)
    for sx in (-1, 1):
        c.d.ellipse(c.s([cx + sx * 10 * s - 4 * s, cy + 28 * s, cx + sx * 10 * s + 4 * s, cy + 36 * s]), fill=INK)
        c.d.ellipse(c.s([cx + sx * 18 * s - 8 * s, cy - 18 * s, cx + sx * 18 * s + 8 * s, cy - 2 * s]), fill=INK)
    # perilla
    c.poly([(cx - 10 * s, cy + 54 * s), (cx + 10 * s, cy + 54 * s), (cx, cy + 82 * s)], WHITE, out=5)

def car(c, cx, cy, s=1.0):
    c.rrect([cx - 62 * s, cy - 60 * s, cx + 46 * s, cy - 14 * s], (120, 180, 255), r=int(18 * s), shadow=0)
    c.rrect([cx - 96 * s, cy - 24 * s, cx + 96 * s, cy + 26 * s], CORAL, r=int(20 * s), shadow=0)
    for sx in (-1, 1):
        x = cx + sx * 54 * s
        c.ellipse([x - 24 * s, cy + 4 * s, x + 24 * s, cy + 52 * s], INK, out=0)
        c.ellipse([x - 10 * s, cy + 18 * s, x + 10 * s, cy + 38 * s], (200, 200, 210), out=0)
    c.d.ellipse(c.s([cx + 78 * s, cy - 14 * s, cx + 92 * s, cy]), fill=YEL)

DOOR_X = [230, 540, 850]
DOOR_COL = [BLUE, TEAL, CORAL]
def door(c, i, top, w=230, h=380, k=1.0, openk=0.0, content=None, hl=0.0):
    if k <= 0.01: return
    cx = DOOR_X[i]; w2 = w * k; h2 = h * k; top2 = top + h * (1 - k)
    x0, x1, y0, y1 = cx - w2 / 2, cx + w2 / 2, top2, top2 + h2
    if hl > 0:
        c.rrect([x0 - 22, y0 - 22, x1 + 22, y1 + 10], YEL, r=36, shadow=0, out=5)
    c.rrect([x0 - 12, y0 - 12, x1 + 12, y1], INK, r=28, shadow=10, out=0)
    c.rrect([x0, y0, x1, y1], (255, 236, 200), r=20, shadow=0, out=0)  # hueco
    if openk > 0 and content:
        (goat if content == "goat" else car)(c, cx, y0 + h2 * 0.55, 0.85 * k)
    pw = w2 * (1 - 0.82 * openk)
    if pw > 4:
        c.rrect([x0, y0, x0 + pw, y1], DOOR_COL[i], r=20, shadow=0, out=6)
        if openk < 0.5:
            f = font("title", int(150 * k))
            s = str(i + 1)
            c.text(x0 + pw / 2 - c.tw(s, f) / 2, y0 + h2 * 0.22, s, f, WHITE, stroke=8 * k, shadow=8 * k)
            c.ellipse([x0 + pw - 40 * k, y0 + h2 * 0.55, x0 + pw - 16 * k, y0 + h2 * 0.55 + 24 * k], YEL, out=4)

# ---------- escenas ----------
def s1(c, t, tk):
    sticker(c, W / 2, 330, "EL CONCURSO", font("title", 64), YEL, k=popt(t, 0.1), tilt=-3)
    pick = DUR[0] - 1.7
    for i in range(3):
        door(c, i, 560, k=popt(t, 0.5 + i * 0.25, 0.45), hl=1 if t > pick else 0)
    sticker(c, W / 2, 1060, "1 coche  ·  2 cabras", font("black", 56), WHITE, k=popt(t, 2.6), tilt=2)
    if t > pick:
        sticker(c, DOOR_X[0] + 30, 500, "TU ELECCIÓN", font("title", 40), CORAL, fg=WHITE, k=popt(t, pick, 0.4), tilt=-6, pad=(20, 10))
    mascot(c, 300, 1560, 180, t, tk, wave=1 if t < 1.5 else 0)

def s2(c, t, tk):
    sticker(c, W / 2, 330, "EL PRESENTADOR ABRE…", font("title", 54), TEAL, k=popt(t, 0.1), tilt=2)
    op = prog(t, 2.2, 3.2)
    for i in range(3):
        door(c, i, 500, openk=op if i == 2 else 0, content="goat" if i == 2 else None, hl=1 if i == 0 else 0)
    if op > 0.9:
        sticker(c, DOOR_X[2], 940, "¡CABRA!", font("title", 40), WHITE, k=popt(t, 3.2, 0.4), tilt=5, pad=(18, 8))
    kb = popt(t, DUR[1] - 3.0, 0.45)
    if kb > 0:
        bubble(c, [80, 1040, 760, 1330], (640, 1450))
        text_c(c, 1080, "¿Quieres cambiar", font("black", 62), INK, k=kb, x_center=420)
        text_c(c, 1170, "de puerta?", font("black", 62), CORAL, k=kb, x_center=420)
    mascot(c, 830, 1600, 160, t, tk, mood="think" if t > DUR[1] - 3.0 else "happy")

def s3(c, t, tk):
    sticker(c, W / 2, 330, "LA INTUICIÓN DICE…", font("title", 54), TEAL, k=popt(t, 0.1), tilt=3)
    k = prog(t, 0.4, 0.8)
    if k > 0:
        for (x, y, r) in [(330, 1330, 22), (390, 1260, 34)]:
            c.ellipse([x - r, y - r, x + r, y + r], WHITE)
        cx, cy = 540, 860
        blobs = [(-260, 40, 160), (-120, -90, 190), (90, -110, 200), (250, 20, 170), (120, 150, 180), (-140, 150, 170)]
        for (dx, dy, r) in blobs:
            c.ellipse([cx + dx - r + 8, cy + dy - r + 8, cx + dx + r + 8, cy + dy + r + 8], INK, out=0)
        for (dx, dy, r) in blobs:
            c.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], WHITE)
        for (dx, dy, r) in blobs:
            c.d.ellipse(c.s([cx + dx - r + OUT, cy + dy - r + OUT, cx + dx + r - OUT, cy + dy + r - OUT]), fill=WHITE)
        text_c(c, 720, "50 / 50", font("title", 200), YEL, k=popt(t, 0.7), stroke=9, shadow=12)
        text_c(c, 1000, "(da igual cambiar)", font("bold", 46), INK, k=prog(t, 1.3, 1.7))
    ks = popt(t, DUR[2] - 1.1, 0.35)
    if ks > 0:
        sticker(c, W / 2, 870, "¡ERROR!", font("title", 120), CORAL, fg=WHITE, k=ks, tilt=-12)
    mascot(c, 250, 1560, 150, t, tk, mood="think")

def s4(c, t, tk):
    sticker(c, W / 2, 330, "LA RESPUESTA REAL", font("title", 58), YEL, k=popt(t, 0.1), tilt=-3)
    rows = [("CAMBIAR", TEAL, 2 / 3, "2 de cada 3", 0.4, 600), ("QUEDARTE", CORAL, 1 / 3, "1 de cada 3", DUR[3] * 0.5, 1000)]
    for name, col, frac, lab, t0, y in rows:
        k = popt(t, t0, 0.45)
        if k <= 0: continue
        c.rrect([80, y, 1000, y + 330], WHITE, r=40, shadow=12)
        c.text(130, y + 40, name, font("title", 66), INK)
        bx0, bx1, by0, by1 = 130, 950, y + 150, y + 250
        c.rrect([bx0, by0, bx1, by1], (240, 232, 214), r=30, shadow=0, out=6)
        fill = frac * prog(t, t0 + 0.3, t0 + 1.3)
        if fill > 0.02:
            c.rrect([bx0, by0, bx0 + (bx1 - bx0) * fill, by1], col, r=30, shadow=0, out=6)
        sticker(c, 790, y + 75, lab, font("black", 44), col, fg=WHITE, k=popt(t, t0 + 1.0, 0.4), tilt=3, pad=(18, 8))
    mascot(c, 540, 1610, 140, t, tk, wave=1 if t > DUR[3] * 0.5 else 0)

def s5(c, t, tk):
    sticker(c, W / 2, 300, "¿POR QUÉ?", font("title", 64), YEL, k=popt(t, 0.1), tilt=3)
    rows = [("car", "Eliges el coche", "PIERDES", CORAL), ("goat", "Eliges una cabra", "GANAS", TEAL), ("goat", "Eliges la otra cabra", "GANAS", TEAL)]
    for j, (icon, txt, res, col) in enumerate(rows):
        t0 = 1.0 + j * 1.6
        k = popt(t, t0, 0.45)
        if k <= 0: continue
        y = 450 + j * 270
        dy = (1 - min(k, 1)) * 60
        c.rrect([70, y + dy, 1010, y + 220 + dy], WHITE, r=36, shadow=10)
        (car if icon == "car" else goat)(c, 190, y + 105 + dy, 0.75)
        c.text(300, y + 40 + dy, txt, font("black", 46), INK)
        c.text(300, y + 115 + dy, "y cambias →", font("bold", 42), (110, 105, 95))
        sticker(c, 860, y + 165 + dy, res, font("title", 40), col, fg=WHITE, k=popt(t, t0 + 0.6, 0.4), tilt=-4, pad=(18, 8))
    k = popt(t, DUR[4] - 3.0, 0.45)
    if k > 0:
        sticker(c, W / 2, 1330, "Cambiar gana en 2 de 3 casos", font("black", 54), YEL, k=k, tilt=-2)
    mascot(c, 860, 1640, 120, t, tk)

def s6(c, t, tk):
    sticker(c, W / 2, 320, "100.000 PARTIDAS SIMULADAS", font("title", 48), BLUE, fg=WHITE, k=popt(t, 0.1), tilt=-2)
    n = int(100000 * prog(t, 0.4, 2.6))
    text_c(c, 430, f"{n:,}".replace(",", "."), font("title", 150), WHITE, k=popt(t, 0.3), stroke=9, shadow=12)
    sw = 66.8 * prog(t, 0.4, 2.6); st = 33.2 * prog(t, 0.4, 2.6)
    sticker(c, W / 2, 720, f"Cambiar: {sw:.1f} %".replace(".", ","), font("black", 66), TEAL, fg=WHITE, k=popt(t, 0.8), tilt=-2)
    sticker(c, W / 2, 870, f"Quedarte: {st:.1f} %".replace(".", ","), font("black", 66), CORAL, fg=WHITE, k=popt(t, 1.1), tilt=2)
    kb = popt(t, DUR[5] - 3.4, 0.45)
    if kb > 0:
        bubble(c, [300, 1010, 1000, 1290], (420, 1400))
        text_c(c, 1050, "¿Tú cambiarías?", font("title", 66), INK, k=kb, x_center=650)
        text_c(c, 1160, "¡Dímelo en comentarios!", font("black", 40), CORAL, k=prog(t, DUR[5] - 3.0, DUR[5] - 2.6), x_center=650)
    mascot(c, 300, 1540, 160, t, tk, wave=1 if t > DUR[5] - 3.4 else 0)
    fa = font("semi", 30); a = prog(t, 1.4, 1.8)
    if a > 0:
        text_c(c, 1740, "Simulación propia (100.000 partidas) y cálculo exacto:", fa, (110, 105, 95))
        text_c(c, 1785, "P(ganar cambiando) = 2/3 ≈ 66,7 %", fa, (110, 105, 95))

SCENES = [s1, s2, s3, s4, s5, s6]

# ---------- fondo y marco ----------
_bg = None
def background():
    global _bg
    if _bg is None:
        img = Image.new("RGBA", (W * S, H * S), CREAM + (255,))
        d = ImageDraw.Draw(img)
        for y in range(0, H, 46):
            for x in range((y // 46) % 2 * 23, W, 46):
                d.ellipse([(x - 5) * S, (y - 5) * S, (x + 5) * S, (y + 5) * S], fill=DOT)
        _bg = img
    return _bg.copy()

def chrome(c, tg, total):
    f = font("title", 36)
    s = "DATOS QUE ENGAÑAN"
    w = c.tw(s, f)
    c.rrect([W / 2 - w / 2 - 26, 104, W / 2 + w / 2 + 26, 172], INK, r=34, out=0, shadow=0)
    c.text(W / 2 - w / 2, 114, s, f, WHITE)
    c.d.rectangle(c.s([0, H - 22, W, H]), fill=INK)
    c.d.rectangle(c.s([0, H - 16, W * tg / total, H]), fill=CORAL)

def frame(i, t):
    img = background(); c = C(img)
    SCENES[i](c, t, talk_level(i, t))
    start = sum(DUR[:i])
    chrome(c, start + t, sum(DUR))
    out = img.convert("RGB").resize((W, H), Image.LANCZOS)
    fo = clamp((DUR[i] - t) / 0.2)
    if fo < 1:
        out = Image.blend(Image.new("RGB", (W, H), CREAM), out, fo)
    return out

def render_scene(i, out):
    tmp = out + ".part.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
           "-pix_fmt", "yuv420p", tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(int(round(DUR[i] * FPS))):
        p.stdin.write(frame(i, k / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)

if __name__ == "__main__":
    mode, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    if len(sys.argv) > 3:  # timings/envolvente desde audio
        cfg = json.load(open(sys.argv[3])); DUR[:] = cfg["dur"]; ENV = cfg.get("env")
    if mode == "stills":
        for i, t in enumerate([6.5, 6.0, 4.6, 4.8, 8.0, 6.5]):
            frame(i, t).save(f"{outdir}/still_{i}.png")
    else:
        from multiprocessing import Pool
        with Pool(min(6, os.cpu_count() or 2)) as pool:
            pool.starmap(render_scene, [(i, f"{outdir}/scene_{i}.mp4") for i in range(len(SCENES))])
        with open(f"{outdir}/list.txt", "w") as fl:
            for i in range(len(SCENES)): fl.write(f"file 'scene_{i}.mp4'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/list.txt",
                        "-c", "copy", f"{outdir}/video_only.mp4"], check=True)
        print("total", sum(DUR))
