"""Gravetoll bosses: the Ferryman, the Wickmother and Sexton Crail. python bosses.py <kind> [prev]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
IRON=hexc(0x4a5058);IROND=hexc(0x1f2329);RUST=hexc(0x6a3c24);RUSTD=hexc(0x2a1a16);BONE=hexc(0xc9bd9c);BONED=hexc(0x8f8265);INK=hexc(0x08080a);BRZ=hexc(0x9c6a34);BRZD=hexc(0x43290f);ROPE=hexc(0x4a3a28);WOOD=hexc(0x3a2a20);WOODD=hexc(0x1a1310)
TEAL=hexc(0x6fffe2);EMB=hexc(0xff7a2a);EMBL=hexc(0xffc860);WAX=hexc(0xcdb892);WAXD=hexc(0x6b5236);CLAY=hexc(0x5a4a3a)
K=lambda v,a,b:max(0,min(1,(v-a)/(b-a)))
def limbs(c,w,m,leg,skin,cloth,sleeve,boots=None):
    for s,k in(('L',1),('R',-1)):
        T=['thigh'+s,'shin'+s]; x=.1*w
        c.add(*loft([((k*.085*w,0,.96),(.1*w*leg,.108*leg)),((k*.095*w,0,.82),(.102*w*leg,.104*leg)),((k*x,-.006,.64),(.084*w*leg,.086*leg)),((k*x,-.01,.5),(.078*w*leg,.08*leg)),((k*x,.004,.3),(.082*w*leg,.086*leg),lambda t:1+.09*math.sin(t*5)),((k*x,.006,.17),(.08*w*leg,.086*leg),lambda t:1+.13*math.sin(t*5+1))],12,caps=(True,False)),cloth,['hips']+T)
        c.add(*loft([((k*x,.006,.34),(.056*leg*w,.062*leg)),((k*x,.012,.2),(.05*leg*w,.056*leg)),((k*x,.012,.06),(.056*leg*w,.07*leg))],10),boots or skin,T)
        c.add(*loft([((k*x,.08*leg,.045),(.034*leg,.03)),((k*x,.02,.06),(.054*leg,.055)),((k*(x+.01),-.08*leg,.045),(.062*leg,.042)),((k*(x+.016),-.15*leg,.03),(.056*leg,.028)),((k*(x+.018),-.19*leg,.022),(.02,.012))],10,ref=V((0,0,1))),boots or skin,['foot'+s,'shin'+s])
        sh=c.bones['uarm'+s][0]; el=c.bones['farm'+s][0]; ha=c.bones['hand'+s][0]; he=c.bones['hand'+s][1]; A=['uarm'+s,'farm'+s]
        L=lambda a,b,t:a+(b-a)*t
        c.add(*loft([(sh+V((-k*.05*w,0,.01)),(.06*m,.066*m)),(sh+V((k*.004,0,-.01)),(.082*m,.084*m)),(L(sh,el,.45),(.066*m,.07*m)),(L(sh,el,.85),(.048*m,.05*m)),(L(el,ha,.12),(.056*m,.058*m)),(L(el,ha,.5),(.052*m,.054*m)),(L(el,ha,.9),(.036*m,.04*m)),(ha,(.034*m,.042*m)),(L(ha,he,.45),(.034*m,.052*m)),(L(ha,he,.85),(.026*m,.046*m))],12),lambda p,s=s:sleeve(p) if p.z>L(el,ha,.35).z else skin(p),['chest']+A+['hand'+s])
        for i in range(4):
            y=-.05*m+i*.03*m; q=L(ha,he,.8); c.add(*lock((q+V((0,y,.0)),q+V((k*.012*m,y,-.05*m)),q+V((-k*.004,y-.006,-.1*m)),q+V((-k*.03*m,y-.01,-.12*m))),.0185*m,.95,6,6),skin,['hand'+s],sub=0)
        q=L(ha,he,.4); c.add(*lock((q+V((-k*.01,-.04*m,.0)),q+V((-k*.03*m,-.08*m,-.03*m)),q+V((-k*.036*m,-.085*m,-.07*m)),q+V((-k*.03*m,-.08*m,-.1*m))),.019*m,.95,6,5),skin,['hand'+s],sub=0)
def torso(c,w,rs,col,bones=('hips','spine','chest')): c.add(*loft([((0,y,z),(rx*w,ry)) for z,y,rx,ry in rs],18,n=2.25),col,list(bones))
def skirt(c,rs,col,n=22,arc=(0,360),tear=.12,solid=.014,bones=('hips','thighL','thighR'),seed=1):
    vs=[];fs=[];a0,a1=arc; full=a1-a0>=360; m=n if full else n+1
    for j,(z,rx,ry,y) in enumerate(rs):
        t=j/(len(rs)-1)
        for i in range(m):
            a=R(a0+(a1-a0)*i/n); f=1+.05*t*math.sin(i*2.3+seed); vs.append(V((math.cos(a)*rx*f,y-math.sin(a)*ry*f,z+(t**3)*tear*abs(((i*.37+seed*.13)%1)*2-1))))
    for j in range(len(rs)-1):
        for i in range(n): a,b=j*m+i,j*m+(i+1)%m; fs.append((a,b,b+m,a+m))
    c.add(vs,fs,col,list(bones),solid=solid)
def head(c,hc,hr,col,brush=None,eyes=TEAL,er=.02,ex=.36,ez=.02):
    br=brush or [((.37,-.85,.02),.32,(0,.42,.0)),((.5,-.72,-.42),.3,(-.06,.2,0)),((.33,-.88,.27),.28,(.0,-.24,-.08)),((0,-.95,-.2),.15,(0,.2,0)),((.55,-.65,-.24),.28,(.07,-.12,.02)),((.72,-.3,-.5),.4,(-.16,0,0))]
    c.add(*sculpt(hc,hr,br,4,lambda q:V((q.x*(1-.3*max(0,-q.z)**1.3),q.y*.94,q.z))),col,['head'],sub=0)
    for k in(1,-1): c.add(*ell((hc.x+k*ex*hr[0],hc.y-hr[1]*.72,hc.z+ez*hr[2]),(er,er*.8,er*.7),8,6),eyes,['head'],sub=0,glow=True)
def chain(c,pts,r,col,bones):
    M=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        a,b=V(a),V(b); d=(b-a); u=d.normalized(); s=u.cross(V((0,0,1)) if abs(u.z)<.8 else V((1,0,0))).normalized(); t=u.cross(s) if i%2 else s; m=(a+b)/2; q=[]
        for j in range(8): g=2*math.pi*j/8; q.append(m+u*math.cos(g)*d.length*.66+t*math.sin(g)*r*2)
        vs=[];fs=[]
        for j in range(8):
            n_=(q[j]-m).normalized(); o=u.cross(t).normalized()
            for e in range(4): g=math.pi/2*e; vs.append(q[j]+n_*math.cos(g)*r*.7+o*math.sin(g)*r*.7)
        for j in range(8):
            for e in range(4): fs.append((j*4+e,((j+1)%8)*4+e,((j+1)%8)*4+(e+1)%4,j*4+(e+1)%4))
        M.append((vs,fs))
    c.add(*join(*M),col,bones,sub=0,smooth=False)
def path(pts,n):
    P=[V(p) for p in pts]; out=[]
    for i in range(n):
        t=i/(n-1)*(len(P)-1); j=min(int(t),len(P)-2); f=t-j; out.append(P[j]+(P[j+1]-P[j])*f)
    return out
def wbone(c):
    h=(c.bones['handR'][0]+c.bones['handR'][1])/2; c.bone('weapon',(h.x,h.y,h.z),(h.x,h.y-.28,h.z),'handR'); return h.x,h.y,h.z
def ferryman():
    random.seed(4); c=Char('ferryman'); w=1.02; c.warp=tall(1.3,.82,1.0); skeleton(c,1.0,w,((.2,1.41),(.31,1.12),(.37,.82)),.13)
    c.bone('cloak1',(0,.12,1.38),(0,.2,.95),'chest'); c.bone('cloak2',(0,.2,.95),(0,.26,.4),'cloak1'); c.bone('jaw',(0,-.05,1.58),(0,-.14,1.3),'head')
    SK=hexc(0x51666a);SKD=hexc(0x22343c);OIL=hexc(0x25312f);OILD=hexc(0x0f1617);NET=hexc(0x5d5a3c)
    skin=lambda p:mix(SKD,SK,.35+.5*math.sin(p.x*31+p.z*23)**2); oil=lambda p:mix(OILD,OIL,K(p.z,.3,1.3))
    limbs(c,w,1.0,.95,skin,oil,oil)
    torso(c,w,[(.88,0,.15,.12),(1.0,0,.14,.115),(1.12,.005,.125,.1),(1.25,0,.155,.12),(1.36,0,.18,.13),(1.43,.005,.17,.1),(1.48,.005,.09,.08)],oil,('hips','spine','chest','neck'))
    # long oilskin coat, open at the front, hem in ribbons
    skirt(c,[(1.0,.165,.14,0),(.84,.22,.2,0),(.6,.28,.26,.02),(.36,.33,.31,.04),(.12,.37,.35,.06)],lambda p:mix(mix(OILD,hexc(0x3f4a3a),.5),OIL,K(p.z,.1,.5)),26,(-62,242),.24)
    c.add(*loft([((0,0,1.0),(.17*w,.142)),((0,0,1.12),(.15*w,.128)),((0,0,1.26),(.178*w,.146)),((0,0,1.38),(.2*w,.146)),((0,.006,1.46),(.15*w,.11)),((0,.03,1.56),(.13,.12)),((0,.04,1.62),(.155,.145))],20,arc=(-66,246),n=2.2),oil,['hips','spine','chest'],solid=.014)
    # net cloak hung with floats and drowned coins
    M=[]
    for i in range(11):
        a=R(10+16*i); M.append(loft([((math.cos(a)*(.2+.04*t),.03+math.sin(a)*(.14+.18*t),1.47-1.05*t-.06*math.sin(i*2)*t),(.011,.011)) for t in(0,.25,.5,.75,1)],5))
    for j in range(1,6):
        t=j/5.4; M.append(loft([((math.cos(R(10+160*i/12))*(.2+.04*t),.03+math.sin(R(10+160*i/12))*(.14+.18*t),1.47-1.05*t-.05*math.sin(i*3+j)),(.009,.009)) for i in range(13)],5))
    c.add(*join(*M),NET,['chest','cloak1','cloak2'],sub=0)
    for i in range(12): a=R(15+150*((i*.618)%1)); t=.25+.7*((i*.37)%1); c.add(*ell((math.cos(a)*(.22+.04*t),.05+math.sin(a)*(.16+.18*t),1.47-1.05*t),(.03,.03,.036),8,6),(BONED,RUST,WOOD)[i%3],['chest','cloak1','cloak2'],sub=0)
    for i in range(9): x=(i-4)*.034; z=1.33-.09*(1-(x/.14)**2); c.add(*lathe([(.002,-.004),(.021,-.004),(.021,.004),(.002,.004)],(x,-.158-.004*(i%2),z),(x*2,-1,.2),10),BRZ,['chest'],sub=0,smooth=False)
    for z,r in((1.02,.17),(.97,.18)): c.add(*loft([((0,0,z+.02),((r-.01)*w,r-.036)),((0,0,z+.015),((r+.008)*w,r-.016)),((0,0,z-.015),((r+.008)*w,r-.016)),((0,0,z-.02),((r-.01)*w,r-.036))],14),ROPE,['hips','spine'],sub=0)
    # head: shrouded skull, rope blindfold, beard of eels
    hc=V((0,-.03,1.69)); hr=(.118,.138,.16); head(c,hc,hr,skin,er=.024)
    for z,rr,tl in((1.6,.127,.02),(1.565,.12,-.02),(1.79,.12,.0)): c.add(*loft([((math.cos(a)*rr,-.024+math.sin(a)*rr*1.16,z+tl*math.cos(a*2)),(.015,.013)) for a in[2*math.pi*i/14 for i in range(15)]],6,ref=V((0,0,1))),ROPE,['head'],sub=0)
    E=[]
    for i in range(9): x=(i-4)*.026; l=.3+.16*((i*.618)%1); E.append(lock(((x,-.12+abs(x)*.5,1.59),(x*1.5,-.2,1.52),(x*1.9+.03*math.sin(i*2),-.17,1.56-l*.6),(x*2.2-.03*math.sin(i*3),-.2,1.56-l)),.021,.9,6,8))
    c.add(*join(*E),lambda p:mix(hexc(0x0e1a1c),hexc(0x35504c),K(p.y,-.12,-.21)),['jaw'])
    # the wide reed hat
    ht=lambda t:1+.02*math.sin(t*9); c.add(*loft([((0,.0,1.755),(.4,.4),ht),((0,.0,1.77),(.41,.41),ht),((0,.005,1.86),(.24,.24)),((0,.01,1.93),(.13,.13)),((0,.015,2.03),(.05,.05)),((0,.016,2.05),(.012,.012))],28,caps=(False,True)),lambda p:mix(hexc(0x2f2a1a),hexc(0x7c6c42),.5+.5*math.sin(math.atan2(p.y,p.x)*28)*.6+.2*math.sin(p.z*160)),['head'],sub=0,smooth=False,solid=.012)
    for i in range(7):
        a=R(205+130*i/6); x,y=math.cos(a)*.385,math.sin(a)*.385; l=.09+.06*(i%3); c.add(*loft([((x,y,1.76),(.003,.003)),((x,y,1.76-l),(.003,.003))],4),ROPE,['head'],sub=0); c.add(*lathe([(.002,-.004),(.02,-.004),(.02,.004),(.002,.004)],(x,y,1.745-l),(x,y,0),10),BRZ,['head'],sub=0,smooth=False)
    # barbed boat hook with a corpse-light swinging under it
    gx,gy,gz=wbone(c); W=['weapon']; Yp=lambda v:gy-v
    c.add(*loft([((gx,Yp(v),gz+.012*math.sin(v*4)),(.021,.021)) for v in(-1.0,-.6,-.2,.2,.6,1.0,1.3)],7),lambda p:mix(WOODD,WOOD,.5+.5*math.sin(p.y*30)),W,sub=0,smooth=False)
    for v in(-.98,-.3,.3,1.0,1.26): c.add(*lathe([(.02,-.03),(.031,-.026),(.031,.026),(.02,.03)],(gx,Yp(v),gz),(0,-1,0),8),RUST if v>0 else ROPE,W,sub=0,smooth=False)
    c.add(*spike((gx,Yp(1.24),gz),(gx,Yp(1.5),gz),(gx,Yp(1.86),gz+.03),.045,.4),IRON,W,sub=0,smooth=False); c.add(*spike((gx,Yp(1.28),gz),(gx,Yp(1.62),gz-.12),(gx,Yp(1.3),gz-.42),.05,.4,4,9),IRON,W,sub=0,smooth=False); c.add(*spike((gx,Yp(1.4),gz-.12),(gx,Yp(1.5),gz-.16),(gx,Yp(1.56),gz-.26),.022,.6),IRON,W,sub=0,smooth=False)
    c.add(*spike((gx,Yp(1.26),gz+.01),(gx,Yp(1.24),gz+.12),(gx,Yp(1.08),gz+.2),.034,.5),IRON,W,sub=0,smooth=False)
    lamp(c,(gx,Yp(.86),gz-.05),.8,TEAL,W); return c
def lamp(c,at,s,col,B,cage=IROND):
    x,y,z=at; c.add(*loft([((x,y,z+.05*s),(.005,.005)),((x,y,z-.04*s),(.005,.005))],4),cage,B,sub=0)
    for h,r in((-.04,.05),(-.27,.055)): c.add(*lathe([(.004,.03*s),(r*s,0),(r*1.2*s,-.02*s),(r*.9*s,-.03*s),(.004,-.03*s)],(x,y,z+h*s),(0,0,1),8),cage,B,sub=0,smooth=False)
    c.add(*ell((x,y,z-.165*s),(.046*s,.046*s,.075*s),8,6),col,B,sub=0,glow=True)
    for i in range(6): a=math.pi/3*i; c.add(*loft([((x+math.cos(a)*.056*s,y+math.sin(a)*.056*s,z-.05*s),(.007*s,.007*s)),((x+math.cos(a)*.074*s,y+math.sin(a)*.074*s,z-.16*s),(.007*s,.007*s)),((x+math.cos(a)*.056*s,y+math.sin(a)*.056*s,z-.28*s),(.007*s,.007*s))],4),cage,B,sub=0,smooth=False)
def candle(c,at,h,r,B):
    x,y,z=at; c.add(*loft([((x,y,z),(r*1.5,r*1.5),lambda t:1+.2*math.sin(t*3)),((x,y,z+h*.25),(r*1.1,r*1.1)),((x,y,z+h),(r,r),lambda t:1+.1*math.sin(t*3+1))],8),lambda p:mix(WAXD,WAX,K(p.z,z-.02,z+h)),B,sub=0)
    c.add(*spike((x,y,z+h),(x+.012,y,z+h+.05),(x-.004,y,z+h+.1),r*.8,1,6,6),lambda p:mix(EMB,EMBL,K(p.z,z+h+.06,z+h)),B,sub=0,glow=True)
def wickmother():
    random.seed(8); c=Char('wickmother'); w=1.7; c.warp=tall(1.06,.95,1.0); skeleton(c,1.0,w,((.2,1.4),(.33,1.13),(.37,.78)),.15)
    c.bone('jaw',(0,-.04,1.6),(0,-.14,1.52),'head'); c.bone('cloak1',(0,.2,1.36),(0,.32,.95),'chest'); c.bone('cloak2',(0,.32,.95),(0,.36,.4),'cloak1')
    SK=hexc(0x8a5f48);SKD=hexc(0x3a211c);CH=hexc(0x2c211e);CHD=hexc(0x110c0c)
    drip=lambda p:.5+.5*math.sin(math.atan2(p.y,p.x)*13+math.sin(p.z*8))
    skin=lambda p:mix(mix(SKD,SK,.4+.5*math.sin(p.x*17+p.z*13)**2),WAX,.55*(drip(p)>.72)); cl=lambda p:mix(CHD,CH,K(p.z,.1,1.2))
    limbs(c,w,1.5,1.25,skin,cl,skin)
    # great belly burned hollow: a furnace behind iron ribs
    torso(c,w,[(.8,-.0,.16,.18),(.9,-.03,.2,.26),(1.04,-.05,.205,.3),(1.18,-.02,.185,.25),(1.3,.0,.19,.2),(1.4,.0,.185,.15),(1.46,.0,.1,.1),(1.54,-.01,.05,.08)],skin,('hips','spine','chest','neck'))
    B=['hips','spine']; bc=V((0,-.05,1.02)); br=(.355,.3)
    c.add(*ell((0,-.17,1.03),(.215,.2,.2),18,12),lambda p:mix(EMB,EMBL,K(math.hypot(p.x,p.z-1.03),.2,.02)),B,sub=0,glow=True)
    M=[]
    for i in range(7):
        a=R(270+(i-3)*17); q=[]
        for j in range(9): t=-1+2*j/8; k=math.sqrt(max(0,1-(t*.72)**2)); q.append(((math.cos(a)*(br[0]*k+.02),bc.y+math.sin(a)*(br[1]*k+.09),bc.z+t*.25),(.019,.016)))
        M.append(loft(q,6))
    for z in(-.24,.0,.24): M.append(loft([((math.cos(R(200+140*j/12))*(br[0]*math.sqrt(1-(z/.35)**2*.5)+.03),bc.y+math.sin(R(200+140*j/12))*(br[1]*math.sqrt(1-(z/.35)**2*.5)+.105),bc.z+z),(.022,.014)) for j in range(13)],6,ref=V((0,0,1))))
    c.add(*join(*M),lambda p:mix(IROND,RUST,.5+.5*math.sin(p.x*40+p.z*30)*.6),B,sub=0,smooth=False)
    # skirts of poured wax and scorched cloth
    skirt(c,[(.86,.36,.3,-.02),(.68,.42,.37,-.01),(.44,.48,.43,.0),(.2,.53,.48,.02),(.02,.56,.52,.03)],lambda p:mix(CHD,mix(CH,hexc(0x5a2418),.6),K(p.z,.0,.7)),30,(0,360),.14)
    D=[]
    for i in range(26):
        a=2*math.pi*i/26; l=.22+.36*((i*.618)%1); rx,ry=.375,.32
        D.append(loft([((math.cos(a)*rx*.98,-.02+math.sin(a)*ry,.93),(.02,.02)),((math.cos(a)*rx*1.06,-.02+math.sin(a)*ry*1.08,.84),(.036,.034)),((math.cos(a)*(rx+.055),-.01+math.sin(a)*(ry+.07),.84-l*.6),(.024,.024)),((math.cos(a)*(rx+.085),math.sin(a)*(ry+.1),.84-l),(.034,.032)),((math.cos(a)*(rx+.09),math.sin(a)*(ry+.105),.8-l),(.006,.006))],7))
    c.add(*join(*D),lambda p:mix(WAXD,WAX,K(p.z,.35,.9)),['hips'],sub=1)
    # shoulders heaped with wax and candles
    for s,k in(('L',1),('R',-1)):
        S=['uarm'+s,'chest']; c.add(*ell((k*.33,.0,1.42),(.16,.17,.09),12,8,(0,k*18,0)),lambda p:mix(WAXD,WAX,K(p.z,1.32,1.5)),S)
        G=[]
        for i in range(8): a=2*math.pi*i/8; x=k*.33+math.cos(a)*.145; y=math.sin(a)*.155; l=.1+.13*((i*.618)%1); G.append(loft([((x,y,1.43),(.03,.03)),((x+math.cos(a)*.012,y*1.06,1.38),(.03,.03)),((x+math.cos(a)*.016,y*1.08,1.38-l),(.022,.022)),((x+math.cos(a)*.016,y*1.08,1.36-l),(.004,.004))],6))
        c.add(*join(*G),lambda p:mix(WAXD,WAX,K(p.z,1.2,1.45)),S)
        for x,y,h,r in((.3,-.06,.16,.03),(.37,.03,.11,.034),(.28,.07,.2,.026),(.4,-.07,.08,.024)): candle(c,(k*x,y,1.49-abs(x-.3)*.4),h,r,S)
    # head under a melted veil, crowned with candles
    hc=V((0,-.04,1.67)); hr=(.12,.135,.15); head(c,hc,hr,lambda p:mix(SKD,INK,.4) if p.z<1.6 and p.y<-.1 else skin(p),eyes=EMBL,er=.021)
    c.add(*ell((0,-.135,1.6),(.034,.03,.02),10,8),EMB,['jaw'],sub=0,glow=True)
    vs=[];fs=[]
    for j in range(7):
        t=j/6
        for i in range(17): a=R(-38+256*i/16); r=.135+.05*t+.012*math.sin(i*3)*t; vs.append(V((math.cos(a)*r,-.02+math.sin(a)*(r+.02),1.82-.4*t-.05*t*math.sin(i*2.1))))
    for j in range(6):
        for i in range(16): a=j*17+i; fs.append((a,a+1,a+18,a+17))
    c.add(vs,fs,lambda p:mix(WAXD,WAX,K(p.z,1.42,1.8)),['head','chest'],solid=.02); c.add(*ell((0,-.01,1.8),(.142,.158,.06),14,8),WAX,['head'])
    for i in range(9): a=R(150+240*i/8) if i<9 else 0; candle(c,(math.cos(a)*.115,-.01+math.sin(a)*.13,1.82),.1+.13*(1-abs(i-4)/4)**1.0+.03*(i%2),.022,['head'])
    # chains and hanging lamps
    chain(c,path([(-.3,-.14,1.42),(-.12,-.24,1.32),(.12,-.24,1.32),(.3,-.14,1.42)],12),.012,IRON,['chest'])
    for x in(-.39,.39): lamp(c,(x,-.12,.9),.8,EMB,['hips'])
    # censer: a furnace-lamp on a great iron staff
    gx,gy,gz=wbone(c); W=['weapon']; Yp=lambda v:gy-v
    c.add(*loft([((gx,Yp(v),gz),(.026,.026)) for v in(-.7,-.2,.4,1.0)],8),IROND,W,sub=0,smooth=False)
    for v in(-.68,-.18,.18,.9): c.add(*lathe([(.026,-.03),(.042,-.02),(.042,.02),(.026,.03)],(gx,Yp(v),gz),(0,-1,0),8),BRZ,W,sub=0,smooth=False)
    c.add(*ell((gx,Yp(1.22),gz),(.15,.19,.15),14,10),lambda p:mix(EMBL,EMB,K((p-V((gx,Yp(1.22),gz))).length,.15,.19)),W,sub=0,glow=True)
    M=[]
    for i in range(8):
        a=math.pi/4*i; M.append(loft([((gx+math.cos(a)*r,Yp(v),gz+math.sin(a)*r),(.018,.018)) for v,r in((.96,.05),(1.05,.15),(1.22,.185),(1.39,.15),(1.48,.04))],5))
        M.append(spike((gx+math.cos(a)*.17,Yp(1.22),gz+math.sin(a)*.17),(gx+math.cos(a)*.24,Yp(1.24),gz+math.sin(a)*.24),(gx+math.cos(a)*.31,Yp(1.3),gz+math.sin(a)*.31),.035,.9))
    c.add(*join(*M),lambda p:mix(IROND,IRON,.5+.5*math.sin(p.y*30)),W,sub=0,smooth=False)
    for v,r in((.96,.07),(1.22,.2),(1.48,.06)): c.add(*lathe([(r-.03,-.02),(r+.006,-.016),(r+.006,.016),(r-.03,.02)],(gx,Yp(v),gz),(0,-1,0),16),RUST,W,sub=0,smooth=False)
    c.add(*spike((gx,Yp(1.47),gz),(gx,Yp(1.6),gz),(gx,Yp(1.76),gz),.05,1),IRON,W,sub=0,smooth=False); return c
def crail():
    random.seed(2); c=Char('crail'); w=1.62; c.warp=tall(1.12,1.0,1.0); skeleton(c,1.0,w,((.215,1.42),(.34,1.12),(.39,.74)),.16); c.bone('cloak1',(0,.2,1.36),(0,.3,1.0),'chest'); c.bone('jaw',(0,-.05,1.6),(0,-.14,1.54),'head')
    SK=hexc(0x7a7f73);SKD=hexc(0x363b38);TR=hexc(0x2b2a30);TRD=hexc(0x121216);LE=hexc(0x4b3021);LED=hexc(0x1d120d);ST=hexc(0x67727c);STD=hexc(0x2e363e)
    skin=lambda p:mix(SKD,SK,.3+.6*math.sin(p.x*13+p.z*17+math.sin(p.y*20))**2); tr=lambda p:mix(TRD,TR,K(p.z,.2,1.0))
    limbs(c,w,1.75,1.25,skin,tr,skin,lambda p:mix(LED,LE,K(p.z,.0,.3)))
    torso(c,w,[(.84,0,.15,.17),(.96,-.015,.165,.2),(1.08,-.02,.165,.21),(1.22,-.01,.185,.22),(1.34,.0,.215,.225),(1.43,.02,.21,.18),(1.5,.03,.13,.13),(1.56,.01,.07,.09)],skin,('hips','spine','chest','neck'))
    # leather apron, belts and grave chains
    vs=[];fs=[]
    for j in range(9):
        t=j/8; z=1.36-.98*t; rx=(.24 if z>1 else .29+.05*t)*(.7+.3*min(1,t*3)); ry=.235+.03*t+(.04*t if z<.9 else 0)
        for i in range(11): a=R(210+120*i/10); vs.append(V((math.cos(a)*rx*1.32,math.sin(a)*ry-.02,z-(.05*abs(((i*.37)%1)*2-1) if j==8 else 0))))
    for j in range(8):
        for i in range(10): a=j*11+i; fs.append((a,a+1,a+12,a+11))
    c.add(vs,fs,lambda p:mix(mix(LED,LE,K(p.z,.35,1.3)),hexc(0x4a0a0c),.75*(math.sin(p.x*19+1)*math.sin(p.z*15)>.45)),['hips','spine','chest','thighL','thighR'],solid=.018)
    for z,a,b in((1.0,.285,.235),(.94,.3,.245)): c.add(*loft([((0,-.012,z+.026),(a-.02,b-.02)),((0,-.012,z+.022),(a,b)),((0,-.012,z-.022),(a+.004,b+.004)),((0,-.012,z-.026),(a-.02,b-.02))],20),LED,['hips','spine'],sub=0)
    c.add(*plate((0,-.262,1.05),(0,-1,0),(0,0,1),.07,.15,.03,ridge=.02),lambda p:mix(BRZD,BRZ,K(p.z,.92,1.04)),['hips','spine'],sub=0,smooth=False,solid=.014)
    chain(c,path([(.3,-.1,1.46),(.16,-.24,1.32),(-.04,-.265,1.16),(-.2,-.22,1.02)],15),.016,IRON,['chest','spine']); chain(c,path([(-.3,-.1,1.46),(-.15,-.25,1.34),(.04,-.275,1.2),(.22,-.23,1.02)],15),.016,IRON,['chest','spine'])
    # gravestone strapped across the back, moss and all
    P=[(-.27,-.5),(-.27,.22),(-.22,.36),(-.1,.45),(.03,.46),(.1,.43),(.12,.36),(.18,.37),(.27,.24),(.27,-.5)]; n=len(P); f=lambda p:mix(mix(STD,ST,.5+.5*math.sin(p.x*9+p.z*11)),hexc(0x3d4a2c),.7*(math.sin(p.x*23)+math.sin(p.z*17+2)>1.0))
    vs=[V((x*(1 if e else .93),y,1.28+z*(1 if e else .95))) for e,y in((0,.2),(1,.225),(1,.31),(0,.34)) for x,z in P]
    c.add(vs,[tuple(range(n-1,-1,-1)),tuple(range(3*n,4*n))]+[(e*n+i,e*n+(i+1)%n,(e+1)*n+(i+1)%n,(e+1)*n+i) for e in range(3) for i in range(n)],f,['chest'],sub=0,smooth=False)
    for i in range(4): c.add(*boxm((0,.345,1.5-.09*i),(.3-.04*i,.012,.022)),STD,['chest'],sub=0,smooth=False)
    c.add(*boxm((0,.345,1.6),(.035,.012,.15)),STD,['chest'],sub=0,smooth=False)
    # shoulder iron: coffin plates and nails
    for s,k in(('L',1),('R',-1)):
        for i in range(3): c.add(*plate((k*(.35+.05*i),0,1.53-.06*i),(k*(.7+.12*i),-.1,.9-.25*i),(-k*.6,0,1),.17,.24,.06,ridge=.03),lambda p:mix(IROND,IRON,K(p.z,1.2,1.5)),['uarm'+s,'chest'],sub=0,smooth=False,solid=.018)
        for y,l in((-.09,.12),(.0,.18),(.09,.12)): c.add(*spike((k*.36,y,1.52),(k*.41,y,1.58),(k*(.43+l*.5),y*1.3,1.56+l),.03,.9),RUST,['uarm'+s,'chest'],sub=0,smooth=False)
        e=c.bones['farm'+s][0]; h=c.bones['hand'+s][0]
        for i in range(3): q=e+(h-e)*(.25+.24*i); c.add(*loft([(q+V((0,0,.035)),(.085,.088)),(q+V((0,0,.03)),(.097,.1)),(q+V((0,0,-.03)),(.092,.096)),(q+V((0,0,-.035)),(.08,.084))],10),IROND if i%2 else RUST,['farm'+s],sub=0,smooth=False)
    # the cracked bell worn as a helm
    hc=V((0,-.045,1.7)); c.add(*ell(hc,(.12,.13,.15),12,10),INK,['head'],sub=0)
    pr=[(.215,-.2),(.222,-.185),(.2,-.15),(.172,-.06),(.16,.06),(.148,.14),(.11,.19),(.05,.21),(.012,.212)]; c.add(*loft([((0,-.045,1.72+h),(r,r*1.04)) for r,h in pr],24,caps=(False,True)),lambda p:mix(BRZD,mix(BRZ,hexc(0x4c7a66),.35*(math.sin(p.x*20)*math.sin(p.z*24)>.25)),K(p.z,1.5,1.9)),['head'],sub=0,solid=.016)
    for z,r in((1.545,.222),(1.8,.163)): c.add(*lathe([(r-.02,-.012),(r+.006,-.009),(r+.006,.009),(r-.02,.012)],(0,-.045,z),(0,0,1),24),BRZ,['head'],sub=0,smooth=False)
    c.add(*loft([((math.cos(a)*.05,-.045,1.965+math.sin(a)*.05),(.014,.014)) for a in[2*math.pi*i/10 for i in range(11)]],6),BRZD,['head'],sub=0,smooth=False)
    bv=bvh_of(c.parts[-4][0]); F=['head']
    for k in(1,-1): c.add(*decal(bv,(k*.066,1.7),[(k*(.066+a),1.7+z) for a,z in((-.036,-.012),(-.03,.006),(.03,.026),(.04,.014),(.03,-.014))],.004),EMBL,F,sub=0,front=True,glow=True)
    zig=[(.012,1.9),(.032,1.85),(.0,1.8),(.024,1.75),(-.012,1.68),(.018,1.63),(-.008,1.58),(.006,1.53)]
    for eps,wd,cl_,g in((.003,.017,INK,False),(.006,.008,EMB,True)):
        vs=[project(bv,x+sx*wd*(.6+.6*(i%2)),z,eps) for i,(x,z) in enumerate(zig) for sx in(-1,1)]; c.add(vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(zig)-1)],cl_,F,sub=0,front=True,glow=g)
    # grave spade as tall as the man
    gx,gy,gz=wbone(c); W=['weapon']; Yp=lambda v:gy-v; spade(c,gx,Yp,gz,W,1.0); lamp(c,(.33,-.16,.93),.9,EMB,['hips']); return c
def spade(c,gx,Yp,gz,W,s,trim=RUST):
    c.add(*loft([((gx,Yp(v*s),gz),(.024*s,.024*s)) for v in(-.95,-.4,.2,.8)],8),lambda p:mix(WOODD,WOOD,.5+.5*math.sin(p.y*22)),W,sub=0,smooth=False)
    c.add(*loft([((gx,Yp(-.93*s),gz+t*s),(.021*s,.021*s)) for t in(-.13,.13)],7),WOOD,W,sub=0,smooth=False)
    for v in(-.93,-.5,.12,.7): c.add(*lathe([(.02*s,-.03),(.034*s,-.024),(.034*s,.024),(.02*s,.03)],(gx,Yp(v*s),gz),(0,-1,0),8),trim,W,sub=0,smooth=False)
    pts=[(.72,.03),(.78,.17),(.86,.2),(1.2,.19),(1.38,.13),(1.52,.0)]; out=[(v,z) for v,z in pts]+[(v,-z) for v,z in reversed(pts[:-1])]; n=len(out); vs=[]
    for e,(x,k) in enumerate(((.022,.86),(.007,1),(-.007,1),(-.022,.86))): vs+=[V((gx+x*s+.035*s*(1-(z/.2)**2)*(1 if v>.75 else 0),Yp((1.08+(v-1.08)*k)*s),gz+z*k*s)) for v,z in out]
    c.add(vs,[tuple(range(n)),tuple(range(4*n-1,3*n-1,-1))]+[(e*n+i,(e+1)*n+i,(e+1)*n+(i+1)%n,e*n+(i+1)%n) for e in range(3) for i in range(n)],lambda p:mix(IROND,IRON,K(abs(p.z-gz),.0,.17*s)) if Yp(1.34*s)<p.y else hexc(0xaeb8c2),W,sub=0,smooth=False)
    c.add(*spike((gx+.03*s,Yp(.6*s),gz),(gx+.05*s,Yp(.85*s),gz),(gx+.045*s,Yp(1.1*s),gz),.035*s,.8),trim,W,sub=0,smooth=False)
def anims(c):
    k=c.name; hu={'ferryman':14,'wickmother':4,'crail':20}[k]; fat=k!='ferryman'; sp=10 if fat else 4
    base={'hips':(hu*.2,0,-10),'hips@':(0,0,-.05),'spine':(hu*.6,0,4),'chest':(hu*.6,0,4),'neck':(hu*.3,0,0),'head':(-hu*1.4,0,4),'jaw':(0,0,0),'thighL':(-24,0,10),'shinL':(30,0,0),'footL':(-8,0,0),'thighR':(4,0,-10),'shinR':(24,0,0),'footR':(-20,0,0),'uarmL':(-16,-sp-8,0),'farmL':(-44,0,0),'handL':(0,0,0),'uarmR':(-18,sp+10,0),'farmR':(-46,0,0),'handR':(0,0,0),'weapon':(20,0,-10),'cloak1':(6,0,0),'cloak2':(8,0,0)}
    if k=='wickmother': base.pop('jaw')
    B=lambda **q:{**base,**{a.replace('_at','@'):v for a,v in q.items() if a in c.bones or a=='hips_at'}}
    c.action('idle',{0:base,1.0:B(hips_at=(0,0,-.075),spine=(hu*.6+4,0,4),chest=(hu*.6+4,0,4),head=(-hu*1.4-4,6,4),uarmL=(-12,-sp-12,0),cloak1=(10,0,2),cloak2=(14,0,4)),2.0:base})
    def st(s,up):
        L,Rr=('L','R') if s>0 else('R','L'); q={'hips':(hu*.3,5*s,-12*s),'hips_at':(0,0,-.08 if not up else 0),'spine':(hu*.6,-3*s,6*s),'chest':(hu*.6,-3*s,6*s),'uarmL':(-10+18*s,-sp-8,0),'uarmR':(-18-10*s,sp+10,0),'cloak1':(16,0,3*s),'cloak2':(18,0,5*s)}
        q.update({'thigh'+L:(-36,0,0),'shin'+L:(16,0,0),'foot'+L:(0,0,0),'thigh'+Rr:(22,0,0),'shin'+Rr:(34,0,0),'foot'+Rr:(16,0,0)} if not up else {'thigh'+L:(-6,0,0),'shin'+L:(14,0,0),'foot'+L:(-4,0,0),'thigh'+Rr:(-28,0,0),'shin'+Rr:(66,0,0),'foot'+Rr:(8,0,0)}); return B(**q)
    c.action('walk',{0:st(1,0),.3:st(1,1),.6:st(-1,0),.9:st(-1,1),1.2:st(1,0)})
    # 1: overhead slam, both hands
    def ov(lean,arm,wp,dz,q): return B(hips=(lean*.3,0,0),spine=(lean*.35,0,0),chest=(lean*.35,0,0),neck=(0,0,0),head=(-lean*.8,0,0),jaw=(0,0,0),uarmR=(arm,0,16),farmR=(-14,0,0),weapon=(wp,0,0),uarmL=(arm+4,0,-24),farmL=(-24,0,0),hips_at=(0,-.08*q,dz),thighL=(-26-30*q,0,8),shinL=(30+26*q,0,0),thighR=(8+22*q,0,-10),shinR=(22,0,0),cloak1=(10+30*q,0,0),cloak2=(10+26*q,0,0))
    c.action('wind1',{0:base,.35:ov(-22,-168,20,.02,0),1.0:ov(-28,-178,10,.04,0)}); c.action('hit1',{0:ov(-28,-178,10,.04,0),.12:ov(54,-62,32,-.26,1),.45:ov(56,-58,32,-.27,1),.9:base})
    # 2: wide sweep
    def sw(yaw,b_,lean): return B(hips=(4,0,b_*.6),spine=(8+lean,0,b_*.5),chest=(8,0,b_*.6),head=(-10,0,-b_*1.0),uarmR=(-72,0,yaw),farmR=(-8,0,0),weapon=(66,0,0),uarmL=(-50,-20,b_*.6),farmL=(-40,0,0),hips_at=(0,-.04,-.14),thighL=(-48,0,12),shinL=(52,0,0),thighR=(26,0,-14),shinR=(24,0,0),cloak1=(20,0,-b_*.4),cloak2=(20,0,-b_*.6))
    c.action('wind2',{0:base,.35:sw(-92,-46,0),1.0:sw(-104,-56,0)}); c.action('hit2',{0:sw(-104,-56,0),.1:sw(-30,-10,6),.2:sw(62,44,10),.4:sw(80,52,10),.85:base})
    # 3: weapon raised one-handed, a call to the dead, then planted
    ra=B(hips=(-8,0,0),spine=(-10,0,0),chest=(-14,0,0),neck=(-6,0,0),head=(-16,0,0),jaw=(30,0,0),uarmR=(-168,16,0),farmR=(-8,0,0),weapon=(100,0,0),uarmL=(-60,-64,0),farmL=(-20,0,0),hips_at=(0,0,.02),thighL=(-8,0,14),shinL=(6,0,0),thighR=(4,0,-14),shinR=(4,0,0),cloak1=(20,0,0),cloak2=(26,0,0))
    pl=B(hips=(16,0,0),spine=(18,0,0),chest=(14,0,0),head=(-36,0,0),uarmR=(-60,0,10),farmR=(-30,0,0),weapon=(128,0,0),uarmL=(-20,-50,0),farmL=(-30,0,0),hips_at=(0,0,-.22),thighL=(-54,0,16),shinL=(66,0,0),thighR=(-10,0,-18),shinR=(56,0,0),footR=(10,0,0))
    c.action('wind3',{0:base,.4:ra,1.0:{**ra,'hips@':(0,0,.05),'uarmL':(-80,-70,0)}}); c.action('hit3',{0:ra,.12:pl,.5:pl,.95:base})
    # 4: thrust and throw
    th=lambda q:B(hips=(6,0,-34+50*q),spine=(8+6*q,0,-14+22*q),chest=(6,0,-16+24*q),head=(-14,0,50-70*q),uarmR=(20-104*q,0,-10),farmR=(-90+84*q,0,0),weapon=(70,0,0),uarmL=(-60+90*q,-20,20),farmL=(-40,0,0),thighL=(-30-40*q,0,6),shinL=(44+10*q,0,0),thighR=(10+30*q,0,-8),shinR=(26-14*q,0,0),hips_at=(0,.06-.2*q,-.12-.06*q))
    c.action('wind4',{0:base,.3:th(0),1.0:th(-.08)}); c.action('hit4',{0:th(-.08),.1:th(1),.35:th(1),.8:base})
    c.action('stagger',{0:base,.12:B(hips=(-18,0,16),spine=(-16,0,8),chest=(-14,0,8),head=(-24,0,-20),uarmL=(-30,-60,0),uarmR=(-20,56,0),farmL=(-20,0,0),farmR=(-20,0,0),thighR=(30,0,-8),shinR=(20,0,0),thighL=(-34,0,6),jaw=(30,0,0)),.6:B(hips=(24,0,-8),spine=(26,0,0),chest=(22,0,0),head=(10,0,10),uarmL=(-10,-10,0),uarmR=(-10,10,0),weapon=(60,0,0),hips_at=(0,0,-.3),thighL=(-70,0,12),shinL=(86,0,0),thighR=(0,0,-12),shinR=(80,0,0),footR=(30,0,0)),1.8:B(hips=(20,0,-8),spine=(24,0,0),chest=(20,0,0),head=(6,0,-10),uarmL=(-10,-10,0),uarmR=(-10,10,0),weapon=(60,0,0),hips_at=(0,0,-.32),thighL=(-70,0,12),shinL=(86,0,0),thighR=(0,0,-12),shinR=(80,0,0),footR=(30,0,0)),2.2:base})
    c.action('flinch',{0:base,.08:B(hips=(-6,0,-22),spine=(0,0,-4),chest=(0,0,-6),head=(-20,0,18)),.3:base})
    c.action('roar',{0:base,.3:B(hips=(14,0,0),spine=(26,0,0),chest=(24,0,0),head=(-20,0,0),uarmL=(-30,-10,20),uarmR=(-30,10,-20),hips_at=(0,0,-.18),thighL=(-46,0,10),shinL=(58,0,0),thighR=(-16,0,-10),shinR=(56,0,0)),.6:{**ra,'uarmR':(-70,64,0),'weapon':(70,0,0)},1.7:{**ra,'uarmR':(-80,70,0),'weapon':(70,0,0),'head':(-26,0,0)},2.2:base})
    kn=B(hips=(8,0,0),spine=(28,0,0),chest=(22,0,0),head=(26,0,0),uarmL=(-6,-14,0),farmL=(-10,0,0),uarmR=(-10,14,0),farmR=(-10,0,0),weapon=(76,0,-30),hips_at=(0,.02,-.52),thighL=(-22,0,12),shinL=(112,0,0),footL=(50,0,0),thighR=(-22,0,-12),shinR=(112,0,0),footR=(50,0,0))
    pr=B(hips=(84,0,8),spine=(6,0,0),chest=(4,0,0),head=(-20,0,30),uarmL=(-150,-20,0),farmL=(-20,0,0),uarmR=(-120,30,0),farmR=(-20,0,0),weapon=(20,0,-40),hips_at=(0,-.3,-.74),thighL=(6,0,8),shinL=(10,0,0),footL=(50,0,0),thighR=(2,0,-10),shinR=(24,0,0),footR=(50,0,0),cloak1=(-6,0,0),cloak2=(-6,0,0))
    c.action('die',{0:base,.2:B(hips=(-20,0,20),spine=(-14,0,8),chest=(-14,0,8),head=(-26,0,-20),uarmL=(-40,-60,0),uarmR=(-30,60,0),jaw=(30,0,0)),.8:kn,1.5:{**kn,'head':(-30,0,0),'spine':(6,0,0)},1.9:kn,2.3:pr,2.8:pr})
KIND={'ferryman':ferryman,'wickmother':wickmother,'crail':crail}
if __name__=='__main__':
    a=sys.argv[1:]; k=a[0]; fresh(); c=KIND[k]().finish(decimate=float(a[1]) if len(a)>1 and a[1]!='prev' else None); anims(c); export(c,f'/tmp/{k}.glb')
    if 'prev' in a:
        T='/tmp/b_'+k; preview(c,T+'_a',((0,-4.6,1.5),(3,3.2,1.9)),'idle',0,(420,560),1.05,55); preview(c,T+'_f',((.4,-1.7,2.0),),'idle',0,(420,560),1.85,60)
        for n,t in(('walk',0),('wind1',.9),('hit1',.2),('wind2',.9),('hit2',.2),('wind3',.9),('hit4',.2),('stagger',1.0),('die',2.6)): preview(c,T+'_'+n,((-2.9,-4.4,2.0),),n,t,(420,420),1.0,42)
