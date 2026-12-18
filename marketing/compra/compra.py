"""Vídeo "DE LA WEB A TU PUERTA": una compra real en lesilverstudios.com dentro de un móvil
(capturas hechas con capturar.js), el seguimiento del envío y el pantalón llegando a casa.

Uso: python3 compra.py <salida.mp4>
"""
import subprocess, sys, os, json
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "compra_9x16.mp4")
W, H, FPS = 1080, 1920, 30
BG = (10, 10, 10)
WHITE = (255, 255, 255)
F_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
f_step = ImageFont.truetype(F_B, 58)
f_small = ImageFont.truetype(F_M, 30)
f_huge = ImageFont.truetype(F_B, 120)
f_mid = ImageFont.truetype(F_B, 64)
f_track = ImageFont.truetype(F_B, 50)

# ---------- móvil ----------
SCR_H = 1480
S = SCR_H / 2532
SCR_W = int(1170 * S)
PX = (W - SCR_W) // 2
PY = 300
BEZEL = 16
RAD = 70

def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    return m
SCR_MASK = rounded_mask(SCR_W, SCR_H, RAD - BEZEL)

def phone(screen, caption=None, tap=None, tap_k=0.0):
    """Pinta el móvil con la pantalla dada. tap = (x, y) en píxeles de la captura; tap_k 0..1 anima el toque."""
    fr = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(fr)
    d.rounded_rectangle((PX - BEZEL, PY - BEZEL, PX + SCR_W + BEZEL, PY + SCR_H + BEZEL), RAD, fill=(34, 34, 34))
    scr = screen.resize((SCR_W, SCR_H), Image.LANCZOS) if screen.size != (SCR_W, SCR_H) else screen
    if tap:
        scr = scr.copy()
        ov = Image.new("RGBA", scr.size, (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        x, y = tap[0] * S, tap[1] * S
        r = 26 + 34 * tap_k
        a = int(170 * (1 - tap_k))
        od.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(120, 120, 120, int(150 * (1 - tap_k * 0.6))))
        od.ellipse((x - r, y - r, x + r, y + r), outline=(80, 80, 80, a), width=5)
        scr = Image.alpha_composite(scr.convert("RGBA"), ov).convert("RGB")
    fr.paste(scr, (PX, PY), SCR_MASK)
    # isla de la cámara
    d.rounded_rectangle((W // 2 - 70, PY + 14, W // 2 + 70, PY + 50), 18, fill=(0, 0, 0))
    if caption:
        d.text((W // 2, 150), caption, font=f_step, fill=WHITE, anchor="mm")
    d.text((W // 2, PY + SCR_H + BEZEL + 48), "LESILVERSTUDIOS.COM", font=f_small, fill=(150, 150, 150), anchor="mm")
    return fr

frames = []
def hold(img, n):
    frames.append((img, n))

meta = json.load(open(os.path.join(HERE, "capturas", "meta.json")))
def caps(tag):
    return [m for m in meta if m["tag"] == tag]
def load(m):
    return Image.open(os.path.join(HERE, m["file"])).convert("RGB").resize((SCR_W, SCR_H), Image.LANCZOS)

def tap_anim(m, caption, offset=(0, 0)):
    scr = load(m)
    t = (m["tap"][0] + offset[0], m["tap"][1] + offset[1])
    for k in range(10):
        hold(phone(scr, caption, t, k / 9), 1)

def caption_box(fr, lines, y, font=f_step):
    d = ImageDraw.Draw(fr)
    for ln in lines:
        l, t, r, b = d.textbbox((0, 0), ln, font=font)
        tw, th = r - l, b - t
        pad = 22
        x = (W - tw) // 2
        d.rectangle((x - pad, y - pad + t, x + tw + pad, y + th + pad + t), fill=(0, 0, 0))
        d.text((x, y), ln, font=font, fill=WHITE)
        y += th + pad * 2 + 10
    return fr

# 1. gancho
fr = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(fr)
d.text((W // 2, H // 2 - 80), "DE LA WEB", font=f_huge, fill=WHITE, anchor="mm")
d.text((W // 2, H // 2 + 70), "A TU PUERTA", font=f_huge, fill=WHITE, anchor="mm")
hold(fr, 30)

# 2. portada de la web y scroll hasta los pantalones
cap = "1. ENTRA EN LA WEB"
hold(phone(load(caps("home")[0]), cap), 22)
for m in caps("home_scroll"):
    hold(phone(load(m), cap), 2)
hold(phone(load(caps("home_grid")[0]), "2. ELIGE TU PANTALÓN"), 12)
tap_anim(caps("home_tap")[0], "2. ELIGE TU PANTALÓN", offset=(0, -170))

# 3. ficha, talla y carrito
cap = "3. TU TALLA"
hold(phone(load(caps("product")[0]), cap), 18)
for m in caps("product_scroll"):
    hold(phone(load(m), cap), 2)
hold(phone(load(caps("product_sizes")[0]), cap), 8)
tap_anim(caps("size_tap")[0], cap)
hold(phone(load(caps("size_selected")[0]), cap), 10)
tap_anim(caps("add_tap")[0], "4. AL CARRITO")
hold(phone(load(caps("cart")[0]), "4. AL CARRITO"), 26)
tap_anim(caps("checkout_tap")[0], "5. PAGA")

# 4. pantalla de pedido confirmado (estilo de la marca)
def confirm_screen():
    sc = Image.new("RGB", (SCR_W, SCR_H), WHITE)
    d = ImageDraw.Draw(sc)
    cx, cy = SCR_W // 2, int(SCR_H * 0.36)
    d.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), fill=(0, 0, 0))
    d.line((cx - 38, cy + 2, cx - 10, cy + 32, cx + 42, cy - 28), fill=WHITE, width=14, joint="curve")
    fb = ImageFont.truetype(F_B, 46)
    fm = ImageFont.truetype(F_M, 30)
    d.text((cx, cy + 150), "PEDIDO", font=fb, fill=(0, 0, 0), anchor="mm")
    d.text((cx, cy + 205), "CONFIRMADO", font=fb, fill=(0, 0, 0), anchor="mm")
    d.text((cx, cy + 290), "SILVERSTUDIOS PANTS · M", font=fm, fill=(60, 60, 60), anchor="mm")
    d.text((cx, cy + 335), "49,83 €", font=fm, fill=(60, 60, 60), anchor="mm")
    d.line((60, cy + 400, SCR_W - 60, cy + 400), fill=(220, 220, 220), width=2)
    d.text((cx, cy + 450), "Te llega en 24-48 h", font=fm, fill=(0, 0, 0), anchor="mm")
    logo = Image.open(os.path.join(ROOT, "marketing/portada/logo_lesilver_negro.png")).convert("RGBA")
    lw = int(SCR_W * 0.6)
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    sc.paste(logo, ((SCR_W - lw) // 2, 110), logo)
    return sc
hold(phone(confirm_screen(), "LISTO."), 42)

# 5. seguimiento del envío
steps = ["PEDIDO CONFIRMADO", "PREPARANDO TU PEDIDO", "EN CAMINO", "ENTREGADO"]
def tracker(active):
    fr = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(fr)
    d.text((W // 2, 330), "24-48 H", font=f_huge, fill=WHITE, anchor="mm")
    x0, y0, gap = 150, 620, 230
    d.line((x0, y0, x0, y0 + gap * (len(steps) - 1)), fill=(60, 60, 60), width=6)
    if active > 0:
        d.line((x0, y0, x0, y0 + gap * min(active, len(steps) - 1)), fill=WHITE, width=6)
    for i, s in enumerate(steps):
        y = y0 + gap * i
        on = i <= active
        d.ellipse((x0 - 24, y - 24, x0 + 24, y + 24), fill=WHITE if on else BG, outline=WHITE if on else (90, 90, 90), width=5)
        d.text((x0 + 70, y), s, font=f_track, fill=WHITE if on else (90, 90, 90), anchor="lm")
    return fr
for a in range(len(steps)):
    hold(tracker(a), 20 if a < len(steps) - 1 else 26)

# 6. llega a casa
def grade(img):
    img = ImageOps.exif_transpose(img).convert("RGB")
    img.thumbnail((2000, 2000), Image.LANCZOS)
    img = ImageEnhance.Color(img).enhance(0.85)
    return ImageEnhance.Contrast(img).enhance(1.1)
def cover(path, fx=0.5, fy=0.5):
    img = grade(Image.open(path))
    iw, ih = img.size
    ar = W / H
    cw, ch = (iw, iw / ar) if iw / ih < ar else (ih * ar, ih)
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.LANCZOS, box=(x, y, x + cw, y + ch))
L = lambda n: os.path.join(ROOT, "marketing/largo/fotos", n)
hold(caption_box(cover(L("IMG_4210.jpg"), 0.45, 0.5), ["DING DONG."], int(H * 0.70), f_mid), 40)
hold(caption_box(cover(L("IMG_4109.jpg"), 0.45, 0.6), ["YA ES TUYO."], int(H * 0.70), f_mid), 36)
for n, fx in [("IMG_4062.jpg", 0.52), ("IMG_4136.jpg", 0.5), ("IMG_4188.jpg", 0.45), ("FullSizeRender.jpg", 0.5)]:
    hold(cover(L(n), fx, 0.6), 8)

# 7. cierre
logo = Image.open(os.path.join(ROOT, "marketing/portada/logo_lesilver_blanco.png")).convert("RGBA")
lw = int(W * 0.72)
logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
end = Image.new("RGB", (W, H), BG)
end.paste(logo, ((W - lw) // 2, H // 2 - logo.height - 20), logo)
d = ImageDraw.Draw(end)
d.text((W // 2, H // 2 + 50), "LESILVERSTUDIOS.COM", font=ImageFont.truetype(F_B, 46), fill=WHITE, anchor="ma")
d.text((W // 2, H // 2 + 125), "ENVÍOS EN 24-48 HORAS", font=f_small, fill=(160, 160, 160), anchor="ma")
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
