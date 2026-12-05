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
    ("bici.jpg", 0.48, 0.55),
    ("escaleras.jpg", 0.55, 0.55),
    ("shorts.jpg", 0.45, 0.55),
    ("bolsa.jpg", 0.55, 0.55),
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

def render(W, H, name, end_logo):
    random.seed(7)
    imgs = [(grade(Image.open(os.path.join(SRC, f))), fx, fy) for f, fx, fy in SHOTS]
    # ritmo: cortes de 5-9 fotogramas, con un "respiro" más largo cada vuelta
    cuts = []
    for loop in range(5):
        for i in range(len(imgs)):
            dur = random.choice([5, 6, 7, 8]) if i < len(imgs) - 1 else 12
            zoom = random.choice([1.0, 1.15, 1.35, 1.6])
            jx, jy = random.uniform(-0.12, 0.12), random.uniform(-0.12, 0.12)
            cuts.append((i, dur, zoom, jx, jy))
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "noise=alls=4:allf=t,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-movflags", "+faststart",
        "-an", os.path.join(OUT, name)], stdin=subprocess.PIPE)
    cache = {}
    for (i, dur, zoom, jx, jy) in cuts:
        img, fx, fy = imgs[i]
        for k in range(dur):
            z = zoom * (1 + 0.006 * k)  # empuje mínimo dentro de cada corte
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
