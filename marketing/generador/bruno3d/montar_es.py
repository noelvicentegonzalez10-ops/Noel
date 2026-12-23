# python montar_es.py frames_ingleses carpeta_es carpeta_final   (pega la franja española sobre cada fotograma)
import sys,os,glob,shutil
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
A,B,C=sys.argv[1:4]
def f(p):
    n=os.path.basename(p); e=f"{B}/f/{n}"
    if os.path.exists(e): shutil.copy(e,f"{C}/{n}"); return
    im=Image.open(p).convert("RGB"); im.paste(Image.open(f"{B}/s/{n}"),(0,1250)); im.save(f"{C}/{n}",quality=95,subsampling=0)
if __name__=="__main__":
    os.makedirs(C,exist_ok=True); P=sorted(glob.glob(A+"/*.jpg"))
    with ProcessPoolExecutor(3) as x: list(x.map(f,P,chunksize=20))
    print(len(P))
