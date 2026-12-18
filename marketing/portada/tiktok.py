"""Vídeo vertical para TikTok / Reels de LESILVER PANTS: cortes rápidos, sin zoom, con textos.
Uso: python3 tiktok.py <salida.mp4> [9x16|4x5]
"""
import subprocess, sys, os, random
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FOT = os.path.join(HERE, "fotos")
TB = os.path.join(HERE, "..", "..", "tienda_backup", "imagenes")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "tiktok_lesilver_pants.mp4")
FPS = 30
# 2º argumento opcional: "9x16" (TikTok / Reels, por defecto) o "4x5" (feed de Instagram)
W, H = (1080, 1350) if len(sys.argv) > 2 and sys.argv[2] == "4x5" else (1080, 1920)
BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"

def grade(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.35)
    return ImageEnhance.Contrast(img).enhance(1.12)

def cover(path, fx=0.5, fy=0.5):
    img = grade(Image.open(path))
    iw, ih = img.size
    ar = W / H
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))

def contain(path):
    """Foto de producto entera sobre fondo blanco (no se recorta el pantalón)."""
    img = grade(Image.open(path))
    # recorta el margen blanco de la foto de producto
    box = ImageOps.invert(img.convert("L")).point(lambda v: 255 if v > 18 else 0).getbbox()
    if box:
        m = 30
        img = img.crop((max(box[0] - m, 0), max(box[1] - m, 0), min(box[2] + m, img.width), min(box[3] + m, img.height)))
    s = min(W * 0.92 / img.width, H * 0.6 / img.height)
    img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H), (255, 255, 255))
    bg.paste(img, ((W - img.width) // 2, (H - img.height) // 2))
    return bg

P = lambda n: os.path.join(FOT, n)
T = lambda n: os.path.join(TB, n)
# fotos donde se ve el pantalón
pants = [cover(P("bici.jpg"), 0.48, 0.55), cover(T("IMG_2757.jpg")), cover(P("escaleras.jpg"), 0.55, 0.55),
         cover(T("IMG_2759.jpg")), cover(P("shorts.jpg"), 0.45, 0.55), cover(T("IMG_2758.jpg"))]
# fotos de ambiente, solo para el gancho
mood = [cover(P("sudadera.jpg"), 0.48, 0.45), cover(P("bolsa.jpg"), 0.55, 0.55), cover(P("moodboard.jpg"))]
front = contain(T("193ecb16-7be7-4d75-9631-ee6a1d4beeba.jpg"))
back = contain(T("538904d7-0b68-41ef-8b3a-592d1f541d5a.jpg"))

f_big = ImageFont.truetype(BOLD, 96)
f_mid = ImageFont.truetype(BOLD, 64)
f_small = ImageFont.truetype(MED, 34)

def caption(frame, lines, y_frac=0.70, font=f_big):
    """Texto blanco sobre caja negra, estilo subtítulo de TikTok."""
    d = ImageDraw.Draw(frame)
    y = int(H * y_frac)
    for ln in lines:
        l, t, r, b = d.textbbox((0, 0), ln, font=font)
        tw, th = r - l, b - t
        pad = 22
        x = (W - tw) // 2
        d.rectangle((x - pad, y - pad + t, x + tw + pad, y + th + pad + t), fill=(0, 0, 0))
        d.text((x, y), ln, font=font, fill=(255, 255, 255))
        y += th + pad * 2 + 8
    return frame

def mark(frame, dark=False):
    d = ImageDraw.Draw(frame)
    c = (20, 20, 20) if dark else (240, 240, 240)
    d.text((W // 2, int(H * 0.078)), "LE SILVER — STUDIOS®", font=f_small, fill=c, anchor="mm")
    return frame

# (imagen, fotogramas, texto, fuente)
random.seed(3)
seq = []
ctr = {"i": 0}
def cuts(n, text=None, font=f_big, lens=(4, 5, 6), pool=None):
    pool = pool or pants
    for _ in range(n):
        seq.append((pool[ctr["i"] % len(pool)], random.choice(lens), text, font))
        ctr["i"] += 1

cuts(8, ["LESILVER", "PANTS"], pool=[mood[0], pants[0], mood[1], pants[1], mood[2], pants[2]])  # gancho ~1.3 s
seq.append((front, 24, ["WASHED BLACK"], f_mid))              # producto delante
seq.append((back, 22, ["COSTURAS EXPUESTAS"], f_mid))         # producto detrás
cuts(7, ["FIT AMPLIO"], f_mid, (5, 6, 7))
cuts(7, ["MONOGRAMA SS"], f_mid, (5, 6, 7))
cuts(8, ["35,64 €"], f_big, (4, 5, 6))
cuts(8, ["UNIDADES", "LIMITADAS"], f_big, (4, 5, 6))

logo = Image.open(os.path.join(HERE, "logo_lesilver_blanco.png")).convert("RGBA")
lw = int(W * 0.74)
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
end = Image.new("RGB", (W, H), (8, 8, 8))
end.paste(logo, ((W - lw) // 2, int(H * 0.44)), logo)
d = ImageDraw.Draw(end)
d.text((W // 2, int(H * 0.56)), "LINK EN LA BIO", font=f_mid, fill=(255, 255, 255), anchor="mm")
d.text((W // 2, int(H * 0.61)), "SPANISH LUXURY — ATHLETIC ESSENTIALS", font=f_small, fill=(170, 170, 170), anchor="mm")

ff = subprocess.Popen([
    "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-vf", "noise=alls=3:allf=t,format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-movflags", "+faststart",
    "-an", OUT], stdin=subprocess.PIPE)
for img, n, text, font in seq:
    fr = img.copy()
    white = img is front or img is back
    mark(fr, dark=white)
    if text:
        caption(fr, text, 0.70, font)
    b = fr.tobytes()
    for _ in range(n):
        ff.stdin.write(b)
for _ in range(int(FPS * 2.2)):
    ff.stdin.write(end.tobytes())
ff.stdin.close(); ff.wait()
