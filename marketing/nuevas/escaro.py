"""Vídeo "¿ES CARO?": formato de subtítulos tipo TikTok sobre las fotos del SILVERSTUDIOS PANTS,
con una calculadora que sube hasta el precio y una lista de gastos que se va marcando.

Uso: python3 escaro.py <salida.mp4> [voz_piper.onnx]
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

# ---------- voz (opcional): Piper, gratuito y local ----------
# python3 escaro.py <salida.mp4> <voz.onnx>   -> con voz; sin el 2º argumento sale sin sonido
VOICE = sys.argv[2] if len(sys.argv) > 2 else None
import wave, tempfile
TMP = tempfile.mkdtemp()
def speak(text):
    """Genera la frase con Piper y devuelve (ruta_wav, segundos)."""
    path = os.path.join(TMP, f"v{len(os.listdir(TMP)):02d}.wav")
    subprocess.run([sys.executable, "-m", "piper", "-m", VOICE, "-f", path,
                    "--length-scale", "0.92", "--sentence-silence", "0.1"],
                   input=text.encode("utf-8"), check=True, capture_output=True)
    with wave.open(path) as w:
        return path, w.getnframes() / w.getframerate()

clips = []      # (ruta_wav, segundo en que empieza)
clock = [0.0]   # tiempo acumulado del vídeo
def add_frames(img, n):
    hold(img, n)
    clock[0] += n / FPS

def group(speech, visuals, min_secs):
    """visuals: lista de (foto, líneas, kwargs, peso). La duración la marca la voz si la hay."""
    total = min_secs
    if VOICE:
        path, dur = speak(speech)
        clips.append((path, clock[0] + 0.05))
        total = max(min_secs, dur + 0.30)
    wsum = sum(v[3] for v in visuals)
    for ph, lines, kw, wgt in visuals:
        fr = photo(ph).copy()
        if kw.get("calc") is not None:
            calc_card(fr, kw["calc"])
        if kw.get("done") is not None:
            gastos_card(fr, kw["done"])
        subtitle(fr, lines)
        add_frames(fr, max(1, round(total * wgt / wsum * FPS)))

# 1. gancho: la calculadora sube hasta el precio
hook = "¿Un pantalón de cuarenta y nueve euros con ochenta y tres es caro?"
hook_secs = 31 / FPS + 1.2
if VOICE:
    hp, hd = speak(hook)
    clips.append((hp, 0.05))
    hook_secs = max(hook_secs, hd + 0.35)
steps = 30
for k in range(steps + 1):
    t = k / steps
    v = PRICE * (1 - (1 - t) ** 3)
    fr = photo(3).copy()
    calc_card(fr, v)
    subtitle(fr, ["¿Un pantalón de", "49,83 € es caro?"])
    add_frames(fr, 1)
fr = photo(3).copy(); calc_card(fr, PRICE); subtitle(fr, ["¿Un pantalón de", "49,83 € es caro?"])
add_frames(fr, max(1, round((hook_secs - 31 / FPS) * FPS)))

group("La gente se piensa que todo es beneficio.",
      [(1, ["La gente se piensa"], {"calc": PRICE}, 1), (2, ["que todo es beneficio."], {"calc": PRICE}, 1.2)], 2.6)
group("Pero antes de ver un solo euro, hay que pagar todo esto.",
      [(9, ["Pero antes de ver", "un solo euro…"], {}, 1.2), (6, ["hay que pagar", "todo esto."], {"done": 0}, 1)], 2.9)

# 2. la lista de gastos se va marcando
items = [(4, "Los diseños.", ["Los diseños."]), (5, "Las muestras.", ["Las muestras."]),
         (7, "La producción.", ["La producción."]), (8, "Las fotos.", ["Las fotos."]),
         (10, "La web, cada mes.", ["La web,", "cada mes."]), (1, "Los envíos.", ["Los envíos."])]
for i, (p, spoken, lines) in enumerate(items, 1):
    group(spoken, [(p, lines, {"done": i}, 1)], 1.1)

group("Y todo lo que nadie ve.", [(3, ["Y todo lo", "que nadie ve."], {"done": len(GASTOS)}, 1)], 1.6)
# calidad: fabricado en Portugal
group("Y además, viene de Portugal.", [(2, ["Y además,", "viene de Portugal."], {}, 1)], 1.6)
group("Fabricado con la mejor calidad.", [(5, ["Fabricado con", "la mejor calidad."], {}, 1)], 1.6)
group("Para que te dure años, no meses.", [(8, ["Para que te dure", "años, no meses."], {}, 1)], 1.6)
group("Por eso hacemos pocas unidades.", [(6, ["Por eso hacemos", "pocas unidades."], {}, 1)], 1.6)
group("Y cada una cuenta.", [(9, ["Y cada una cuenta."], {}, 1)], 1.4)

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
end_secs = 2.2
if VOICE:
    ep, ed = speak("Le Sílver Stúdios. Link en la bio.")
    clips.append((ep, clock[0] + 0.2))
    end_secs = max(end_secs, ed + 0.8)
add_frames(end, round(end_secs * FPS))

# pista de audio: cada frase en su momento
AUDIO = None
if VOICE:
    with wave.open(clips[0][0]) as w0:
        rate, sw, ch = w0.getframerate(), w0.getsampwidth(), w0.getnchannels()
    buf = bytearray(int(clock[0] * rate) * sw * ch)
    for path, start in clips:
        with wave.open(path) as w:
            data = w.readframes(w.getnframes())
        off = int(start * rate) * sw * ch
        end_ = min(len(buf), off + len(data))
        buf[off:end_] = data[: end_ - off]
    AUDIO = os.path.join(TMP, "voz.wav")
    with wave.open(AUDIO, "wb") as w:
        w.setnchannels(ch); w.setsampwidth(sw); w.setframerate(rate); w.writeframes(bytes(buf))

cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
if AUDIO:
    cmd += ["-i", AUDIO, "-c:a", "aac", "-b:a", "160k", "-af", "highpass=f=70,loudnorm=I=-14:TP=-1.5"]
else:
    cmd += ["-an"]
cmd += ["-vf", "format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "20",
        "-movflags", "+faststart", "-shortest", OUT]
ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for img, n in frames:
    b = img.tobytes()
    for _ in range(n):
        ff.stdin.write(b)
ff.stdin.close(); ff.wait()
