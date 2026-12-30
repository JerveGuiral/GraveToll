import sys,numpy as np,soundfile as sf
from PIL import Image
from scipy.signal import stft
ims=[]
for f in sys.argv[2:]:
    x,sr=sf.read(f); x=x.mean(1) if x.ndim>1 else x
    F,T,Z=stft(x,sr,nperseg=4096,noverlap=3072); m=20*np.log10(np.abs(Z)+1e-6); y=np.geomspace(40,16000,220)[::-1]; idx=np.clip(np.searchsorted(F,y),0,len(F)-1)
    g=m[idx][:,np.linspace(0,m.shape[1]-1,700).astype(int)]; g=np.clip((g+95)/65,0,1); im=np.stack([g**.8*255,g**1.6*220,(1-g)*g*300],-1).clip(0,255).astype(np.uint8); ims.append(np.concatenate([im,np.zeros((8,700,3),np.uint8)]))
    X=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(len(x),1/sr); b=[(20,120),(120,400),(400,1500),(1500,5000),(5000,16000)]; tot=X.sum(); s=int(.25*sr); L=[round(20*np.log10(np.sqrt((x[i:i+4*sr]**2).mean())+1e-9),1) for i in range(0,len(x)-sr*4,sr*8)]
    print(f.split('/')[-1],'bands dB',[round(10*np.log10(X[(fr>=a)&(fr<c)].sum()/tot),1) for a,c in b],'level',L)
Image.fromarray(np.concatenate(ims)).save(sys.argv[1])
