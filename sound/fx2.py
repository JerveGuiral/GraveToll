"""Sounds for the sword, scythe, daggers, bow and wand and their skills. Run after fx.py: it adds these to the end of the same sound file."""
import re,os,shutil
S_=open('/tmp/au/fx.py').read(); H=S_[:S_.index("# ---------------- the hero's weapons")]; exec(H)
for d in('def hitter(','def fire2(','def quire('): exec(S_[(i:=S_.index('\n'+d)+1):re.search(r'\n(?=[a-zA-Z#])',S_[i:]).start()+i])
WH=['Whack, thwack','Slap, smack','Thump, thud','Smash, crash','Crushing','Breaking','Squish','Splash, splatter','Chop','Thunk','Bang']
rs=np.random.RandomState(29); globals()['rs']=rs
def pluck(f,d,k,bright=.5):
    n_=int(SR/f); b=lp(rs.randn(n_),900+9000*bright); o=np.zeros(int(d*SR)); o[:n_]=b
    for i in range(n_,len(o)): o[i]=(.5*o[i-n_]+.5*o[i-n_-1 if i>n_ else 0])*k
    return pk(o)
def creak(d,f0,f1,q=9):
    t=T(d); f=np.interp(t,[0,d],[f0,f1])*(1+.12*np.interp(t,np.linspace(0,d,int(d*40)+3),rs.randn(int(d*40)+3))); ph=np.cumsum(f)/SR; x=np.diff(np.floor(ph),prepend=0)*rs.uniform(.5,1,len(t)); return pk(sum(reson(x,F,q)*g for F,g in((430,1),(980,.8),(1900,.5),(3300,.25))))
def shimmer(d,f0,f1,n_,k=.3): # many small glassy tones
    o=np.zeros(int(d*SR)+9000)
    for i in range(n_): s=rs.rand()**1.2*d*.8; g=ring_(np.exp(rs.uniform(np.log(f0),np.log(f1))),.2,rs.uniform(.02,.07),((1,1),(2.76,.4),(5.4,.15))); i0=int(s*SR); o[i0:i0+len(g)]+=g*rs.uniform(.2,1)*(1-s/d*k)
    return pk(o[:int(d*SR)])
def spark(d,n_,k=.02): # electricity: torn clicks over a hum
    x=np.zeros(int(d*SR)+4000)
    for i in range(n_): s=rs.rand()**1.6*d*.85; w=int(rs.uniform(.001,.012)*SR); i0=int(s*SR); x[i0:i0+w]+=rs.randn(w)*rs.uniform(.3,1)*np.exp(-np.arange(w)/(w*.4))
    x=x[:int(d*SR)]; h=np.sign(np.sin(2*np.pi*110*T(d)))*np.interp(T(d),np.linspace(0,d,int(d*70)+3),rs.rand(int(d*70)+3)**3); return pk(mix((hp(x,1100),0,1),(bp(h,700,5200)*e(d,.002,d*.35),0,.55)))
def blade(d,c,w,lo,hi,f): return pk(mix((air(d,c,w,[(0,lo),(c*1.1,hi),(d,lo*1.4)],2.2),0,1),(ring_(f,d,.16)*bell_e(d,c*1.15,w*1.5),0,.22)))
def cut(d,at): return sum(0 for _ in()) or pk(mix(*[(blade(.22,.06,.03,1300*rs.uniform(.8,1.3),5200*rs.uniform(.8,1.2),rs.uniform(2600,4200)),s,g) for s,g in at]))
# ---- plain attacks
for i in(1,2):
    j=1+(i-1)*.16
    put(f'sw-knife{i}',mix((air(.17,.05,.022,[(0,2200*j),(.06,7200*j),(.17,3000)],2.6),0,1),(ring_(5200*j,.17,.05)*bell_e(.17,.06,.035),0,.2)),.42)
    put(f'bow{i}',mix((pluck(98*j,.4,.985,.35)*e(.4,.001,.09),0,1),(thump(190*j,80,.12,.03),0,.7),(air(.3,.07,.05,[(0,900),(.08,4200*j),(.3,1500)],1.7),.01,.75),(crunch(.04,5,900,4000),0,.3)),.62)
put('bowdraw',mix((creak(.32,38,110),0,.8),(bp(ns(.32),500,2600)*bell_e(.32,.2,.1),0,.3)),.3)
put('bowbig',mix((pluck(65,.8,.99,.3)*e(.8,.001,.2),0,1),(boomx(.8,62),0,.75),(air(.7,.14,.12,[(0,500),(.15,3600),(.7,700)],1.4),0,1),(ring_(1500,.7,.2)*bell_e(.7,.14,.14),0,.15)),.95,.2)
best('arrowhit',lambda r:mix((hitter(r,edge=1.2,w=.9,c=.5),0,1),(debris(r(.05,.1),int(r(3,7)),300,1400,6),0,r(.4,1.1)),(pluck(r(120,210),.16,.95,.2),0,r(.1,.3))),WH+['Arrow'],.62,2,40)
for i in(1,2): put(f'bolt{i}',mix((air(.34,.05,.06,[(0,500*i**.2),(.06,2600),(.34,700)],1.6),0,1),(fire(.34,.01,.1),0,.7),(np.sin(2*np.pi*np.cumsum(np.interp(T(.34),[0,.05,.34],[320,720*i**.15,260]))/SR)*e(.34,.01,.07),0,.3)),.5,.12)
put('boltbig',mix((air(.7,.1,.13,[(0,250),(.12,1900),(.7,350)],1.2),0,1),(fire(.7,.03,.22),0,.95),(thump(160,60,.4,.1),0,.7),(shimmer(.5,900,2600,9),.02,.18)),.8,.2)
best('bolthit',lambda r:mix((fire2(.4,.003,r(.05,.12),r),0,1),(lp(ns(.2),r(500,1200))*e(.2,.001,.03),0,r(.8,1.8)),(crunch(.08,int(r(6,16)),1200,7000),0,r(.3,.8))),['Burst, pop','Fire','Crackle','Whoosh, swoosh, swish','Explosion','Thump, thud'],.55,2,40)
# ---- sword
put('passing',mix((air(.6,.13,.08,[(0,400),(.14,4600),(.6,700)],1.8),0,1),(blade(.5,.14,.05,900,6000,3100),.02,.7),(thump(120,60,.2,.05),0,.5),(chain(.12,4),.3,.1)),.85,.15)
put('guard',mix((blade(.3,.08,.05,700,3600,2100),0,.6),(ring_(1240,1.1,.36,((1,1),(1.51,.6),(2.32,.7),(3.9,.4))),.07,.55),(bell(784,1.1,.4),.07,.35)),.6,.25)
put('answer',mix((ring_(720,1.1,.24,((1,1),(1.52,.9),(2.31,.8),(3.93,.7),(6.1,.5))),0,1),(bp(ns(.08),1500,11000)*e(.08,.001,.012),0,1.1),(boomx(.9,58),.02,.9),(blade(.5,.1,.06,800,5400,2900),.05,.9)),1.,.25)
put('verse',mix((blade(.9,.5,.3,1500,5200,2400),0,.6),(bell(392,1.6,.8),0,.6),(quire(1.4,196,'uo'),0,.35),(air(.9,.5,.25,[(0,200),(.6,2600),(.9,900)]),0,.5)),.85,.35)
put('choir',mix((quire(1.3,220,'ou'),0,.6),*[(blade(.3,.07,.05,1800,6200,3000+300*i),.08*i,.35) for i in range(6)],(shimmer(.9,1600,4200,14),.1,.2)),.75,.35)
put('spear',mix((air(.7,.12,.1,[(0,400),(.13,3800),(.7,600)],1.7),0,1),(bell(392,1.1,.45),.03,.4),(ring_(2100,.7,.25)*bell_e(.7,.16,.15),0,.3),(thump(150,60,.25,.07),0,.6)),.88,.2)
# ---- scythe
put('reap',mix((air(.85,.26,.16,[(0,130),(.28,1500),(.85,260)],1.1),0,1),(blade(.8,.28,.12,500,3300,1500),0,.75),(lp(ns(.6),260)*bell_e(.6,.28,.14),0,.8)),.95,.15)
put('round',mix((blade(.4,.1,.07,500,3000,1700),0,1),*[(air(.22,.09,.05,[(0,260),(.09,1500),(.22,300)]),.2+.13*i,.7-.09*i) for i in range(5)]),.75,.1)
put('catch',mix((thump(210,120,.12,.03),0,1),(debris(.06,4,300,1200,6),0,.7),(ring_(1900,.4,.12),.01,.3)),.5)
D2=1.9; put('siphon',mix((move(ns(D2),[(0,240),(.5,520),(1.3,900),(D2,1500)],3)*np.interp(T(D2),[0,.25,1.6,D2],[0,1,.9,0]),0,1),(throat(D2,[(0,110),(.6,165),(1,240)],'uoa',.7,.8,.9,1.6,.02,[(0,0),(.3,.8),(.85,1),(1,0)]),0,.28),(wet(1.6,30,300,1800),.1,.35)),.55,.25,b=.2)
def caw(p,d=.34): return throat(d,[(0,p*.92),(.2,p*1.12),(.7,p),(1,p*.8)],'ea',.85,.55,.62,3.2,0,[(0,0),(.07,1),(.6,.85),(1,0)],.05,.3)
flap=lambda n_,s=.075:mix(*[(bp(ns(.09),260,2200)*bell_e(.09,.03,.018),i*s*rs.uniform(.85,1.15),rs.uniform(.5,1)) for i in range(n_)])
put('crows',mix((flap(16),0,.9),(caw(520),.1,.7),(caw(610,.28),.42,.55),(caw(470,.38),.62,.6),(air(.9,.3,.25,[(0,300),(.4,900),(.9,300)]),0,.35)),.75,.25)
for i,p in((1,540),(2,450),(3,630)): put(f'caw{i}',mix((caw(p,.3),0,1),(flap(4),0,.35)),.4,.2)
put('moonrise',mix((quire(1.7,110,'uoa'),0,.8),(bell(196,1.9,1.),0,.6),(move(ns(1.6),[(0,160),(1.2,900),(1.6,2400)],2)*np.interp(T(1.6),[0,1.3,1.6],[0,1,0]),0,.8),(lp(ns(1.7),110)*bell_e(1.7,1.2,.4)*3,0,.7)),.95,.35)
# ---- daggers
put('knives',mix(*[(air(.16,.04,.02,[(0,2400),(.05,rs.uniform(5000,8000)),(.16,3200)],2.4),i*.018,rs.uniform(.5,1)) for i in range(7)],(chain(.08,5),0,.12)),.62)
put('shade',mix((air(.4,.22,.1,[(0,2600),(.22,500),(.4,160)],1.3),0,1),(lp(ns(.4),300)*bell_e(.4,.2,.08),0,1),(blade(.24,.06,.03,1600,7000,3600),.2,.9)),.75,.15)
put('dance',cut(1.4,[(.09*i,rs.uniform(.6,1)) for i in range(16)]),.55,.1)
put('mark',mix((knv:=air(.16,.04,.02,[(0,2400),(.05,6500),(.16,3000)],2.4),0,.8),(knv,.05,.6),(bell(1174,.9,.3),.06,.6),(throat(.5,[(0,200),(1,170)],'u',.2,1.4,.8,1.2),.03,.25)),.5,.3)
put('markpop',mix((bell(587,.8,.22),0,.6),(boomx(.55,75),0,.9),(wet(.3,16,300,2600),.01,.7),(bp(ns(.07),1500,10000)*e(.07,.001,.012),0,.8)),.85,.12)
put('smoke',mix((lp(ns(1.1),900)*e(1.1,.03,.28),0,1),(bp(ns(1.1),1800,7000)*e(1.1,.05,.3),0,.35),(thump(130,60,.2,.06),0,.8)),.6,.15)
put('hundred',mix((air(.35,.2,.08,[(0,3000),(.2,500),(.35,150)]),0,.7),(cut(1.6,[(.3+.055*i,rs.uniform(.5,1)) for i in range(22)]),0,1),(bell(392,1.4,.6),.05,.3)),.8,.2)
# ---- bow
def rain_(d,n_): return mix(*[(mix((air(.14,.03,.02,[(0,6000),(.05,3000),(.14,1200)],2),0,.8),(debris(.04,3,300,1500,5),.05,.8)),rs.rand()*d,rs.uniform(.3,1)) for i in range(n_)])
put('arrowrain',mix((rain_(1.7,46),0,1),(bp(ns(1.9),900,4200)*bell_e(1.9,.7,.5),0,.4)),.62,.12)
put('snare',mix((ring_(620,.5,.13,((1,1),(1.52,.8),(2.31,.8),(3.93,.6))),0,.9),(chain(.35,9),.02,.4),(thump(170,80,.15,.04),0,.8)),.6,.12)
put('snaretoll',mix((bell(392,1.9,.8),0,1),(boomx(.9,56),0,.9),(chain(.3,8),.02,.15)),.95,.25)
# ---- wand
put('flare',mix((fire(.8,.04,.28),0,1),(air(.8,.12,.14,[(0,260),(.14,1500),(.8,400)],1.2),0,.9),(thump(140,60,.3,.08),0,.6)),.75,.15)
put('flareburst',mix((boomx(1.1,46),0,1),(fire(1.1,.005,.34),0,1),(debris(.4,12,300,2200,5),.02,.35)),1.,.2)
for i in(1,2): put(f'zap{i}',mix((spark(.5,46),0,1),(bp(ns(.05),1200,12000)*e(.05,.0005,.012),0,1.2),(thump(170,60,.2,.05),0,.6)),.8,.15)
for i in(1,2,3): put(f'zapjump{i}',mix((spark(.18,16),0,1),(bp(ns(.03),2000,12000)*e(.03,.0005,.006),0,.9)),.45,.08)
put('frost',mix((air(1.,.16,.16,[(0,6500),(.2,3200),(1.,1200)],1.3),0,.8),(shimmer(1.,1700,6200,34),.02,.6),(debris(.5,16,1800,7000,16),.12,.5),(bell(784,1.2,.5),0,.25),(lp(ns(.4),300)*e(.4,.004,.09),0,.8)),.8,.3)
put('starcall',mix((shimmer(1.1,900,3200,22),0,.7),(bell(392,1.4,.7),0,.5),(move(ns(1.1),[(0,300),(.8,2600),(1.1,3400)],2)*np.interp(T(1.1),[0,.8,1.1],[0,1,0]),0,.8)),.6,.3)
best('starfall',lambda r:mix((boomx(r(.7,1.),r(42,60)),0,1),(fire2(.7,.004,r(.12,.25),r),0,r(.6,1.2)),(debris(r(.25,.5),int(r(8,22)),300,2600,5),.01,r(.3,.9))),['Explosion','Burst, pop','Boom','Smash, crash','Thump, thud','Fire'],.85,2,24)
D3=1.9; put('hollow',mix((drv(sweep(D3,38,62,1.)*np.interp(T(D3),[0,.3,1.7,D3],[0,.8,1,0]),1.5),0,.9),(move(ns(D3),[(0,900),(1.5,220),(D3,140)],4)*np.interp(T(D3),[0,.3,1.7,D3],[0,.7,1,0]),0,.8),(quire(D3,82,'uu'),0,.45),(shimmer(1.7,500,1500,16),0,.12)),.7,.25,b=.15)
put('hollowburst',mix((boomx(1.6,36),0,1.1),(air(1.,.06,.18,[(0,4000),(.1,1400),(1.,200)],1.),0,.8),(bell(196,1.6,.6),0,.35),(debris(.5,14,300,2400,5),.02,.3)),1.05,.3)
put('dawn',mix((quire(1.9,196,'oua'),0,.8),(bell(784,1.9,1.),0,.35),(bell(1174,1.6,.8),.25,.25),(shimmer(1.6,1200,4800,30),.1,.3),(move(ns(1.4),[(0,300),(.9,3200),(1.4,5000)],1.8)*np.interp(T(1.4),[0,.95,1.4],[0,1,0]),0,.55)),.8,.4)
if __name__=='__main__':
    import soundfile as sf; O='/tmp/au/out/'
    if not os.path.exists(O+'base.wav'): shutil.copy(O+'sfx.wav',O+'base.wav'); shutil.copy(O+'sfx.json',O+'base.json')
    z0,_=sf.read(O+'base.wav'); tab=json.load(open(O+'base.json')); pos=len(z0)/SR; parts=[z0]
    def lev(x): w=int(.06*SR); p=np.convolve(hp(x,120)**2,np.ones(w)/w,'same').max(); return np.sqrt(p)
    for k,(x,g) in B.items():
        q=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); last=np.nonzero(q>q.max()*.014)[0][-1]+1; x=fade(x[:last],.0005,.09 if last<len(x) else .02)
        y=x*(.26*g/lev(x)); m=np.abs(y).max(); y=np.tanh(y/.9)*.9 if m>.9 else y; y=np.pad(y,(0,int(.06*SR))); tab[k]=[round(pos,4),round(len(x)/SR,3)]; parts.append(y); pos+=len(y)/SR
    z=np.concatenate(parts); sf.write(O+'sfx.wav',z,SR,subtype='PCM_16'); subprocess.run(['ffmpeg','-y','-v','error','-i',O+'sfx.wav','-ac','1','-c:a','libmp3lame','-b:a','96k',O+'sfx.mp3'],check=True)
    json.dump(tab,open(O+'sfx.json','w'),separators=(',',':')); print(len(B),'new,',len(tab),'sounds',round(pos,1),'s',os.path.getsize(O+'sfx.mp3')//1024,'KB'); print({k:tab[k][1] for k in B})
