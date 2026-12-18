"""Vídeo minimalista "ARCHIVO 001": estética de ficha técnica / plano de patronaje.
Fondo hueso, tinta negra, tipografía mono, fotos en una ventana que cambia de forma,
y el producto anotado como un plano técnico (las líneas se invierten sobre la prenda).

Uso: python3 minimal.py <salida.mp4> [9x16|4x5] [largo]
"""
import subprocess, sys, os, random
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FOT = os.path.join(HERE, "fotos")
TB = os.path.join(HERE, "..", "..", "tienda_backup", "imagenes")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "minimal_archivo001_9x16.mp4")
W, H = (1080, 1350) if len(sys.argv) > 2 and sys.argv[2] == "4x5" else (1080, 1920)
FPS = 30
LARGO = "largo" in sys.argv[3:]
SLOW = 1.5 if LARGO else 1.0  # en la versión larga todo respira más
PAPER = (242, 242, 240)
INK = (12, 12, 12)
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
MONO_B = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
f_xs = ImageFont.truetype(MONO, 26)
f_s = ImageFont.truetype(MONO, 34)
f_sb = ImageFont.truetype(MONO_B, 34)
f_title = ImageFont.truetype(BOLD, 78)
M = 70  # margen

def bw(img):
    img = ImageOps.exif_transpose(img).convert("L")
    img = ImageOps.autocontrast(img, cutoff=1)
    return ImageEnhance.Contrast(img).enhance(1.1).convert("RGB")

def cover_to(img, w, h, fx=0.5, fy=0.5):
    iw, ih = img.size
    ar = w / h
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((w, h), Image.LANCZOS, box=(x, y, x + cw, y + ch))

def blank():
    return Image.new("RGB", (W, H), PAPER)

def chrome(fr, fig, right="ARCHIVO / 001"):
    """Cabecera y pie fijos, como una ficha de archivo."""
    d = ImageDraw.Draw(fr)
    top = int(H * 0.055)
    d.text((M, top), "LE SILVER — STUDIOS®", font=f_xs, fill=INK)
    d.text((W - M, top), right, font=f_xs, fill=INK, anchor="ra")
    d.line((M, top + 44, W - M, top + 44), fill=INK, width=2)
    bot = H - int(H * 0.055)
    d.line((M, bot - 44, W - M, bot - 44), fill=INK, width=2)
    d.text((M, bot - 30), fig, font=f_xs, fill=INK)
    d.text((W - M, bot - 30), "SPANISH LUXURY", font=f_xs, fill=INK, anchor="ra")
    return fr

# ---------- material ----------
P = lambda n: os.path.join(FOT, n)
T = lambda n: os.path.join(TB, n)
looks = [(bw(Image.open(p)), fx, fy) for p, fx, fy in [
    (P("bici.jpg"), 0.48, 0.55), (T("IMG_2758.jpg"), 0.5, 0.5), (P("sudadera.jpg"), 0.48, 0.45),
    (T("IMG_2757.jpg"), 0.5, 0.5), (P("escaleras.jpg"), 0.55, 0.55), (P("shorts.jpg"), 0.45, 0.55),
    (T("IMG_2759.jpg"), 0.5, 0.5), (P("bolsa.jpg"), 0.55, 0.55), (P("moodboard.jpg"), 0.5, 0.5)]]

def packshot(path):
    # sin autocontraste: así se ve el lavado gris del tejido
    img = ImageEnhance.Contrast(ImageOps.exif_transpose(Image.open(path)).convert("L")).enhance(1.05).convert("RGB")
    box = ImageOps.invert(img.convert("L")).point(lambda v: 255 if v > 18 else 0).getbbox()
    img = img.crop(box)
    s = min(W * 0.80 / img.width, H * 0.42 / img.height)
    img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    x, y = (W - img.width) // 2, int(H * 0.43) - img.height // 2
    base = blank()
    # multiplicar: el blanco de la foto se funde con el papel
    region = base.crop((x, y, x + img.width, y + img.height))
    base.paste(ImageChops.multiply(region, img), (x, y))
    return base, (x, y, img.width, img.height)

front, fr_rect = packshot(T("193ecb16-7be7-4d75-9631-ee6a1d4beeba.jpg"))
back, bk_rect = packshot(T("538904d7-0b68-41ef-8b3a-592d1f541d5a.jpg"))

# puntos anotados (fracción dentro de la foto) y leyenda
FRONT_PTS = [((0.686, 0.057), "CINTURA ELÁSTICA"), ((0.625, 0.40), "CORDÓN EN CONTRASTE"),
             ((0.854, 0.707), "COSTURA EXPUESTA"), ((0.165, 0.80), "MONOGRAMA SS")]
BACK_PTS = [((0.559, 0.222), "COSTURA TRASERA"), ((0.338, 0.507), "LAVADO VINTAGE")]

def annotate(base, rect, pts, shown, first_num, legend_start):
    """Marcadores numerados que se invierten sobre la prenda (modo diferencia)."""
    fr = base.copy()
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, w, h = rect
    for i, ((fx, fy), _) in enumerate(pts[:shown]):
        cx, cy = x0 + fx * w, y0 + fy * h
        r = 26
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255), width=3)
        d.text((cx, cy), f"{first_num + i:02d}", font=f_xs, fill=(255, 255, 255), anchor="mm")
        # cruz de registro fina
        d.line((cx - r - 16, cy, cx - r - 4, cy), fill=(255, 255, 255), width=2)
        d.line((cx + r + 4, cy, cx + r + 16, cy), fill=(255, 255, 255), width=2)
    fr = ImageChops.difference(fr, layer)
    dd = ImageDraw.Draw(fr)
    y = legend_start
    for i, (_, label) in enumerate(pts[:shown]):
        dd.text((M, y), f"{first_num + i:02d}", font=f_sb, fill=INK)
        dd.text((M + 90, y), "— " + label, font=f_s, fill=INK)
        y += 56
    return fr

# ---------- montaje ----------
frames = []  # lista de (imagen, repeticiones)
def hold(img, n):
    frames.append((img, n))

# 1. intro: una línea se dibuja y aparece el título tecleado
intro_txt = "ARCHIVO 001 — LESILVER PANTS"
for k in range(14):
    fr = blank(); d = ImageDraw.Draw(fr)
    x = M + (W - 2 * M) * min(1, (k + 1) / 10)
    d.line((M, H // 2, x, H // 2), fill=INK, width=2)
    hold(fr, 1)
for k in range(0, len(intro_txt) + 1, 2):
    fr = blank(); d = ImageDraw.Draw(fr)
    d.line((M, H // 2, W - M, H // 2), fill=INK, width=2)
    d.text((M, H // 2 + 24), intro_txt[:k] + ("█" if k < len(intro_txt) else ""), font=f_s, fill=INK)
    hold(fr, 1)
hold(fr, 10)

# 2. ventana: las fotos cambian a corte seco y la ventana cambia de forma en cada corte
random.seed(11)
shapes = [(0.56, 0.40), (0.70, 0.36), (0.48, 0.46), (0.78, 0.30), (0.62, 0.42)]
n_cuts = 18
for i in range(n_cuts):
    img, fx, fy = looks[i % len(looks)]
    sw, sh = shapes[i % len(shapes)]
    w, h = int(W * sw), int(H * sh)
    fr = chrome(blank(), f"FIG. {i + 1:03d}")
    fr.paste(cover_to(img, w, h, fx, fy), ((W - w) // 2, int(H * 0.45) - h // 2))
    d = ImageDraw.Draw(fr)
    yb = int(H * 0.45) + h // 2 + 22
    d.text(((W - w) // 2, yb), f"LOOK {i % len(looks) + 1:02d}", font=f_xs, fill=INK)
    d.text(((W + w) // 2, yb), f"{w}×{h}", font=f_xs, fill=INK, anchor="ra")
    hold(fr, random.choice([4, 5, 5, 6]))

# 2b. (solo versión larga) lookbook: cada look se queda un momento en una ventana grande
if LARGO:
    pants_looks = [0, 1, 3, 4, 5, 6]  # índices de "looks" donde se ve el pantalón
    for j, li in enumerate(pants_looks):
        img, fx, fy = looks[li]
        w, h = int(W * 0.80), int(H * 0.50)
        cap = f"LOOK {j + 1:02d} / {len(pants_looks):02d}"
        for c in range(0, len(cap) + 1, 2):
            fr = chrome(blank(), "LOOKBOOK")
            fr.paste(cover_to(img, w, h, fx, fy), ((W - w) // 2, int(H * 0.44) - h // 2))
            d = ImageDraw.Draw(fr)
            d.text(((W - w) // 2, int(H * 0.44) + h // 2 + 22), cap[:c], font=f_s, fill=INK)
            hold(fr, 1)
        hold(fr, 26)

# 3. plano técnico delantero: los marcadores aparecen uno a uno
legend_y = fr_rect[1] + fr_rect[3] + int(H * 0.05)
base = chrome(front.copy(), "FIG. A — DELANTERO", "LESILVER PANTS")
hold(base, 10)
for s in range(1, len(FRONT_PTS) + 1):
    hold(annotate(base, fr_rect, FRONT_PTS, s, 1, legend_y), int(16 * SLOW))
hold(annotate(base, fr_rect, FRONT_PTS, len(FRONT_PTS), 1, legend_y), int(18 * SLOW))

# 4. trasero
base = chrome(back.copy(), "FIG. B — TRASERO", "LESILVER PANTS")
hold(base, 6)
for s in range(1, len(BACK_PTS) + 1):
    hold(annotate(base, bk_rect, BACK_PTS, s, 5, legend_y), int(16 * SLOW))
hold(annotate(base, bk_rect, BACK_PTS, len(BACK_PTS), 5, legend_y), int(14 * SLOW))

# 4b. (solo versión larga) detalles: recortes fijos de la prenda, sin zoom animado
if LARGO:
    src = ImageEnhance.Contrast(ImageOps.exif_transpose(Image.open(T("193ecb16-7be7-4d75-9631-ee6a1d4beeba.jpg"))).convert("L")).enhance(1.05).convert("RGB")
    bb = ImageOps.invert(src.convert("L")).point(lambda v: 255 if v > 18 else 0).getbbox()
    src = src.crop(bb)
    for n, ((fx, fy), label) in enumerate(FRONT_PTS, 1):
        side = int(src.width * 0.26)
        cx, cy = int(fx * src.width), int(fy * src.height)
        x = min(max(cx - side // 2, 0), src.width - side)
        y = min(max(cy - side // 2, 0), src.height - side)
        ws = int(W * 0.70)
        crop = src.resize((ws, ws), Image.LANCZOS, box=(x, y, x + side, y + side))
        fr = chrome(blank(), f"DETALLE {n:02d}", "LESILVER PANTS")
        px, py = (W - ws) // 2, int(H * 0.43) - ws // 2
        region = fr.crop((px, py, px + ws, py + ws))
        fr.paste(ImageChops.multiply(region, crop), (px, py))
        d = ImageDraw.Draw(fr)
        d.rectangle((px, py, px + ws, py + ws), outline=INK, width=2)
        d.text((px, py + ws + 24), f"{n:02d} — {label}", font=f_s, fill=INK)
        hold(fr, 36)

# 5. ficha: las líneas se teclean
spec = [("COLOR", "WASHED BLACK"), ("FIT", "AMPLIO"), ("TALLAS", "S / M / L / XL"),
        ("PRECIO", "35,64 €"), ("EDICIÓN", "LIMITADA")]
def spec_frame(chars):
    fr = chrome(blank(), "FICHA", "ARCHIVO / 001")
    d = ImageDraw.Draw(fr)
    y = int(H * 0.30)
    d.text((M, y), "LESILVER", font=f_title, fill=INK)
    d.text((M, y + 88), "PANTS", font=f_title, fill=INK)
    y += 250
    left = chars
    for k, v in spec:
        line = f"{k} " + "." * (14 - len(k)) + f" {v}"
        if left <= 0:
            break
        d.text((M, y), line[:left], font=f_s, fill=INK)
        left -= len(line)
        y += 64
    return fr
total = sum(len(f"{k} " + "." * (14 - len(k)) + f" {v}") for k, v in spec)
step = 2 if LARGO else 4
for c in range(0, total + 1, step):
    hold(spec_frame(c), 1)
hold(spec_frame(total), int(30 * SLOW))

# 6. cierre: logo negro sobre papel
logo = Image.open(os.path.join(HERE, "logo_lesilver_negro.png")).convert("RGBA")
lw = int(W * 0.70)
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
end = blank()
end.paste(logo, ((W - lw) // 2, H // 2 - logo.height), logo)
d = ImageDraw.Draw(end)
d.line((M, H // 2 + 40, W - M, H // 2 + 40), fill=INK, width=2)
d.text((M, H // 2 + 64), "LINK EN LA BIO", font=f_s, fill=INK)
d.text((W - M, H // 2 + 64), "001", font=f_s, fill=INK, anchor="ra")
hold(end, int(54 * SLOW))

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-vf", "noise=alls=2:allf=t,format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-movflags", "+faststart",
    "-an", OUT], stdin=subprocess.PIPE)
for img, n in frames:
    b = img.tobytes()
    for _ in range(n):
        ff.stdin.write(b)
ff.stdin.close(); ff.wait()
