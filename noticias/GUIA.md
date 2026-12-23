# Te afecta: guía de la cuenta

Noticias de España explicadas en medio minuto: qué cambia, cuánto y si te afecta.

## Perfil (copiar y pegar)
- **Nombre:** Te afecta
- **Usuario:** `@teafecta.es` (alternativas: `@teafecta.tv`, `@teafecta.hoy`). No está comprobado que estén libres.
- **Bio (máx. 80 caracteres):** Noticias que te afectan, en un minuto. / Con datos y con fuentes. 📲 Pásalas
- **Foto:** `marca/avatar.png`

## Cómo lo hace En Plata (visto en su web el 22-12-2026)
- Vídeos de un minuto con voz, hechos con IA. Los lleva una persona, Alejandro Lozano, desde Málaga.
- Empieza por lo que te cambia a ti, da cifras cortas, cierra con un resumen ("En plata: ...") y a veces con una pregunta A, B o C para que comenten.
- Cada vídeo tiene su página con las fuentes enlazadas. Suele publicar entre una y cuatro noticias al día.
- Capta correos con un resumen semanal, busca patrocinadores y vende formación.
- Dice tener más de 230.000 seguidores entre todas sus redes. Sus vídeos más vistos son de política en campaña electoral.

**Qué copiamos:** el método. **Qué no:** nombre, logo, colores, rayos, frases ni guiones.

## Estructura de cada vídeo
1. Pregunta de portada
2. El dato grande
3. Antes y después
4. ¿Te afecta? SÍ / NO / OJO
5. Pregunta A o B para que comenten
6. Cierre, "Síguenos" y fuente

Los vídeos sin audio duran 23 segundos y están en `videos/sin-audio/`. Al subirlos, añade un sonido en tendencia desde TikTok.
En `videos/` quedan los cuatro primeros con voz, con el diseño anterior.

## Formato nuevo: historia (a partir del vídeo 10)
Aprendido de un vídeo viral de En Plata: un dibujo nuevo casi cada segundo, justo cuando se nombra; frases muy cortas; personajes; subtítulos palabra a palabra; y un final para compartir.
- Guion y dibujos: `historias/10-pimienta.js`. `{a}` marca cuándo entra cada dibujo. Biblioteca en `dibujos.js`.
- Generar: `node historia.js 10-pimienta`. También crea el guion con tiempos en `historias/`.
- Voz: lee los subtítulos según se iluminan.

### 10-pimienta
**Texto:** Si vas a cocinar en Nochebuena, mira antes el bote de pimienta 🌶️ Hay lotes con semillas tóxicas, pero no son todos. La lista oficial está en aesan.gob.es. ¿Tienes alguno en casa? Te leo 👇 #alertaalimentaria #pimienta #nochebuena #cocina #noticias
**Fuentes:** AESAN, [aviso general](https://www.aesan.gob.es/actualidad/actualidad-noticias/marcas-por-presencia-de-semillas-de-Abrus-precatorius), [pimienta](https://www.aesan.gob.es/alertas/2026_94_amp) y [sazonadores](https://www.aesan.gob.es/alertas/2026_95). Vuelve a mirarlas antes de publicar: la lista cambia.

### 13-movil
**Texto:** En enero te suben el móvil 📱 Vodafone el 1, Orange el 11 y Movistar el 13. Y si no aceptas la subida, puedes irte sin penalización, aunque tengas permanencia. Mira la fecha de tu aviso. ¿Con qué compañía estás? 👇 #movil #movistar #vodafone #orange #noticias

Fuentes (resúmenes de prensa, no los comunicados de las compañías): [Movilforum](https://movilforum.com/movistar-orange-y-vodafone-subiran-tarifas-en-enero-vodafone-aplicara-hasta-348-euros-mas-al-mes-desde-el-1-de-enero/) · [El Output](https://eloutput.com/noticias/general/movistar-orange-y-vodafone-suben-precios-en-enero-hasta-7-euros-mas-al-mes-en-orange/) · [Hoy Aragón](https://www.hoyaragon.es/innovacion/movistar-vodafone-orange-suben-precios-enero-2027/20261203071125154723.html)

### 11-gordo (sustituye al 03)
**Texto:** ¿Te ha tocado el Gordo? No vayas al banco sin ver esto 💸 De 400.000 € te quedan 328.000 €. Y si lo compartes, que os apunten a todos. ¿Con quién llevabas tú el décimo? 👇 #loteriadenavidad #elgordo #hacienda #decimo #noticias
**Fuentes:** [Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/no-residentes/irnr-sin-establecimiento-permanente/gravamen-especial-sobre-premios-loterias-apuestas.html), [OCU](https://www.ocu.org/consumo-familia/derechos-consumidor/consejos/compartir-loteria-navidad), [elDiario.es](https://www.eldiario.es/loteria-de-navidad/cobrar-premios-loteria-navidad-2026_1_13740797.html), [El Diario de Madrid](https://www.eldiariodemadrid.es/economia/decimo-compartido-loteria-navidad-2026-cobrar-hacienda-donaciones/20261218093444149870.html)

### 12-pensiones (sustituye al 01)
**Texto:** Tu pensión sube en enero 📈 La mayoría, un 3,5 %. Las mínimas, más. Pásaselo a tus padres o a tus abuelos. ¿Te parece suficiente? 👇 #pensiones #jubilacion #jubilados #pension2027 #noticias
**Fuentes:** [Ministerio](https://www.inclusion.gob.es/w/mas-de-10-6-millones-de-pensiones-contributivas-subiran-el-3-5-y-las-minimas-y-no-contributivas-lo-haran-entre-el-8-8-y-el-14-2-en-2027), [Hoy Aragón](https://www.hoyaragon.es/bolsillo/pension-minima-conyuge-cargo-1434-euros-2027/20261217091217155867.html), [Moncloa.com](https://www.moncloa.com/2026/12/17/pension-2027-pension-minima-3487944/)

En los guiones, `72.000~setentaydosmil` muestra lo primero y usa lo segundo para calcular cuánto tarda la voz.

## Los 9 primeros vídeos

### 01-pensiones
**Voz:** ¿Tu pensión sube en enero? El Congreso ya lo ha aprobado. Las pensiones contributivas suben un tres coma cinco por ciento, desde el uno de enero. Si ahora cobras mil doscientos euros, pasarás a cobrar mil doscientos cuarenta y dos. Son cuarenta y dos euros más cada mes. Si tu pensión es contributiva, te afecta. Si es una mínima o no contributiva, sube más: entre un ocho coma ocho y un catorce coma dos por ciento. Y la máxima tiene un tope: tres mil cuatrocientos ochenta y un euros al mes. Si conoces a alguien que cobre pensión, pásaselo.  
**Texto:** Las pensiones suben en 2027. Mira cuánto te toca 👇 ¿Te parece A) bien, B) poco o C) me da igual? #pensiones #jubilacion #noticias #españa

### 02-smi
**Voz:** ¿Cobras el salario mínimo? En enero cambia. Pasa a mil doscientos ochenta y seis euros brutos al mes, en catorce pagas. Ahora son mil doscientos veintiuno. Eso son sesenta y cinco euros más al mes, y novecientos diez más al año. A jornada completa, te afecta. A media jornada también, en proporción: seiscientos cuarenta y tres euros. Y ojo: si cobras en doce pagas, el mínimo es de mil quinientos euros al mes. Guárdalo, y revisa tu nómina de enero.  
**Texto:** Nuevo salario mínimo 2027: 1.286 €. ¿Cobras en A) 12 pagas o B) 14? Te leo 👇 #smi #salariominimo #nomina #trabajo

### 03-loteria
**Voz:** ¿Te ha tocado el Gordo? Pues no te lo llevas entero. De cada décimo, Hacienda se queda setenta y dos mil euros. Es el veinte por ciento de lo que supera los cuarenta mil. El premio es de cuatrocientos mil euros, y tú cobras trescientos veintiocho mil. Si tu premio pasa de cuarenta mil euros, te afecta. Si es menor, lo cobras entero. Y ojo si compartes el décimo: esos cuarenta mil euros sin impuestos se reparten entre todos. Si compartes décimo con alguien, pásaselo.  
**Texto:** Lo que se queda Hacienda de tu décimo. ¿Con quién lo compartías? 👇 #loteriadenavidad #elgordo #hacienda

### 04-permiso
**Voz:** ¿Cuántos días te dan en el trabajo si fallece alguien? Ha cambiado. Ahora son diez días laborables, si es tu pareja, tu padre, tu madre o un hijo. Antes eran solo dos días. O cuatro, si tenías que viajar. Para tu cónyuge o tu pareja de hecho, diez días. Para padres e hijos, también diez. Y ojo: para hermanos y abuelos son tres días, o cinco si tienes que viajar. Guárdalo, por si algún día lo necesitas.  
**Texto:** El permiso por fallecimiento ha cambiado. Guárdalo 👇 #trabajo #derechoslaborales #permisos

### 05-nacimiento
**Texto:** El permiso por nacimiento sube a 20 semanas, pero no para todos 👇 #maternidad #paternidad #bebe #permisos

### 06-transporte
**Texto:** Lo que cuesta ir en tren y bus en 2027 👇 #transportepublico #cercanias #renfe #abonounico

### 07-autonomos
**Texto:** Autónomos: así queda la cuota de 2027 👇 #autonomos #cuotaautonomos #emprender

### 08-devoluciones
**Texto:** Antes de devolver un regalo, mira esto 👇 #devoluciones #navidad #regalos #consumo

### 09-hipoteca
**Texto:** Hipoteca variable: mira cuánto sube. Dato provisional de diciembre 👇 #hipoteca #euribor #vivienda

**Orden:** publica `03-loteria` primero, porque es la noticia del día. Después, dos al día: 01 y 08, 09 y 04, 02 y 06, 07 y 05. El 08 funciona mejor justo después de Navidad y de Reyes.

**Ojo con 09:** la media del euríbor es la del 22 de diciembre. Si lo publicas en enero, actualiza la cifra.

## De dónde salen los datos
Contrastados el 22-12-2026 en resúmenes de búsqueda de prensa y webs jurídicas. **El BOE no se pudo abrir desde aquí: échale un vistazo antes de publicar.**
- 01: RDL 46/2026 · [Infobae](https://www.infobae.com/espana/agencias/2026/12/22/congreso-convalida-la-subida-del-35-de-pensiones-con-el-apoyo-de-todos-grupos-menos-vox/) · [Deia](https://www.deia.eus/economia/2026/12/16/subiran-pensiones-2027-tipo-prestacion-11861445.html)
- 02: RD 1013/2026 · [BOE](https://www.boe.es/boe/dias/2026/11/19/pdfs/BOE-A-2026-24189.pdf) · [El Derecho](https://elderecho.com/publicado-en-el-boe-el-decreto-que-eleva-el-smi-en-un-53-para-2027-hasta-los-1-286-euros-mensuales)
- 03: [Agencia Tributaria](https://sede.agenciatributaria.gob.es/Sede/no-residentes/irnr-sin-establecimiento-permanente/gravamen-especial-sobre-premios-loterias-apuestas.html) · [Artículo 14](https://www.articulo14.es/economia/loteria-de-navidad-2026-cuanto-se-lleva-hacienda-del-gordo-y-cuanto-queda-de-cada-premio-20261215.html)
- 04: RDL 42/2026 · [Noticias de Navarra](https://www.noticiasdenavarra.com/politica/2026/12/22/diez-dias-fallecimiento-semana-nacimiento-permisos-11884841.html) · [ECIJA](https://advisory.ecija.com/nuevos-permisos-laborales-en-2026-cambios-en-el-permiso-por-fallecimiento-cuidados-paliativos-y-nacimiento/)

- 05: RDL 42/2026 · [Moncloa.com](https://www.moncloa.com/2026/11/26/permiso-nacimiento-20-semanas-requisitos-3475041/) · [INEAF](https://www.ineaf.es/tribuna/permiso-por-nacimiento/)
- 06: [Ministerio de Transportes](https://www.transportes.gob.es/ministerio/comunicacion/sala-prensa/mar-24112026-1321) · [elDiario.es](https://www.eldiario.es/economia/gobierno-prorroga-ayudas-transporte-mantiene-abono-unico-jovenes_1_13688832.html)
- 07: RDL 46/2026 · [Deia](https://www.deia.eus/economia/2026/12/16/boe-publica-mantenimiento-cuotas-autonomos-11861718.html) · [Telecinco](https://www.telecinco.es/noticias/economia/empleo/20261216/cuotas-autonomos-2027-tarifa-plana-prorroga-tablas-cotizacion_18_020979259.html)
- 08: [Consumo](https://portal-cec.consumo.gob.es/sites/default/files/documentos/FOLLETO_DERECHO_DESISTIMIENTO_JULIO_2026.pdf) · [Comunidad de Madrid](https://www.comunidad.madrid/servicios/consumo/cambios-devoluciones-consejos-utiles)
- 09: [Euribordiario](https://www.euribordiario.es/noticias/euribor-diario-22-diciembre-2026-cede-media-3323). Las cuotas están calculadas con la fórmula de préstamo francés.

## Hacer un vídeo nuevo
Añade una noticia a `noticias.json` (en `voz`, una frase por escena, con los números en letra) y ejecuta `node generar.js 05-mi-noticia`.

Sale sin audio. Con `--con-voz` lleva locución: hace falta `pip install piper-tts numpy` y el modelo [es_ES davefx](https://huggingface.co/rhasspy/piper-voices/tree/main/es/es_ES/davefx/medium) (voz libre, CC0) guardado con su `.json` en `voz/`, o su ruta en `PIPER_MODELO`.

 Iconos: `hucha`, `nomina`, `decimo`, `calendario`, `biberon`, `tren`, `tienda`, `regalo`, `casa`.

## Reglas
- Cada cifra, con dos fuentes; una de ellas oficial.
- Sin adjetivos ni opinión. Si algo está pendiente de aprobar, se dice.
- Si te equivocas, comentario fijado con la corrección.
