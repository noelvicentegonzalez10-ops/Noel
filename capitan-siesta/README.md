# Capitán Siesta – cómic animado para TikTok
**El superhéroe más poderoso del mundo… mientras duerme. Si se despierta, morimos todos.**

## Cuenta (la creas tú)
- **Nombre:** Capitán Siesta
- **Usuario** (sin comprobar si están libres): `capitansiesta` · `capitansiesta.comic` · `elcapitansiesta`
- **Biografía:** El héroe más fuerte del mundo 💥 Pero está dormido 😴 NO LO DESPIERTES
- **Foto:** `marca/perfil.png`

## Episodio 1 – Hora de la siesta
- **Vídeo:** `episodios/01-hora-de-la-siesta.mp4` (30 s)
- **Descripción:** Hagas lo que hagas, NO lo despiertes 😴💥 ¿Quién le ha llamado? Parte 2 pronto #comic #animacion #superheroes #humor #siesta
- **Portada:** segundo 8, el título con el héroe
- **Comentario para fijar:** ¿Qué villano debería despertarlo en la parte 2? 👇

## Próximos episodios
| Nº | Título | Idea |
|---|---|---|
| 2 | Está despierto | Despierto es el villano más peligroso. Solo la abuela y una nana pueden pararlo |
| 3 | El Taladro | El vecino que hace obras a las 8 de la mañana es un supervillano |
| 4 | Doctor Café | Crea un arma: el café con leche gigante |
| 5 | El mosquito | El enemigo al que nadie ha vencido jamás |
| 6 | Origen | Cómo un colchón radiactivo lo cambió todo |

## Generar el vídeo
Necesita ffmpeg, Playwright con Chromium y `pip install numpy scipy`.
```
cd motor && mkdir -p /tmp/cs
python audio.py /tmp/cs/mezcla.wav
node render.js ep01.js /tmp/cs ../episodios/01-hora-de-la-siesta.mp4
```
Música y efectos propios. Tipografía Bangers (licencia en `motor/bangers-LICENSE.txt`).
