"""Baja las eses y da un poco de cuerpo a la voz. uso: suaviza.py voz.wav salida.wav (48 kHz)"""
import sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,resample_poly
x,s=sf.read(sys.argv[1]); x=resample_poly(x,48000//s,1); s=48000
h=sosfiltfilt(butter(2,4200,'high',fs=s,output='sos'),x); k=np.hanning(int(.012*s)); k/=k.sum(); e=np.sqrt(np.maximum(0,np.convolve(h**2,k,'same')))
g=np.minimum(1,(.022/(e+1e-6)))**.65; g=np.convolve(np.maximum(g,.35),k,'same'); y=x-h*(1-g)
y+=.18*sosfiltfilt(butter(1,[110,320],'band',fs=s,output='sos'),x); r=lambda a:np.sqrt((a**2).mean()); print('eses antes',e.max().round(3),'despues',(e*g).max().round(3)); sf.write(sys.argv[2],y/np.abs(y).max()*.9,s)
