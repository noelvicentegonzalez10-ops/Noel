"""Vídeo "¿ES CARO?": formato de subtítulos tipo TikTok sobre las fotos del SILVERSTUDIOS PANTS,
con una calculadora que sube hasta el precio y una lista de gastos que se va marcando.

Uso: python3 escaro.py <salida.mp4>
"""
import subprocess, sys, os
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "escaro_9x16.mp4")
W, H, FPS = 1080, 1920, 30
F_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F_S = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
f_sub = ImageFont.truetype(F_B, 72)
f_calc = ImageFont.truetype(F_M, 84)
f_card_t = ImageFont.truetype(F_B, 34)
f_card = ImageFont.truetype(F_S, 30)
f_small = ImageFont.truetype(F_M, 30)
PRICE = 49.83

# (foto, foco x, foco y)
FOCUS = {1: (0.5, 0.5), 2: (0.62, 0.6), 3: (0.45, 0.6), 4: (0.30, 0.5), 5: (0.62, 0.6),
         6: (0.42, 0.6), 7: (0.48, 0.5), 8: (0.45, 0.6), 9: (0.5, 0.55), 10: (0.55, 0.5)}
_cache = {}
def photo(n):
    if n not in _cache:
        img = ImageOps.exif_transpose(Image.open(os.path.join(HERE, "fotos", f"{n:02d}.jpg"))).convert("RGB")
        fx, fy = FOCUS[n]
        iw, ih = img.size
        ar = W / H
        cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
        x = min(max(fx * iw - cw / 2, 0), iw - cw)
        y = min(max(fy * ih - ch / 2, 0), ih - ch)
        _cache[n] = img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))
    return _cache[n]

def subtitle(fr, lines, y=int(H * 0.60)):
    """Subtítulo blanco con sombra suave, como los de TikTok."""
    sh = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(fr)
    yy = y
    pos = []
    for ln in lines:
        l, t, r, b = d.textbbox((0, 0), ln, font=f_sub)
        x = (W - (r - l)) // 2 - l
        pos.append((x, yy, ln))
        sd.text((x, yy), ln, font=f_sub, fill=200, stroke_width=6, stroke_fill=200)
        yy += (b - t) + 18
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    fr.paste((0, 0, 0), (0, 0), sh)
    for x, yy, ln in pos:
        d.text((x, yy), ln, font=f_sub, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    return fr

def calc_card(fr, value):
    d = ImageDraw.Draw(fr)
    x0, y0, w, h = 60, 200, 380, 190
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 34, fill=(14, 14, 14))
    txt = f"{value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    d.text((x0 + w - 34, y0 + h - 40), txt + " €", font=f_calc, fill=(255, 255, 255), anchor="rs")
    d.text((x0 + 30, y0 + 26), "SILVERSTUDIOS PANTS", font=ImageFont.truetype(F_M, 20), fill=(150, 150, 150))
    return fr

GASTOS = ["Diseños", "Muestras", "Producción", "Fotos", "Web (cada mes)", "Envíos"]
def gastos_card(fr, done):
    d = ImageDraw.Draw(fr)
    w = 380
    h = 90 + 52 * len(GASTOS)
    x0, y0 = W - 60 - w, 200
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 30, fill=(250, 250, 248))
    d.text((x0 + 30, y0 + 28), "GASTOS", font=f_card_t, fill=(0, 0, 0))
    for i, g in enumerate(GASTOS):
        y = y0 + 90 + 52 * i
        cx, cy = x0 + 46, y + 16
        if i < done:
            d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), fill=(0, 0, 0))
            d.line((cx - 7, cy, cx - 2, cy + 6, cx + 8, cy - 6), fill=(255, 255, 255), width=4)
            col = (0, 0, 0)
        else:
            d.ellipse((cx - 15, cy - 15, cx + 15, cy + 15), outline=(190, 190, 190), width=3)
            col = (170, 170, 170)
        d.text((cx + 34, cy), g, font=f_card, fill=col, anchor="lm")
    return fr

frames = []
def hold(img, n):
    frames.append((img, n))
def seg(n_photo, lines, secs, calc=None, done=None):
    fr = photo(n_photo).copy()
    if calc is not None:
        calc_card(fr, calc)
    if done is not None:
        gastos_card(fr, done)
    subtitle(fr, lines)
    hold(fr, int(secs * FPS))

# 1. gancho: la calculadora sube hasta el precio
steps = 30
for k in range(steps + 1):
    t = k / steps
    v = PRICE * (1 - (1 - t) ** 3)
    fr = photo(3).copy()
    calc_card(fr, v)
    subtitle(fr, ["¿Un pantalón de", "49,83 € es caro?"])
    hold(fr, 1)
seg(3, ["¿Un pantalón de", "49,83 € es caro?"], 1.2, calc=PRICE)
seg(1, ["La gente se piensa"], 1.2, calc=PRICE)
seg(2, ["que todo es beneficio."], 1.4, calc=PRICE)
seg(9, ["Pero antes de ver", "un solo euro…"], 1.6)
seg(6, ["hay que pagar", "todo esto."], 1.3, done=0)

# 2. la lista de gastos se va marcando
items = [(4, ["Los diseños."]), (5, ["Las muestras."]), (7, ["La producción."]), (8, ["Las fotos."]),
         (10, ["La web,", "cada mes."]), (1, ["Los envíos."])]
for i, (p, lines) in enumerate(items, 1):
    seg(p, lines, 1.1, done=i)

seg(3, ["Y todo lo", "que nadie ve."], 1.6, done=len(GASTOS))
# calidad: fabricado en Portugal
seg(2, ["Y además,", "viene de Portugal."], 1.6)
seg(5, ["Fabricado con", "la mejor calidad."], 1.6)
seg(8, ["Para que te dure", "años, no meses."], 1.6)
seg(6, ["Por eso hacemos", "pocas unidades."], 1.6)
seg(9, ["Y cada una cuenta."], 1.4)

# 3. cierre
logo = Image.open(os.path.join(ROOT, "marketing/portada/logo_lesilver_blanco.png")).convert("RGBA")
lw = int(W * 0.72)
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
end = Image.new("RGB", (W, H), (8, 8, 8))
end.paste(logo, ((W - lw) // 2, H // 2 - logo.height - 30), logo)
d = ImageDraw.Draw(end)
d.text((W // 2, H // 2 + 40), "SILVERSTUDIOS PANTS — 49,83 €", font=ImageFont.truetype(F_B, 44), fill=(255, 255, 255), anchor="ma")
d.text((W // 2, H // 2 + 110), "MADE IN PORTUGAL", font=f_small, fill=(200, 200, 200), anchor="ma")
d.text((W // 2, H // 2 + 160), "LESILVERSTUDIOS.COM", font=f_small, fill=(160, 160, 160), anchor="ma")
hold(end, 66)

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-vf", "format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-movflags", "+faststart",
    "-an", OUT], stdin=subprocess.PIPE)
for img, n in frames:
    b = img.tobytes()
    for _ in range(n):
        ff.stdin.write(b)
ff.stdin.close(); ff.wait()
