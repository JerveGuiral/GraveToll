"""All Gravetoll sound effects, made from noise, resonators, sine sweeps and a small throat model. writes one sprite plus a table of times"""
import sys,json
from kit import *
from say import say
from scipy.signal import resample_poly,lfilter
rs=np.random.RandomState(11)
def T(d): return np.arange(int(d*SR))/SR
def ns(d): return rs.randn(int(d*SR))
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,21000)],'bp',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'lp',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'hp',fs=SR,output='sos'),x)
def reson(x,f,q): w=2*np.pi*f/SR; r=np.exp(-w/(2*q)); return lfilter([1-r],[1,-2*r*np.cos(w),r*r],x)
def mix(*L):
    """(signal, start seconds, gain)"""
    n_=max(int(s*SR)+len(x) for x,s,g in L); o=np.zeros(n_)
    for x,s,g in L: i=int(s*SR); o[i:i+len(x)]+=x*g
    return o
def pk(x): return x/max(1e-9,np.abs(x).max())
def fade(x,a=.002,b=.03):
    x=x.copy(); i=int(a*SR); j=min(len(x),int(b*SR)); x[:i]*=np.linspace(0,1,i); x[-j:]*=np.linspace(1,0,j)**1.5; return x
def e(d,a,k): t=T(d); return np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/k)
def bell_e(d,c,w): t=T(d); return np.exp(-((t-c)/w)**2)
def sweep(d,f0,f1,k=.05): t=T(d); f=f1+(f0-f1)*np.exp(-t/k); return np.sin(2*np.pi*np.cumsum(f)/SR)
def move(x,path,q=1.2,step=256):
    """noise through a band that glides along path [(t,hz)]"""
    o=np.zeros(len(x)); ts,fs=zip(*path); t=np.arange(0,len(x),step)/SR; F=np.exp(np.interp(t,ts,np.log(fs))); lo=bd=0.; y=[]
    f=np.repeat(2*np.sin(np.pi*np.minimum(F,9000)/SR/1),step)[:len(x)]; d=1/q
    out=np.empty(len(x))
    for i in range(len(x)):
        lo+=f[i]*bd; hi=x[i]-lo-d*bd; bd+=f[i]*hi; out[i]=bd
    return out
def drv(x,d): return np.tanh(pk(x)*d)/np.tanh(d)
def rvb(x,sec=.9,g=.25,dark=4000,seed=5): 
    ir=room(sec,dark,seed)[:,0]; return mix((x,0,1),(pk(fftconvolve(x,ir))*np.abs(x).max(),0,g))
def pit(x,semi): r=2**(semi/12); n2=int(len(x)/r); return np.interp(np.arange(n2)*r,np.arange(len(x)),x)
# ---- pieces ----
def air(d,c,w,path,q=1.1): return pk(move(ns(d),path,q)*bell_e(d,c,w))
def ring_(f,d,k,parts=((1,1),(2.71,.6),(5.15,.45),(8.3,.25),(11.7,.15)),det=.003):
    t=T(d); return pk(sum(a*np.sin(2*np.pi*f*m*(1+rs.randn()*det)*t+rs.rand()*6)*np.exp(-t/(k/m**.6)) for m,a in parts)*np.minimum(1,t/.0008))
def thump(f0,f1,d,k): return drv(sweep(d,f0,f1,.028)*e(d,.001,k),1.8)
def wet(d=.22,n_=9,lo=300,hi=2600):
    o=np.zeros(int(d*SR)+4000)
    for i in range(n_):
        s=rs.rand()**1.6*d*.7; w=.012+rs.rand()*.03; f=np.exp(rs.uniform(np.log(lo),np.log(hi))); g=reson(rs.randn(int(w*3*SR)),f,5)*e(w*3,.002,w); g=pk(g)[:len(g)//1*1]; i0=int(s*SR); o[i0:i0+len(g)]+=g*(1-s/d*.6)
    return pk(lp(o,5200))
def crunch(d=.12,n_=14,lo=900,hi=6500):
    o=np.zeros(int(d*SR)+2500)
    for i in range(n_):
        s=rs.rand()**1.4*d; f=np.exp(rs.uniform(np.log(lo),np.log(hi))); g=reson(rs.randn(1200),f,3)*np.exp(-np.arange(1200)/(120+rs.rand()*260)); i0=int(s*SR); o[i0:i0+1200]+=pk(g)*rs.uniform(.3,1)
    return pk(o)
def debris(d=.7,n_=18,lo=500,hi=4000,q=8): 
    o=np.zeros(int(d*SR)+6000)
    for i in range(n_):
        s=rs.rand()**1.3*d; f=np.exp(rs.uniform(np.log(lo),np.log(hi))); g=reson(rs.randn(5000)*np.exp(-np.arange(5000)/60),f,q); i0=int(s*SR); o[i0:i0+5000]+=pk(g)*rs.uniform(.15,1)*(1-s/d*.75)
    return pk(o)
def fire(d,a=.03,k=.5): x=lp(ns(d),900)*1.6+bp(ns(d),900,4500)*.35; m=1+.6*np.interp(T(d),np.arange(0,d+.05,.035),rs.randn(len(np.arange(0,d+.05,.035)))); return pk(mix((x*m*e(d,a,k),0,1),(crunch(d*.8,int(d*26),1500,7000),0,.12)))
def splash(d=.8): return pk(mix((bp(ns(d),500,6000)*e(d,.01,.13),0,.9),(lp(ns(d),700)*e(d,.004,.09),0,1.2),(wet(d*.8,26,500,3800),.05,.55)))
def chain(d=.5,n_=12): 
    o=np.zeros(int(d*SR)+9000)
    for i in range(n_): s=rs.rand()*d; g=ring_(rs.uniform(1500,3800),.18,.05); i0=int(s*SR); o[i0:i0+len(g)]+=g*rs.uniform(.2,1)
    return pk(o)
def bell(f,d,k): 
    t=T(d); y=0
    for m,a,c in((.5,.5,1),(1,.75,.85),(1.19,.5,.7),(1.5,.3,.5),(2,.8,.5),(2.52,.3,.36),(3.01,.35,.3),(4.1,.3,.2),(5.4,.25,.14),(6.8,.18,.09),(8.4,.12,.06)):
        for dt in(-.0009,.0011): y=y+a*np.sin(2*np.pi*f*m*(1+dt)*t+rs.rand()*.5)*np.exp(-t/(k*c))
    return pk(pk(y)*np.minimum(1,t/.0012)+hp(ns(d),2500)*np.exp(-t/.008)*.05)
def drops(d,n_,lo,hi,k=.03): 
    o=np.zeros(int(d*SR)+9000)
    for i in range(n_): f=rs.uniform(lo,hi); L=int(k*4*SR); g=np.sin(2*np.pi*np.cumsum(f*(1+.5*np.linspace(0,1,L)))/SR)*np.exp(-np.arange(L)/(k*SR)); s=int(rs.rand()*(d*SR-L)); o[s:s+L]+=g*rs.uniform(.2,1)
    return o[:int(d*SR)]
def boomx(d=1.6,f=48): return pk(mix((thump(150,f,d,d*.28),0,1),(drv(lp(ns(d),420)*e(d,.002,d*.2),2),0,.8),(bp(ns(d),400,3500)*e(d,.001,.06),0,.7)))
# ---- a throat: pulses with a rough edge pushed through moving vowels ----
VOW={'a':(730,1090,2440,3400),'o':(480,820,2400,3200),'u':(320,720,2250,3100),'e':(530,1840,2480,3500),'i':(290,2250,3000,3700),'r':(420,1200,1650,3000),'m':(240,1000,2200,2900)}
def throat(d,f0,vow,rough=.5,breath=.25,size=1.,drive=2.2,vib=0,env_=None,jit=.03,sub=.5):
    t=T(d); ts,hz=zip(*[(a*d,b) for a,b in f0]); f=np.exp(np.interp(t,ts,np.log(hz))); nk=int(d*60)+3; f=f*(1+jit*np.interp(t,np.linspace(0,d,nk),rs.randn(nk)))*(1+vib*np.sin(2*np.pi*5.6*t)); ph=np.cumsum(f)/SR
    p=ph%1; pulse=np.where(p<.62,np.sin(np.pi*p/.62)**2,0)-.35*np.exp(-((p-.62)/.05)**2)*2; src=np.diff(pulse,prepend=0)*30/np.maximum(f/100,.4)
    src=src*(1-sub*rough*(np.floor(ph)%2)); nm=int(d*85)+3; src=src*(1-rough*.7*np.clip(np.interp(t,np.linspace(0,d,nm),rs.rand(nm)*1.3-.1),0,1)); src=pk(src)+rs.randn(len(t))*breath*.35*(.4+.6*(p<.62))
    outs=[]; 
    for v in vow: 
        y=np.zeros(len(t))
        for (F,q,g) in zip(VOW[v],(5,8,10,9),(1,.75,.4,.25)): y+=reson(src,F/size,q)*g*np.sqrt(F/500)
        outs.append(y/np.sqrt((y**2).mean()))
    if len(outs)==1: y=outs[0]
    else:
        pos=t/d*(len(outs)-1); y=sum(o*np.clip(1-np.abs(pos-i),0,1) for i,o in enumerate(outs))
    if env_ is None: env_=[(0,0),(.08,1),(.55,.85),(1,0)]
    a,b=zip(*env_); y=y*np.interp(t/d,a,b); return pk(hp(drv(y,drive),70))
B={}
_tg=None
def score(y,good,bad):
    global _tg
    import sherpa_onnx as so
    C='/tmp/au/asr/sherpa-onnx-ced-small-audio-tagging-2024-04-19/'
    if _tg is None: _tg=so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=C+'model.onnx',num_threads=4),labels=C+'class_labels_indices.csv',top_k=50))
    z=np.concatenate([np.zeros(3000),pk(y)*.7,np.zeros(max(3000,int(1.5*SR)-len(y)))]); st=_tg.create_stream(); st.accept_waveform(16000,resample_poly(z,160,441).astype(np.float32)); r=_tg.compute(st); return sum(good.get(q.name,0)*q.prob-bad.get(q.name,0)*q.prob for q in r),[(q.name,round(q.prob,2)) for q in r[:3]]
BADS={'Music':.6,'Drum machine':1,'Electronic music':1,'Synthesizer':1,'Fart':1,'Machine gun':1,'Gunshot, gunfire':.7,'Heart murmur':.6,'Drum':.6,'Speech':.4}
def best(name,f,good,g=1.,keep=1,n=46,rv=0,**k):
    c=[]
    for i in range(n): y=f(lambda a,b:rs.uniform(a,b)); c.append((*score(rvb(y,.8,rv) if rv else y,{q:1 for q in good},BADS),y))
    c.sort(key=lambda z:-z[0]); print(name,round(c[0][0],2),c[0][1],flush=True)
    for i in range(keep): put(name+(str(i+1) if keep>1 else ''),c[i][2],g,rv,**k)
def put(name,x,g=1.,rv=0,a=.0015,b=.03): B[name]=(fade(pk(rvb(x,.8,rv) if rv else x),a,b),g)
# ---------------- the hero's weapons
for i in(1,2):
    j=1+(i-1)*.12
    put(f'sw-staff{i}',mix((air(.3,.1,.05,[(0,300*j),(.12,1300*j),(.3,500)]),0,1),(air(.3,.1,.045,[(0,120),(.12,330*j),(.3,160)]),0,.7)),.55)
    put(f'sw-blade{i}',mix((air(.42,.13,.06,[(0,500*j),(.14,3000*j),(.42,900)],2),0,1),(air(.42,.12,.07,[(0,160),(.14,500),(.42,200)]),0,.6),(ring_(2300*j,.42,.12)*bell_e(.42,.16,.09),0,.16)),.6)
    put(f'sw-fast{i}',mix((air(.24,.075,.034,[(0,1400*j),(.09,5200*j),(.24,2000)],2.4),0,1),(ring_(3900*j,.24,.07)*bell_e(.24,.09,.05),0,.22)),.5)
    put(f'sw-chain{i}',mix((air(.4,.13,.06,[(0,350*j),(.14,1700*j),(.4,500)]),0,1),(chain(.24,9),.02,.12)),.58)
    put(f'sw-heavy{i}',mix((air(.5,.17,.075,[(0,140*j),(.18,760*j),(.5,180)],1),0,1),(air(.5,.17,.08,[(0,70),(.18,210*j),(.5,80)]),0,.9)),.72)
    put(f'sw-tool{i}',mix((air(.34,.11,.05,[(0,420*j),(.12,2100*j),(.34,700)],1.5),0,1),(ring_(1500*j,.34,.09)*bell_e(.34,.12,.07),0,.2)),.56)
WH=['Whack, thwack','Slap, smack','Thump, thud','Smash, crash','Crushing','Breaking','Squish','Splash, splatter','Chop','Thunk','Bang']
def hitter(r,lo=.0,edge=1.,w=1.,c=.6,d=.2):
    f=r(160,320); return mix((bp(ns(.09),r(700,2200),r(5000,11000))*e(.09,.0008,r(.006,.03)),0,edge*r(.5,1.3)),(lp(ns(.2),r(300,1100))*e(.2,.001,r(.015,.05)),0,r(.8,2.6)),(thump(f,r(60,110),.2,r(.02,.06)),0,r(.15,.7)),(wet(r(.1,.28),int(r(6,20)),r(250,500),r(1400,4200)),r(.004,.03),w*r(.4,1.2)),(crunch(r(.05,.14),int(r(8,24)),r(500,1200),r(3000,7500)),r(0,.01),c*r(.3,1.2)))
best('hit-blade',lambda r:mix((hitter(r,edge=1.4,c=.4),0,1),(ring_(r(1800,4200),.2,r(.015,.05)),0,r(.05,.22))),WH+['Sound effect'],.8,3,70)
best('hit-blunt',lambda r:hitter(r,edge=.6,c=1.1),WH,.85,3,70)
best('hit-big',lambda r:mix((hitter(r,edge=1.1,w=1.2,c=1.3),0,1),(lp(ns(.5),r(200,600))*e(.5,.002,r(.05,.12)),0,r(1,3)),(debris(r(.2,.4),int(r(8,20)),400,3000,5),.01,r(.2,.6))),WH,1,2,70)
best('gib',lambda r:mix((wet(r(.4,.8),int(r(26,60)),r(200,350),r(1500,4000)),0,1),(crunch(r(.12,.3),int(r(14,34)),600,5000),0,r(.3,1)),(lp(ns(.3),r(300,900))*e(.3,.002,.06),0,r(.8,2)),(bp(ns(.5),800,5000)*e(.5,.02,r(.05,.14)),0,r(.2,.7))),['Splash, splatter','Squish','Slosh','Crushing','Crack','Breaking','Smash, crash','Liquid'],.9,2,60)
best('body',lambda r:mix((lp(ns(.3),r(250,900))*e(.3,.002,r(.02,.07)),0,2),(thump(r(110,200),55,.2,r(.03,.06)),0,r(.2,.6)),(debris(.2,int(r(4,12)),200,1500,4),.01,r(.2,.7)),(wet(.16,5,250,1200),.03,.25)),['Thump, thud','Thunk','Whack, thwack','Bang'],.6,2)
def fire2(d,a,k,r,cr=.5): 
    m=np.interp(T(d),np.linspace(0,d,int(d*9)+4),rs.uniform(.5,1.,int(d*9)+4)); x=lp(ns(d),r(300,900))*r(1,2.4)+bp(ns(d),500,r(2500,6000))*r(.2,.7); return pk(mix((x*m*e(d,a,k),0,1),(crunch(d*.85,int(d*r(12,40)),1200,8000),0,cr*r(.1,.5))))
FI=['Fire','Crackle','Burst, pop','Steam','Whoosh, swoosh, swish']
best('x-burn',lambda r:fire2(.7,.03,r(.15,.35),r),FI,.5); best('x-ice',lambda r:mix((debris(r(.2,.4),int(r(10,26)),r(1800,3500),r(6000,10000),r(10,30)),0,1),(crunch(.1,14,2500,9000),0,r(.3,1))),['Shatter','Glass','Crack','Breaking','Crumpling, crinkling','Chink, clink'],.5)
put('x-bell',bell(392,1.1,.5),.4)
def chain2(d,n_,r,lo=900,hi=5200):
    o=np.zeros(int(d*SR)+9000)
    for i in range(n_):
        f=np.exp(r(np.log(lo),np.log(hi))); g=ring_(f,.12,r(.008,.03),((1,1),(1.37,.8),(1.83,.8),(2.6,.7),(3.7,.6)))+hp(ns(.12),2500)*np.exp(-T(.12)/.004)*.9; i0=int(rs.rand()*d*SR); o[i0:i0+len(g)]+=g*r(.2,1)
    return pk(o)
CH_=['Chink, clink','Jingle, tinkle','Clatter','Keys jangling','Coin (dropping)','Clang','Tools']
best('x-chain',lambda r:chain2(r(.25,.45),int(r(8,26)),r),CH_,.45); best('chainl',lambda r:chain2(r(.6,.9),int(r(20,60)),r),CH_,.45)
best('m-bone',lambda r:crunch(r(.08,.2),int(r(10,30)),r(600,1200),r(3000,8000)),['Crack','Crushing','Breaking','Splinter','Knock','Snap'],.5)
best('m-straw',lambda r:mix((bp(ns(.25),r(1000,2500),r(6000,10000))*e(.25,.002,r(.03,.09)),0,1),(crunch(r(.15,.25),int(r(20,60)),2200,9000),0,r(.4,1.2))),['Rustle','Rustling leaves','Crumpling, crinkling','Crushing','Whip'],.55)
best('m-stone',lambda r:mix((debris(r(.2,.4),int(r(8,24)),r(300,600),r(2000,4000),r(4,9)),0,1),(bp(ns(.06),900,7000)*e(.06,.001,r(.006,.02)),0,r(.4,1.2)),(lp(ns(.15),600)*e(.15,.001,.03),0,r(.4,1.5))),['Crushing','Breaking','Smash, crash','Crack','Thunk','Chop','Clatter'],.6)
best('m-shell',lambda r:mix((crunch(r(.06,.14),int(r(8,24)),600,r(2600,5000)),0,1),(ring_(r(400,900),.14,r(.01,.04),((1,1),(1.7,.6),(2.9,.4))),0,r(.2,.8))),['Knock','Crack','Tap','Thunk','Wood','Crushing'],.55)
best('m-metal',lambda r:mix((ring_(r(500,1100),.5,r(.05,.18),((1,1),(1.52,.8),(2.31,.8),(3.93,.6),(6.1,.4))),0,1),(bp(ns(.05),1500,9000)*e(.05,.001,r(.006,.016)),0,r(.4,1.4))),['Clang','Chink, clink','Hammer','Tools'],.45)
best('m-wood',lambda r:mix((debris(r(.08,.2),int(r(4,12)),r(200,400),r(900,2000),r(3,7)),0,1),(crunch(r(.05,.12),int(r(6,16)),900,5000),0,r(.3,1.)),(lp(ns(.1),700)*e(.1,.001,.02),0,r(.3,1.4))),['Wood','Chop','Knock','Crack','Splinter','Thunk','Breaking'],.6)
best('m-ember',lambda r:mix((fire2(.4,.005,r(.06,.14),r),0,1),(debris(.2,int(r(4,12)),500,3000,6),0,r(.2,.8))),FI+['Crushing'],.55)
best('block',lambda r:mix((ring_(r(420,980),.6,r(.08,.24),((1,1),(1.52,.8),(2.31,.8),(3.93,.7),(6.1,.5))),0,1),(debris(.12,6,300,1100,5),0,r(.3,1)),(bp(ns(.05),2000,10000)*e(.05,.001,r(.006,.016)),0,r(.5,1.4))),['Clang','Hammer','Smash, crash','Chink, clink','Bang'],.75,2)
# ---------------- moves and skills
put('note',mix((bell(392,1.1,.4),0,1),(ring_(1568,.5,.12,((1,1),(2,.4))),0,.25)),.34)
for i in(1,2): put(f'dash{i}',mix((air(.4,.1,.06,[(0,400),(.13,2600+i*300),(.4,700)]),0,1),(air(.4,.12,.09,[(0,90),(.13,260),(.4,100)]),0,.7),(bp(ns(.16),1500,6000)*e(.16,.004,.04),0,.2)),.62)
t=T(1.0); put('charge',mix((air(1.,.95,.45,[(0,180),(1,1500)],2.4),0,.5),(pk(np.sin(2*np.pi*np.cumsum(98*2**(t*1.0))/SR)+.5*np.sin(2*np.pi*np.cumsum(294*2**(t*1.0))/SR))*np.linspace(0,1,len(t))**1.5,0,.8)),.35,b=.08)
put('ready',mix((bell(587,1.,.4),0,1),(ring_(2349,.4,.12),0,.25)),.5)
put('bellswing',mix((air(.6,.13,.09,[(0,130),(.16,1100),(.6,200)]),0,.8),(bell(147,2.6,1.1),.08,1),(boomx(.8,50),.1,.7)),.95)
put('crescent',mix((air(.75,.12,.07,[(0,900),(.12,4200),(.75,500)],2),0,1),(ring_(1760,.75,.22)*bell_e(.75,.14,.16),0,.35),(pk(np.sin(2*np.pi*np.cumsum(np.interp(T(.75),[0,.1,.75],[180,520,110]))/SR))*bell_e(.75,.16,.17),0,.5),(bell(330,.75,.3),.03,.4)),.9)
put('leapup',mix((air(.55,.2,.13,[(0,150),(.3,2100),(.55,900)]),0,1),(thump(90,190,.2,.06),0,.6),(fire(.5,.12,.2),0,.4)),.7)
put('slam',mix((boomx(1.7,42),0,1),(debris(1.,36,300,2600,6),.04,.55),(fire(1.3,.02,.35),.02,.5),(ring_(300,1.,.25,((1,1),(1.52,.8),(2.31,.6),(3.93,.4))),0,.25)),1.1,.2)
for i in(1,2,3): j=.92+i*.06; put(f'spin{i}',mix((air(.42,.18,.09,[(0,300*j),(.18,1900*j),(.42,400)],1.6),0,1),(ring_(1900*j,.42,.12)*bell_e(.42,.2,.1),0,.18),(air(.42,.18,.1,[(0,120),(.18,420*j),(.42,140)]),0,.6)),.6)
put('storm',mix((move(ns(3.),[(0,250),(.5,700),(1.4,520),(2.3,900),(3,250)],1.6)*np.interp(T(3.),[0,.3,2.5,3],[0,1,.9,0]),0,1),),.5,b=.3)
put('stormend',mix((air(.9,.1,.09,[(0,2400),(.2,800),(.9,140)]),0,.9),(boomx(1.,52),.05,.9),(bell(196,1.4,.6),.05,.6)),.9)
put('tollrise',mix((air(1.05,1.0,.42,[(0,110),(1.05,2600)],1.8),0,.7),(bell(196,1.6,.8),0,.6),(bell(147,1.6,.8),.24,.8),(bell(98,1.8,.9),.48,1)),.8)
put('toll',mix((bell(65.4,5.,2.6),0,1),(bell(98,4.,1.8),.012,.7),(bell(130.8,3.,1.2),.2,.4),(boomx(2.4,36),0,1.1),(debris(1.4,40,250,2200,6),.06,.35)),1.3,.35)
put('raise',mix((throat(1.5,[(0,70),(.5,120),(1,96)],'uoa',.3,1.,.9,1.2,.02,[(0,0),(.5,.9),(1,0)]),0,.55),(air(1.5,.7,.4,[(0,300),(.8,1500),(1.5,600)],4),0,.6),(bell(294,2.,.9),.1,.8),(bell(441,1.6,.6),.32,.4),(debris(.6,12,200,900,4),.05,.5)),.8,.3)
put('rest',mix((bell(392,1.8,.8),0,.7),(bell(294,1.8,.8),.13,.8),(bell(196,2.2,1.),.28,1),(air(1.6,.5,.4,[(0,1400),(1.6,300)],3),0,.35)),.75,.3)
put('absorb',mix((air(.5,.14,.1,[(0,700),(.2,3000),(.5,1800)],5),0,.6),(ring_(1175,.6,.22,((1,1),(2,.5),(3,.3))),.05,.7),(ring_(1760,.5,.2,((1,1),(2,.4))),.12,.4)),.42)
put('revive',mix((bell(262,2.6,1.2),0,.9),(bell(392,2.4,1.),.14,.8),(bell(523,2.2,.9),.28,.7),(air(1.4,.4,.3,[(0,300),(.6,3000),(1.4,900)],2),0,.6)),.9,.3)
put('drink',mix((wet(.4,7,350,900),0,1),(ring_(1568,.7,.25,((1,1),(2,.4))),.28,.6),(ring_(2093,.7,.25,((1,1),(2,.4))),.38,.5)),.6)
put('brandy',mix((wet(.35,6,350,900),0,.9),(fire(.8,.05,.25),.28,.9)),.65); put('salt',mix((bp(ns(.6),3000,12000)*e(.6,.03,.14),0,.8),(bell(784,1.4,.6),.1,.6)),.55)
best('jar',lambda r:mix((debris(r(.25,.5),int(r(20,60)),r(2000,3500),r(7000,11000),r(10,40)),0,1),(fire2(1.1,.02,r(.25,.45),r),.03,r(.4,1.)),(crunch(.08,16,2000,9000),0,r(.4,1.))),['Shatter','Glass','Breaking','Smash, crash','Fire'],.9); put('throw',air(.36,.12,.07,[(0,300),(.14,1500),(.36,500)]),.5)
put('heart',mix((thump(75,42,.22,.06),0,1),(thump(68,40,.22,.05),.2,.7)),.7)
for i in(1,2): put(f'ouch{i}',mix((thump(150,55,.25,.08),0,1),(crunch(.06,8,900,4500),0,.5),(chain(.12,3),0,.12)),.8)
# Maren: short breaths and shouts
def mar(p,semi=0,s=1.): x=say(p,'bf_emma:.6+bf_isabella:.4',s,True); x=x[np.argmax(np.abs(x)>.06*np.abs(x).max()):]; return hp(pit(x,semi),140)
for i,(p,s,v) in enumerate([('hˈʌ',.5,1.35),('hˈɑː',.2,1.3),('hˈɛː',.6,1.35),('jˈɑː',.4,1.25)]): put(f'maren-e{i+1}',mar(p,s,v),.3)
for i,(p,s,v) in enumerate([('ˈʌ',1,1.35),('ˈaː',1.2,1.25),('ˈʊː',1,1.3)]): put(f'maren-h{i+1}',mar(p,s,v),.42)
put('maren-d',mix((mar('ˈɑːː',0,.9),0,1),(air(.9,.3,.25,[(0,900),(.9,400)],2),.3,.3)),.5,.2)
# ---------------- the world
WD=['Smash, crash','Breaking','Splinter','Wood','Crack','Crushing','Clatter','Chop']
best('crate',lambda r:mix((debris(r(.3,.6),int(r(12,34)),r(200,400),r(1200,2600),r(3,7)),0,1),(crunch(r(.12,.3),int(r(16,44)),700,6000),0,r(.5,1.4)),(lp(ns(.2),700)*e(.2,.001,r(.02,.05)),0,r(.6,1.8))),WD,.75,2,70)
best('stone',lambda r:mix((debris(r(.5,.9),int(r(18,44)),r(250,450),r(1800,3400),r(4,8)),0,1),(crunch(.2,22,500,4000),0,r(.4,1.2)),(lp(ns(.5),500)*e(.5,.002,r(.05,.12)),0,r(.8,2.4))),WD,.8)
for i in(1,2): put(f'blast{i}',mix((boomx(1.5,40+i*5),0,1),(fire(1.4,.02,.4),.01,.8),(debris(.8,18,400,3000,6),.08,.35)),1.05,.2)
best('splash',lambda r:mix((bp(ns(.9),r(300,900),r(4000,8000))*e(.9,r(.01,.05),r(.1,.25)),0,r(.5,1.2)),(lp(ns(.4),r(400,900))*e(.4,.004,r(.04,.1)),0,r(.6,1.6)),(wet(.8,int(r(24,70)),r(300,700),r(2500,5000)),r(.03,.12),r(.4,1.)),(drops(.9,int(r(10,40)),500,2400,.02),.1,r(.2,.8))),['Splash, splatter','Water','Slosh','Liquid','Pour'],.8)
best('sizzle',lambda r:mix((fire2(1.,.02,r(.2,.4),r),0,1),(bp(ns(1.),r(2500,5000),12000)*e(1.,.03,r(.2,.4)),0,r(.3,1.))),['Sizzle','Fire','Steam','Hiss','Crackle','Frying (food)'],.75)
put('bell',mix((bell(98,5.5,2.8),0,1),(bell(196,4.,1.6),.02,.6),(bell(294,3.,1.),.1,.35)),1.05,.35)
put('gate',mix((throat(1.6,[(0,46),(.4,60),(1,40)],'o',.9,.3,.7,2,0,[(0,0),(.1,1),(.8,.8),(1,0)],.12),0,.5),(debris(1.3,30,140,900,5),0,.8),(boomx(1.,48),1.1,.9)),.9,.25)
put('gateshut',mix((boomx(1.2,40),0,1),(chain(.4,12),.03,.3),(debris(.5,14,200,1100,5),.02,.5)),1.,.3)
put('chest',mix((throat(.5,[(0,150),(.6,260),(1,210)],'e',.95,.1,.7,2,0,[(0,0),(.1,.6),(.9,.8),(1,0)],.05),0,.3),(thump(150,80,.15,.04),.4,.7),(bell(523,1.8,.6),.42,.6),(bell(659,1.8,.6),.52,.6),(bell(784,2.,.7),.62,.7),(chain(.5,14),.45,.35)),.85,.25)
put('curse',mix((throat(1.8,[(0,58),(.5,82),(1,44)],'uoau',.7,.6,.8,2.5),0,1),(bell(49,2.6,1.4),0,.9),(air(1.8,.9,.6,[(0,2500),(1.8,300)],5),0,.4)),1.,.35)
best('coin',lambda r:mix((ring_(r(2200,4200),.3,r(.03,.09),((1,1),(1.53,.7),(2.4,.6),(3.1,.4))),0,1),(ring_(r(3000,5600),.26,r(.03,.08),((1,1),(1.53,.7),(2.4,.6))),r(.03,.09),r(.4,1)),(bp(ns(.03),3000,12000)*e(.03,.0005,.004),0,.5)),['Coin (dropping)','Chink, clink','Jingle, tinkle'],.28,3)
put('iron',mix((ring_(880,.5,.14),0,1),(ring_(1320,.5,.14),.07,.6)),.4); put('gear',mix((ring_(1480,.8,.2),0,.6),(bell(587,1.2,.5),0,.8),(bell(880,1.2,.5),.12,.7)),.6); put('gold',mix((bell(587,1.6,.7),0,.7),(bell(740,1.6,.7),.1,.7),(bell(880,1.6,.7),.2,.7),(bell(1175,2.,.8),.3,.8),(chain(.6,16),.3,.2)),.75,.3)
put('stepin',mix((bell(147,1.4,.7),0,1)),.4); put('wave',mix((throat(1.6,[(0,82),(.3,98),(1,92)],'oa',.35,.1,1,3,0,[(0,0),(.12,1),(.7,.8),(1,0)],.006),0,1),(throat(1.6,[(0,123),(.3,147),(1,138)],'oa',.3,.1,1,3,0,[(0,0),(.15,1),(.7,.8),(1,0)],.006),0,.6),(boomx(1.2,44),0,.6)),.8,.4)
# ---------------- menus
put('tap',mix((debris(.05,3,700,1600,7),0,1),(ring_(1250,.14,.03,((1,1),(2.4,.4))),0,.4)),.34); put('open',mix((bp(ns(.2),800,5000)*bell_e(.2,.07,.04),0,.7),(debris(.05,3,500,1200,6),.05,.8)),.36); put('page',mix((bp(ns(.34),1200,8000)*bell_e(.34,.12,.07),0,1),(bp(ns(.34),2500,9000)*bell_e(.34,.22,.03),0,.5)),.3)
put('equip',mix((chain(.16,6),0,.6),(ring_(990,.5,.13),.08,.9),(thump(170,90,.12,.03),.07,.7)),.5); put('unequip',mix((chain(.2,6),0,.8),(thump(140,70,.14,.04),.05,.8)),.4); put('buy',mix((ring_(3300,.25,.06),0,.8),(ring_(3900,.25,.06),.07,.9),(ring_(4600,.3,.07),.15,.8),(thump(150,90,.1,.03),0,.5)),.4)
put('forge',mix((ring_(1040,.9,.25,((1,1),(1.52,.8),(2.31,.8),(3.93,.7),(6.1,.5))),0,1),(bp(ns(.06),2500,11000)*e(.06,.001,.012),0,.8),(ring_(1040,.9,.25,((1,1),(1.52,.8),(2.31,.8),(3.93,.7),(6.1,.5))),.26,.8),(bell(523,1.4,.6),.3,.5)),.6); put('claim',mix((bell(392,1.4,.6),0,.8),(bell(523,1.4,.6),.1,.8),(bell(659,1.6,.7),.2,.8)),.55); put('raid',mix((bell(98,3.,1.5),0,1),(boomx(1.4,42),0,.6),(air(1.4,.5,.4,[(0,200),(.7,900),(1.4,200)]),0,.5)),.8,.3); put('no',mix((thump(130,85,.16,.05),0,1),(thump(110,75,.16,.05),.09,.8)),.35)
# ---------------- bosses
put('b-slam',mix((boomx(1.9,36),0,1),(debris(1.1,36,220,1900,6),.03,.6),(crunch(.2,20,500,3000),0,.4)),1.15,.25); put('b-sweep',mix((air(.7,.2,.11,[(0,110),(.22,900),(.7,130)],1.),0,1),(air(.7,.2,.11,[(0,60),(.22,190),(.7,60)]),0,1),(chain(.3,6),.08,.18)),.95); put('b-hook',mix((chain2(.7,60,lambda a,b:rs.uniform(a,b)),0,1),(air(.5,.12,.08,[(0,500),(.14,2600),(.5,700)]),0,.9),(ring_(660,.6,.2),.3,.5)),.85)
put('b-charge',mix(*[(thump(120,45,.2,.06),i*.16,.6+.1*i) for i in range(6)],(air(1.2,.7,.4,[(0,120),(.8,700),(1.2,300)]),0,.7)),.9); put('b-ring',mix((bell(73.4,3.2,1.5),0,1),(boomx(1.2,42),0,.8),(air(1.2,.2,.25,[(0,900),(1.2,140)]),0,.5)),1.,.25); best('b-fire',lambda r:mix((fire2(1.9,.05,r(.4,.8),r),0,1),(boomx(1.2,50),0,r(.3,.8))),['Fire','Explosion','Burst, pop','Whoosh, swoosh, swish','Eruption'],1.); put('b-graves',mix((debris(1.5,44,160,1100,5),0,1),(boomx(1.4,40),.05,.8),(throat(1.4,[(0,55),(.5,75),(1,50)],'uo',.8,.6,.8),.1,.5)),1.,.25)
put('b-call',mix((throat(1.9,[(0,62),(.25,98),(.7,92),(1,60)],'uoa',.6,.35,.85,3,.01),0,1),(throat(1.9,[(0,93),(.25,147),(.7,138),(1,90)],'uoa',.6,.35,.85,3,.01),.03,.5)),1.,.45); put('b-lob',mix((air(.5,.16,.1,[(0,160),(.18,900),(.5,260)]),0,1),(fire(.5,.05,.2),0,.4)),.8); put('b-warn',mix((air(.7,.62,.3,[(0,140),(.7,700)],3),0,1),(ring_(330,.7,.4)*np.linspace(0,1,int(.7*SR))**2,0,.4)),.45,b=.06)
put('stagger',mix((boomx(1.3,46),0,1),(bell(165,2.4,1.),0,.8),(debris(.8,20,400,2500,8),.02,.5)),1.05,.25); put('fell',mix((bell(49,6.,3.),0,1),(bell(73.4,5.,2.4),.03,.6),(boomx(3.,32),0,1.1),(debris(2.,50,180,1700,6),.12,.5),(throat(2.4,[(0,90),(.2,75),(1,34)],'aou',.85,.6,.75,3),.05,.7)),1.35,.4); put('phase',mix((throat(1.7,[(0,60),(.2,105),(.7,88),(1,50)],'oaau',.9,.4,.75,4),0,1),(boomx(1.8,38),0,.8),(bell(55,3.,1.6),0,.7)),1.2,.4)
# ---------------- enemies: n notices you, a attacks, h is hit, d dies
import glob,pickle
H={}
for f in sorted(glob.glob('/tmp/au/hunt-*.pkl')): H.update({k:[y for q,y in v] for k,v in pickle.load(open(f,'rb')).items()})
used={}
def take(src,semi,i,dur=None):
    L=H[src]; y=pit(L[i%len(L)].astype(float),semi)
    if dur and len(y)>dur*SR: y=fade(y[:int(dur*SR)],.004,dur*SR*.0+dur*.45)
    return y
def lay(y,extra): return mix((pk(y),0,1),*extra) if extra else y
def kind(k,n_,a,h,d,ex=None,g=1.,rv=.12):
    ex=ex or {}
    for s_,(src,semi,ix),gain,dur in(('n',n_,.55,None),('a',a,.6,.75),('h',h,.46,.3),('d',d,.66,None)):
        for j,i in enumerate(ix): put(f'{k}-{s_}{j+1}',lay(take(src,semi+(-.7 if j else 0),i,dur),ex.get(s_,[])),gain*g,rv if s_ in'nd' else .06,b=.05)
R_=lambda a,b:rs.uniform(a,b)
dr=lambda d,n_,lo,hi,q=5:debris(d,n_,lo,hi,q)
kind('drowned',('moan',-7,(0,4)),('groan',0,(0,3)),('hurt',0,(0,1)),('moan',-9,(1,5)),{'d':[(wet(.7,16,300,1100),.3,.3)]})
kind('reedback',('groan',-4,(1,5)),('grunt',-4,(0,3)),('grunt',-2,(1,2)),('groan',-6,(2,6)),{'d':[(dr(.5,22,350,2400),.35,.45)],'n':[(dr(.3,7,300,1200),.1,.25)]})
kind('wick',('moan',-1,(6,8)),('shriek',-4,(3,6)),('hurt',4,(2,3)),('moan',1,(7,9)),{'a':[(fire2(.4,.05,.15,R_),.1,.4)],'d':[(fire2(.8,.1,.3,R_),.2,.6)]})
kind('netter',('groan',2,(4,7)),('hurt',1,(4,5)),('hurt',3,(6,7)),('moan',-5,(2,10)),{'a':[(bp(ns(.3),700,4000)*bell_e(.3,.12,.07),.05,.4)]})
kind('tidedead',('moan',-5,(3,11)),('groan',1,(8,9)),('groan',4,(6,10)),('moan',-6,(4,12)),{s_:[(wet(.5,14,300,1500),.05,.4)] for s_ in'nahd'})
kind('moorman',('deep',0,(0,2)),('roar',-5,(3,5)),('grunt',-6,(4,5)),('roar',-8,(4,6)),{'a':[(chain2(.35,18,R_),.12,.35)],'d':[(chain2(.7,40,R_),.5,.4)],'n':[(chain2(.7,24,R_),.1,.22)]})
clk=lambda n_,sp: mix(*[(ring_(rs.uniform(700,1500),.05,.006,((1,1),(1.7,.8),(3.1,.7),(4.7,.5)))+hp(ns(.05),1500)*np.exp(-T(.05)/.003),i*sp*rs.uniform(.8,1.2),rs.uniform(.5,1)) for i in range(n_)])
hiss=lambda d,a=2500,b=9000: bp(ns(d),a,b)*bell_e(d,d*.35,d*.25)
kind('crawler',('yelp',4,(0,3)),('shriek',7,(0,2)),('yelp',7,(1,2)),('shriek',4,(1,4)),{'n':[(clk(9,.05),0,1.6),(hiss(.6),.05,.8)],'a':[(clk(5,.035),0,1),(hiss(.35,1800,8000),0,.8)],'d':[(crunch(.25,24,700,4000),.1,.9)],'h':[(clk(2,.03),0,1.2)]},.85)
ice=lambda d,n_: dr(d,n_,2200,8500,18)
kind('frozen',('moan',-2,(9,13)),('groan',-1,(10,11)),('hurt',-1,(8,9)),('groan',-3,(12,13)),{'n':[(ice(.7,14),.1,.3)],'a':[(ice(.2,7),0,.35)],'h':[(ice(.18,10),0,.5)],'d':[(ice(.8,44),.15,.8)]})
kind('cragram',('goat',0,(0,1)),('goat',-4,(2,3)),('goat',3,(4,5)),('goat',-3,(6,7)),{'a':[(dr(.35,8,250,900),0,.4)]})
kind('quarrier',('roar',-8,(0,2)),('roar',-9,(7,8)),('grunt',-8,(6,7)),('groan',-10,(0,3)),{'n':[(dr(.6,14,250,1200),.2,.3)],'h':[(dr(.15,6,350,1700),0,.5)],'d':[(boomx(1.,44),.9,.6),(dr(.7,24,250,1500),.9,.5)]})
kind('stoker',('growl',-2,(3,4)),('roar',-4,(9,10)),('grunt',-5,(8,9)),('roar',-7,(11,12)),{'n':[(fire2(1.,.2,.4,R_),0,.5)],'a':[(fire2(.7,.3,.3,R_),0,.5)],'d':[(fire2(1.2,.3,.4,R_),.1,.6)]})
kind('cinder',('dog',5,(6,8)),('yelp',2,(4,5)),('yelp',5,(6,7)),('yelp',-2,(8,9)),{'n':[(fire2(.5,.05,.2,R_),0,.4)],'a':[(bp(ns(.7),3000,11000)*np.linspace(.2,1,int(.7*SR)),0,.5)],'d':[(fire2(.6,.05,.2,R_),.05,.5)]})
rust=lambda d,n_: mix((bp(ns(d),1800,9000)*bell_e(d,d*.4,d*.25),0,.7),(crunch(d*.8,n_,2200,8000),0,.6))
kind('strawman',('moan',-3,(10,12)),('hurt',-1,(10,11)),('hurt',2,(12,13)),('moan',-4,(8,13)),{'n':[(rust(.8,24),0,1.1)],'a':[(rust(.4,14),0,1.1)],'h':[(rust(.22,14),0,1.3)],'d':[(rust(.9,46),0,1.2)]},.95)
kind('fenhound',('growl',0,(0,1)),('dog',0,(0,1)),('yelp',0,(10,11)),('howl',1,(0,1)),{'n':[(take('dog',-1,2),.75,1.)],'a':[(take('dog',0,3),.24,.9)]})
def quire(d,f,v,**k): return pk(mix(*[(throat(d,[(0,f*r*.97),(.2,f*r),(1,f*r*.94)],v,.12,.7,1.05,1.3,.012,[(0,0),(.25,1),(.7,.8),(1,0)],.008,.1),rs.rand()*.05,g) for r,g in((1,1),(1.19,.7),(1.5,.7),(2,.4))]))
for a_,b_ in((1,196),(2,175)): put(f'choir-n{a_}',quire(1.3,b_,'ua'),.5,.3); put(f'choir-a{a_}',mix((quire(.8,b_*1.33,'ae'),0,1),(take('groan',3,a_),0,.6)),.55,.2); put(f'choir-h{a_}',mix((quire(.35,b_*1.6,'e'),0,.7),(take('hurt',2,a_,.3),0,.8)),.44); put(f'choir-d{a_}',mix((quire(1.3,b_*1.26,'au'),0,.9),(take('moan',-2,a_),0,.7)),.6,.3)
kind('mourner',('howl',3,(2,3)),('howl',5,(4,5)),('yelp',-3,(12,13)),('howl',1,(6,7)),{'a':[(bell(440,1.4,.6),.1,.25)]},.9,.3)
kind('pallbearer',('deep',-1,(1,3)),('groan',-8,(4,7)),('grunt',-8,(10,11)),('deep',-2,(4,5)),{'n':[(dr(.6,8,150,700,4),.3,.5)],'a':[(dr(.3,8,200,900),.2,.5)],'h':[(dr(.12,5,200,1000),0,.6)],'d':[(boomx(.9,48),.8,.7),(dr(.5,16,200,1300),.8,.6)]})
kind('huge',('roar',-11,(1,3)),('roar',-9,(0,5)),('groan',-9,(8,9)),('roar',-12,(2,6)),{},1.1,.3)
put('net',mix((bp(ns(.3),900,5000)*e(.3,.005,.06),0,1),(debris(.2,8,500,1800,5),0,.4)),.5)
best('rock',lambda r:mix((lp(ns(.8),r(250,700))*e(.8,.002,r(.06,.16)),0,2),(debris(r(.4,.8),int(r(16,40)),r(250,450),r(1600,3400),r(3,8)),.01,r(.5,1.2)),(crunch(.15,16,500,4000),0,r(.3,1))),['Smash, crash','Crushing','Breaking','Bang','Thunk','Thump, thud','Clatter'],.85)
best('flame',lambda r:fire2(1.3,r(.08,.2),r(.6,1.),r),['Fire','Whoosh, swoosh, swish','Steam','Hiss','Crackle','Blowtorch'],.75,b=.2)
for i in(1,2,3): put(f'step{i}',mix((lp(ns(.12),700)*e(.12,.003,.022),0,1.4),(crunch(.07,8,700,3800),.004,.35)),.2)
put('fuse',mix((bp(ns(.9),3500,12000)*np.interp(T(.9),[0,.05,.9],[0,.5,1]),0,1),(crunch(.85,34,3000,9000),0,.5)),.4); put('coffin',mix((throat(.8,[(0,120),(.5,210),(1,160)],'e',.95,.1,.7,2,0,None,.06),0,.4),(debris(.4,10,200,1000,5),.55,1),(boomx(.7,55),.6,.7)),.8,.2); put('hoof',mix(*[(debris(.05,3,250,900,5),i*.1,.6+.08*i) for i in range(6)]),.55); put('arcsw',mix((air(.5,.17,.09,[(0,130),(.18,900),(.5,170)]),0,1)),.6)
# ---------------- weather and places
put('thunder',mix((boomx(3.,34),.02,1),(drv(lp(ns(3.4),260)*np.interp(T(3.4),[0,.05,.5,1.,1.5,3.4],[0,1,.5,.8,.35,0]),1.5),0,.9),(hp(ns(.25),2000)*e(.25,.001,.04),0,.5)),.95,.3); put('gust',move(ns(2.8),[(0,240),(1,800),(1.7,560),(2.8,220)],2.2)*bell_e(2.8,1.2,.7),.5); put('bubble',mix(*[(np.sin(2*np.pi*np.cumsum(np.linspace(280+i*70,620+i*110,int(.09*SR)))/SR)*bell_e(.09,.04,.022),i*.11+rs.rand()*.04,.7) for i in range(5)]),.3); put('roar',mix((fire(1.6,.25,.6),0,1),(lp(ns(1.6),160)*bell_e(1.6,.5,.4)*4,0,.8)),.7); put('fartoll',lp(rvb(bell(73.4,5.,2.6),3.,.9,2600),900),.55); put('rumble',drv(lp(ns(2.),130)*bell_e(2.,.8,.5),1.5),.6)
def loopify(x,f=1.5): k=int(f*SR); a=np.linspace(0,1,k); y=x[k:].copy(); y[-k:]=y[-k:]*np.cos(a*np.pi/2)+x[:k]*np.sin(a*np.pi/2); return y
def slow(d,n_,lo=.5,hi=1.): m=int(d*n_)+3; return np.interp(T(d),np.linspace(0,d,m),rs.uniform(lo,hi,m))
D=13.5
AMB={'stilt':mix((bp(ns(D),300,1400)*slow(D,.8),0,.35),(bp(ns(D),2500,9000)*slow(D,1.5,.6),0,.14),(drops(D,80,500,1400),0,.12),(move(ns(D),[(0,400),(4,700),(9,350),(D,400)],4),0,.25)),
 'causeway':mix((lp(ns(D),500)*(.5+.5*np.sin(2*np.pi*T(D)/6)**2),0,1.),(bp(ns(D),900,6000)*np.clip(np.sin(2*np.pi*T(D)/6-.7),0,1)**2,0,.3),(move(ns(D),[(0,500),(5,900),(9,400),(D,500)],4),0,.35)),
 'crag':mix((move(ns(D),[(0,420),(3,1000),(6,500),(10,1200),(D,420)],7),0,1.),(move(ns(D),[(0,900),(4,1500),(8,800),(D,900)],9),0,.4),(lp(ns(D),220)*slow(D,1),0,.8)),
 'works':mix((lp(ns(D),180)*slow(D,3,.7),0,1.6),(bp(ns(D),500,2500)*slow(D,6,.3),0,.14),(crunch(D-.2,220,1500,7000),0,.12)),
 'reeds':mix((bp(ns(D),1800,8000)*slow(D,1.2,.1)**1.6,0,.5),(move(ns(D),[(0,500),(6,900),(D,500)],4),0,.35),(sum(np.sin(2*np.pi*f*T(D))*(np.sin(2*np.pi*r*T(D))>.3)*np.clip(np.sin(2*np.pi*T(D)/p),0,1) for f,r,p in((4200,17,4.5),(4650,21,6.),(3900,14,3))),0,.018)),
 'chapel':mix((lp(ns(D),240)*slow(D,.6,.6),0,1.),(rvb(drops(D,22,900,2300,.02),3.,1.,5000)[:int(D*SR)],0,.5),(quire(D,98,'uou'),0,.05))}
if __name__=='__main__':
    import soundfile as sf
    gap_=.06; pos=.4; parts=[np.zeros(int(.4*SR))]; parts[0][int(.1*SR)]=.95; parts[0][int(.1*SR)+1]=-.95; tab={}; ir=None
    def lev(x): # loudness of the strongest 60 ms
        w=int(.06*SR); p=np.convolve(hp(x,120)**2,np.ones(w)/w,'same').max(); return np.sqrt(p)
    for k,(x,g) in B.items():
        q=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); last=np.nonzero(q>q.max()*.014)[0][-1]+1; x=fade(x[:last],.0005,.09 if last<len(x) else .02)
        y=x*(.26*g/lev(x)); m=np.abs(y).max(); y=np.tanh(y/.9)*.9 if m>.9 else y; y=np.pad(y,(0,int(gap_*SR))); tab[k]=[round(pos,4),round(len(x)/SR,3)]; parts.append(y); pos+=len(y)/SR
    z=np.concatenate(parts); sf.write('/tmp/au/out/sfx.wav',z,SR,subtype='PCM_16'); subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/au/out/sfx.wav','-ac','1','-c:a','libmp3lame','-b:a','96k','/tmp/au/out/sfx.mp3'],check=True)
    json.dump(tab,open('/tmp/au/out/sfx.json','w'),separators=(',',':')); print(len(tab),'sounds',round(pos,1),'s',os.path.getsize('/tmp/au/out/sfx.mp3')//1024,'KB')
    for k,x in AMB.items():
        y=loopify(x[:int(D*SR)]); y=y/np.sqrt((y**2).mean())*.05; y=np.clip(y,-.9,.9); save(np.stack([y,y],1),'amb-'+k,True,64)
