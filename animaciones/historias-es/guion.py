# voz: N narrador, R rey, P pirata, C cocinero, A astronauta. (voz, texto) y pausa tras la linea
PIRATA=[
([('N','Este pirata enterró su tesoro en una isla... ¡y se comió el mapa, para que nadie lo robara!')],.15),
([('N','Genial. Excepto que al día siguiente... él tampoco se acordaba dónde estaba.')],.25),
([('N','Entonces empezó a cavar. Un hoyo. Diez hoyos. ¡Mil hoyos!')],.2),
([('N','El rey pasó en su barco, y se burló:'),('R','¡Si encuentras algo ahí, te regalo mi corona!')],.35),
([('N','Esa noche cayó una tormenta... y los mil hoyos se llenaron de agua.')],.3),
([('N','A la mañana siguiente, la isla tenía mil piscinas.')],.15),
([('N','Llegaron turistas de todo el mundo. Y el pirata les cobró la entrada: ¡una moneda de oro cada uno!')],.2),
([('N','Se hizo tan rico, que el rey tuvo que hacer fila... y pagar con la corona.')],.35),
([('N','¿Y el tesoro perdido? Llevaba todo este tiempo... sentado encima.')],1.5)]
LUNA=[
([('N','A este astronauta lo olvidaron en la Luna. Y solo le quedaba batería para una llamada.')],.15),
([('N','¿Llamó a su jefe? No. ¿Llamó a su mamá? Tampoco. Pidió una pizza.')],.25),
([('N','El cocinero se rio:'),('C','¡Claro, campeón! ¡Si no llega en treinta minutos, es gratis!')],.2),
([('N','Pero una promesa... es una promesa.')],.15),
([('N','Así que amarró su horno a mil botellas de refresco, las agitó... ¡y salió volando!')],.45),
([('N','Pasó las nubes. Pasó un satélite. Pasó una vaca. Nadie sabe por qué.')],.25),
([('N','Llegó a la Luna con un segundo de sobra. El astronauta lloró de felicidad. ¡Estaba salvado!')],.2),
([('N','Se comieron la pizza, se subieron al horno... y ya no quedaba refresco.')],.6),
([('N','Ahora hay dos perdidos en la Luna. Por suerte, el cocinero traía teléfono.'),('C','¿Bueno? Sí... dos pizzas, por favor.')],1.5)]
HISTORIAS=dict(pirata=PIRATA,luna=LUNA)
VOCES=dict(N=('em_alex',1.0,1.13),R=('em_santa',.94,1.12),C=('em_santa',1.10,1.18))
