"""Small studio: plays written notes through a sampled orchestra (FluidR3, MIT licence), adds room, glue and seamless loops."""
import numpy as np, tinysoundfont, re, subprocess, os
from scipy.signal import butter, sosfilt, fftconvolve
import soundfile as sf
SR=44100; SF='/tmp/au/fluid.sf2'
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n(s):
    m=re.match(r'([A-G])([#b]?)(-?\d)$',s); return NM[m[1]]+{'#':1,'b':-1,'':0}[m[2]]+12*(int(m[3])+1)
class Rnd(np.random.RandomState): pass
R=Rnd(7)
def mel(txt,start=0,vel=88,leg=.97,tr=0):
    """'D4:1 F4:.5 -:2 D4+A4:1' notes and beats; | is ignored; ! after beats = accent"""
    out=[];t=start
    for w in txt.replace('|',' ').split():
        p,d=w.split(':'); acc=d.endswith('!'); d=float(d.rstrip('!'))
        if p!='-':
            for q in p.split('+'): out.append((t,d*leg,n(q)+tr,vel+(16 if acc else 0)))
        t+=d
    return out
_syn=None
def synth():
    global _syn
    if _syn is None: s=tinysoundfont.Synth(samplerate=SR,gain=-6); _syn=(s,s.sfload(SF))
    return _syn
def play(ev,prog,bpm,beats,bank=0,hum=.012,velh=5,loops=2,swell=None,drum=False):
    """render events (beat,len,key,vel) for `loops` passes and keep the last one, so tails wrap round the loop"""
    s,fid=synth(); s.sounds_off(0) if hasattr(s,'sounds_off') else None
    s.program_select(0,fid,128 if drum else bank,prog,drum); spb=60/bpm; L=beats*spb; q=[]
    for l in range(loops):
        for b,d,k,v in ev:
            t=(b*spb)+l*L+max(-.004,R.randn()*hum) ; vv=int(np.clip(v+R.randn()*velh,8,127)); q.append((max(0,t),1,k,vv)); q.append((max(0,t)+max(.03,d*spb),0,k,0))
    q.sort(key=lambda e:(e[0],e[1])); N=int(round(L*SR)); T=N*loops; out=np.zeros((T,2),np.float32); pos=0
    for t,on,k,v in q+[(T/SR,2,0,0)]:
        p=min(T,int(t*SR))
        if p>pos: out[pos:p]=np.frombuffer(s.generate(p-pos),np.float32).reshape(-1,2); pos=p
        if on==1: s.noteon(0,k,v)
        elif on==0: s.noteoff(0,k)
    s.notes_off(0) if hasattr(s,'notes_off') else None
    s.generate(SR*4); return out[N*(loops-1):].astype(np.float64)
def eq(x,lo=None,hi=None,order=2):
    if lo: x=sosfilt(butter(order,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi: x=sosfilt(butter(order,hi,'lp',fs=SR,output='sos'),x,axis=0)
    return x
def wrapf(f,x): # run a filter so that the loop point stays seamless
    N=len(x); y=f(np.concatenate([x[-min(N,SR*3):],x])); return y[-N:]
def room(sec=2.6,dark=3800,seed=1,pre=.018):
    r=np.random.RandomState(seed); N=int(sec*1.3*SR); t=np.arange(N)/SR; ir=r.randn(N,2)*np.exp(-6.9*t/sec)[:,None]
    out=np.zeros_like(ir); # high notes die sooner
    for f0,f1,k in((90,400,1.0),(400,1500,1.15),(1500,dark,1.7),(dark,9000,3.2)): out+=sosfilt(butter(1,[f0,f1],'bp',fs=SR,output='sos'),ir,axis=0)*np.exp(-6.9*t*(k-1)/sec)[:,None]
    for d,g in((.011,.8),(.019,.6),(.027,.5),(.041,.35)): i=int(d*SR); out[i]+=np.array([g,g*.8])*2.4*(1 if i%2 else -1)
    out=np.concatenate([np.zeros((int(pre*SR),2)),out]); return out/np.sqrt((out**2).sum(0))
HALL=room(3.0,3600,2); CAVE=room(4.6,2600,3,.03); YARD=room(1.5,5200,4,.012)
def rev(x,ir,loop=True):
    y=np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1)
    if not loop: return y
    N=len(x); o=y[:N].copy(); tail=y[N:]
    while len(tail): k=min(N,len(tail)); o[:k]+=tail[:k]; tail=tail[k:]
    return o
def sat(x,d=1.5): return np.tanh(x*d)/np.tanh(d)
def pan(x,p): a=(p+1)*np.pi/4; return np.stack([x[:,0]*np.cos(a)*1.414,x[:,1]*np.sin(a)*1.414],1)
def norm(x,rms): return x*rms/max(1e-9,np.sqrt((x**2).mean()))
def comp(x,th=.25,ratio=3,at=.005,rel=.12):
    from scipy.ndimage import maximum_filter1d
    e=np.abs(x).max(1); e=maximum_filter1d(e,int(at*SR)*2+1); a=np.exp(-1/(rel*SR)); b=butter(1,1/rel/2,'lp',fs=SR,output='sos'); e2=np.maximum(sosfilt(b,np.concatenate([e[-SR:],e]))[-len(e):],1e-5); g=np.where(e2>th,(th/e2)**(1-1/ratio),1); return x*g[:,None]
def limit(x,c=.89):
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    p=np.abs(x).max(1); g=np.minimum(1,c/np.maximum(p,1e-9)); w=int(.006*SR); g=-maximum_filter1d(-g,2*w+1,mode='wrap'); g=uniform_filter1d(g,w,mode='wrap'); return np.clip(x*g[:,None],-.98,.98)
# ---- own percussion, made from sine sweeps, noise and metal partials ----
def env(N,a,d): t=np.arange(N)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def boom(f=52,d=.5,snap=.4,seed=0):
    N=int(SR*d*4); t=np.arange(N)/SR; r=np.random.RandomState(seed); ph=2*np.pi*np.cumsum(f*(1+1.7*np.exp(-t/.022)))/SR; b=np.sin(ph)*env(N,.002,d); c=eq(r.randn(N,1),500,3200)[:,0]*env(N,.001,.018)*snap; return np.tanh((b+c)*1.6)
def clang(f=410,d=.5,seed=1,bright=1.):
    N=int(SR*d*4); t=np.arange(N)/SR; r=np.random.RandomState(seed); y=np.zeros(N)
    for m,a in((1,.7),(1.52,.6),(2.31,.8),(2.93,.5),(4.12,.55*bright),(5.43,.4*bright),(6.8,.35*bright),(8.9,.2*bright)): y+=a*np.sin(2*np.pi*f*m*(1+r.randn()*.004)*t+r.rand()*6)*np.exp(-t/d*(.6+m*.28))
    return y*np.minimum(1,t/.001)*.35+eq(r.randn(N,1),2500,None)[:,0]*env(N,.0005,.012)*.6
def tolling(f=147,d=3.2):
    N=int(SR*d*1.8); t=np.arange(N)/SR; y=np.zeros(N)
    for m,a,k in((.5,.55,1),(1,.7,.9),(1.19,.55,.75),(1.5,.35,.6),(2,.8,.55),(2.52,.25,.4),(3.01,.3,.32),(4.1,.25,.22),(5.4,.18,.15),(6.8,.12,.1)):
        for det in(-.0008,.0011): y+=.5*a*np.sin(2*np.pi*f*m*(1+det)*t)*np.exp(-t/(d*k))
    return y*np.minimum(1,t/.002)*.4
def hits(sample,beats,bpm,total,hum=.004,vel=None):
    N=int(round(total*60/bpm*SR)); o=np.zeros((N,2)); 
    for i,b in enumerate(beats):
        b,v=(b if isinstance(b,tuple) else(b,1)); s=int((b*60/bpm+abs(R.randn())*hum)*SR); x=sample*v*(1+R.randn()*.06); p=R.randn()*.12; k=0
        while k<len(x):
            a=(s+k)%N; m=min(len(x)-k,N-a); o[a:a+m,0]+=x[k:k+m]*(1-p); o[a:a+m,1]+=x[k:k+m]*(1+p); k+=m
    return o
PADS=.25
def save(x,name,loop=True,kb=96):
    """loops carry a quarter second of themselves on both sides; the game loops inside, so the codec's silence never shows"""
    p=int(PADS*SR); y=np.concatenate([x[-p:],x,x[:p]]) if loop else x; w=f'/tmp/au/out/{name}.wav'; sf.write(w,y,SR,subtype='PCM_16')
    subprocess.run(['ffmpeg','-y','-v','error','-i',w,'-c:a','libmp3lame','-b:a',f'{kb}k','-ar','44100',f'/tmp/au/out/{name}.mp3'],check=True); print(name,round(len(x)/SR,3),'s',os.path.getsize(f'/tmp/au/out/{name}.mp3')//1024,'KB','rms',round(20*np.log10(np.sqrt((x**2).mean())),1),'peak',round(np.abs(x).max(),2))
