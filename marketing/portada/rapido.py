"""Vídeo de cortes rápidos estilo lookbook (Silver Studios).
Uso: python3 rapido.py <carpeta_fotos> <carpeta_salida> <logo_blanco.png>
"""
import subprocess, sys, os, random
from PIL import Image, ImageOps, ImageEnhance

SRC, OUT, LOGO = sys.argv[1], sys.argv[2], sys.argv[3]
FPS = 30
# archivo, foco x, foco y
SHOTS = [
    ("sudadera.jpg", 0.48, 0.45),
    ("pantalones_pared.jpg", 0.50, 0.60),
    ("bici.jpg", 0.48, 0.55),
    ("escaleras.jpg", 0.55, 0.55),
    ("pantalones_bolsa.jpg", 0.53, 0.60),
    ("shorts.jpg", 0.45, 0.55),
    ("bolsa.jpg", 0.55, 0.55),
    ("pantalones_tienda.jpg", 0.27, 0.60),
    ("moodboard.jpg", 0.5, 0.5),
]

def grade(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.35)
    return ImageEnhance.Contrast(img).enhance(1.12)

def crop_at(img, W, H, fx, fy, zoom):
    iw, ih = img.size
    ar = W / H
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    cw, ch = cw / zoom, ch / zoom
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))

def render(W, H, name, end_logo, web=False):
    random.seed(7)
    imgs = [(grade(Image.open(os.path.join(SRC, f))), fx, fy) for f, fx, fy in SHOTS]
    # ritmo: cortes de 5-9 fotogramas, con un "respiro" más largo cada vuelta
    cuts = []
    for loop in range(5):
        for i in range(len(imgs)):
            dur = random.choice([5, 6, 7, 8]) if i < len(imgs) - 1 else (8 if web else 12)
            zoom = 1.0
            jx, jy = 0.0, 0.0
            cuts.append((i, dur, zoom, jx, jy))
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "format=yuv420p" if web else "noise=alls=4:allf=t,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "29" if web else "24", "-movflags", "+faststart",
        "-an", os.path.join(OUT, name)], stdin=subprocess.PIPE)
    cache = {}
    for (i, dur, zoom, jx, jy) in cuts:
        img, fx, fy = imgs[i]
        for k in range(dur):
            z = zoom  # sin zoom
            key = (i, round(z, 3), jx, jy)
            frame = crop_at(img, W, H, fx + jx, fy + jy, z)
            ff.stdin.write(frame.tobytes())
    if end_logo:
        logo = Image.open(LOGO).convert("RGBA")
        lw = int(W * 0.62)
        logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
        card = Image.new("RGB", (W, H), (8, 8, 8))
        card.paste(logo, ((W - lw) // 2, (H - logo.height) // 2), logo)
        for _ in range(int(FPS * 1.6)):
            ff.stdin.write(card.tobytes())
    ff.stdin.close(); ff.wait()

os.makedirs(OUT, exist_ok=True)
render(1920, 1080, "silverstudios_rapido_16x9.mp4", end_logo=False)
render(1080, 1920, "silverstudios_rapido_9x16.mp4", end_logo=True)
# portada de la tienda: bucle continuo, sin tarjeta final ni grano (pesa menos y carga rápido)
render(1920, 1080, "portada_web_ordenador.mp4", end_logo=False, web=True)
render(1080, 1920, "portada_web_movil.mp4", end_logo=False, web=True)
