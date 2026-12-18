"""Vídeo "RECORTE": las fotos solo se ven a través de unas letras gigantes (SILVER / STUDIOS),
luego unas franjas abren la pantalla y siguen las fotos a color con cortes secos,
los dos pantalones frente a frente con su precio, y cierre con la web.

Uso: python3 recorte.py <salida.mp4> [9x16|4x5]
"""
import subprocess, sys, os, random
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "recorte_9x16.mp4")
VERT = not (len(sys.argv) > 2 and sys.argv[2] == "4x5")
W, H = (1080, 1920) if VERT else (1080, 1350)
FPS = 30
BLACK = (6, 6, 6)
WHITE = (255, 255, 255)
F_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
F_MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
f_small = ImageFont.truetype(F_MED, 28)
f_label = ImageFont.truetype(F_BOLD, 44)
f_price = ImageFont.truetype(F_MED, 40)
M = 60

def grade(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((2000, 2000), Image.LANCZOS)
    img = ImageEnhance.Color(img).enhance(0.8)
    return ImageEnhance.Contrast(img).enhance(1.12)

def cover(path, fx=0.5, fy=0.5):
    img = grade(Image.open(path))
    iw, ih = img.size
    ar = W / H
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))

P = lambda *a: os.path.join(ROOT, *a)
# (foto, foco x, foco y, producto)
SHOTS = [
    (P("marketing/largo/fotos/FullSizeRender.jpg"), 0.5, 0.62, "SILVERSTUDIOS PANTS"),
    (P("marketing/portada/fotos/bici.jpg"), 0.48, 0.55, "LESILVER PANTS"),
    (P("marketing/largo/fotos/IMG_4062.jpg"), 0.52, 0.6, "SILVERSTUDIOS PANTS"),
    (P("tienda_backup/imagenes/IMG_2758.jpg"), 0.5, 0.5, "LESILVER PANTS"),
    (P("marketing/largo/fotos/IMG_4136.jpg"), 0.5, 0.6, "SILVERSTUDIOS PANTS"),
    (P("tienda_backup/imagenes/IMG_2757.jpg"), 0.5, 0.5, "LESILVER PANTS"),
    (P("marketing/largo/fotos/IMG_4109.jpg"), 0.45, 0.6, "SILVERSTUDIOS PANTS"),
    (P("marketing/portada/fotos/escaleras.jpg"), 0.55, 0.55, "LESILVER PANTS"),
    (P("marketing/largo/fotos/IMG_4188.jpg"), 0.45, 0.6, "SILVERSTUDIOS PANTS"),
    (P("tienda_backup/imagenes/IMG_2759.jpg"), 0.5, 0.5, "LESILVER PANTS"),
    (P("marketing/largo/fotos/IMG_4210.jpg"), 0.55, 0.6, "SILVERSTUDIOS PANTS"),
    (P("marketing/portada/fotos/shorts.jpg"), 0.45, 0.55, "LESILVER PANTS"),
]
shots = [(cover(p, fx, fy), name) for p, fx, fy, name in SHOTS]

# ---------- máscara de letras gigantes ----------
def fit_font(text, width):
    size = 100
    while True:
        f = ImageFont.truetype(F_BLACK, size + 10)
        l, t, r, b = f.getbbox(text)
        if r - l > width:
            return ImageFont.truetype(F_BLACK, size)
        size += 10

# vertical: 4 líneas enormes tipo cartel; 4:5: 2 líneas
WORDS = ["SIL", "VER", "STU", "DIOS"] if VERT else ["SILVER", "STUDIOS"]
def text_mask():
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    fonts = [fit_font(w, W - 2 * M) for w in WORDS]
    gap = 18
    heights = [f.getbbox(w)[3] - f.getbbox(w)[1] for f, w in zip(fonts, WORDS)]
    k = min(1.0, (H * 0.80 - gap * (len(WORDS) - 1)) / sum(heights))
    if k < 1.0:  # no cabe en alto: se reduce todo por igual
        fonts = [ImageFont.truetype(F_BLACK, int(f.size * k)) for f in fonts]
    boxes = [f.getbbox(w) for f, w in zip(fonts, WORDS)]
    heights = [b[3] - b[1] for b in boxes]
    y = (H - sum(heights) - gap * (len(WORDS) - 1)) // 2
    rows = []
    for w, f, b, h in zip(WORDS, fonts, boxes, heights):
        x = (W - (b[2] - b[0])) // 2 - b[0]
        d.text((x, y - b[1]), w, font=f, fill=255)
        rows.append((y, y + h))
        y += h + gap
    return m, rows
MASK, ROWS = text_mask()
# contorno fino blanco de las letras, para que se lean aunque la foto sea oscura
from PIL import ImageFilter
EDGE = MASK.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 60 else 0)
WHITE_IMG = Image.new("RGB", (W, H), WHITE)
def through_letters(img):
    fr = Image.composite(img, Image.new("RGB", (W, H), BLACK), MASK)
    return Image.composite(WHITE_IMG, fr, EDGE)

frames = []
def hold(img, n):
    frames.append((img, n))

def small_chrome(fr, left, right, color=WHITE):
    d = ImageDraw.Draw(fr)
    d.text((M, int(H * 0.05)), left, font=f_small, fill=color)
    d.text((W - M, int(H * 0.05)), right, font=f_small, fill=color, anchor="ra")
    return fr

# A. fotos a través de las letras, cortes rápidos
black = Image.new("RGB", (W, H), BLACK)
random.seed(5)
for i in range(18):
    img, _ = shots[i % len(shots)]
    fr = through_letters(img)
    small_chrome(fr, "LE SILVER — STUDIOS®", "001 + 002")
    hold(fr, random.choice([4, 4, 5, 6]))

# B. las franjas se abren desde las letras hasta llenar la pantalla
img, _ = shots[0]
n_open = 14
bands = 10
for k in range(1, n_open + 1):
    t = k / n_open
    t = t * t * (3 - 2 * t)
    m = MASK.copy()
    d = ImageDraw.Draw(m)
    bh = H / bands
    for j in range(bands):
        cy = (j + 0.5) * bh
        half = bh / 2 * t
        d.rectangle((0, cy - half, W, cy + half), fill=255)
    fr = Image.composite(img, black, m)
    hold(fr, 1)

# C. pantalla completa a color, cortes secos, contador y nombre del producto
order = list(range(len(shots)))
for n, i in enumerate(order, 1):
    img, name = shots[i]
    fr = img.copy()
    d = ImageDraw.Draw(fr)
    d.text((M, H - int(H * 0.05)), f"{n:02d} / {len(order):02d}", font=f_small, fill=WHITE, anchor="ls")
    d.text((W - M, H - int(H * 0.05)), name, font=f_small, fill=WHITE, anchor="rs")
    hold(fr, random.choice([7, 8, 9, 10]))

# D. los dos pantalones frente a frente
def packshot(path, maxw, maxh):
    img = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    box = ImageOps.invert(img.convert("L")).point(lambda v: 255 if v > 18 else 0).getbbox()
    img = img.crop(box)
    s = min(maxw / img.width, maxh / img.height)
    return img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)

PRODUCTS = [
    (P("tienda_backup/imagenes/193ecb16-7be7-4d75-9631-ee6a1d4beeba.jpg"), "LESILVER PANTS", "35,64 €", "001"),
    (P("marketing/largo/fotos/IMG_0413.jpg"), "SILVERSTUDIOS PANTS", "49,83 €", "002"),
]
def duo(shown):
    fr = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(fr)
    if VERT:
        cells = [(0, 0, W, H // 2), (0, H // 2, W, H)]
    else:
        cells = [(0, 0, W // 2, H), (W // 2, 0, W, H)]
    d.line(((cells[1][0], cells[1][1]), (cells[1][0] if not VERT else W, cells[1][1] if VERT else H)), fill=BLACK, width=2)
    for (x0, y0, x1, y1), (path, name, price, num) in list(zip(cells, PRODUCTS))[:shown]:
        cw, ch = x1 - x0, y1 - y0
        img = packshot(path, cw * 0.72, ch * 0.58)
        # las dos prendas apoyadas en la misma línea, y los textos alineados
        floor = y0 + int(ch * 0.12) + int(ch * 0.58)
        px = x0 + (cw - img.width) // 2
        fr.paste(img, (px, floor - img.height))
        ty = floor + 36
        fl = f_label if VERT else ImageFont.truetype(F_BOLD, 36)
        fp = f_price if VERT else ImageFont.truetype(F_MED, 34)
        d.text((x0 + cw // 2, ty), name, font=fl, fill=BLACK, anchor="ma")
        d.text((x0 + cw // 2, ty + 56), price, font=fp, fill=BLACK, anchor="ma")
        d.text((x0 + 40, y0 + 40), num, font=f_small, fill=BLACK)
    return fr
hold(duo(1), 22)
hold(duo(2), 60)

# E. cierre: fotos dentro de las letras otra vez y la web
for i in range(8):
    img, _ = shots[(i * 5) % len(shots)]
    hold(through_letters(img), 4)
logo = Image.open(P("marketing/portada/logo_lesilver_blanco.png")).convert("RGBA")
lw = int(W * 0.72)
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
end = black.copy()
end.paste(logo, ((W - lw) // 2, H // 2 - logo.height - 20), logo)
d = ImageDraw.Draw(end)
d.text((W // 2, H // 2 + 40), "LESILVERSTUDIOS.COM", font=f_label, fill=WHITE, anchor="ma")
d.text((W // 2, H // 2 + 110), "SPANISH LUXURY — ATHLETIC ESSENTIALS", font=f_small, fill=(160, 160, 160), anchor="ma")
hold(end, 66)

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-vf", "noise=alls=3:allf=t,format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-movflags", "+faststart",
    "-an", OUT], stdin=subprocess.PIPE)
for img, n in frames:
    b = img.tobytes()
    for _ in range(n):
        ff.stdin.write(b)
ff.stdin.close(); ff.wait()
