# Te afecta: guía de la cuenta

Noticias de España explicadas en 21 segundos: qué cambia, cuánto y si te afecta.

## Perfil (copiar y pegar)
- **Nombre:** Te afecta
- **Usuario:** `@teafecta.es` (alternativas: `@teafecta.tv`, `@teafecta.hoy`). No está comprobado que estén libres.
- **Bio:** Las noticias que cambian algo en tu día a día. Con datos y con fuente.
- **Foto:** `marca/avatar.png`

## Estructura de cada vídeo
1. Pregunta de portada (3 s)
2. El dato grande (4 s)
3. Antes y después (4,5 s)
4. ¿Te afecta? SÍ / NO / OJO (6 s)
5. Fuente y "Síguenos" (3 s)

## Los 4 primeros vídeos

### 01-pensiones
**Voz:** ¿Tu pensión sube en enero? Las contributivas suben un tres coma cinco por ciento. Si cobras mil doscientos euros, pasarás a mil doscientos cuarenta y dos. Las mínimas y las no contributivas suben más: entre un ocho coma ocho y un catorce coma dos. ¿Conoces a alguien que cobre pensión? Pásaselo.  
**Texto:** Las pensiones suben en 2027. Mira cuánto te toca 👇 #pensiones #jubilacion #noticias #españa

### 02-smi
**Voz:** ¿Cobras el mínimo? En enero sube a mil doscientos ochenta y seis euros brutos al mes, en catorce pagas. Son sesenta y cinco más que ahora. A media jornada, seiscientos cuarenta y tres. Y si cobras en doce pagas, mil quinientos euros. Revisa tu nómina de enero.  
**Texto:** Nuevo salario mínimo 2027: 1.286 €. Revisa tu nómina 👇 #smi #salariominimo #nomina #trabajo

### 03-loteria
**Voz:** ¿Te ha tocado el Gordo? No te lo llevas entero. De los cuatrocientos mil euros del décimo, Hacienda se queda setenta y dos mil. Los primeros cuarenta mil no pagan, y del resto, el veinte por ciento. ¿Premio más pequeño? Hasta cuarenta mil lo cobras entero.  
**Texto:** Lo que se queda Hacienda de tu décimo 👇 #loteriadenavidad #elgordo #hacienda

### 04-permiso
**Voz:** ¿Cuántos días te dan si fallece alguien? Para tu pareja, tus padres o tus hijos, ahora son diez días laborables. Antes eran dos. Para hermanos y abuelos son tres, o cinco si tienes que viajar. Guárdalo, por si lo necesitas.  
**Texto:** El permiso por fallecimiento ha cambiado. Guárdalo 👇 #trabajo #derechoslaborales #permisos

**Orden:** publica `03-loteria` primero, porque es la noticia del día. Después 01, 04 y 02.

## De dónde salen los datos
Contrastados el 22-12-2026 en resúmenes de búsqueda de prensa y webs jurídicas. **El BOE no se pudo abrir: compruébalo antes de publicar**, sobre todo los días para hermanos y abuelos, en los que las fuentes no coinciden del todo.
- 01: RDL 46/2026 · [Infobae](https://www.infobae.com/espana/agencias/2026/12/22/congreso-convalida-la-subida-del-35-de-pensiones-con-el-apoyo-de-todos-grupos-menos-vox/) · [Deia](https://www.deia.eus/economia/2026/12/16/subiran-pensiones-2027-tipo-prestacion-11861445.html)
- 02: RD 1013/2026 · [BOE](https://www.boe.es/boe/dias/2026/11/19/pdfs/BOE-A-2026-24189.pdf) · [El Derecho](https://elderecho.com/publicado-en-el-boe-el-decreto-que-eleva-el-smi-en-un-53-para-2027-hasta-los-1-286-euros-mensuales)
- 03: [Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/no-residentes/irnr-sin-establecimiento-permanente/gravamen-especial-sobre-premios-loterias-apuestas.html) · [Artículo 14](https://www.articulo14.es/economia/loteria-de-navidad-2026-cuanto-se-lleva-hacienda-del-gordo-y-cuanto-queda-de-cada-premio-20261215.html)
- 04: RDL 42/2026 · [Noticias de Navarra](https://www.noticiasdenavarra.com/politica/2026/12/22/diez-dias-fallecimiento-semana-nacimiento-permisos-11884841.html) · [ECIJA](https://advisory.ecija.com/nuevos-permisos-laborales-en-2026-cambios-en-el-permiso-por-fallecimiento-cuidados-paliativos-y-nacimiento/)

## Hacer un vídeo nuevo
Añade una noticia a `noticias.json` y ejecuta `node generar.js 05-mi-noticia`. Iconos: `hucha`, `nomina`, `decimo`, `calendario`.

## Reglas
- Cada cifra, con dos fuentes; una de ellas oficial.
- Sin adjetivos ni opinión. Si algo está pendiente de aprobar, se dice.
- Si te equivocas, comentario fijado con la corrección.
