import sys,pickle
from beasts import *
def sc(y,fav):
    z=np.concatenate([np.zeros(3000),pk(y)*.6,np.zeros(max(3000,int(1.6*SR)-len(y)))])+rs.randn(3000+len(y)+max(3000,int(1.6*SR)-len(y)))*.0008; s=tg.create_stream(); s.accept_waveform(16000,resample_poly(z,160,441).astype(np.float32)); q=0;top=[]
    for e_ in tg.compute(s): q+=GOOD.get(e_.name,0)*e_.prob*(2.5 if e_.name in fav else 1)-BAD.get(e_.name,0)*e_.prob; top.append((e_.name,round(e_.prob,2)))
    return q,top[:4]
FM={'a':(700,1150,2500,3500),'o':(500,850,2450,3300),'u':(340,760,2300,3200),'e':(540,1700,2480,3500),'i':(300,2200,3000,3700),'r':(430,1250,1700,3000),'q':(620,1450,2500,3500)}
def throat2(r,d,f0,vow,size,tilt,rough,sub,breath,jit,drive,wob):
    n_=int(d*SR); t=np.arange(n_)/SR; ts,hz=zip(*f0); f=np.exp(np.interp(t/d,ts,np.log(hz)))
    def walk(rate,a): m=int(d*rate)+4; k=np.interp(t,np.linspace(0,d,m),r.randn(m)); return 1+a*k
    f=f*walk(9,wob)*walk(70,jit); ph=np.cumsum(f)/SR; cyc=np.floor(ph).astype(int); p=ph-cyc; amp=1+rough*.9*(r.rand(cyc[-1]+2)-.5)*2; oq=.55+.2*r.rand(cyc[-1]+2)*rough; q=oq[cyc]; g=np.where(p<q,(p/q)**2*(1-(p/q))*6.75,0)*np.clip(amp[cyc],0,2)*np.where(cyc%2,1-sub,1)
    src=np.diff(g,prepend=0)*60; src=lp(src,tilt,1); src=lp(src,tilt*2.5,1); nz=hp(r.randn(n_),300)*(.35+.65*g); src=src/np.sqrt((src**2).mean()+1e-9)+breath*nz/np.sqrt((nz**2).mean())*.5
    outs=[]
    for v in vow:
        y=np.zeros(n_)
        for (F,Q,G) in zip(FM[v],(4.5,6,8,8),(1,.7,.4,.22)): y+=reson(src,min(F/size,9000),Q)*G*(F/500)**.6
        y+=src*.03; outs.append(y/np.sqrt((y**2).mean()))
    pos=t/d*(len(outs)-1); y=sum(o*np.clip(1-np.abs(pos-i),0,1) for i,o in enumerate(outs)) if len(outs)>1 else outs[0]
    at=r.uniform(.02,.12); e_=np.interp(t/d,[0,at,r.uniform(.45,.7),1],[0,1,r.uniform(.6,1),0])*walk(12,.12); return pk(hp(drv(y*e_,drive),60))
AR={ # f0 range, bend, vowels, size, durations, favourites
'growl':((55,95),['ra','ro','uo','a','rar'],(.65,.9),(.5,1.2),{'Growling','Roar','Snarl'}),
'groan':((80,140),['uoa','oau','ao','o','qou'],(.85,1.05),(.6,1.3),{'Groan','Wail, moan'}),
'grunt':((90,170),['a','o','qo','ao'],(.8,1.05),(.16,.36),{'Grunt','Groan'}),
'roar':((90,180),['aqa','oao','qa','ea'],(.65,.95),(.5,1.2),{'Roar','Growling','Screaming'}),
'shriek':((330,760),['ea','iea','ae','e'],(1.0,1.5),(.3,.9),{'Screaming','Wail, moan','Yell'}),
'moan':((220,430),['uao','oau','ua','aou'],(1.0,1.25),(.6,1.5),{'Wail, moan','Crying, sobbing','Whimper','Groan'}),
'dog':((180,420),['ra','rao','ea'],(.75,1.0),(.14,.3),{'Bark','Dog','Canidae, dogs, wolves','Growling'}),
'howl':((300,560),['uou','ouo'],(.9,1.1),(.8,1.6),{'Howl','Canidae, dogs, wolves','Wail, moan'}),
'deep':((38,70),['ra','ro','uo','oa','rar'],(.5,.72),(.5,1.4),{'Growling','Roar','Groan','Roaring cats (lions, tigers)'}),
'yelp':((420,900),['i','ie','e','ea'],(1.0,1.5),(.12,.3),{'Whimper (dog)','Whimper','Screaming','Dog','Yell'}),
'hurt':((110,260),['a','ea','ae','qa'],(.85,1.1),(.2,.42),{'Grunt','Groan','Yell','Screaming'}),
'goat':((190,330),['ea','qe','a'],(.8,1.),(.4,1.),{'Goat','Bleat','Sheep'})}
if __name__=='__main__':
    N=int(sys.argv[1]); from multiprocessing import Pool
    def run(k):
        global tg
        fr,vs,sz,du,fav=AR[k]; r=np.random.RandomState(sum(map(ord,k))); c=[]
        for i in range(N):
            f=r.uniform(*fr); d=r.uniform(*du); u=r.uniform(1.,1.5); dn=r.uniform(.5,.95); pk_=r.uniform(.12,.5); a=dict(d=d,f0=[(0,f*r.uniform(.8,1)),(pk_,f*u),(1,f*dn)],vow=vs[r.randint(len(vs))],size=r.uniform(*sz),tilt=np.exp(r.uniform(np.log(500),np.log(3500))),rough=r.uniform(0,1),sub=r.uniform(0,.8)*(r.rand()<.7),breath=r.uniform(.05,1.4),jit=r.uniform(.0,.06),drive=r.uniform(1,3),wob=r.uniform(.0,.06)); seed=r.randint(1<<30)
            if k=='goat': a['trem']=1
            tr=a.pop('trem',0); y=throat2(np.random.RandomState(seed),**a)
            if tr: tt=np.arange(len(y))/SR; y=pk(y*(1-.7*(.5+.5*np.sin(2*np.pi*r.uniform(8,12)*tt))**2))
            if r.rand()<.6: y=np.pad(y,(0,5000)); y=pk(rvb(y,.5,r.uniform(.05,.2)))
            q,top=sc(y,fav); c.append((q,y.astype(np.float32),top))
        c.sort(key=lambda z:-z[0]); print(k,'|'.join(f'{z[0]:.2f} {z[2][:3]}' for z in c[:5]),flush=True); return k,[(z[0],z[1]) for z in c[:14]]
    ks=sys.argv[2].split(','); out=dict(run(k) for k in ks); pickle.dump(out,open(f'/tmp/au/hunt-{ks[0]}.pkl','wb'))
