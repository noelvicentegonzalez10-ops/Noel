# Bloque Croqueta 3D – comedia de vecinos animada
Escenas cortas en 3D, con voz y sin viñetas. Personajes originales.

- **Salami (3B):** debe 14 meses de comunidad y hace lo que sea por dinero.
- **Doña Milagritos (2A):** parece adorable. No lo es.

## Capítulo 1 – Baila, Salami
- **Vídeo:** `episodios/01-baila-salami.mp4` (40 s)
- **Descripción:** Debía 14 meses de comunidad y aceptó bailar 🕺💸 ¿Quién tiene la culpa, él o ella? #animacion #humor #vecinos #3danimation #parati
- **Comentario para fijar:** Yo voto que ha sido la abuela 👵👇
- **Portada:** `marca/portada-01-baila-salami.png` (se genera con `motor/portada.js`)
- **Voz provisional** (sintética). Si se publica con ella, añadir a la descripción: «Voz: corpus Sharvard, CC BY 3.0» (voz de la abuela). La de Salami es CC0. Con ElevenLabs no hace falta.
- Al publicar, revisa el ajuste **Contenido generado por IA** de TikTok.

## Generar
Necesita ffmpeg, Playwright con Chromium y `pip install numpy scipy piper-tts`.
```
cd motor
python audio.py ../episodios/01-baila-salami.json /tmp/bc3d --voz eleven
#   voz provisional: --voz piper --piper es_ES-davefx-medium.onnx,es_ES-sharvard-medium.onnx
ANCHO=720 node render.js /tmp/bc3d ../episodios/01-baila-salami.mp4     # unos 5-10 minutos
```
Las bocas, los cortes de plano y los subtítulos se ajustan solos a la duración de las voces.
Música y efectos propios. Three.js (MIT) y Lilita One (OFL); licencias en `motor/`.
