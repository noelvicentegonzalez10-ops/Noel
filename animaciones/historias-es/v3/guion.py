# voz: N narrador, R rey, P pirata, K nino, C cocinero, A astronauta
PIRATA=[
([('N','Este pirata tenía tanto miedo de que lo robaran... que enterró su tesoro, ¡y se comió el mapa!')],.2),
([('N','Al día siguiente volvió por él. Y descubrió un pequeño problema.'),('P','¿Dónde lo enterré?')],.3),
([('N','Cavó un hoyo. Nada. Cavó diez. Nada. Cavó mil... y se sentó a llorar.')],.35),
([('N','El rey pasó en su barco, y se burló de él:'),('R','¡Si le sacas una sola moneda a esa isla, te regalo mi corona!')],.35),
([('N','Y esa noche, para colmo, una tormenta inundó todo.')],.35),
([('N','Pero al amanecer... ya no eran mil hoyos. ¡Eran mil piscinas!')],.25),
([('N','Llegó un turista. Luego cien. Luego, el reino entero. Y cada uno pagaba una moneda.')],.2),
([('N','En un mes, el pirata era más rico que el rey. Y el rey... tuvo que cumplir su palabra.')],.4),
([('N','Todo era perfecto. Hasta que un niño le preguntó:'),('K','Señor, ¿y qué hay en ese cofre donde está sentado?')],.75),
([('P','¿Cuál cofre?')],1.7)]
LUNA=[
([('N','Este astronauta arreglaba una antena en la Luna... cuando su cohete se fue sin él.')],.2),
([('N','Le quedaba batería para una sola llamada. Podía pedir un rescate. Pero tenía hambre.')],.25),
([('C','¿Pizzería Don Beto, a dónde se la mando?'),('A','A la Luna.')],.45),
([('N','Don Beto miró el letrero de su pared: llegamos a donde sea, o es gratis.')],.2),
([('N','En cuarenta años, jamás había regalado una pizza. Y no iba a empezar hoy.')],.25),
([('N','Amarró su horno a mil botellas de refresco, las agitó... ¡y salió volando!')],.45),
([('N','Pasó las nubes. Pasó un satélite. Y pasó una vaca. Nadie sabe por qué.')],.25),
([('N','Llegó justo a tiempo. El astronauta lloró de alegría:'),('A','¡Viniste a rescatarme!'),('C','No. Son cien pesos.')],.5),
([('N','Pero la cartera... se había ido en el cohete.')],.4),
([('N','Así que, por primera vez en cuarenta años, Don Beto regaló una pizza.')],.3),
([('N','Se la comieron juntos, mirando la Tierra. Y entonces notó que ya no quedaba refresco para volver.')],.4),
([('C','¿Bueno? ¿Hacen entregas a la Luna?')],1.7)]
HISTORIAS=dict(pirata=PIRATA,luna=LUNA)
VOCES=dict(N=('em_alex',1.0,1.13),R=('em_santa',.94,1.10),C=('em_santa',1.08,1.12),K=('ef_dora',1.30,1.05),P=('em_alex',.90,1.0),A=('em_alex',1.14,1.05))
