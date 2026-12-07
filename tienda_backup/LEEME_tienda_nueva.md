# Copiar LE SILVER — STUDIOS a la tienda nueva

La tienda vieja es lesilver-store.myshopify.com, con el correo de Noel. Este es el plan para montar la nueva:

1. **Tema.** Si el usuario sube el .zip del tema Dwell exportado de la tienda vieja, se instala ese tema (queda idéntico).
   Si no, se instala Dwell (Theme Store 3623) y se rehacen a mano los cambios de abajo.
2. **Producto.** Hay que crear LESILVER PANTS:
   - Los datos están en `productos.json`.
   - Las fotos están en `imagenes/`. Se suben con el widget upload_file; las subidas con curl a URLs firmadas fueron denegadas.
   - Usar `productSet`. Activarlo y publicarlo en la Tienda online.
   - Stock por talla: S 0, M 0, L 2, XL 7. Política DENY.
3. **Menús.**
   - main-menu: Inicio (/), Catálogo (/collections/all), Contacto (/pages/contact).
   - footer: Buscar.
   - Crear también la página "Contacto".
4. **Vídeo de portada.**
   - En móvil va `../marketing/portada/portada_web_movil.mp4`, con la sección hero cuadrada en móvil.
   - En ordenador va la foto IMG_2758.jpg, hasta que el usuario suba `portada_web_ordenador.mp4`.
5. Revisar con capturas y **preguntar antes de publicar**.

## Cambios del tema Dwell (por si hay que rehacerlos)

### Logo

- `snippets/logo-lesilver.liquid`:
  - Es un SVG con el texto "LE SILVER — STUDIOS®", sacado de `../marketing/portada/logo_lesilver.svg` (viewBox 0 0 2112 182, fill currentColor).
  - Lleva un parámetro `style` cuyo valor por defecto es `display:block;height:clamp(12px,1.45vw,21px);width:auto;aspect-ratio:2112/182;color:currentColor`.
- `blocks/_header-logo.liquid`: rodear los dos `render 'image'` con `{%- if settings.logo == blank -%}{% render "logo-lesilver" %}{%- else -%} ... {%- endif -%}`.
- `blocks/logo.liquid`: el texto de respaldo se sustituye por `render 'logo-lesilver', style: 'display:block;width:100%;height:auto;aspect-ratio:2112/182;color:currentColor'`.

### Ajustes generales (config/settings_data.json, "current")

- Paleta: background #FFFFFF, foreground #000000, color1 #000000, color3 #EFEFEF, color4 #D4D4D4.
- Fuentes:
  - body y subheading: helvetica_n4.
  - heading y accent: helvetica_n7.
- Tamaños: paragraph 13, h2 28, h3 18, h4 14, h5 13, h6 11.
- Mayúsculas en h1, h2, h3, h4, h5 y h6.
- Botón secundario: borde de 1.
- Radios a 0.

### Cabecera (sections/header-group.json)

- **Barra de anuncios:** fondo #000000, cambia cada 4 segundos.
  - Formato de cada anuncio: font_size 0.6875rem, letter_spacing loose, en mayúsculas.
  - Mensajes, en este orden:
    1. ENVÍOS EN 24-48 HORAS
    2. SPANISH LUXURY — ATHLETIC ESSENTIALS
    3. NUEVO DROP — LESILVER PANTS (enlaza a /products/lesilver-pants)
    4. PAGO 100% SEGURO
    5. UNIDADES LIMITADAS
    6. DEVOLUCIONES EN 14 DÍAS
    7. DISEÑADO EN ESPAÑA
- **Cabecera:**
  - Logo centrado.
  - Menú centrado en la fila de abajo: 0.75rem, en mayúsculas, estilo texto.
  - Buscador a la izquierda.
  - Ancho completo y sticky "always".
  - Transparente en la portada, con el logo invertido y el texto en #FFFFFF.

### Portada (templates/index.json)

- **Hero:**
  - Pantalla completa sustituida por altura custom 75.
  - Ancho completo, con degradado hacia arriba (#00000030).
  - Título h1 "Athletic Essentials" en blanco y mayúsculas.
  - Botón sin estilo "VER COLECCIÓN" que enlaza a /collections/all.
  - Contenido abajo y centrado.
  - Móvil: custom_mobile_media true, con el vídeo.
  - Ajuste propio `square_on_mobile`, añadido a sections/hero.liquid: un `<style>` que en móvil (<750px) pone `#Hero-{{ section.id }}` con min-height de 100vw.
- **Lista de productos "Nuestra selección":**
  - 5 columnas en ordenador y 2 en móvil.
  - Tarjetas en vertical (portrait).
  - Título y precio a 0.75rem.
  - Botón "VER TODO".
- **Sección negra:**
  - Texto: "Diseñado en España. Silverstudios — Spanish luxury. Le Silver athletic essentials. Sportswear atelier."
  - Botón "DESCUBRE LA COLECCIÓN".
- La lista de colecciones está desactivada.

### Ficha de producto (templates/product.json)

- Bloque de inventario: avisa de pocas unidades con un umbral de 10, colocado antes del selector de talla.
- Galería en cuadrícula de 2 columnas, con la primera imagen grande.
- Título custom de 2rem, en mayúsculas.
- Tallas como botones.
- Botones de compra apilados.
- Pago acelerado desactivado: falta activar Shopify Payments y Apple Pay.
- Acordeón "Detalles". Las filas de materiales y envío están desactivadas.
- Las secciones media_with_content y product_recommendations están desactivadas.

### Pie (sections/footer-group.json)

- Newsletter con el botón "Unirme".
- Logo grande.
- Menú "Shop".
- Grupos y divisores extra desactivados.
- Enlaces a redes sociales vacíos.
