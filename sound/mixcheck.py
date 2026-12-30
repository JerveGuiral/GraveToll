import sys,numpy as np,soundfile as sf
from ear import what
x,sr=sf.read(sys.argv[1]); print('len',len(x)/sr,'peak',np.abs(x).max().round(2),'clip%',(np.abs(x)>.985).mean()*100)
for i in range(0,len(x)-sr*3,sr*3):
    y=x[i:i+sr*3]; print(i//sr,round(20*np.log10(np.sqrt((y**2).mean())+1e-9),1),what(y.mean(1)))
