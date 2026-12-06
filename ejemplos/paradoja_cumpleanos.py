"""Datos que engañan — estilo cartoon. Paradoja del cumpleaños. 1080x1920, 30 fps."""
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
    "¿Cuántas personas necesitas en una sala para que haya un cincuenta por ciento de probabilidad de que dos cumplan años el mismo día?",
    "La mayoría piensa en unas ciento ochenta y tres, la mitad de trescientos sesenta y cinco. Error.",
    "Bastan solo veintitrés personas. Con eso, la probabilidad ya supera el cincuenta por ciento.",
    "Y sube rapidísimo: con cincuenta personas es del noventa y siete por ciento. Y con setenta, es casi seguro.",
    "¿El truco? No comparas tu cumpleaños con el de los demás: comparas todas las parejas posibles. Y con veintitrés personas hay doscientas cincuenta y tres parejas.",
    "¿En tu clase había dos que cumplían el mismo día? Cuéntamelo en comentarios.",
]
DUR = [7.6, 6.4, 5.6, 7.2, 9.4, 5.2]
ENV = None  # envolvente de audio por escena (para mover la boca); None = simulada

def talk_level(i, t):
    if ENV is not None:
        e = ENV[i]; k = int(t * FPS)
        return e[k] if k < len(e) else 0.0
    speak_end = DUR[i] - 0.6
    if t < 0.15 or t > speak_end: return 0.0
    return clamp(0.5 + 0.5 * math.sin(t * 17) * math.sin(t * 5.3 + 1))

# ---------- escenas ----------
def s1(c, t, tk):
    sticker(c, W / 2, 330, "¿SABÍAS QUE…?", font("title", 54), YEL, k=popt(t, 0.1), tilt=-4)
    k = popt(t, 0.3, 0.5)
    if k > 0:
        bubble(c, [70, 470, 1010, 1180], (430, 1330))
        f = font("black", 70)
        lines = [[("¿Cuántas personas", INK)], [("necesitas en una sala", INK)],
                 [("para que haya un ", INK)], [("50 %", CORAL), (" de probabilidad", INK)],
                 [("de que dos cumplan", INK)], [("años el ", INK), ("mismo día", BLUE), ("?", INK)]]
        for j, ln in enumerate(lines):
            rich_c(c, 520 + j * 105, ln, f, prog(t, 0.5 + j * 0.55, 0.9 + j * 0.55))
    mascot(c, 360, 1560, 190, t, tk, wave=1 if t < 1.5 else 0)

def s2(c, t, tk):
    sticker(c, W / 2, 330, "LA INTUICIÓN DICE…", font("title", 54), TEAL, k=popt(t, 0.1), tilt=3)
    # nube de pensamiento
    k = prog(t, 0.4, 0.8)
    if k > 0:
        for (x, y, r) in [(330, 1330, 22), (390, 1260, 34)]:
            c.ellipse([x - r, y - r, x + r, y + r], WHITE)
        cx, cy = 540, 860
        for (dx, dy, r) in [(-260, 40, 160), (-120, -90, 190), (90, -110, 200), (250, 20, 170), (120, 150, 180), (-140, 150, 170)]:
            c.ellipse([cx + dx - r + 8, cy + dy - r + 8, cx + dx + r + 8, cy + dy + r + 8], INK, out=0)
        for (dx, dy, r) in [(-260, 40, 160), (-120, -90, 190), (90, -110, 200), (250, 20, 170), (120, 150, 180), (-140, 150, 170)]:
            c.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], WHITE)
        for (dx, dy, r) in [(-260, 40, 160), (-120, -90, 190), (90, -110, 200), (250, 20, 170), (120, 150, 180), (-140, 150, 170)]:
            c.d.ellipse(c.s([cx + dx - r + OUT, cy + dy - r + OUT, cx + dx + r - OUT, cy + dy + r - OUT]), fill=WHITE)
        f = font("title", 260)
        text_c(c, 690, "183", f, YEL, k=popt(t, 0.7), stroke=9, shadow=12)
        text_c(c, 1010, "(la mitad de 365)", font("bold", 46), INK, k=prog(t, 1.3, 1.7))
    # sello ERROR
    ks = popt(t, DUR[1] - 1.1, 0.35)
    if ks > 0:
        sticker(c, W / 2, 870, "¡ERROR!", font("title", 120), CORAL, fg=WHITE, k=ks * 1.0, tilt=-12)
    mascot(c, 250, 1560, 150, t, tk, mood="think")

def s3(c, t, tk):
    sticker(c, W / 2, 330, "BASTAN SOLO", font("title", 60), YEL, k=popt(t, 0.1), tilt=-3)
    kb = popt(t, 0.3, 0.5)
    if kb > 0:
        starburst(c, W / 2, 820, 360 * kb, 270 * kb, 16, t * 0.25, YEL)
        n = int(round(23 * prog(t, 0.3, 1.6)))
        text_c(c, 610, str(n), font("title", 330), WHITE, k=kb, stroke=12, shadow=16)
    sticker(c, W / 2, 1170, "PERSONAS", font("title", 70), BLUE, fg=WHITE, k=popt(t, 1.2), tilt=2)
    k = popt(t, 2.2, 0.45)
    if k > 0:
        sticker(c, W / 2, 1360, "Probabilidad: 50,7 %", font("black", 60), TEAL, k=k, tilt=-2)
    mascot(c, 860, 1640, 130, t, tk, wave=1)

CX0, CX1, CY0, CY1 = 190, 960, 1330, 640
NMAX = 80
def gx(n): return CX0 + (CX1 - CX0) * n / NMAX
def gy(p): return CY0 + (CY1 - CY0) * p

def s4(c, t, tk):
    sticker(c, W / 2, 330, "¡SUBE RAPIDÍSIMO!", font("title", 58), CORAL, fg=WHITE, k=popt(t, 0.1), tilt=-3)
    k = prog(t, 0.2, 0.6)
    if k > 0:
        c.rrect([70, 480, 1010, 1470], WHITE, r=40, shadow=12)
        fa = font("bold", 34)
        for p in (0, .25, .5, .75, 1):
            y = gy(p)
            c.line([(CX0, y), (CX1, y)], (235, 228, 210), 3)
            s = f"{int(p*100)}%"; c.text(CX0 - 20 - c.tw(s, fa), y - 22, s, fa, INK)
        for n in (0, 20, 40, 60, 80):
            s = str(n); c.text(gx(n) - c.tw(s, fa) / 2, CY0 + 16, s, fa, INK)
        text_c(c, CY0 + 70, "personas en la sala", font("bold", 36), (110, 105, 95))
        c.line([(CX0, CY1 - 20), (CX0, CY0), (CX1 + 10, CY0)], INK, 6)
    kc = clamp((t - 0.6) / 4.2)
    nmax = NMAX * kc
    pts = []
    for i in range(301):
        n = nmax * i / 300; lo = int(n); fr = n - lo
        pts.append((gx(n), gy(p_bday(lo) * (1 - fr) + p_bday(lo + 1) * fr)))
    if kc > 0:
        c.line(pts, INK, 22); c.line(pts, YEL, 12)
    fm = font("black", 44)
    for n, lab, col, dx, dy in ((23, "23 → 50,7 %", TEAL, 190, 80), (50, "50 → 97 %", CORAL, 60, 120), (70, "70 → 99,9 %", BLUE, -150, 230)):
        if nmax >= n:
            kk = popt(t, 0.6 + 4.2 * n / NMAX, 0.4)
            x, y = gx(n), gy(p_bday(n))
            r = 20 * kk
            c.ellipse([x - r, y - r, x + r, y + r], col, out=5)
            sticker(c, x + dx, y + dy, lab, fm, col, fg=WHITE, k=kk, tilt=0, pad=(18, 8))
    mascot(c, 880, 1660, 120, t, tk)

def s5(c, t, tk):
    sticker(c, W / 2, 300, "¿EL TRUCO?", font("title", 64), YEL, k=popt(t, 0.1), tilt=3)
    rich_c(c, 400, [("No comparas ", INK), ("TU", CORAL), (" cumpleaños:", INK)], font("black", 54), prog(t, 0.5, 0.9))
    rich_c(c, 470, [("comparas ", INK), ("todas las parejas", BLUE)], font("black", 54), prog(t, 1.2, 1.6))
    cx, cy, R, N = W / 2, 1000, 330, 23
    pos = [(cx + R * math.cos(2 * math.pi * i / N - math.pi / 2), cy + R * math.sin(2 * math.pi * i / N - math.pi / 2)) for i in range(N)]
    pairs = [(i, j) for i in range(N) for j in range(i + 1, N)]
    kp = clamp((t - 3.2) / 4.0); m = int(len(pairs) * kp)
    for (i, j) in pairs[:m]:
        c.line([pos[i], pos[j]], (240, 150, 120), 2)
    cols = [CORAL, TEAL, BLUE, YEL, PINK]
    for i, (x, y) in enumerate(pos):
        k = popt(t, 1.6 + i * 0.05, 0.35)
        if k <= 0: continue
        r = 30 * k
        c.ellipse([x - r, y - r, x + r, y + r], cols[i % 5], out=5)
        c.d.ellipse(c.s([x - r * .38 - 4, y - r * .2 - 5, x - r * .38 + 4, y - r * .2 + 5]), fill=INK)
        c.d.ellipse(c.s([x + r * .38 - 4, y - r * .2 - 5, x + r * .38 + 4, y - r * .2 + 5]), fill=INK)
        c.d.arc(c.s([x - r * .35, y - r * .1, x + r * .35, y + r * .45]), 20, 160, fill=INK, width=3 * S)
    shown = 253 if t > 7.2 else m
    k = popt(t, 3.2, 0.4)
    if k > 0:
        sticker(c, W / 2, 1450, f"23 personas = {shown} parejas", font("black", 56), YEL, k=k, tilt=-2)
    mascot(c, 540, 1000, 105, t, tk)

def s6(c, t, tk):
    kb = popt(t, 0.1, 0.5)
    if kb > 0:
        bubble(c, [80, 420, 1000, 900], (430, 1060))
        text_c(c, 480, "¿En tu clase", font("title", 92), INK, k=kb)
        text_c(c, 600, "había dos?", font("title", 92), CORAL, k=kb)
        text_c(c, 750, "¡Cuéntamelo en comentarios!", font("black", 46), INK, k=prog(t, 0.8, 1.2))
    mascot(c, 360, 1340, 190, t, tk, wave=1)
    sticker(c, 790, 1220, "SIGUE PARA MÁS", font("title", 44), YEL, k=popt(t, 1.6), tilt=6, pad=(22, 12))
    fa = font("semi", 30); a = prog(t, 1.4, 1.8)
    if a > 0:
        text_c(c, 1700, "Cálculo exacto: P = 1 − (365·364·…·343) / 365²³", fa, (110, 105, 95))
        text_c(c, 1745, "Supuesto: 365 días equiprobables, sin años bisiestos", fa, (110, 105, 95))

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
        for i, t in enumerate([5.5, 4.6, 3.5, 6.0, 7.6, 3.0]):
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
