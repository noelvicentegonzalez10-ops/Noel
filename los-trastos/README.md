# Los Trastos – canal de TikTok
**La vida secreta de las cosas de tu casa cuando no miras.**

## Crear la cuenta (lo haces tú, unos 5 minutos)
1. TikTok → Perfil → menú de cuentas → **Añadir cuenta** → regístrate con un correo distinto al de Mimopata.
2. **Nombre:** Los Trastos
3. **Usuario** (prueba en este orden, no está comprobado si están libres): `lostrastos` · `lostrastos.tv` · `lostrastosanimados`
4. **Biografía:** Tus cosas hablan cuando no miras 🧦👀 Animaciones nuevas cada semana
5. **Foto:** `marca/perfil.png`

## Episodio 1 – La verdad sobre los calcetines perdidos
- **Vídeo:** `episodios/01-calcetin-perdido.mp4`
- **Descripción:** Por fin sabemos dónde van los calcetines 🧦🏝️ ¿Cuántos has perdido tú? #animacion #humor #calcetines #dibujosanimados #parati
- **Portada:** el momento de las gafas de sol en la playa (segundo 25)
- **Comentario para fijar:** ¿Qué objeto de tu casa quieres que hable en el próximo? 👇
- La voz es sintética: al publicar, revisa el ajuste **Contenido generado por IA**.

## Próximos episodios
| Nº | Título | Idea |
|---|---|---|
| 2 | El móvil al 1 % | Se despide de todos dramáticamente… y el cargador no llega al enchufe |
| 3 | La reunión de la nevera | El yogur caducado intenta convencer a todos de que aún es joven |
| 4 | El despertador | Lleva años madrugando y todos le odian: hoy va a terapia |
| 5 | El táper que no volvió | Lo prestaron a un vecino en 2019. Hoy regresa |
| 6 | La bolsa de bolsas | Una secta dentro del cajón de la cocina |

## Cómo se genera un vídeo
Hace falta `ffmpeg`, Playwright con Chromium y `pip install numpy scipy`.
```
cd motor
python audio.py ../episodios/01-calcetin-perdido.json /tmp/ep1 --voz eleven
node render.js ep01.js /tmp/ep1 ../episodios/01-calcetin-perdido.mp4
```
- `--voz eleven` usa ElevenLabs (clave guardada en el entorno). Las bocas y los subtítulos se ajustan solos a la voz nueva.
- `--voz piper --piper es_ES-davefx-medium.onnx` usa la voz libre provisional (`pip install piper-tts`, modelo CC0 de rhasspy/piper-voices).
- Música y efectos sintetizados por el propio programa. Tipografía Lilita One (licencia en `motor/lilita-LICENSE.txt`).
