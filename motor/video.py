"""Datos que engañan — motor de vídeo con plantillas (misma estética que ejemplos/paradoja_cumpleanos.py).
Uso:
  python3 motor/video.py scripts/X.py stills CARPETA
  python3 motor/video.py scripts/X.py full CARPETA [timing.json]
El archivo del vídeo (scripts/X.py) define NARR (lista de textos, uno por escena) y SCENES
(lista de escenas hechas con las plantillas: hook, intuition, bignum, bars, cards, chips, cta,
o funciones propias f(c, t, tk) usando los ayudantes de estilo)."""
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


# =====================================================================
# PLANTILLAS DE ESCENA (misma estética del vídeo de la paradoja del cumpleaños)
# Cada plantilla devuelve una función de escena f(c, t, tk). D() = duración de la escena actual.
# =====================================================================
CUR = 0
def D(): return DUR[CUR]
GREY = (110, 105, 95)

def fit_font(kind, size, s, maxw):
    f = font(kind, size)
    while size > 20 and ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(s, font=f) / S > maxw:
        size -= 4; f = font(kind, size)
    return f

def _parts(ln):
    return [(ln, INK)] if isinstance(ln, str) else ln

def title_st(c, t, title, col, tilt=-3, y=330):
    fg = WHITE if col in (CORAL, BLUE) else INK
    sticker(c, W / 2, y, title, fit_font("title", 60, title, 880), col, fg=fg, k=popt(t, 0.1), tilt=tilt)

def cloud(c, cx=540, cy=860):
    for (x, y, r) in [(330, 1330, 22), (390, 1260, 34)]:
        c.ellipse([x - r, y - r, x + r, y + r], WHITE)
    blobs = [(-260, 40, 160), (-120, -90, 190), (90, -110, 200), (250, 20, 170), (120, 150, 180), (-140, 150, 170)]
    for (dx, dy, r) in blobs:
        c.ellipse([cx + dx - r + 8, cy + dy - r + 8, cx + dx + r + 8, cy + dy + r + 8], INK, out=0)
    for (dx, dy, r) in blobs:
        c.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], WHITE)
    for (dx, dy, r) in blobs:
        c.d.ellipse(c.s([cx + dx - r + OUT, cy + dy - r + OUT, cx + dx + r - OUT, cy + dy + r - OUT]), fill=WHITE)

def hook(title, lines, col=YEL):
    """Gancho: título + bocadillo con varias líneas + Dato saludando."""
    def f(c, t, tk):
        title_st(c, t, title, col)
        n = len(lines)
        k = popt(t, 0.3, 0.5)
        if k > 0:
            bubble(c, [70, 470, 1010, 470 + 105 * n + 80], (430, 470 + 105 * n + 230))
            span = max(0.5, D() * 0.6) / n
            for j, ln in enumerate(lines):
                parts = _parts(ln)
                fnt = fit_font("black", 70, "".join(p for p, _ in parts), 880)
                rich_c(c, 520 + j * 105, parts, fnt, prog(t, 0.5 + j * span, 0.9 + j * span))
        mascot(c, 360, 1590, 180, t, tk, wave=1 if t < 1.5 else 0)
    return f

def intuition(title, big, sub, err="¡ERROR!", col=TEAL):
    """Lo que dice la intuición, en una nube de pensamiento, y sello ¡ERROR! al final."""
    def f(c, t, tk):
        title_st(c, t, title, col, tilt=3)
        if prog(t, 0.4, 0.8) > 0:
            cloud(c)
            text_c(c, 700, big, fit_font("title", 230, big, 640), YEL, k=popt(t, 0.7), stroke=9, shadow=12)
            text_c(c, 1010, sub, fit_font("bold", 46, sub, 640), INK, k=prog(t, 1.3, 1.7))
        if err:
            ks = popt(t, D() - 1.1, 0.35)
            if ks > 0:
                sticker(c, W / 2, 870, err, font("title", 120), CORAL, fg=WHITE, k=ks, tilt=-12)
        mascot(c, 250, 1560, 150, t, tk, mood="think")
    return f

def bignum(title, big, below=None, extra=None, count=None, fmt=None, col=YEL, below_col=BLUE, extra_col=TEAL, extra_at=0.45, big_col=WHITE):
    """Cifra gigante sobre una estrella. count=(objetivo) anima un contador con fmt(n)."""
    def f(c, t, tk):
        title_st(c, t, title, col)
        kb = popt(t, 0.3, 0.5)
        if kb > 0:
            starburst(c, W / 2, 820, 380 * kb, 285 * kb, 16, t * 0.25, YEL)
            s = big
            if count is not None:
                v = count * prog(t, 0.3, 1.8)
                s = fmt(v) if fmt else str(int(round(v)))
            text_c(c, 640, s, fit_font("title", 300, big, 820), big_col, k=kb, stroke=12, shadow=16)
        if below:
            sticker(c, W / 2, 1180, below, fit_font("title", 66, below, 900), below_col, fg=WHITE, k=popt(t, 1.2), tilt=2)
        if extra:
            sticker(c, W / 2, 1370, extra, fit_font("black", 58, extra, 920), extra_col, fg=WHITE if extra_col in (CORAL, BLUE, TEAL) else INK, k=popt(t, D() * extra_at, 0.45), tilt=-2)
        mascot(c, 860, 1660, 120, t, tk, wave=1)
    return f

def bars(title, rows, col=YEL, footer=None, footer_col=YEL):
    """Tarjetas con barra de progreso. rows = [(nombre, color, fracción 0..1, etiqueta)]."""
    def f(c, t, tk):
        title_st(c, t, title, col)
        n = len(rows)
        h = 300 if n <= 2 else 260
        gap = 70 if n <= 2 else 40
        y0 = 520
        for j, (name, rc, frac, lab) in enumerate(rows):
            t0 = 0.4 + j * D() * (0.55 / max(1, n - 1) if n > 1 else 0)
            k = popt(t, t0, 0.45)
            if k <= 0: continue
            y = y0 + j * (h + gap)
            c.rrect([80, y, 1000, y + h], WHITE, r=40, shadow=12)
            c.text(130, y + 34, name, fit_font("title", 56, name, 430), INK)
            bx0, bx1, by0, by1 = 130, 950, y + h - 140, y + h - 50
            c.rrect([bx0, by0, bx1, by1], (240, 232, 214), r=30, shadow=0, out=6)
            fill = frac * prog(t, t0 + 0.3, t0 + 1.3)
            if fill > 0.02:
                c.rrect([bx0, by0, bx0 + (bx1 - bx0) * fill, by1], rc, r=30, shadow=0, out=6)
            sticker(c, 800, y + 64, lab, fit_font("black", 44, lab, 330), rc, fg=WHITE if rc != YEL else INK, k=popt(t, t0 + 1.0, 0.4), tilt=3, pad=(18, 8))
        if footer:
            sticker(c, W / 2, y0 + n * (h + gap) + 30, footer, fit_font("black", 54, footer, 920), footer_col, k=popt(t, D() - 2.6, 0.45), tilt=-2)
        mascot(c, 880, 1690, 110, t, tk, wave=1)
    return f

def cards(title, rows, footer=None, col=YEL, footer_col=YEL):
    """Lista de tarjetas. rows = [(icono_texto, color_icono, línea1, línea2, resultado, color_resultado)]."""
    def f(c, t, tk):
        title_st(c, t, title, col, tilt=3, y=300)
        n = len(rows)
        span = D() * 0.5 / max(1, n)
        for j, (ico, icol, l1, l2, res, rcol) in enumerate(rows):
            t0 = 0.8 + j * span
            k = popt(t, t0, 0.45)
            if k <= 0: continue
            y = 450 + j * 270
            dy = (1 - min(k, 1)) * 60
            c.rrect([70, y + dy, 1010, y + 220 + dy], WHITE, r=36, shadow=10)
            c.ellipse([110, y + 40 + dy, 250, y + 180 + dy], icol)
            text_c(c, y + 80 + dy, ico, fit_font("title", 52, ico, 120), WHITE, stroke=4, x_center=180)
            c.text(290, y + 40 + dy, l1, fit_font("black", 44, l1, 680), INK)
            if l2: c.text(290, y + 112 + dy, l2, fit_font("bold", 40, l2, 420), GREY)
            if res:
                sticker(c, 850, y + 165 + dy, res, fit_font("title", 38, res, 260), rcol, fg=WHITE if rcol != YEL else INK, k=popt(t, t0 + 0.6, 0.4), tilt=-4, pad=(18, 8))
        if footer:
            sticker(c, W / 2, 450 + n * 270 + 60, footer, fit_font("black", 54, footer, 920), footer_col, k=popt(t, D() - 2.8, 0.45), tilt=-2)
        mascot(c, 860, 1690, 110, t, tk)
    return f

def chips(title, items, caption=None, question=None, col=CORAL):
    """Fichas redondas que aparecen una a una. items = [(texto, color)]; question = ficha final '?'."""
    def f(c, t, tk):
        title_st(c, t, title, col)
        n = len(items) + (1 if question else 0)
        per = min(n, 3)
        span = D() * 0.45 / max(1, n)
        for j in range(n):
            txt, ic = items[j] if j < len(items) else (question, YEL)
            row, colm = divmod(j, per)
            cnt = min(per, n - row * per)
            cx = W / 2 + (colm - (cnt - 1) / 2) * 300
            cy = 640 + row * 300
            k = popt(t, 0.5 + j * span, 0.4)
            if k <= 0: continue
            r = 120 * k
            c.ellipse([cx - r + 8, cy - r + 8, cx + r + 8, cy + r + 8], INK, out=0)
            c.ellipse([cx - r, cy - r, cx + r, cy + r], ic)
            c.ellipse([cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72], ic, out=5)
            text_c(c, cy - 36 * k, txt, fit_font("title", int(58), txt, 170), WHITE, k=k, stroke=5, x_center=cx)
        if caption:
            rows_used = (n + per - 1) // per
            sticker(c, W / 2, 640 + rows_used * 300 + 20, caption, fit_font("black", 54, caption, 920), YEL, k=popt(t, D() * 0.6, 0.45), tilt=-2)
        mascot(c, 300, 1620, 150, t, tk, mood="think" if question else "happy")
    return f

def cta(title, lines, question, sub, foot1, foot2, col=BLUE):
    """Cierre: título, 1-2 pegatinas de dato, bocadillo con pregunta y fuente al pie."""
    def f(c, t, tk):
        title_st(c, t, title, col, tilt=-2, y=320)
        for j, (txt, lc) in enumerate(lines):
            sticker(c, W / 2, 520 + j * 160, txt, fit_font("black", 64, txt, 920), lc, fg=WHITE if lc != YEL else INK, k=popt(t, 0.5 + j * 0.4), tilt=-2 if j % 2 == 0 else 2)
        kb = popt(t, max(0.8, D() - 3.4), 0.45)
        if kb > 0:
            bubble(c, [300, 1010, 1000, 1290], (420, 1400))
            text_c(c, 1050, question, fit_font("title", 66, question, 640), INK, k=kb, x_center=650)
            text_c(c, 1160, sub, fit_font("black", 40, sub, 640), CORAL, k=prog(t, D() - 3.0, D() - 2.6), x_center=650)
        mascot(c, 300, 1540, 160, t, tk, wave=1 if t > D() - 3.4 else 0)
        fa = font("semi", 30); a = prog(t, 1.0, 1.4)
        if a > 0:
            text_c(c, 1740, foot1, fit_font("semi", 30, foot1, 1000), GREY)
            text_c(c, 1785, foot2, fit_font("semi", 30, foot2, 1000), GREY)
    return f

NARR = []; SCENES = []; DUR = []; ENV = None

def talk_level(i, t):
    if ENV is not None:
        e = ENV[i]; k = int(t * FPS)
        return e[k] if k < len(e) else 0.0
    if t < 0.15 or t > DUR[i] - 0.6: return 0.0
    return clamp(0.5 + 0.5 * math.sin(t * 17) * math.sin(t * 5.3 + 1))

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
    global CUR
    CUR = i
    img = background(); c = C(img)
    SCENES[i](c, t, talk_level(i, t))
    chrome(c, sum(DUR[:i]) + t, sum(DUR))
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
    spec, mode, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    exec(open(spec, encoding="utf-8").read(), globals())
    if not DUR: DUR = [round(len(n) / 14.5 + 1.0, 2) for n in NARR]
    assert len(NARR) == len(SCENES), "NARR y SCENES deben tener la misma longitud"
    os.makedirs(outdir, exist_ok=True)
    if len(sys.argv) > 4:
        cfg = json.load(open(sys.argv[4])); DUR[:] = cfg["dur"]; ENV = cfg.get("env")
    if mode == "stills":
        for i in range(len(SCENES)):
            frame(i, DUR[i] * 0.85).save(f"{outdir}/still_{i}.png")
        ims = [Image.open(f"{outdir}/still_{i}.png").resize((270, 480)) for i in range(len(SCENES))]
        sheet = Image.new("RGB", (270 * min(4, len(ims)), 480 * ((len(ims) + 3) // 4)), CREAM)
        for i, im in enumerate(ims): sheet.paste(im, ((i % 4) * 270, (i // 4) * 480))
        sheet.save(f"{outdir}/sheet.png")
    else:
        from multiprocessing import Pool
        with Pool(min(6, os.cpu_count() or 2)) as pool:
            pool.starmap(render_scene, [(i, f"{outdir}/scene_{i}.mp4") for i in range(len(SCENES))])
        with open(f"{outdir}/list.txt", "w") as fl:
            for i in range(len(SCENES)): fl.write(f"file 'scene_{i}.mp4'\n")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{outdir}/list.txt",
                        "-c", "copy", f"{outdir}/video_only.mp4"], check=True)
        print("total", round(sum(DUR), 2))
