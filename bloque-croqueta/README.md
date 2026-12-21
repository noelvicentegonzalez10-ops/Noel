# Bloque Croqueta – comedia de vecinos en cómic para TikTok
**Un edificio. Tres vecinos insoportables. Ninguna solución.**

## Vecinos
- **Capitán Salami (3B):** superhéroe en paro. Casi todos los problemas los ha causado él. Debe 14 meses de comunidad.
- **Mila Gritos (2A):** la presidenta. Cuando grita, se rompen cosas. Se la oye desde Portugal.
- **Don Cosme (bajo):** no oye nada, pero siempre acierta.

Personajes, nombres y guiones originales.

## Cuenta (la creas tú)
- **Nombre:** Bloque Croqueta
- **Usuario** (sin comprobar si están libres): `bloquecroqueta` · `bloquecroqueta.tv` · `elbloquecroqueta`
- **Biografía:** Tus vecinos son malos. Los nuestros, peores 🏢💥 Capítulo nuevo cada semana
- **Foto:** `marca/perfil.png`

## Capítulo 1 – La derrama
- **Vídeo:** `episodios/01-la-derrama.mp4` (42 s)
- **Descripción:** ¿Quién ha roto el ascensor? 🏢💥 ¿Qué vecino eres tú: 1, 2 o 3? #comic #animacion #humor #vecinos #comunidaddevecinos
- **Comentario para fijar:** Etiqueta a tu Mila Gritos 📢👇

## Próximos capítulos
| Nº | Título | Idea |
|---|---|---|
| 2 | El wifi de Mila | Alguien le roba el wifi. La red se llama «NO_SOY_SALAMI» |
| 3 | Obras a las ocho | Salami se construye una guarida secreta. Con taladro. Un domingo |
| 4 | El vecino nuevo | Un vampiro muy educado… y es el único que paga la comunidad |
| 5 | La piscina | No hay presupuesto, así que Salami inunda la azotea |
| 6 | Elecciones | Mila se juega la presidencia contra una planta. Va ganando la planta |

## Generar el vídeo
Necesita ffmpeg, Playwright con Chromium y `pip install numpy scipy`.
```
cd motor && mkdir -p /tmp/bc
python audio.py dialogos01.js /tmp/bc/mezcla.wav
node render.js ep01.js /tmp/bc ../episodios/01-la-derrama.mp4
```
Voces inventadas, música y efectos propios. Tipografía Bangers (licencia en `motor/bangers-LICENSE.txt`).
