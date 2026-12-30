import sys,glob,os
from PIL import Image,ImageFilter,ImageChops
import numpy as np
src,dst,sz=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src+'/*.png')):
    im=Image.open(f).convert('RGBA'); s=im.width; a=np.asarray(im).astype(float)/255; rgb,al=a[...,:3],a[...,3]
    mx,mn=rgb.max(-1),rgb.min(-1); sat=(mx-mn)/np.maximum(mx,.01); hot=np.clip((mx-.8)*5,0,1)*np.clip((sat-.35)*2.5,0,1)*al
    A=Image.fromarray((al*255).astype('uint8')); k=max(3,int(s*.022)|1); ink=A.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(s*.004)); inkA=np.asarray(ink)/255.
    g=np.stack([np.asarray(Image.fromarray((np.clip(rgb[...,i]*hot,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(s*.055)))/255. for i in range(3)],-1); gA=np.clip(g.max(-1)*2.0,0,.85); gc=g/np.maximum(g.max(-1,keepdims=True),.004)
    # glow under the ink under the picture
    outA=gA; out=gc*gA[...,None]; ic=np.array([.022,.028,.04]); out=out*(1-inkA[...,None])+ic*inkA[...,None]; outA=outA*(1-inkA)+inkA; out=out*(1-al[...,None])+np.clip(rgb*1.04,0,1)*al[...,None]; outA=outA*(1-al)+al
    r=np.concatenate([out/np.maximum(outA[...,None],.004),outA[...,None]],-1); Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).resize((sz,sz),Image.LANCZOS).save(f'{dst}/{os.path.basename(f)}')
