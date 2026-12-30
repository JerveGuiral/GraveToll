"""Sounds of the northern road: six enemies, new attacks, three places. Run after fx2.py: it adds these to the end of the same sound file."""
import os,shutil,json,subprocess
S_=open('/tmp/au/fx.py').read(); exec(S_[:S_.index("if __name__=='__main__':")]); AMB.clear(); B.clear(); rs=np.random.RandomState(53); globals()['rs']=rs
def shimmer(d,f0,f1,n_,k=.3):
    o=np.zeros(int(d*SR)+9000)
    for i in range(n_): s=rs.rand()**1.2*d*.8; g=ring_(np.exp(rs.uniform(np.log(f0),np.log(f1))),.2,rs.uniform(.02,.07),((1,1),(2.76,.4),(5.4,.15))); i0=int(s*SR); o[i0:i0+len(g)]+=g*rs.uniform(.2,1)*(1-s/d*k)
    return pk(o[:int(d*SR)])
flap=lambda n_,s=.075,lo=200,hi=1500:mix(*[(bp(ns(.1),lo,hi)*bell_e(.1,.035,.02),i*s*rs.uniform(.85,1.15),rs.uniform(.5,1)) for i in range(n_)])
sand=lambda d,c=.4: mix((bp(ns(d),1400,7000)*bell_e(d,d*c,d*.28),0,.8),(lp(ns(d),500)*bell_e(d,d*c,d*.25),0,1.2))
# ---- enemies
kind('brine',('moan',-4,(5,12)),('hurt',-2,(3,8)),('hurt',1,(5,9)),('moan',-7,(6,13)),{'n':[(ice(.6,12),.1,.35)],'a':[(ice(.25,9),0,.4)],'h':[(ice(.2,14),0,.7)],'d':[(ice(.9,50),.1,.9),(sand(.8),.2,.5)]})
kind('saltmaw',('growl',-4,(5,6)),('roar',-2,(4,6)),('grunt',-3,(8,9)),('roar',-5,(9,12)),{'n':[(hiss(.7,1800,7000),0,.8),(clk(6,.05),.1,.5)],'a':[(hiss(.4,1500,6500),0,.6)],'d':[(sand(.8),.3,.6)]})
kind('bearer',('deep',-1,(6,8)),('groan',-7,(3,10)),('grunt',-7,(2,5)),('deep',-3,(7,9)),{'n':[(clk(5,.12),.1,.4)],'a':[(dr(.3,8,200,900),.2,.5)],'d':[(boomx(.9,50),.8,.7),(sand(.7),.8,.5)]})
puffx=lambda d,k: mix((lp(ns(d),1100)*e(d,.012,k),0,1),(bp(ns(d),2200,8000)*e(d,.02,k*1.3),0,.35),(wet(d*.6,16,300,1600),0,.4))
kind('sporeling',('moan',2,(4,9)),('groan',4,(5,8)),('hurt',5,(4,6)),('moan',1,(3,7)),{'n':[(wet(.6,16,250,1200),.05,.5)],'a':[(wet(.35,12,300,1500),0,.6)],'h':[(wet(.2,9,300,1800),0,.8)],'d':[(puffx(.9,.2),.15,.9)]},.9)
kind('gravemoth',('yelp',6,(2,5)),('shriek',9,(4,7)),('yelp',9,(3,7)),('shriek',5,(5,8)),{'n':[(flap(9,.06),0,1.3)],'a':[(flap(6,.05,300,2200),0,1.4)],'h':[(flap(3,.05),0,1)],'d':[(flap(10,.07),0,1.1)]},.75)
kind('rootback',('groan',-5,(2,9)),('grunt',-5,(1,4)),('grunt',-3,(0,3)),('groan',-7,(4,5)),{'n':[(dr(.4,9,250,1100),.1,.5)],'a':[(crunch(.2,12,400,2600),0,.4)],'d':[(dr(.6,26,300,2000),.3,.7)]})
kind('hookling',('groan',3,(0,6)),('shriek',-6,(1,5)),('hurt',2,(1,7)),('moan',-2,(0,10)),{'n':[(chain2(.4,12,R_),.1,.4)],'a':[(chain2(.25,14,R_),0,.6)],'d':[(chain2(.5,22,R_),.4,.4),(wet(.5,14,300,1400),.1,.4)]})
kind('redhound',('growl',2,(2,7)),('dog',-3,(4,5)),('yelp',-2,(8,11)),('howl',-3,(3,8)),{'n':[(take('dog',-4,7),.6,1.)],'a':[(take('dog',-3,8),.2,.9)],'d':[(wet(.6,16,300,1300),.2,.4)]})
kind('flenser',('deep',1,(2,5)),('roar',-6,(8,13)),('grunt',-5,(6,11)),('roar',-8,(5,10)),{'n':[(mix(*[(ring_(rs.uniform(1700,2100),.4,.12),i*.24,.7) for i in range(3)]),.1,.5)],'a':[(ring_(1900,.4,.1),.15,.25)],'d':[(wet(.8,24,250,1200),.2,.5),(boomx(.8,50),.7,.5)]})
# their short cries are picked by ear from many takes: anything comical is thrown out
GD={'Grunt':1,'Groan':1,'Growling':1,'Screaming':.8,'Yell':.8,'Roar':1,'Snarl':1,'Animal':.4,'Crushing':.5,'Shatter':.6,'Breaking':.6,'Whimper':.5}; BD={'Fart':2.5,'Oink':2,'Pig':1.5,'Quack':2,'Duck':1.5,'Burping, eructation':2,'Music':.7,'Buzz':.6,'Boing':1,'Owl':.8,'Hoot':1,'Gunshot, gunfire':.5}
def pickh(k,s_,srcs,lo,hi,dur,gain,ex):
    c=[]
    for i in range(44):
        y=lay(take(srcs[rs.randint(len(srcs))],rs.uniform(lo,hi),rs.randint(14),dur),ex()); c.append((score(y,GD,BD),y))
    c.sort(key=lambda z:-z[0][0]); print(k,s_,round(c[0][0][0],2),c[0][0][1],flush=True)
    for j in(0,1): put(f'{k}-{s_}{j+1}',c[j][1],gain,.06,b=.05)
pickh('brine','h',['grunt','groan','roar'],-3,2,.3,.46,lambda:[(ice(.2,14),0,.7)]); pickh('brine','a',['roar','hurt','shriek'],-7,0,.7,.6,lambda:[(ice(.25,9),0,.4)])
pickh('saltmaw','h',['roar','growl','shriek'],-6,2,.3,.46,lambda:[(hiss(.25,1800,7000),0,.5)]); pickh('saltmaw','a',['roar','growl'],-4,1,.7,.6,lambda:[(hiss(.4,1500,6500),0,.6)])
pickh('sporeling','h',['grunt','moan','shriek'],-3,5,.3,.42,lambda:[(wet(.18,7,400,1800),0,.4)]); pickh('hookling','h',['grunt','roar','shriek'],-4,4,.3,.46,lambda:[(chain2(.15,6,R_),0,.25)]); pickh('hookling','a',['shriek','roar'],-7,1,.7,.6,lambda:[(chain2(.25,14,R_),0,.5)])
pickh('flenser','h',['grunt','roar','deep'],-8,-3,.32,.46,lambda:[(ring_(1900,.2,.05),0,.2)])
# ---- what weapons sound like on them
best('m-soft',lambda r:mix((wet(r(.12,.22),int(r(10,24)),r(200,400),r(1200,2400)),0,1),(lp(ns(.15),r(500,1000))*e(.15,.002,r(.02,.05)),0,r(1,2))),['Squish','Splash, splatter','Slap, smack','Thump, thud','Gush'],.55)
# ---- attacks and events
put('puff',puffx(1.1,.24),.6,.15); put('gush',mix((bp(ns(1.3),250,2600)*e(1.3,.05,.3),0,1),(wet(1.2,60,200,1700),0,.9),(lp(ns(1.2),240)*e(1.2,.03,.3),0,1.6)),.75,.15)
put('dig',mix((sand(1.,.3),0,1),(dr(.8,24,200,1200),0,.6),(lp(ns(.9),150)*bell_e(.9,.3,.2)*3,0,.7)),.6); put('burst',mix((boomx(1.,55),0,1),(sand(.9,.12),0,.9),(dr(.7,26,350,2600,7),.03,.8)),.95,.12)
for i in(1,2): put(f'spikes{i}',mix((boomx(.8,60),0,.8),*[(mix((ice(.18,8),0,1),(crunch(.08,10,900,5000),0,.8)),i_*.035,1-.05*i_) for i_ in range(9)],(shimmer(.7,1400,4800,18),.1,.25)),.85,.15)
put('bite',mix((boomx(.8,50),0,1),(mix(*[(crunch(.06,14,700,4200),j*.018,1) for j in range(3)]),0,1.1),(wet(.5,30,220,1500),.03,.8),(throat(.6,[(0,80),(1,50)],'a',.8,.6,.7,3),.02,.5)),1.05,.15)
# ---- the places
AMB.update({'pale':mix((move(ns(D),[(0,260),(3,620),(7,330),(10,760),(D,260)],5),0,1.),(bp(ns(D),3500,10000)*slow(D,1.2,.1)**2,0,.4),(lp(ns(D),200)*slow(D,1),0,.6),(rvb(mix(*[(bell(1318*rs.uniform(.97,1.03),1.2,.4),rs.uniform(.5,11),rs.uniform(.3,1)) for _ in range(5)],(np.zeros(int(D*SR)),0,1)),2.,.8,5000)[:int(D*SR)],0,.1)),
 'moth':mix((lp(ns(D),320)*slow(D,.7,.6),0,1.),(sum(np.sin(2*np.pi*f*T(D))*(np.sin(2*np.pi*r*T(D))>.4)*np.clip(np.sin(2*np.pi*T(D)/p),0,1) for f,r,p in((3100,13,5.4),(3650,19,6.75),(2700,9,4.5))),0,.022),(rvb(drops(D,16,700,1900,.03),3.,1.,4200)[:int(D*SR)],0,.4),(mix(*[(flap(int(rs.uniform(4,9)),.05,300,1700),rs.uniform(0,12),rs.uniform(.2,.7)) for _ in range(9)],(np.zeros(int(D*SR)),0,1))[:int(D*SR)],0,.2)),
 'red':mix((lp(ns(D),220)*slow(D,1.5,.6),0,1.),(bp(ns(D),900,5200)*slow(D,3,.6),0,.16),(drops(D,120,350,1100),0,.2),(rvb(mix(*[(bell(98,4.,2.),k_,.7) for k_ in(1.,7.)],(np.zeros(int(D*SR)),0,1)),2.5,1.,2200)[:int(D*SR)],0,.12),(rvb(mix(*[(chain(.4,7),rs.uniform(0,12),rs.uniform(.2,.6)) for _ in range(6)],(np.zeros(int(D*SR)),0,1)),1.6,.8,3500)[:int(D*SR)],0,.09))})
if __name__=='__main__':
    import soundfile as sf; O='/tmp/au/out/'
    if not os.path.exists(O+'base2.wav'): shutil.copy(O+'sfx.wav',O+'base2.wav'); shutil.copy(O+'sfx.json',O+'base2.json')
    z0,_=sf.read(O+'base2.wav'); tab=json.load(open(O+'base2.json')); pos=len(z0)/SR; parts=[z0]
    def lev(x): w=int(.06*SR); p=np.convolve(hp(x,120)**2,np.ones(w)/w,'same').max(); return np.sqrt(p)
    for k,(x,g) in B.items():
        q=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); last=np.nonzero(q>q.max()*.014)[0][-1]+1; x=fade(x[:last],.0005,.09 if last<len(x) else .02)
        y=x*(.26*g/lev(x)); m=np.abs(y).max(); y=np.tanh(y/.9)*.9 if m>.9 else y; y=np.pad(y,(0,int(.06*SR))); tab[k]=[round(pos,4),round(len(x)/SR,3)]; parts.append(y); pos+=len(y)/SR
    z=np.concatenate(parts); sf.write(O+'sfx.wav',z,SR,subtype='PCM_16'); subprocess.run(['ffmpeg','-y','-v','error','-i',O+'sfx.wav','-ac','1','-c:a','libmp3lame','-b:a','96k',O+'sfx.mp3'],check=True)
    json.dump(tab,open(O+'sfx.json','w'),separators=(',',':')); print(len(B),'new,',len(tab),'sounds',round(pos,1),'s',os.path.getsize(O+'sfx.mp3')//1024,'KB')
    for k,x in AMB.items():
        y=loopify(x[:int(D*SR)]); y=y/np.sqrt((y**2).mean())*.05; y=np.clip(y,-.9,.9); save(np.stack([y,y],1),'amb-'+k,True,64)
