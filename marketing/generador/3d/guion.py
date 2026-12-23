"""Guion: frase de voz -> planos (nombre, fracción de la frase)."""
FPS=24; GAP=.24
GUION=[
("En este pueblo, los amigos se consiguen lanzando snacks.",[("aereo",.42),("lanzador",.58)]),
("Cuanto más lejos lanzas, mejor es el amigo que viene.",[("vuelo",.45),("animales",.55)]),
("Yo soy Pata.",[("hola",1)]),
("Y mi primer lanzamiento llegó… a un metro.",[("unmetro",1)]),
("Vino un caracol. Lo llamé Turbo.",[("caracol",.5),("turbo",.5)]),
("El pueblo entero se rió de mí.",[("risas",1)]),
("Así que entrené. Todos los días.",[("entreno",1)]),
("Una dominada. Luego diez. Luego mil.",[("una",.38),("diez",.31),("mil",.31)]),
("Y volví con mis snacks Sweet Dreams.",[("bolsa",1)]),
("¡Lancé con todas mis fuerzas!",[("lanza",1)]),
("Voló sobre el bosque. Voló toda la noche.",[("bosque",.48),("noche",.52)]),
("Y al día siguiente, alguien llamó a mi puerta.",[("puerta",.55),("susto",.45)]),
("¡Un dragón! Pero no quería comerme.",[("dragon",.45),("cara",.55)]),
("Solo quería otro snack.",[("premio",1)]),
("Ahora duerme en mi jardín.",[("duerme",1)]),
("¿Y tú? ¿Hasta dónde lanzarías? Mimopata.",[("ytu",.62),("final",.38)]),
]
EXTRA_FINAL=1.4
def planos(durs):
    """[(nombre, inicio, fin)] y [(frase, inicio, dur)]"""
    t=0;P=[];V=[]
    for i,((txt,ps),d) in enumerate(zip(GUION,durs)):
        V.append((txt,t+.05,d)); D=d+GAP; a=t
        for n,f in ps: P.append([n,a,a+D*f]); a+=D*f
        t+=D
    P[-1][2]+=EXTRA_FINAL
    return P,V,P[-1][2]
