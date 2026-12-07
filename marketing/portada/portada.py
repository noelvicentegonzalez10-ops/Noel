"""Vídeo de portada Silver Studios: versión horizontal (cabecera tienda) y vertical (redes).

Uso: python3 portada.py <carpeta_fotos> <carpeta_salida>
"""
import subprocess, sys, os
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
FPS = 30
BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"

# (archivo, foco x, foco y) en orden de aparición
SHOTS = [
    ("perchero.jpg", 0.52, 0.55),
    ("shorts.jpg", 0.45, 0.55),
    ("bici.jpg", 0.48, 0.58),
    ("escaleras.jpg", 0.55, 0.62),
    ("bolsa.jpg", 0.55, 0.52),
    ("moodboard.jpg", 0.5, 0.5),
]
CLIP = 2.4   # segundos por foto
FADE = 0.5   # fundido entre fotos


def grade(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img = ImageEnhance.Color(img).enhance(0.35)
    img = ImageEnhance.Contrast(img).enhance(1.12)
    # tono plateado frío muy suave
    r, g, b = img.split()
    b = b.point(lambda v: min(255, int(v * 1.03 + 2)))
    return Image.merge("RGB", (r, g, b))


def crop_at(img, W, H, fx, fy, zoom):
    """Recorte con el aspecto W:H centrado en el foco, ampliado `zoom`."""
    iw, ih = img.size
    ar = W / H
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    cw, ch = cw / zoom, ch / zoom
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))


def ease(t):
    return t * t * (3 - 2 * t)


def tracked(draw, xy, text, font, fill, spacing, anchor_center=True):
    widths = [draw.textlength(c, font=font) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor_center:
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=font, fill=fill)
        x += w + spacing
    return total


def render(W, H, name, vertical):
    imgs = [(grade(Image.open(os.path.join(SRC, f))), fx, fy) for f, fx, fy in SHOTS]
    s = W / 1920 if not vertical else W / 1080
    f_logo = ImageFont.truetype(BOLD, int((150 if not vertical else 130) * s))
    f_sub = ImageFont.truetype(MED, int((30 if not vertical else 34) * s))
    f_mark = ImageFont.truetype(MED, int(24 * s))

    intro = 1.6 if vertical else 0.0
    outro = 2.4
    body = len(imgs) * CLIP
    total = intro + body + outro
    n = int(total * FPS)

    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-vf", "noise=alls=4:allf=t,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "24", "-movflags", "+faststart",
        "-an", os.path.join(OUT, name)], stdin=subprocess.PIPE)

    black = Image.new("RGB", (W, H), (10, 10, 10))

    def shot(i, local):
        img, fx, fy = imgs[i]
        p = min(max(local / CLIP, 0.0), 1.0)
        zoom = 1.0 + 0.10 * (p if i % 2 == 0 else 1 - p) + 0.02
        return crop_at(img, W, H, fx, fy, zoom)

    for k in range(n):
        t = k / FPS
        if t < intro:
            frame = black.copy()
        elif t < intro + body:
            tt = t - intro
            i = min(int(tt / CLIP), len(imgs) - 1)
            local = tt - i * CLIP
            frame = shot(i, local)
            if local > CLIP - FADE and i + 1 < len(imgs):
                a = ease((local - (CLIP - FADE)) / FADE)
                frame = Image.blend(frame, shot(i + 1, 0.0), a)
            if i == 0 and tt < FADE and not vertical:
                frame = Image.blend(black, frame, ease(tt / FADE))
            if i == len(imgs) - 1 and local > CLIP - FADE:
                a = ease((local - (CLIP - FADE)) / FADE)
                frame = Image.blend(frame, black, a)
        else:
            frame = black.copy()

        d = ImageDraw.Draw(frame)
        # marca pequeña permanente en las fotos
        if intro <= t < intro + body:
            m = int(48 * s)
            d.text((m, m), "LE SILVER — STUDIOS®", font=f_mark, fill=(235, 235, 235))
            d.text((W - m, H - m), "SPANISH LUXURY", font=f_mark, fill=(235, 235, 235), anchor="rd")

        # títulos: intro (solo vertical) y cierre
        def title(alpha):
            c = int(240 * alpha)
            col = (c, c, c)
            cy = H / 2
            tracked(d, (W / 2, cy - f_logo.size * 0.75), "SILVERSTUDIOS", f_logo, col, -4 * s)
            sub = "LE SILVER ATHLETIC ESSENTIALS" if not vertical else "ATHLETIC ESSENTIALS"
            tracked(d, (W / 2, cy + f_logo.size * 0.45), sub, f_sub, col, 6 * s)

        if t < intro:
            a = min(1, t / 0.4, (intro - t) / 0.4)
            title(max(0, a))
        elif t >= intro + body:
            to = t - intro - body
            a = min(1, to / 0.5, (outro - to) / 0.5)
            title(max(0, a))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()


os.makedirs(OUT, exist_ok=True)
render(1920, 1080, "silverstudios_portada_16x9.mp4", vertical=False)
render(1080, 1920, "silverstudios_portada_9x16.mp4", vertical=True)
