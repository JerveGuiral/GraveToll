import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
RUST=hexc(0x5a3524);RUSTD=hexc(0x2a1a16);IRON=hexc(0x4a5058);IROND=hexc(0x23272d);INK=hexc(0x08080a)
BONE=hexc(0xc9bd9c);BONED=hexc(0xa89a78);GLOW=hexc(0x7dffe0);PIT=hexc(0x1a1216);FLESH=hexc(0x6e1a1c);WEED=hexc(0x33503a);WEEDD=hexc(0x18251f);STRAW=hexc(0x7a6640);STRAWD=hexc(0x3a2f1e);ROPE=hexc(0x2a1f16)
def lamplighter(c,w):
    from bosses import lamp,candle,WAX,WAXD
    OIL=hexc(0x6e3f22); OILD=hexc(0x2a1710); FL=hexc(0xff8a2e); FLL=hexc(0xffd070)
    # an iron lantern cage around the head
    M=[]
    for i in range(8): a=2*math.pi*i/8+.39; M.append(loft([((math.cos(a)*r,-.01+math.sin(a)*(r+.02),z),(.0085,.0085)) for z,r in((1.5,.15),(1.6,.185),(1.74,.19),(1.86,.15),(1.95,.05))],5))
    for z,r in((1.5,.155),(1.72,.195),(1.9,.12)): M.append(loft([((math.cos(a)*r,-.01+math.sin(a)*(r+.02),z),(.011,.011)) for a in[2*math.pi*i/16 for i in range(17)]],5,ref=V((0,0,1))))
    c.add(*join(*M),IROND,['head'],sub=0,smooth=False)
    c.add(*spike((0,0,1.93),(.02,.01,2.02),(-.01,0,2.14),.05,1,6,6),lambda p:mix(FL,FLL,max(0,min(1,(2.08-p.z)*8))),['head'],sub=0,glow=True)
    # a rack of oil jars on the back
    for x,z,s in((-.1,1.2,1),(.1,1.22,1.05),(0,1.42,.95),(-.13,1.44,.7),(.15,1.46,.7)):
        c.add(*lathe([(.02,-.1*s),(.06*s,-.09*s),(.092*s,.0),(.08*s,.06*s),(.04*s,.09*s),(.05*s,.115*s),(.02,.115*s)],(x,.2,z),(0,.1,1),12),lambda p:mix(OILD,OIL,.5+.5*math.sin(p.z*50)),['chest','spine'],sub=0); c.add(*lathe([(.094*s,-.012),(.1*s,-.006),(.1*s,.006),(.094*s,.012)],(x,.2,z),(0,.1,1),12),ROPE,['chest','spine'],sub=0)
    for x in(-.09,.09): c.add(*loft([((x,-.13,1.12),(.02,.008)),((x*1.2,-.13,1.3),(.02,.008)),((x*1.3,-.02,1.47),(.02,.012)),((x*1.2,.14,1.4),(.02,.01)),((x,.14,1.12),(.02,.01))],6),ROPE,['chest','spine'],sub=0)
    # burning jar in the right hand, wax down the arms
    hx,hz=-.343*w,.74; c.add(*lathe([(.02,-.1),(.05,-.09),(.075,-.02),(.062,.035),(.03,.06),(.04,.08),(.015,.08)],(hx,-.03,hz),(0,0,1),12),OIL,['handR'],sub=0)
    c.add(*spike((hx,-.03,hz+.06),(hx+.03,-.03,hz+.14),(hx-.01,-.03,hz+.24),.04,1,6,6),lambda p:mix(FL,FLL,max(0,min(1,(hz+.16-p.z)*9))),['handR'],sub=0,glow=True)
    for k in(1,-1): c.add(*ell((k*.2*w,0,1.43),(.085,.09,.05),10,6),WAX,['uarm'+('L' if k>0 else 'R'),'chest'])
    candle(c,(.2*w,-.02,1.46),.09,.02,['uarmL','chest'])
from bosses import lamp,candle,chain,WAX,WAXD
import bosses as bb
K01=lambda v:max(0,min(1,v))
grad=lambda a,b,z0,z1:(lambda p:mix(a,b,K01((p.z-z0)/(z1-z0))))
wob=lambda a,f,s=0:(lambda t:1+a*math.sin(t*f+s))
def shaftY(c,hx,hz,y0,y1,r,col,B=['handR'],seg=7): c.add(*lathe([(r*.6,y0),(r,y0+.01),(r,y1),(r*.6,y1+.01)],(hx,0,hz),(0,-1,0),seg),col,B,sub=0)
def flatY(c,hx,hz,out,th,face,edge,B=['handR'],rim=.8):
    """blade from an outline of (forward, up) points"""
    n=len(out); cy=sum(p[0] for p in out)/n; cz=sum(p[1] for p in out)/n; vs=[]
    for x,k in((th,rim),(.002,1),(-.002,1),(-th,rim)): vs+=[V((hx+x,-(cy+(y-cy)*(1-(1-k)*.4)),hz+cz+(z-cz)*k)) for y,z in out]
    o=c.add(vs,[tuple(range(n)),tuple(range(4*n-1,3*n-1,-1))]+[(e*n+i,(e+1)*n+i,(e+1)*n+(i+1)%n,e*n+(i+1)%n) for e in range(3) for i in range(n)],face,B,sub=0,smooth=False)
    ca=o.data.color_attributes['Col'].data
    for i in range(n,3*n): ca[i].color=(*edge,1)
def coat(c,w,lo,hi,z=.5,flare=.26,open_=(-74,186),B=None,seg=16): # a long coat from the shoulders to the knees
    t=wob(.05,6); c.add(*loft([((0,.01,z),(flare*w,flare*.86),wob(.09,5)),((0,.01,.78),(.205*w,.17),t),((0,0,.97),(.17*w,.13)),((0,.006,1.1),(.158*w,.125)),((0,.0,1.25),(.18*w,.14)),((0,.0,1.38),(.2*w,.135)),((0,.004,1.45),(.12,.1))],seg,arc=open_,n=2.2),lambda p:mix(lo,hi,K01((p.z-z)*1.5)*(.75+.25*math.sin(p.x*37+p.y*23))),B or['hips','spine','chest','thighL','thighR'],solid=.014)
def sleeves(c,w,lo,hi,end=.98):
    for s,k in(('L',1),('R',-1)):
        X=lambda v:k*v*w; c.add(*loft([((X(.13),0,1.41),(.055,.065)),((X(.2),0,1.39),(.082,.086)),((X(.245),.008,1.27),(.066,.07)),((X(.29),.012,1.13),(.06,.066)),((X(.318),-.002,end),(.076,.08),wob(.12,5))],10,caps=(True,False)),lambda p:mix(lo,hi,K01((p.z-1.0)*2.6)),['chest','uarm'+s,'farm'+s])
def mane(c,col,n=18,l=(.2,.5),B=['head'],R0=(.13,.145),z0=1.83):
    H=[]
    for i in range(n):
        a=R(-30+240*i/(n-1)); x,y=math.cos(a),math.sin(a); q=random.uniform(*l); H.append(lock(((x*.03,y*.03,z0),(x*R0[0],y*R0[1],z0),(x*(R0[0]+.02),y*(R0[1]+.025),z0-.12),(x*R0[0],y*(R0[1]+.01),z0-.04-q)),.027,.35))
    c.add(*join(*H),col,B)
def netter(c,w,skin): # Netcaster: a drowned fisher in an oilskin, with a gaff and a net
    OC=hexc(0xa8842c); OD=hexc(0x3d2f14); NET=hexc(0x9a8a62); GLS=hexc(0x57d8c0)
    coat(c,w,OD,OC,.42,.27); sleeves(c,w,OD,OC)
    c.add(*lathe([(.01,.125),(.06,.115),(.11,.08),(.14,.02),(.155,-.015),(.25,-.075),(.32,-.16),(.3,-.165),(.15,-.05),(.13,-.02)],(0,.012,1.79),(0,.16,1),20),lambda p:mix(OD,OC,.45+.55*K01((p.z-1.72)*6)),['head'],sub=0)
    c.add(*lathe([(.148,.0),(.16,.004),(.16,.03),(.148,.034)],(0,.012,1.79),(0,.16,1),18),ROPE,['head'],sub=0)
    mane(c,WEEDD,13,(.2,.42))
    N=[];f=lambda i,j:V((-.2*w+(i/9)*.43*w,-.168-.02*math.sin(i*1.3)-.045*math.sin(j/8*math.pi),1.42-(i/9)*.12-(j/8)*(.52+.12*math.sin(i*.9)))) # the net, slung across the chest
    for i in range(10): N.append(loft([(f(i+(j%2)*.0,j),(.0075,.0075)) for j in range(9)],4))
    for j in range(9): N.append(loft([(f(i,j),(.0075,.0075)) for i in range(10)],4))
    c.add(*join(*N),NET,['chest','spine','hips'],sub=0,smooth=False)
    for i,j,s in((1,8,.036),(4,8,.045),(7,8,.04),(9,6,.034),(0,5,.03)): q=f(i,j); c.add(*ell(q+V((0,-.02,-.02)),(s,s,s),10,7),GLS,['spine','hips'],sub=0,glow=True)
    c.add(*loft([((-.2*w,-.05,1.46),(.034,.03)),((0,-.16,1.4),(.03,.026)),((.22*w,-.14,1.3),(.03,.026)),((.23*w,.1,1.2),(.03,.026)),((-.0,.17,1.33),(.03,.026)),((-.2*w,.06,1.46),(.034,.03))],7,ref=V((0,0,1))),NET,['chest'],sub=0)
    hx,hz=-.343*w,.79; shaftY(c,hx,hz,-.6,.95,.016,hexc(0x4a3a28)); c.add(*join(*[loft([((hx,-.93,hz),(.02,.02)),((hx,-1.12,hz+.02),(.02,.02)),((hx,-1.26,hz-.03),(.018,.018)),((hx,-1.28,hz-.14),(.015,.015)),((hx,-1.18,hz-.22),(.012,.012)),((hx,-1.08,hz-.19),(.002,.002))],6),spike((hx,-1.1,hz+.02),(hx,-1.3,hz+.06),(hx,-1.44,hz+.08),.022,.8)]),IRON,['handR'],sub=0,smooth=False)
    for y in(-.4,.1,.9): c.add(*lathe([(.018,-.03),(.024,-.02),(.024,.02),(.018,.03)],(hx,-y,hz),(0,-1,0),8),ROPE,['handR'],sub=0)
def moorman(c,w,skin): # Moorman: kept the moorings, and carries an anchor
    SH=hexc(0x7f8a78); SHD=hexc(0x2c3a36); VER=hexc(0x3f7f6c); CO=hexc(0x24363a); COD=hexc(0x0f181c); TE=hexc(0x4ff0d8)
    coat(c,w,COD,CO,.55,.25)
    c.add(*lathe([(.13,-.16),(.17,-.14),(.185,-.04),(.18,.07),(.13,.165),(.03,.2)],(0,.0,1.7),(0,0,1),14),lambda p:mix(hexc(0x4a2f16),VER,.5+.5*math.sin(p.x*30+p.z*24)),['head'],sub=0) # a bronze diving bell worn as a helmet
    for z,r in((1.56,.18),(1.76,.19)): c.add(*lathe([(r-.02,-.018),(r+.012,-.012),(r+.012,.012),(r-.02,.018)],(0,0,z),(0,0,1),16),hexc(0x8a6030),['head'],sub=0,smooth=False)
    c.add(*lathe([(.09,-.02),(.112,-.01),(.112,.02),(.088,.035)],(0,-.165,1.68),(0,-1,0),14),hexc(0x8a6030),['head'],sub=0,smooth=False); c.add(*ell((0,-.172,1.68),(.09,.045,.09),12,8),TE,['head'],sub=0,glow=True)
    for a in(0,60,120): c.add(*boxm((0,-.216,1.68),(.18,.012,.011),(0,a,0)),hexc(0x3a2612),['head'],sub=0,smooth=False)
    for k in(1,-1):
        S=['uarm'+('L' if k>0 else 'R'),'chest']; c.add(*ell((k*.23*w,0,1.45),(.15,.17,.11),12,8,(0,k*18,0)),lambda p:mix(SHD,SH,.5+.5*math.sin(p.x*46+p.y*31+p.z*20)),S,sub=0)
        for i in range(9): a=i*2.4; r=.04+.012*i; q=V((k*(.23*w+math.cos(a)*r),math.sin(a)*r*1.2,1.545-.35*r)); c.add(*lathe([(.03,-.01),(.022,.03),(.012,.042),(.014,.02)],q,(k*.4+math.cos(a)*.3*k,math.sin(a)*.4,1),7),mix(SH,BONE,.5),S,sub=0,smooth=False)
    CH=[((.24*w*math.cos(a),-.02+.2*math.sin(a),1.36-.36*i/20)) for i,a in[(i,R(30+i*36)) for i in range(21)]]; c.add(*join(*[loft([(CH[i],(.024,.024)),((V(CH[i])+V(CH[i+1]))/2,(.034,.02)),(CH[i+1],(.024,.024))],5) for i in range(20)]),RUST,['chest','spine','hips'],sub=0,smooth=False)
    hx,hz=-.343*w,.79; shaftY(c,hx,hz,-.4,.98,.032,IROND,seg=8); A=[]
    for k in(1,-1): A.append(loft([((hx,-.98,hz),(.05,.05)),((hx,-1.0,hz+k*.16),(.046,.05)),((hx,-.9,hz+k*.31),(.04,.046)),((hx,-.74,hz+k*.4),(.028,.034))],7)); A.append(spike((hx,-.8,hz+k*.36),(hx,-.68,hz+k*.44),(hx,-.52,hz+k*.42),.07,.5))
    A.append(loft([((hx,-.98,hz),(.055,.055)),((hx,-1.08,hz),(.045,.045)),((hx,-1.2,hz),(.003,.003))],7)); c.add(*join(*A),lambda p:mix(RUSTD,IRON,.5+.5*math.sin(p.y*22+p.z*17)),['handR'],sub=0,smooth=False)
    c.add(*loft([((hx+math.cos(a)*.08,.4+math.sin(a)*.08,hz),(.018,.018)) for a in[R(i*30) for i in range(13)]],6,ref=V((0,0,1))),RUST,['handR'],sub=0); c.add(*loft([((hx-.2,.22,hz),(.024,.024)),((hx+.2,.22,hz),(.024,.024))],6),IROND,['handR'],sub=0)
    for i in range(6): x=(i-2.5)*.08; c.add(*lock(((x,.12,1.42),(x*1.2,.2,1.38),(x*1.3,.24,1.1),(x*1.2,.2,.72-.05*(i%3))),.04,.3),lambda p:mix(WEEDD,WEED,K01(p.z-.7)),['chest','spine'])
def crawler(c,w,skin): # Tidecrawler: drags itself on long arms under a shell
    SH=hexc(0x8a7a6a); SHD=hexc(0x2f2a30); PK=hexc(0xb8647a); TE=hexc(0x4ff0d8)
    c.add(*ell((0,.13,1.18),(.27,.2,.4),16,12,(8,0,0)),lambda p:mix(SHD,mix(SH,PK,.35+.35*math.sin(p.z*16)),.5+.5*math.sin(math.hypot(p.x,p.z-1.2)*52)),['chest','spine'],sub=0)
    for i in range(7): z=.88+i*.1; c.add(*spike((0,.28,z),(0,.4,z+.03),(0,.48,z+.13),.05-.003*abs(i-3)*2,.8,6),BONED,['chest','spine'],sub=0,smooth=False)
    for k in(1,-1):
        for i in range(5): z=.9+i*.12; c.add(*spike((k*.2,.2,z),(k*.33,.26,z+.02),(k*.42,.27,z-.05),.04,.7,5),BONED,['chest','spine'],sub=0,smooth=False)
        s='L' if k>0 else 'R'; X=lambda v:k*v*w
        for i in range(4): c.add(*spike((X(.346),-.055+i*.03,.76),(X(.36),-.07+i*.034,.62),(X(.34),-.1+i*.034,.5),.024,.7,5),BONE,['hand'+s],sub=0,smooth=False)
        c.add(*ell((X(.3),.01,1.1),(.065,.075,.12),9,7),lambda p:mix(SHD,SH,.5+.5*math.sin(p.z*60)),['uarm'+s,'farm'+s],sub=0)
    for i in range(3): c.add(*ell(((i-1)*.12,.33+.02*(i%2),1.05+.17*i),(.032,.03,.032),8,6),TE,['chest','spine'],sub=0,glow=True)
    mane(c,WEEDD,17,(.35,.7)); 
    for i in range(8): x=(i-3.5)*.055; c.add(*lock(((x,.02,.95),(x*1.4,.08,.7),(x*1.7,.05,.4),(x*1.5,.1,.02+.05*(i%3))),.05,.3),lambda p:mix(WEEDD,WEED,.5+.5*math.sin(p.z*20)),['hips','thighL','thighR','shinL','shinR'])
def stoker(c,w,skin): # Stoker: a furnace with a man around it
    IR=hexc(0x5a5450); ID=hexc(0x1c1816); LE=hexc(0x5a3620); LED=hexc(0x1f120c); HO=hexc(0xff6a18); HL=hexc(0xffd060)
    c.add(*lathe([(.16,.0),(.24,.02),(.27,.12),(.275,.28),(.25,.42),(.18,.5),(.12,.52)],(0,-.01,.93),(0,0,1),16),lambda p:mix(ID,IR,.45+.4*math.sin(p.z*30)+.15*math.sin(p.x*50)),['spine','chest','hips'],sub=0)
    c.add(*ell((0,-.24,1.14),(.13,.07,.13),12,8),lambda p:mix(HO,HL,K01(1.15-(p-V((0,-.3,1.12))).length*7)),['spine'],sub=0,glow=True)
    c.add(*loft([((math.cos(a)*.145,-.265,1.14+math.sin(a)*.145),(.024,.03)) for a in[R(i*30) for i in range(13)]],6,ref=V((0,1,0))),ID,['spine'],sub=0,smooth=False)
    c.add(*join(*[boxm((x,-.31,1.14),(.018,.02,.25)) for x in(-.08,-.04,0,.04,.08)]),ID,['spine'],sub=0,smooth=False)
    for z in(.98,1.33): c.add(*lathe([(.255,-.02),(.288,-.014),(.288,.014),(.255,.02)],(0,-.01,z),(0,0,1),16),ID,['spine'],sub=0,smooth=False)
    for k,h in((1,.62),(-1,.46)): c.add(*lathe([(.05,0),(.055,h*.8),(.075,h*.84),(.075,h),(.05,h),(.045,h*.9)],(k*.13,.2,1.3),(k*.12,.22,1),10),lambda p:mix(IR,ID,K01((p.z-1.4)*2)),['chest'],sub=0,smooth=False); c.add(*ell((k*(.13+h*.12),.2+h*.22,1.3+h*.98),(.046,.046,.03),8,5),HO,['chest'],sub=0,glow=True)
    c.add(*loft([((0,-.03,.42),(.25,.2),wob(.08,5)),((0,-.02,.7),(.23,.19)),((0,0,.96),(.24,.2))],14,arc=(20,160)),lambda p:mix(LED,LE,K01((p.z-.4)*1.8)),['hips','thighL','thighR'],solid=.016)
    c.add(*lathe([(.1,-.09),(.14,-.07),(.155,.03),(.13,.12),(.06,.165),(.01,.17)],(0,.0,1.71),(0,.1,1),12),lambda p:mix(ID,IR,.4+.4*K01((p.z-1.6)*4)),['head'],sub=0,smooth=False)
    c.add(*boxm((0,-.15,1.7),(.17,.03,.05)),ID,['head'],sub=0,smooth=False); c.add(*boxm((0,-.162,1.7),(.14,.02,.018)),HL,['head'],sub=0,glow=True)
    for i in range(5): c.add(*boxm(((i-2)*.028,-.148,1.62),(.012,.02,.05)),HO,['head'],sub=0,glow=True)
    for k in(1,-1):
        S=['uarm'+('L' if k>0 else 'R'),'chest']
        for i in range(3): c.add(*plate((k*(.24+.04*i),0,1.5-.055*i),(k*(.75+.1*i),-.05,.8-.2*i),(-k*.6,0,1),.13,.17,.05,ridge=.02),lambda p:mix(ID,IR,K01((p.z-1.22)*3.2)),S,sub=0,smooth=False,solid=.014)
        c.add(*lathe([(.06,-.1),(.075,-.09),(.07,.07),(.058,.08)],(k*.325*w,-.01,.94),(k*.1,0,1),9),LED,['farm'+('L' if k>0 else 'R')],sub=0)
    hx,hz=-.343*w,.79; shaftY(c,hx,hz,-.55,.8,.02,hexc(0x3a2a1e)); M=[]
    for x,rz in((-1,0),(1,0)): pass
    prof=[(.78,.05),(.86,.16),(1.1,.17),(1.24,.13),(1.3,0)]; vs=[V((hx+sx*q,-y,hz-.02-.05*(q/.17)**2*-1)) for y,q in prof for sx in(-1,0,1)]; c.add(vs,[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(4) for j in range(2)],lambda p:mix(IR,HO,K01((-p.y-1.12)*5)),['handR'],sub=0,smooth=False,solid=.022)
def strawman(c,w,skin): # Stookman: harvest straw that got up and walked
    S1=hexc(0xd0a040); S2=hexc(0x6a4a1c); SK_=hexc(0x9a8052); SKd=hexc(0x4a3820); G=hexc(0xffb030); RD=hexc(0x7a2418); RDD=hexc(0x2a0e0c)
    H=[]; tone=lambda p:mix(S2,S1,.5+.5*math.sin(p.x*61+p.z*43+p.y*37))
    c.add(*ell((0,-.015,1.7),(.15,.165,.175),14,10),lambda p:mix(SKd,SK_,.55+.45*math.sin(p.x*40+p.z*31)),['head'],sub=0)
    for k in(1,-1): c.add(*spike((k*.02,-.178,1.735),(k*.05,-.185,1.75),(k*.095,-.15,1.775),.024,.6,5),G,['head'],sub=0,glow=True,smooth=False)
    MO=[(-.085,1.652),(-.06,1.64),(-.03,1.634),(0,1.632),(.03,1.634),(.06,1.64),(.085,1.652)]; c.add(*join(*[loft([((MO[i][0],-.182+abs(MO[i][0])*.25,MO[i][1]),(.012,.012)),((MO[i+1][0],-.182+abs(MO[i+1][0])*.25,MO[i+1][1]),(.007,.007))],5) for i in range(6)]),G,['head'],sub=0,glow=True); c.add(*join(*[boxm((x,-.187+abs(x)*.25,1.64),(.007,.012,.05)) for x in(-.07,-.045,-.02,.005,.03,.055)]),INK,['head'],sub=0,smooth=False)
    c.add(*lathe([(.02,.3),(.05,.27),(.09,.17),(.15,.03),(.17,.0),(.36,-.05),(.38,-.075),(.16,-.03),(.13,-.01)],(0,.03,1.81),(.06,.26,1),18),lambda p:mix(RDD,hexc(0x4a3018),K01((p.z-1.74)*4+.2*math.sin(p.x*50))),['head'],sub=0,smooth=False)
    for i in range(26): a=2*math.pi*i/26; x,y=math.cos(a),math.sin(a); H.append(spike((x*.09,y*.09,1.55),(x*.2,y*.18,1.5),(x*(.24+.05*(i%3)),y*(.22+.05*(i%2)),1.36-.05*(i%3)),.017,.7,4))
    for i in range(30): a=2*math.pi*i/30; x,y=math.cos(a),math.sin(a); H.append(spike((x*.13*w,y*.1,.98),(x*.24*w,y*.2,.82),(x*(.25+.05*(i%3))*w,y*(.22+.04*(i%2)),.5+.06*(i%4)),.022,.7,4))
    c.add(*join(*H),tone,['chest','hips','spine'],sub=0,smooth=False)
    coat(c,w,RDD,RD,.78,.19)
    for s,k in(('L',1),('R',-1)):
        X=lambda v:k*v*w; c.add(*loft([((X(.14),0,1.41),(.055,.065)),((X(.2),0,1.39),(.082,.086)),((X(.245),.008,1.27),(.068,.07)),((X(.285),.012,1.12),(.075,.08),wob(.15,4))],10,caps=(True,False)),lambda p:mix(RDD,RD,K01((p.z-1.1)*4)),['chest','uarm'+s,'farm'+s])
        F=[]
        for i in range(14): a=2*math.pi*i/14; F.append(spike((X(.29)+math.cos(a)*.03,math.sin(a)*.03,1.12),(X(.32)+math.cos(a)*.06,math.sin(a)*.06-.01,.98),(X(.35)+math.cos(a)*.085,math.sin(a)*.085-.02,.76-.03*(i%3)),.014,.7,4))
        for i in range(12): a=2*math.pi*i/12; F.append(spike((k*.1*w+math.cos(a)*.03,math.sin(a)*.03,.44),(k*.105*w+math.cos(a)*.08,math.sin(a)*.08,.3),(k*.11*w+math.cos(a)*.13,math.sin(a)*.13,.06),.018,.7,4))
        c.add(*join(*F[:14]),tone,['farm'+s,'hand'+s],sub=0,smooth=False); c.add(*join(*F[14:]),tone,['shin'+s,'foot'+s],sub=0,smooth=False)
        hx,hz=X(.343),.79; B=['hand'+s]; shaftY(c,hx,hz,-.12,.16,.017,hexc(0x3a2a1a),B); out=[(.14,-.02)]+[(.16+.34*math.sin(t*2.9),.0+.42*t**.8) for t in[i/9 for i in range(10)]]; inn=[(.16+.25*math.sin(t*2.7),.03+.36*t) for t in[i/9 for i in range(8,-1,-1)]]
        flatY(c,hx,hz,out+inn,.009,lambda p:mix(hexc(0x3a3a3e),hexc(0x7a7a80),.5+.5*math.sin(p.z*40)),hexc(0xe8ecf0),B,.9)
    c.add(*loft([((-.42,.13,1.4),(.022,.022)),((0,.15,1.43),(.03,.03)),((.42,.13,1.4),(.022,.022))],7),hexc(0x3a2a1a),['chest'],sub=0)
    for k in(1,-1): c.add(*loft([((k*.36,.13,1.4),(.008,.008)),((k*.37,.14,1.18),(.008,.008))],4),ROPE,['chest'],sub=0); lamp(c,(k*.37,.14,1.12),.5,G,['chest'])
def mourner(c,w,skin): # Mourner: walks behind every coffin, and calls the dead back
    VL=hexc(0x5a4a86); VD=hexc(0x15122a); LN=hexc(0xb8b0d8); G=hexc(0xb48aff); FL=hexc(0xe8dcff)
    c.add(*loft([((0,.05,.0),(.34,.36),wob(.1,7)),((0,.03,.3),(.27,.27),wob(.08,7)),((0,.01,.7),(.2,.18),wob(.05,7)),((0,0,.98),(.15,.12)),((0,0,1.2),(.16,.12)),((0,0,1.38),(.185,.125)),((0,0,1.46),(.1,.085))],20,n=2.1),lambda p:mix(VD,VL,K01(p.z*.75+.12*math.sin(math.atan2(p.y,p.x)*9))),['hips','spine','chest','thighL','thighR','shinL','shinR'])
    sleeves(c,w,VD,VL,.86)
    for s,k in(('L',1),('R',-1)): c.add(*loft([((k*.29*w,.01,1.1),(.06,.07)),((k*.33*w,.02,.9),(.09,.12)),((k*.34*w,.06,.62),(.07,.17),wob(.1,5)),((k*.34*w,.09,.42),(.01,.05))],9),lambda p:mix(VD,VL,K01((p.z-.4)*1.4)),['farm'+s],sub=0,solid=.0)
    c.add(*loft([((0,.09,.62),(.26,.14),wob(.09,8)),((0,.09,1.0),(.23,.14),wob(.05,8)),((0,.05,1.4),(.2,.15)),((0,.01,1.62),(.15,.165)),((0,.0,1.78),(.145,.165)),((0,.02,1.88),(.08,.1)),((0,.03,1.92),(.01,.01))],18,arc=(-32,212),n=2.1),lambda p:mix(VD,LN,K01((p.z-.55)*.62)*(.82+.18*math.sin(math.atan2(p.y,p.x)*13))),['head','chest','spine'],solid=.01) # the veil
    TH=[(math.cos(a)*.15,.0+math.sin(a)*.17,1.82) for a in[R(i*20) for i in range(19)]]; c.add(*loft([(p,(.012,.012)) for p in TH],5,ref=V((0,0,1))),hexc(0x2a2018),['head'],sub=0)
    for i in range(12): a=R(i*30+10); x,y=math.cos(a)*.15,math.sin(a)*.17; c.add(*spike((x,y,1.82),(x*1.2,y*1.2,1.87),(x*1.35,y*1.35,1.98 if i%2 else 1.92),.014,.8),hexc(0x2a2018),['head'],sub=0,smooth=False)
    hx,hz=-.343*w,.76; shaftY(c,hx,hz,-.1,.1,.012,IROND); c.add(*loft([((hx,-.1,hz),(.012,.012)),((hx,-.24,hz+.03),(.012,.012)),((hx,-.3,hz-.06),(.012,.012))],5),IROND,['handR'],sub=0); lamp(c,(hx,-.3,hz-.2),1.0,G,['handR'])
    c.add(*lathe([(.02,.12),(.04,.1),(.05,.04),(.075,-.05),(.065,-.05),(.02,.0)],(.343*w,-.04,.68),(0,0,1),12),hexc(0x9c6a34),['handL'],sub=0)
    for k in(1,-1): c.add(*spike((k*.018,-.176,1.7),(k*.04,-.184,1.712),(k*.078,-.162,1.735),.017,.6,6),FL,['head'],sub=0,glow=True)
def pallbearer(c,w,skin): # Pallbearer: still carrying the last coffin
    WO=hexc(0x4f3a30); WD=hexc(0x17100f); BK=hexc(0x34304a); BD=hexc(0x100e1a); BR=hexc(0xa87a3a); G=hexc(0xb48aff)
    coat(c,w,BD,BK,.44,.27); sleeves(c,w,BD,BK)
    O=[(-.17,-.72),(-.3,.28),(-.17,.62),(.17,.62),(.3,.28),(.17,-.72)]; n=6; M=Euler((R(-9),R(14),0)).to_matrix(); o=V((.03,.32,1.3)); vs=[o+M@V((x*k,y,z*(1 if k==1 else .965))) for y,k in((.15,1),(-.13,1),(-.17,.86)) for x,z in O]
    c.add(vs,[tuple(range(n)),tuple(range(3*n-1,2*n-1,-1))]+[(e*n+i,(e+1)*n+i,(e+1)*n+(i+1)%n,e*n+(i+1)%n) for e in range(2) for i in range(n)],lambda p:mix(WD,WO,.5+.35*math.sin(p.x*60)+.15*math.sin(p.z*9)),['chest','spine'],sub=0,smooth=False)
    for z in(-.45,.1,.45): c.add(*[(lambda q:([o+M@v for v in q[0]],q[1]))(boxm((0,.0,z),(.53 if z else .6,.34,.045)))][0],BR if z>.4 else IROND,['chest','spine'],sub=0,smooth=False)
    c.add(*[(lambda q:([o+M@v for v in q[0]],q[1]))(lathe([(.0,.17),(.035,.16),(.05,.06),(.1,-.09),(.0,-.09)],(0,.17,.22),(0,0,1),10))][0],BR,['chest','spine'],sub=0)
    for x,z in((-.2,.66),(.0,.68),(.19,.66)): q=o+M@V((x,0,z)); candle(c,q,.1,.025,['chest','spine'])
    for k in(1,-1): c.add(*loft([((k*.12,.2,1.02),(.026,.02)),((k*.17,-.13,1.1),(.026,.02)),((k*.17,-.15,1.3),(.026,.02)),((k*.15,-.02,1.47),(.026,.02)),((k*.12,.18,1.44),(.026,.02))],6),hexc(0x6a5a44),['chest','spine'],sub=0)
    c.add(*lathe([(.02,.21),(.115,.205),(.135,.17),(.14,.03),(.15,.0),(.235,-.012),(.235,-.03),(.14,-.02)],(0,.005,1.79),(0,.1,1),16),lambda p:mix(BD,BK,.6),['head'],sub=0,smooth=False); c.add(*loft([((0,.15,1.83),(.05,.012)),((0,.24,1.72),(.09,.012)),((.02,.27,1.4),(.12,.012)),((.0,.26,1.2),(.1,.004))],6),BD,['head'],sub=0)
    hx,hz=-.343*w,.79; chain(c,[(hx,.0,hz),(hx,-.2,hz-.0),(hx,-.4,hz+.0),(hx,-.58,hz)],.02,IRON,['handR']); sl=[(.56,-.17),(.56,.17),(.98,.17),(1.1,.1),(1.14,0),(1.1,-.1),(.98,-.17)]; m=len(sl); vs=[V((hx+x,-y,hz+z)) for x in(.06,-.06) for y,z in sl]; c.add(vs,[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(i,m+i,m+(i+1)%m,(i+1)%m) for i in range(m)],lambda p:mix(hexc(0x3a3a48),hexc(0x8a8a9c),.5+.5*math.sin(p.y*33+p.z*25)),['handR'],sub=0,smooth=False)
    c.add(*join(*[boxm((hx+k*.064,-y,hz),(.008,.02,.2 if a else .1)) for k in(1,-1) for y,a in((.72,0),(.8,1),(.88,0),(.96,1))]),G,['handR'],sub=0,glow=True)
def quarrier(c,w,skin): # Quarrier: froze at the rock face
    LE=hexc(0x6a4a34); LD=hexc(0x20160f); FU=hexc(0xb8b4b0); FD=hexc(0x55504e); IC=hexc(0x9fdcff); ICD=hexc(0x4a90c8); FL=hexc(0xffc860)
    coat(c,w,LD,LE,.6,.23); sleeves(c,w,LD,LE,1.0)
    F=[]
    for i in range(34): a=2*math.pi*i/34; x,y=math.cos(a),math.sin(a); F.append(spike((x*.13*w,y*.1,1.5-.02*y),(x*.24*w,y*.2,1.53),(x*(.29+.03*(i%3))*w,y*(.25+.03*(i%2)),1.43-.04*(i%3)),.034,.7,5))
    for i in range(24): a=2*math.pi*i/24; x,y=math.cos(a),math.sin(a); F.append(spike((x*.18*w,y*.15,.7),(x*.25*w,y*.22,.66),(x*.27*w,y*.24,.52-.03*(i%2)),.034,.7,4))
    c.add(*join(*F),lambda p:mix(FD,FU,.5+.5*math.sin(p.x*71+p.y*53)),['chest','spine','hips'],sub=0,smooth=False)
    c.add(*lathe([(.01,.16),(.09,.14),(.145,.06),(.158,-.02),(.21,-.045),(.21,-.06),(.15,-.045)],(0,.0,1.77),(0,.08,1),14),lambda p:mix(hexc(0x2a2018),hexc(0x7a5a38),K01((p.z-1.7)*5)),['head'],sub=0,smooth=False); candle(c,(0,-.16,1.82),.09,.024,['head'])
    B=[]
    for i in range(9): x=(i-4)*.024; B.append(spike((x,-.125+x*x*4,1.57),(x*1.2,-.16+x*x*4,1.5),(x*1.1,-.15,1.4-.05*math.cos(i*1.7)),.018,.8,5))
    c.add(*join(*B),lambda p:mix(IC,ICD,K01((1.56-p.z)*6)),['jaw','head'],sub=0,smooth=False)
    I=[]
    for k,x,y,z,l in((1,.24,.02,1.5,.34),(1,.19,.08,1.5,.24),(1,.3,-.03,1.46,.22),(1,.27,.1,1.42,.26),(-1,.25,.05,1.48,.2),(-1,.2,.1,1.45,.16)): I.append(spike((k*x*w,y,z-.05),(k*(x+.03)*w,y+.02,z+l*.5),(k*(x+.1)*w,y+.06,z+l),.05,1,5,4))
    c.add(*join(*I),lambda p:mix(ICD,IC,K01((p.z-1.45)*3)),['uarmL','uarmR','chest'],sub=0,smooth=False)
    c.add(*join(*[spike((x*w,.13,z),(x*w*1.1,.28,z+.05),(x*w*1.3,.36,z+.17),.045,1,5,4) for x,z in((-.08,1.2),(.06,1.3),(.1,1.1),(-.02,1.38))]),IC,['chest','spine'],sub=0,smooth=False)
    hx,hz=-.343*w,.79; shaftY(c,hx,hz,-.42,.82,.021,hexc(0x4a3626)); P=[(y,z) for y,z in[(.98+.0,-.0)]]
    A=[loft([((hx,-.8,hz),(.04,.045)),((hx,-.82,hz+k*.14),(.032,.04)),((hx,-.77,hz+k*.3),(.024,.03)),((hx,-.65,hz+k*.44),(.002,.003))],6) for k in(1,-1)]; c.add(*join(*A,boxm((hx,-.8,hz),(.08,.1,.1))),lambda p:mix(IROND,hexc(0x9aa4ae),K01(abs(p.z-hz)*2.6)),['handR'],sub=0,smooth=False)
    chain(c,[(-.15*w,-.12,1.0),(-.05,-.2,.93),(.06,-.2,.92),(.16*w,-.12,1.0)],.016,IRON,['hips'])
KINDS={
 'netter':dict(w=.95,col=(0x6f8a86,0x2c4244,0x3a4a50,0x141c22),eye=0x7dffe0,fit=netter),
 'moorman':dict(w=1.32,col=(0x5f8078,0x23393a,0x24363a,0x0f181c),eye=0x4ff0d8,fit=moorman),
 'crawler':dict(w=1.0,col=(0x86a094,0x35504c,0x3a4a44,0x182420),eye=0x4ff0d8,fit=crawler),
 'stoker':dict(w=1.3,col=(0x8a5a40,0x2c1812,0x4a3022,0x180e0a),eye=0xffc040,fit=stoker),
 'strawman':dict(w=.95,col=(0x9a8052,0x4a3820,0x6a5228,0x2a1f10),eye=0xffb030,fit=strawman),
 'mourner':dict(w=.88,col=(0xa8a0c0,0x4a4468,0x3a3060,0x15122a),eye=0xd0a8ff,fit=mourner),
 'pallbearer':dict(w=1.28,col=(0x8f86a8,0x3a344e,0x2c283e,0x100e1a),eye=0xc89aff,fit=pallbearer),
 'quarrier':dict(w=1.1,col=(0x8fb0c4,0x3c566a,0x4a3626,0x1a120c),eye=0xbfeaff,fit=quarrier)}

def build(kind):
    reed=kind=='reedback'; wk=kind=='wick'; CF=KINDS.get(kind); random.seed(9 if reed else 5); c=Char(kind); w=CF['w'] if CF else 1.3 if reed else .95; c.warp=tall(1.08 if reed else 1.15,.86 if reed else .8,1.0); skeleton(c,1.0,w,((.2,1.4),(.29,1.14),(.34,.88)),.13)
    SK=hexc(0x6f7768 if reed else 0x74868a); SKD=hexc(0x373c36 if reed else 0x35454d); CL=hexc(0x3f372b if reed else 0x343b45); CLD=hexc(0x1c1814 if reed else 0x171b22)
    if wk: SK=hexc(0x7d6a58); SKD=hexc(0x3a2a24); CL=hexc(0x5a3522); CLD=hexc(0x1d110d)
    if CF: SK,SKD,CL,CLD=[hexc(x) for x in CF['col']]
    b=c.bone; b('jaw',(0,-.02,1.6),(0,-.13,1.54),'head')
    if reed: b('shield',(.34*w,-.02,.95),(.34*w,-.2,.95),'farmL')
    BL=hexc(0x560d11); blood=lambda p,q:mix(q,BL,.85) if p.y<.02 and math.sin(p.x*23+2)*math.sin(p.z*19+1)+.5*math.sin(p.x*51+p.z*37)>.62 else q
    skin=lambda p:mix(SKD,SK,max(0,min(1,.35+.65*math.sin(p.x*31+p.z*17+math.sin(p.y*40))*.5+.35)))
    for s,k in(('L',1),('R',-1)):
        T=['thigh'+s,'shin'+s]; x=.1*w; bare=(s=='R')
        c.add(*loft([((k*.085*w,0,.96),(.098*w,.105)),((k*.095*w,0,.84),(.1*w,.1)),((k*x,-.006,.66),(.078*w,.08)),((k*x,-.01,.5),(.074*w,.078)),((k*x,.0,.36 if bare else .26),(.086*w,.088),lambda t:1+.13*math.sin(t*5)),((k*x,.0,.32 if bare else .2),(.088*w,.09),lambda t:1+.16*math.sin(t*5+1))],12,caps=(True,False)),lambda p:mix(CLD,CL,min(1,max(0,(p.z-.2)*2.2))),['hips']+T)
        c.add(*loft([((k*x,-.005,.54),(.046,.05)),((k*x,-.02,.49),(.05,.052)),((k*x,.012,.36),(.047,.056)),((k*(x+.003),.018,.2),(.031,.034)),((k*(x+.005),.018,.1),(.036,.042)),((k*(x+.005),.0,.05),(.036,.05))],10),skin,T)
        c.add(*loft([((k*(x+.005),.07,.04),(.026,.026)),((k*(x+.005),.02,.05),(.042,.045)),((k*(x+.01),-.07,.035),(.05,.032)),((k*(x+.014),-.13,.025),(.052,.022)),((k*(x+.014),-.15,.022),(.03,.014))],8,ref=V((0,0,1))),skin,['foot'+s,'shin'+s])
        for i in range(4): c.add(*lock(((k*(x+.014)+(i-1.5)*.027,-.135,.026),(k*(x+.014)+(i-1.5)*.029,-.165,.036),(k*(x+.014)+(i-1.5)*.031,-.185,.03),(k*(x+.014)+(i-1.5)*.032,-.2,.008)),.013,.9,5,4),BONED,['foot'+s],sub=0)
    # body: a hollow belly under a torn shirt, ribs showing on one side
    c.add(*loft([((0,0,.88),(.135*w,.1)),((0,0,.97),(.145*w,.1)),((0,.01,1.08),(.1*w,.075)),((0,.004,1.2),(.13*w,.1)),((0,-.002,1.32),(.165*w,.118)),((0,.004,1.41),(.165*w,.092)),((0,.004,1.45),(.09,.07)),((0,.0,1.5),(.05,.052)),((0,-.01,1.6),(.05,.052))],14,n=2.2),lambda p:mix(FLESH,PIT,.45) if (p.x<.01 and p.y<-.03 and 1.09<p.z<1.33) else skin(p),['hips','spine','chest','neck'])
    Rb=[]
    for i,z in enumerate((1.33,1.285,1.24,1.195,1.15)):
        q=[]; rx=(.17-.012*i)*w; ry=.128-.007*i
        for j in range(7): a=R(182+88*j/6); q.append(((math.cos(a)*rx,math.sin(a)*ry-.004,z-.028*math.sin(math.pi*j/6)-.012*j/6),(.0125,.0125)))
        Rb.append(loft(q,6,ref=V((0,0,1))))
    Rb.append(loft([((0,-.128,1.36),(.016,.01)),((0,-.132,1.25),(.02,.012)),((0,-.118,1.14),(.012,.01))],6)); c.add(*join(*Rb),BONE,['chest','spine'])
    tear=lambda t:1+.06*math.sin(t*6)+.05*math.sin(t*11)
    c.add(*loft([((0,0,.86),(.17*w,.135),tear),((0,.0,.96),(.158*w,.118)),((0,.006,1.08),(.128*w,.1)),((0,.002,1.2),(.147*w,.118)),((0,-.002,1.32),(.182*w,.133)),((0,.004,1.405),(.182*w,.108)),((0,.006,1.455),(.1,.08))],16,arc=(-78,186),n=2.2),lambda p:blood(p,mix(CLD,CL,min(1,max(0,(p.z-.88)*2.4)))),['hips','spine','chest'],solid=.013)
    c.add(*loft([((0,0,1.02),(.148*w,.112)),((0,0,1.01),(.162*w,.126)),((0,0,.965),(.166*w,.13)),((0,0,.955),(.15*w,.115))],14),ROPE,['hips','spine'])
    vs=[];fs=[];N=15
    for i in range(N):
        a=2*math.pi*i/N; z=.72+.1*math.sin(i*2.4)+.05*math.sin(i*5.1)
        for t,rr in((0,.16),(.5,.185),(1,.2)): vs.append(V((math.cos(a)*rr*w*1.02,math.sin(a)*rr*.86,.98+(z-.98)*t)))
    for i in range(N):
        for j in range(2): a,b2=i*3+j,((i+1)%N)*3+j; fs.append((a,b2,b2+1,a+1))
    c.add(vs,fs,lambda p:mix(CLD,CL,min(1,max(0,(p.z-.62)*2.5))),['hips','thighL','thighR'],solid=.012)
    for s,k in(('L',1),('R',-1)):
        A=['uarm'+s,'farm'+s]; X=lambda v:k*v*w
        if s=='L' or reed: c.add(*loft([((X(.14),0,1.405),(.05,.06)),((X(.2),0,1.385),(.074,.078)),((X(.235),.006,1.28),(.066,.07),tear),((X(.256),.01,1.21),(.074,.077),lambda t:1+.16*math.sin(t*4))],10,caps=(True,False)),lambda p:mix(CLD,CL,min(1,max(0,(p.z-1.15)*5))),['chest']+A)
        m=1.25 if reed else 1
        c.add(*loft([((X(.15),0,1.39),(.045*m,.05*m)),((X(.2),0,1.375),(.058*m,.06*m)),((X(.245),.008,1.27),(.043*m,.047*m)),((X(.287),.014,1.15),(.034*m,.036*m)),((X(.295),.01,1.1),(.041*m,.044*m)),((X(.318),-.002,.99),(.033*m,.036*m)),((X(.335),-.01,.9),(.025*m,.03*m)),((X(.342),-.014,.86),(.03,.042)),((X(.346),-.018,.81),(.024,.04))],10),skin,['chest']+A+['hand'+s])
        for i in range(4):
            y=-.055+i*.026; c.add(*lock(((X(.346),y,.825),(X(.356),y-.004,.77),(X(.35),y-.012,.72),(X(.33),y-.016,.672)),.0165,.95,6,6),lambda p:skin(p) if p.z>.728 else BL,['hand'+s],sub=0)
        c.add(*lock(((X(.335),-.045,.85),(X(.32),-.085,.82),(X(.315),-.09,.78),(X(.312),-.085,.74)),.016,.95,6,5),skin,['hand'+s],sub=0)
    # head: sunken sockets, no nose, hanging jaw
    hc=V((0,-.018,1.69)); hr=(.118,.136,.15)
    def tap(q):
        z=q.z; f=1-.3*max(0,-z)**1.3; return V((q.x*f,q.y*.94,max(z,-.72)))
    br=[((.37,-.85,.02),.32,(0,.42,.0)),((.5,-.72,-.42),.3,(-.06,.2,0)),((.33,-.88,.27),.28,(.0,-.2,-.08)),((0,-.95,-.2),.15,(0,.2,0)),((.55,-.65,-.24),.28,(.07,-.12,.02)),((.72,-.3,-.5),.4,(-.16,0,0)),((.62,-.35,.35),.3,(-.05,.0,0)),((0,-.8,-.55),.3,(0,-.05,0))]
    def hcol(p):
        d=math.hypot((abs(p.x)-.37*hr[0])/hr[0],(p.z-(hc.z+.02*hr[2]))/hr[2]); n=math.hypot(p.x/hr[0],(p.z-(hc.z-.2*hr[2]))/hr[2])
        if p.y<hc.y-.03: 
            if d<.2: return PIT
            if d<.3: return mix(PIT,SKD,.5)
            if n<.11: return PIT
        return skin(p)
    F=['head']; h=c.add(*sculpt(hc,hr,br,4,tap),hcol,F,sub=0)
    for k in(1,-1): c.add(*ell((k*.043,-.112,1.692),(.0185,.016,.0125),8,6,(0,k*-16,0)),hexc(CF['eye']) if CF else hexc(0xffb24a) if wk else GLOW,F,sub=0,glow=True); c.add(*ell((k*.116,.0,1.68),(.012,.024,.034),6,5,(0,k*14,0)),skin,F)
    te=[];tb=[]
    for i in range(7): a=(i-3)/3; te.append(boxm((a*.045,-.128+.024*a*a,1.578),(.0125,.012,.026)))
    for i in range(6): a=(i-2.5)/2.5; tb.append(boxm((a*.04,-.122+.024*a*a,1.545),(.0125,.012,.022)))
    c.add(*join(*te),BONE,F,sub=0); c.add(*join(*tb),BONE,['jaw'],sub=0)
    c.add(*loft([((-.088,.0,1.6),(.02,.014)),((-.082,-.045,1.55),(.024,.016)),((-.05,-.1,1.522),(.024,.018)),((0,-.12,1.515),(.024,.02)),((.05,-.1,1.522),(.024,.018)),((.082,-.045,1.55),(.024,.016)),((.088,.0,1.6),(.02,.014))],8,ref=V((0,0,1))),skin,['jaw'])
    c.add(*ell((0,-.055,1.55),(.058,.06,.03),10,6),mix(PIT,FLESH,.4),['jaw'],sub=0)
    if CF: CF['fit'](c,w,skin); return c
    if not reed:
        HR=[];q=lambda p:mix(WEEDD,hexc(0x2a3a3c),.5) if p.x<.02 else WEEDD
        cv,cf=sculpt(hc+V((0,.014,.01)),(.124,.142,.156),[],3); ks=[i for i,p in enumerate(cv) if p.z>1.765 or p.y>.03+max(0,(1.7-p.z)*.4)]; mp={o:i for i,o in enumerate(ks)}
        c.add([cv[i] for i in ks],[tuple(mp[i] for i in f) for f in cf if all(i in mp for i in f)],q,F,sub=0,solid=.01)
        for i in range(15):
            a=R(-20+ i*220/14); x,y=math.cos(a),math.sin(a); l=random.uniform(.24,.5)
            HR.append(lock(((x*.03,y*.03,1.838),(x*.13,y*.14+.0,1.84),(x*.15,y*.165,1.72),(x*.125,y*.15,1.8-l)),.026,.35))
        for x,z in((-.05,1.63),(.02,1.7),(.075,1.6)): HR.append(lock(((x*.4,-.03,1.842),(x*.9,-.13,1.86),(x*1.1,-.17,1.78),(x*1.2,-.148,z)),.02,.3))
        c.add(*join(*HR),q,F)
        if wk: lamplighter(c,w)
        else:
            for i in range(3): c.add(*plate((.205+.03*i,-.005,1.475-.048*i),(.7+.12*i,-.15,.9-.25*i),(-.6,0,1),.1,.15,.04,ridge=.024),lambda p:mix(RUSTD,IRON,max(0,min(1,(p.z-1.26)*3.6))),['uarmL','chest'],sub=0,smooth=False,solid=.011)
            c.add(*plate((.075,-.12,1.42),(.35,-1,.15),(-.1,0,1),.085,.27,.035,ridge=.02),lambda p:mix(RUSTD,IRON,max(0,min(1,(p.z-1.14)*3.2))),['chest'],sub=0,smooth=False,solid=.011)
            for k in(1,-1): c.add(*plate((k*.135,-.06,.97),(k*.8,-.8,0),(0,0,1),.075,.25,.025),lambda p:mix(RUSTD,RUST,max(0,min(1,(p.z-.72)*4))),['hips','thigh'+('L' if k>0 else 'R')],sub=0,smooth=False,solid=.011)
            c.add(*plate((-.1*w,-.075,.5),(0,-1,.1),(0,0,1),.056,.3,.025),lambda p:mix(RUSTD,IRON,max(0,min(1,(p.z-.2)*3))),['shinR'],sub=0,smooth=False,solid=.01)
            for x,y,z,dx,dz in((.05,.1,1.38,.05,.26),(-.06,.1,1.33,-.09,.2),(.0,.1,1.22,.02,.14)): c.add(*spike((x,y-.05,z-.03),(x+dx*.4,y+.12,z+dz*.4),(x+dx,y+.24,z+dz),.017,1,5),RUSTD,['chest','spine'],sub=0,smooth=False)
            hx,hz=-.343*w,.79; bl=[(-.02,0),(-.02,.035),(-.42,.05),(-.62,.13),(-.72,.02),(-.6,.0),(-.55,-.045),(-.42,-.03),(-.36,-.06),(-.2,-.035)]
            o=len(bl); vs=[V((hx+sx*.006,y,hz+z)) for sx in(1,-1) for y,z in bl]; c.add(vs,[tuple(range(o)),tuple(range(2*o-1,o-1,-1))]+[(i,(i+1)%o,o+(i+1)%o,o+i) for i in range(o)],lambda p:mix(RUSTD,mix(IRON,RUST,.5+.5*math.sin(p.y*40)),min(1,max(0,.35+(hz+.05-p.z)*8))),['handR'],sub=0,smooth=False)
            c.add(*lathe([(.012,-.05),(.016,-.045),(.016,.14),(.012,.145)],(hx,.03,hz+.015),(0,1,0),6),ROPE,['handR'],sub=0)
        W=[]
        for x,y,z,l in((.17,-.07,1.44,.4),(.12,-.12,1.42,.3),(.2,.05,1.43,.45),(.05,.12,1.44,.4),(-.1,.11,1.44,.5)): W.append(lock(((x*.8,y*.8,z+.02),(x*1.2,y*1.35,z),(x*1.15,y*1.5,z-l*.5),(x*1.0,y*1.45,z-l)),.024,.22))
        c.add(*join(*W),WEED,['chest','spine','uarmL'])
        for x,y,z in((.13,-.105,1.36),(.16,-.09,1.31),(.12,-.118,1.29),(-.02,.12,1.3),(.03,.125,1.26)): c.add(*lathe([(.003,.022),(.012,.018),(.022,-.004)],(x,y,z),(x*4,y*7,.1),8),BONE,['chest'],sub=0)
    else:
        H=[]
        for i in range(17):
            a=R(-52+284*i/16); x,y=math.cos(a),math.sin(a); H.append(loft([((x*.2,y*.2-.0,1.5+.05*(i%2)),(.022,.016)),((x*.168,y*.185,1.7),(.026,.02)),((x*.1,y*.12+.02,1.88),(.024,.018)),((x*.03,y*.04+.05,2.0+.07*((i*5)%3)),(.004,.004))],5))
        for i in range(5): x=(i-2)*.04; H.append(loft([((x*1.1,-.165+abs(x)*.4,1.775-.025*(i%2)),(.006,.006)),((x*1.0,-.16+abs(x)*.4,1.81),(.022,.016)),((x*.6,-.07,1.92),(.02,.016)),((x*.2,.04,2.04),(.004,.004))],5))
        c.add(*join(*H),lambda p:mix(STRAWD,STRAW,.5+.5*math.sin(math.atan2(p.y,p.x)*14+p.z*9)),F,sub=0,smooth=False)
        for z,rr in((1.8,.172),(1.62,.2)): c.add(*loft([((0,.01,z+.014),(rr-.01,rr)),((0,.01,z+.01),(rr+.018,rr+.028)),((0,.01,z-.01),(rr+.02,rr+.03)),((0,.01,z-.014),(rr-.01,rr))],14,arc=(-55,235) if z<1.7 else None),IROND,F,sub=0,smooth=False)
        for k in(1,-1):
            for i in range(3): c.add(*plate((k*(.24+.045*i),0,1.5-.05*i),(k*(.7+.12*i),-.1,.9-.25*i),(-k*.6,0,1),.13,.18,.05,ridge=.03),lambda p:mix(RUSTD,IRON,max(0,min(1,(p.z-1.22)*3.2))),['uarm'+('L' if k>0 else 'R'),'chest'],sub=0,smooth=False,solid=.014)
            for y,l in((-.07,.13),(.02,.2),(.1,.14)): c.add(*spike((k*.25,y,1.5),(k*.3,y,1.56),(k*(.31+l*.5),y*1.3,1.53+l),.024,.9),BONED,['uarm'+('L' if k>0 else 'R'),'chest'],sub=0,smooth=False)
        S=[]
        for i in range(9):
            x=(i-4)*.052; t=x*1.1; S.append(loft([((x*.85,.17+.02*(i%2),1.0),(.028,.028)),((x,.2+.025*(i%2),1.3),(.034,.034)),((x+t*.3,.21+.03*(i%2),1.66+.07*math.cos(i*2)),(.028,.028)),((x+t*1.1,.3+.05*(i%2),1.98+.17*math.cos(i*2.3)),(.004,.004))],7))
        c.add(*join(*S),lambda p:mix(STRAWD,STRAW,.5+.5*math.sin(p.x*110)) if p.z<1.75 else BONED,['chest','spine'])
        for z in(1.14,1.42): c.add(*loft([((0,.05,z+.018),(.235,.2)),((0,.05,z+.014),(.25,.215)),((0,.05,z-.014),(.25,.215)),((0,.05,z-.018),(.235,.2))],16),ROPE,['chest','spine'],sub=0)
        # woven tower shield carried across the front of the left arm
        sx,sz,sy=.27,.98,-.2; B=['shield']; vs=[];fs=[]; SS=[]
        for i in range(9):
            u=(i-4)/4; x=sx-.06+u*.27; y=sy+.09*u*u; top=.46-.12*u*u; bot=.52-.16*u*u; SS.append(loft([((x,y,sz-bot),(.012,.012)),((x,y,sz-bot+.04),(.034,.026)),((x,y-.012,sz),(.038,.03)),((x,y,sz+top-.07),(.034,.026)),((x+u*.03,y-.02,sz+top+.09+.06*(i%2)),(.002,.002))],6))
        c.add(*join(*SS),lambda p:mix(STRAWD,STRAW,.45+.55*math.sin(p.z*34+round((p.x-.21)/.0675)*math.pi)),B)
        for z in(-.34,-.02,.3):
            q=[]
            for j in range(9): u=(j-4)/4; q.append(((sx-.06+u*.3,sy+.09*u*u-.034,sz+z),(.026,.013)))
            c.add(*loft([(p_,(.034,.012)) for p_,_ in q],4,ref=V((0,0,1))),lambda p:mix(RUST,IRON,.5+.5*math.sin(p.x*60)),B,sub=0,smooth=False)
            for j in(1,3,5,7): u=(j-4)/4; c.add(*spike((sx-.06+u*.3,sy+.09*u*u-.04,sz+z),(sx-.06+u*.31,sy-.08,sz+z),(sx-.06+u*.34,sy-.15,sz+z+.01),.02,1),IRON,B,sub=0,smooth=False)
        kc=V((sx-.06,sy-.075,sz+.13)); kv,kf=sculpt(kc,(.082,.07,.1),br,3,tap); c.add(kv,kf,lambda p:INK if (math.hypot((abs(p.x-kc.x)-.032)/.022,(p.z-kc.z)/.022)<1 or math.hypot((p.x-kc.x)/.012,(p.z-kc.z+.03)/.02)<1) and p.y<kc.y else BONE,B,sub=0)
        c.add(*join(*[boxm((kc.x+(i-2.5)*.016,kc.y-.052,kc.z-.082),(.011,.012,.03)) for i in range(6)]),BONED,B,sub=0,smooth=False)
        for k in(1,-1): c.add(*spike((kc.x+k*.06,kc.y,kc.z+.05),(kc.x+k*.15,kc.y-.02,kc.z+.07),(kc.x+k*.17,kc.y-.05,kc.z+.2),.026,.9),BONED,B,sub=0)
    return c
def anims(c):
    reed=c.name=='reedback'
    base={'hips':(6,0,0),'hips@':(0,0,-.05),'spine':(22,0,0),'chest':(24,0,0),'neck':(12,0,0),'head':(-42,8,0),'jaw':(16,0,0),'thighL':(-24,0,6),'shinL':(34,0,0),'footL':(-14,0,0),'thighR':(-10,0,-8),'shinR':(30,0,0),'footR':(-22,0,0),'uarmL':(-52,0,-4),'farmL':(-40,0,0),'handL':(20,0,0),'uarmR':(-44,0,4),'farmR':(-46,0,0),'handR':(24,0,0)}
    if reed: base.update({'spine':(12,0,-6),'chest':(12,0,-8),'neck':(6,0,6),'head':(-20,0,8),'uarmL':(-34,0,-14),'farmL':(-40,0,0),'shield':(58,0,14),'uarmR':(6,12,0),'farmR':(-50,0,0)})
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    def st(s):
        L,Rr=('L','R') if s>0 else('R','L'); k={'hips':(6,5*s,-10*s),'hips@':(0,0,-.07),'spine':(22 if not reed else 12,0,6*s),'chest':(24 if not reed else 12,-4*s,6*s),'head':(-42 if not reed else -20,10*s,-6*s),'thigh'+L:(-38,0,0),'shin'+L:(22,0,0),'foot'+L:(-2,0,0),'thigh'+Rr:(22,0,0),'shin'+Rr:(34,0,0),'foot'+Rr:(14,0,0)}
        if not reed: k.update({'uarmL':(-52+12*s,0,-4),'uarmR':(-44-12*s,0,4)})
        else: k['uarmR']=(6+18*s,12,0)
        return B(**{a.replace('@','_at'):v for a,v in k.items()})
    def mid(s):
        L,Rr=('L','R') if s>0 else('R','L'); return B(**{'hips_at':(0,0,-.02),'thigh'+L:(-8,0,0),'shin'+L:(14,0,0),'foot'+L:(-4,0,0),'thigh'+Rr:(-22,0,0),'shin'+Rr:(62,0,0),'foot'+Rr:(6,0,0)})
    c.action('walk',{0:st(1),.25:mid(1),.5:st(-1),.75:mid(-1),1:st(1)}); c.action('idle',{0:base,.8:B(hips_at=(0,0,-.065),chest=(28 if not reed else 15,0,0),head=(-44 if not reed else -22,-8,0),jaw=(24,0,0)),1.6:base})
    if reed: up=B(hips=(-4,0,-20),spine=(-4,0,-10),chest=(-6,0,-14),head=(-6,0,30),uarmR=(-150,0,-14),farmR=(-50,0,0),jaw=(34,0,0),shield=(58,0,30)); hit=B(hips=(16,0,18),spine=(20,0,12),chest=(18,0,16),head=(-20,0,-20),uarmR=(-58,0,20),farmR=(-8,0,0),handR=(10,0,0),thighL=(-52,0,0),shinL=(44,0,0),thighR=(24,0,0),jaw=(6,0,0))
    else: up=B(hips=(-6,0,0),spine=(-8,0,0),chest=(-10,0,0),head=(-4,0,0),uarmL=(-156,0,-16),uarmR=(-162,0,16),farmL=(-46,0,0),farmR=(-46,0,0),handL=(-30,0,0),handR=(-30,0,0),jaw=(38,0,0)); hit=B(hips=(18,0,0),spine=(26,0,0),chest=(24,0,0),head=(-44,0,0),uarmL=(-62,0,10),uarmR=(-62,0,-10),farmL=(-10,0,0),farmR=(-10,0,0),thighL=(-56,0,0),shinL=(46,0,0),thighR=(24,0,0),jaw=(4,0,0))
    c.action('windup',{0:base,.3:up,.8:{**up,'hips@':(0,0,-.02)}}); c.action('hit',{0:up,.09:hit,.22:hit,.5:base})
    c.action('stagger',{0:base,.1:B(hips=(-16,0,14),spine=(-16,0,8),chest=(-14,0,8),head=(-22,0,-20),jaw=(36,0,0),uarmL=(-30,-46,0),uarmR=(-30,46,0),farmL=(-20,0,0),farmR=(-20,0,0),thighR=(30,0,-8),shinR=(20,0,0),thighL=(-34,0,6)),.7:B(hips=(-8,0,-10),spine=(-8,0,-8),chest=(-6,0,-6),head=(-10,0,18),uarmL=(-24,-34,0),uarmR=(-24,34,0)),1.2:base})
    fly=B(hips=(-64,0,20),spine=(-20,0,0),chest=(-18,0,10),head=(-30,0,-20),jaw=(40,0,0),uarmL=(-120,-30,0),farmL=(-20,0,0),uarmR=(-100,40,0),farmR=(-30,0,0),thighL=(-50,0,14),shinL=(40,0,0),thighR=(-10,0,-16),shinR=(70,0,0),hips_at=(0,0,-.1))
    ly=B(hips=(-88,0,0),hips_at=(0,.3,-.8),spine=(-3,0,0),chest=(-3,0,6),head=(4,0,34),jaw=(34,0,0),thighL=(-30,0,16),shinL=(60,0,0),thighR=(-14,0,-14),shinR=(30,0,0),uarmL=(-8,-70,0),farmL=(-20,0,0),uarmR=(-10,76,0),farmR=(-30,0,0))
    c.action('air',{0:base,.12:fly,.3:{**fly,'hips':(-96,0,30),'uarmL':(-80,-60,0)},.6:{**fly,'hips':(-92,0,10)}}); c.action('down',{0:{**fly,'hips':(-92,0,10)},.08:ly,.6:ly})
    c.action('getup',{0:ly,.25:B(hips=(-40,0,-20),hips_at=(0,.2,-.6),spine=(30,0,0),chest=(26,0,0),head=(-10,0,0),uarmR=(40,30,0),farmR=(-10,0,0),uarmL=(-40,0,0),thighL=(-90,0,10),shinL=(110,0,0),thighR=(-40,0,-10),shinR=(100,0,0)),.5:B(hips=(20,0,0),hips_at=(0,0,-.34),spine=(34,0,0),chest=(26,0,0),head=(-50,0,0),thighL=(-80,0,8),shinL=(96,0,0),thighR=(-20,0,-8),shinR=(80,0,0)),.8:base})
    cr=B(hips=(60,0,0),hips_at=(0,-.1,-.56),spine=(10,0,0),chest=(-10,0,0),head=(-70,0,0),jaw=(40,0,0),uarmL=(-150,0,-10),farmL=(-10,0,0),uarmR=(-90,0,10),farmR=(-60,0,0),thighL=(20,0,0),shinL=(20,0,0),thighR=(-10,0,0),shinR=(40,0,0))
    c.action('rise',{0:cr,.2:{**cr,'uarmL':(-90,0,-10),'farmL':(-60,0,0),'uarmR':(-150,0,10),'farmR':(-10,0,0)},.4:cr,.75:B(hips=(24,0,0),hips_at=(0,0,-.3),spine=(30,0,0),chest=(20,0,0),head=(-50,0,0),thighL=(-70,0,0),shinL=(90,0,0),thighR=(-20,0,0),shinR=(70,0,0)),1.0:base})
    # second attack: a wide sideways hack (shield bash for the Reedback)
    if reed:
        u2=B(hips=(-2,0,34),spine=(-4,0,16),chest=(-2,0,18),head=(-10,0,-50),uarmL=(-50,0,30),farmL=(-50,0,0),shield=(58,0,20)); h2=B(hips=(20,0,-20),spine=(18,0,-12),chest=(12,0,-14),head=(-24,0,30),uarmL=(-84,0,-16),farmL=(-8,0,0),shield=(66,0,0),thighL=(-60,0,0),shinL=(50,0,0),thighR=(30,0,0),hips_at=(0,-.12,-.12))
    else:
        u2=B(hips=(4,0,-40),spine=(8,0,-24),chest=(8,0,-26),head=(-20,0,70),uarmR=(-70,0,-70),farmR=(-30,0,0),uarmL=(-60,0,20),jaw=(36,0,0)); h2=B(hips=(16,0,34),spine=(18,0,22),chest=(14,0,24),head=(-34,0,-50),uarmR=(-84,0,50),farmR=(-6,0,0),handR=(40,0,0),uarmL=(30,-20,0),thighL=(-54,0,0),shinL=(46,0,0),thighR=(26,0,0))
    c.action('windup2',{0:base,.3:u2,.8:{**u2,'hips@':(0,0,-.1)}}); c.action('hit2',{0:u2,.1:h2,.24:h2,.52:base})
    c.action('flinch',{0:base,.06:B(hips=(-8,0,18),spine=(-4,0,14),chest=(-2,0,16),head=(-10,0,-34),uarmL=(-30,-24,0)),.28:base})
    dn=B(hips=(-88,0,0),hips_at=(0,.3,-.8),spine=(-3,0,0),chest=(-3,0,6),neck=(0,0,0),head=(4,0,34),jaw=(34,0,0),thighL=(-10,0,16),shinL=(30,0,0),thighR=(-26,0,-14),shinR=(50,0,0),uarmL=(-8,-70,0),farmL=(-20,0,0),uarmR=(-10,76,0),farmR=(-30,0,0))
    if reed: dn['shield']=(20,0,0)
    c.action('die',{0:base,.18:B(hips=(-30,0,0),hips_at=(0,.1,-.12),spine=(-18,0,0),chest=(-14,0,0),head=(-24,0,0),uarmL=(-70,-30,0),uarmR=(-60,30,0),thighL=(-40,0,0),shinL=(60,0,0)),.45:dn,.8:dn})
def beast(kind): # four-legged dead: fenhound, cragram and cinderhound share one skeleton
    random.seed(6); c=Char(kind); b=c.bone; ram=kind=='cragram'; cin=kind=='cinder'; t=1.35 if ram else 1.0
    b('root',(0,0,0),(0,0,.2)); b('hips',(0,.4,.78),(0,.2,.8),'root'); b('spine',(0,.2,.8),(0,-.08,.82),'hips'); b('chest',(0,-.08,.82),(0,-.36,.86),'spine'); b('neck',(0,-.36,.86),(0,-.54,1.0),'chest'); b('head',(0,-.54,1.0),(0,-.86,.96),'neck'); b('jaw',(0,-.6,.95),(0,-.84,.88),'head'); b('tail1',(0,.42,.8),(0,.62,.68),'hips'); b('tail2',(0,.62,.68),(0,.78,.46),'tail1')
    for s,k in(('L',1),('R',-1)):
        b('uarm'+s,(k*.13*t,-.3,.8),(k*.145*t,-.22,.48),'chest'); b('farm'+s,(k*.145*t,-.22,.48),(k*.145*t,-.31,.15),'uarm'+s); b('hand'+s,(k*.145*t,-.31,.15),(k*.15*t,-.42,.04),'farm'+s)
        b('thigh'+s,(k*.12*t,.36,.78),(k*.145*t,.24,.46),'hips'); b('shin'+s,(k*.145*t,.24,.46),(k*.145*t,.46,.22),'thigh'+s); b('foot'+s,(k*.145*t,.46,.22),(k*.15*t,.34,.04),'shin'+s)
    if ram: SK,SKD,FU,FUD,EYE=[hexc(x) for x in(0x5a6470,0x22282f,0xc8ccd0,0x5f6a78,0xbfeaff)]
    elif cin: SK,SKD,FU,FUD,EYE=[hexc(x) for x in(0x3a3230,0x120e0e,0x2a2220,0x0c0808,0xffc040)]
    else: SK,SKD,FU,FUD,EYE=[hexc(x) for x in(0x6f7a5c,0x2c3428,0x9a7a34,0x2f2814,0xffd050)]
    HO=hexc(0xff6a18); HL=hexc(0xffd060); IC=hexc(0x9fdcff); ICD=hexc(0x4a90c8)
    skin=lambda p:mix(SKD,SK,K01(.35+.65*math.sin(p.x*31+p.z*27+math.sin(p.y*34))*.5+.3)); T=['hips','spine','chest']
    c.add(*loft([((0,.5,.76),(.04*t,.05)),((0,.44,.78),(.12*t,.13)),((0,.3,.79),(.135*t,.145)),((0,.1,.79),(.105*t,.11)),((0,-.08,.79),(.14*t,.18)),((0,-.26,.82),(.155*t,.2)),((0,-.38,.88),(.12*t,.15)),((0,-.5,.97),(.075*t,.1)),((0,-.58,1.0),(.07,.08))],14,ref=V((0,0,1))),skin,T+['neck'])
    M=[] # ribs and spine showing through
    if not ram:
        for i in range(6):
            y=-.26+i*.075; ry=.2-.018*i; q=[]
            for j in range(7): a=R(200+j*140/6-90+0); q.append(((math.cos(R(-20+j*220/6))*(.158-.008*i)*t,y+.03*math.sin(j*.6),.81-math.sin(R(-20+j*220/6))*ry*1.02),(.012,.012)))
            M.append(loft(q,5,ref=V((0,1,0))))
        c.add(*join(*M),HO if cin else BONE,['chest','spine'],sub=0,glow=cin)
    SP=[]
    for i in range(12): y=.46-i*.08; z=(.9 if i<9 else .9+(i-8)*.05)+(.03 if 5<i<10 else 0); SP.append(spike((0,y,z),(0,y+.04,z+.08),(0,y+.12,z+(.2 if not ram else .1)+.05*math.sin(i*2)),.03,.7,5,4))
    if not ram: c.add(*join(*SP),BONED if not cin else hexc(0x1a1212),T+['neck'],sub=0,smooth=False)
    # coat: reed mane, wool or char
    F=[];n=150 if ram else 46
    for i in range(n):
        if ram: a=random.uniform(0,2*math.pi); y=random.uniform(-.5,.46); x=math.cos(a)*(.17*t); z=.82+math.sin(a)*.2+(.05 if y<-.3 else 0); F.append(spike((x*.85,y,z),(x*1.25,y+.04,z+math.sin(a)*.05-.02),(x*1.3,y+.1,z-.12+math.sin(a)*.03),.05,.8,5,4))
        else: a=R(random.uniform(20,160)); y=random.uniform(-.58,-.12); x=math.cos(a)*.13; z=.9+math.sin(a)*.09+max(0,-.35-y)*.5; F.append(spike((x,y,z),(x*1.7,y+.08,z+.1),(x*2.2,y+.24,z+random.uniform(-.06,.1)),.02,.6,4,4))
    c.add(*join(*F),lambda p:mix(FUD,FU,.5+.5*math.sin(p.x*53+p.y*47+p.z*29)),T+['neck'],sub=0,smooth=False)
    for s,k in(('L',1),('R',-1)): # legs
        q=1.35 if ram else 1; X=lambda v:k*v*t
        c.add(*loft([((X(.1),-.3,.86),(.07*q,.1*q)),((X(.135),-.28,.74),(.062*q,.09*q)),((X(.145),-.23,.5),(.042*q,.05*q)),((X(.145),-.28,.3),(.032*q,.036*q)),((X(.145),-.31,.15),(.034*q,.036*q)),((X(.147),-.33,.07),(.045*q,.045*q))],9),skin,['chest','uarm'+s,'farm'+s,'hand'+s])
        c.add(*loft([((X(.09),.38,.84),(.08*q,.12*q)),((X(.125),.32,.68),(.075*q,.115*q)),((X(.145),.25,.47),(.045*q,.055*q)),((X(.145),.37,.34),(.032*q,.036*q)),((X(.145),.455,.22),(.032*q,.034*q)),((X(.147),.41,.1),(.032*q,.034*q)),((X(.15),.38,.05),(.042*q,.045*q))],9),skin,['hips','thigh'+s,'shin'+s,'foot'+s])
        for bone,y in(('hand',-.36),('foot',.33)):
            if ram: c.add(*loft([((X(.148),y+.04,.09),(.05,.05)),((X(.149),y+.01,.0),(.066,.07))],8),hexc(0x1a1a1f),[bone+s],sub=0,smooth=False)
            else:
                c.add(*ell((X(.15),y,.045),(.052,.07,.04),8,6),skin,[bone+s],sub=0)
                for i in range(3): c.add(*spike((X(.15)+(i-1)*.03,y-.05,.05),(X(.15)+(i-1)*.034,y-.1,.06),(X(.15)+(i-1)*.036,y-.13,.0),.014,.9,5),HO if cin else BONED,[bone+s],sub=0,smooth=False,glow=cin)
    hc=V((0,-.68,.99)); L=1.0 if not ram else .92 # skull
    c.add(*loft([((0,-.5,.99),(.07,.08)),((0,-.58,1.01),(.1,.1)),((0,-.66,1.01),(.1,.085)),((0,-.74,.985),(.066,.056)),((0,-.86,.96),(.05,.04)),((0,-.92,.95),(.036,.028)),((0,-.94,.945),(.01,.01))],12,ref=V((0,0,1))),lambda p:mix(skin(p),BONE,.55 if not cin else 0),['head'])
    c.add(*loft([((0,-.6,.94),(.07,.03)),((0,-.72,.905),(.05,.024)),((0,-.86,.885),(.038,.02)),((0,-.91,.885),(.01,.01))],9,ref=V((0,0,1))),lambda p:mix(skin(p),BONED,.5 if not cin else 0),['jaw'])
    TE=[];TJ=[]
    for k in(1,-1):
        c.add(*ell((k*.066,-.665,1.035),(.022,.026,.018),8,6,(0,0,k*20)),EYE,['head'],sub=0,glow=True)
        if not ram:
            for i in range(5): y=-.75-i*.035; TE.append(spike((k*.043,y,.945),(k*.045,y,.92),(k*.043,y-.005,.885 if i in(1,3) else .9),.012,1,5)); TJ.append(spike((k*.034,y+.01,.9),(k*.036,y+.01,.92),(k*.034,y,.945),.01,1,5))
            c.add(*spike((k*.06,-.56,1.07),(k*.1,-.5,1.16),(k*.12,-.42,1.24),.04,.4,6),skin,['head'],sub=0,smooth=False)
        else:
            HN=[]; 
            for i in range(13): a=R(-60+i*33); r=.2*(1-.045*i); HN.append(((k*(.07+.018*i),-.5-math.cos(a)*r*.6+.0,1.02+math.sin(a)*r*.0+.1-math.cos(a+1.2)*r),(.062*(1-i/14),.062*(1-i/14)*(1+.18*(i%2)))))
            c.add(*loft(HN,8,ref=V((1,0,0))),lambda p:mix(hexc(0x4a3f34),hexc(0xb0a080),.5+.5*math.sin(p.z*70+p.y*50)),['head'],sub=0)
    if TE: c.add(*join(*TE),BONE,['head'],sub=0,smooth=False); c.add(*join(*TJ),BONE,['jaw'],sub=0,smooth=False)
    if ram:
        c.add(*join(*[spike((x,y,z),(x*1.2,y+.06,z+.13),(x*1.5,y+.14,z+l),.05,1,5,4) for x,y,z,l in((.05,.1,.95,.34),(-.07,.0,.96,.28),(.02,-.15,1.0,.36),(-.05,.25,.93,.24),(.1,-.05,.94,.2),(-.1,-.22,.96,.22))]),lambda p:mix(ICD,IC,K01((p.z-.95)*4)),T,sub=0,smooth=False)
        c.add(*join(*[spike((x,-.8+abs(x),.89),(x,-.8,.82),(x*1.1,-.76,.72-abs(x)),.022,1,5,4) for x in(-.04,-.015,.015,.04)]),IC,['jaw'],sub=0,smooth=False)
    c.add(*loft([((0,.46,.8),(.04,.04)),((0,.6,.7),(.032,.032)),((0,.72,.56),(.024,.024)),((0,.8,.42),(.004,.004))],7,ref=V((1,0,0))) if not ram else ell((0,.5,.78),(.06,.09,.06),8,6),skin,['tail1','tail2'] if not ram else ['tail1'])
    if cin:
        fl=lambda p:mix(HL,HO,K01((p.z-.9)*3)); Q=[]
        for i in range(16): y=.4-i*.06; z=.9+(.1 if i>11 else 0); Q.append(spike((.03*math.sin(i*2),y,z),(.04*math.sin(i*3),y+.08,z+.12),(.02,y+.18,z+.2+.09*math.sin(i*1.7)),.045,.7,5,4))
        c.add(*join(*Q),fl,T+['neck'],sub=0,glow=True); c.add(*spike((0,.72,.56),(0,.86,.5),(0,.98,.66),.05,1,6),fl,['tail2'],sub=0,glow=True); c.add(*ell((0,-.1,.8),(.12,.24,.13),10,7),HO,['chest','spine'],sub=0,glow=True)
    return c
def qanims(c):
    ram=c.name=='cragram'
    base={'hips':(0,0,0),'hips@':(0,0,-.03),'spine':(2,0,0),'chest':(4,0,0),'neck':(8,0,0),'head':(6,0,0),'jaw':(10,0,0),'uarmL':(4,0,0),'farmL':(-6,0,0),'handL':(0,0,0),'uarmR':(-4,0,0),'farmR':(-2,0,0),'handR':(0,0,0),'thighL':(-2,0,0),'shinL':(4,0,0),'footL':(0,0,0),'thighR':(4,0,0),'shinR':(0,0,0),'footR':(0,0,0),'tail1':(-14,0,0),'tail2':(-10,0,0)}
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    gath=B(hips=(16,0,0),hips_at=(0,0,.02),spine=(-14,0,0),chest=(-12,0,0),neck=(0,0,0),head=(-4,0,0),uarmL=(40,0,0),farmL=(-50,0,0),uarmR=(26,0,0),farmR=(-62,0,0),handL=(40,0,0),handR=(40,0,0),thighL=(-52,0,0),shinL=(28,0,0),thighR=(-40,0,0),shinR=(36,0,0),tail1=(10,0,0))
    land_=B(hips=(4,0,0),hips_at=(0,0,-.08),uarmL=(-6,0,0),farmL=(-4,0,0),uarmR=(-26,0,0),farmR=(-8,0,0),thighL=(-10,0,0),shinL=(10,0,0),thighR=(16,0,0),shinR=(16,0,0))
    ext=B(hips=(-10,0,0),hips_at=(0,0,.05),spine=(10,0,0),chest=(6,0,0),neck=(6,0,0),head=(-4,0,0),uarmL=(-58,0,0),farmL=(-10,0,0),uarmR=(-44,0,0),farmR=(-18,0,0),thighL=(46,0,0),shinL=(-6,0,0),thighR=(34,0,0),shinR=(4,0,0),footL=(30,0,0),footR=(30,0,0),tail1=(-40,0,0))
    c.action('walk',{0:gath,.25:ext,.42:land_,.6:B(hips=(6,0,0),uarmL=(20,0,0),uarmR=(10,0,0),thighL=(20,0,0),thighR=(30,0,0)),1:gath})
    c.action('idle',{0:base,.6:B(hips_at=(0,0,-.05),neck=(20,0,14),head=(10,0,14),jaw=(18,0,0)),1.2:B(hips_at=(0,0,-.03),neck=(18,0,-14),head=(8,0,-12)),1.8:base})
    up=B(hips=(6,0,0),hips_at=(0,.12,-.2),spine=(8,0,0),chest=(6,0,0),neck=(-16,0,0),head=(20,0,0),jaw=(30,0,0),uarmL=(-34,0,0),farmL=(-20,0,0),uarmR=(-26,0,0),farmR=(-28,0,0),thighL=(-46,0,0),shinL=(52,0,0),footL=(-20,0,0),thighR=(-40,0,0),shinR=(48,0,0),footR=(-20,0,0),tail1=(-40,0,0))
    if ram: up=B(hips=(12,0,0),hips_at=(0,.1,-.08),chest=(12,0,0),neck=(30,0,0),head=(34,0,0),uarmL=(30,0,0),farmL=(-60,0,0),uarmR=(-10,0,0),thighL=(-20,0,0),shinL=(20,0,0))
    hit=B(hips=(-14,0,0),hips_at=(0,-.22,.1),spine=(-4,0,0),neck=(4,0,0),head=(-12,0,0),jaw=(4,0,0),uarmL=(-70,0,0),farmL=(-10,0,0),uarmR=(-60,0,0),farmR=(-20,0,0),thighL=(40,0,0),shinL=(-6,0,0),thighR=(34,0,0),shinR=(0,0,0),tail1=(-50,0,0))
    if ram: hit=B(hips=(-6,0,0),hips_at=(0,-.26,.02),neck=(-10,0,0),head=(-30,0,0),uarmL=(-40,0,0),uarmR=(-30,0,0),thighL=(36,0,0),thighR=(30,0,0))
    c.action('windup',{0:base,.3:up,.8:{**up,'neck':(up['neck'][0]-4,0,0)}}); c.action('hit',{0:up,.09:hit,.24:hit,.5:base})
    u2=B(hips=(-26,0,0),hips_at=(0,.06,.06),spine=(-10,0,0),chest=(-10,0,0),neck=(-10,0,0),jaw=(36,0,0),uarmL=(-60,0,0),farmL=(-60,0,0),uarmR=(-46,0,0),farmR=(-70,0,0),thighL=(20,0,0),shinL=(10,0,0),thighR=(24,0,0),shinR=(10,0,0)); h2=B(hips=(10,0,0),hips_at=(0,-.2,-.14),spine=(6,0,0),neck=(16,0,0),head=(0,0,0),jaw=(0,0,0),uarmL=(-40,0,0),farmL=(-6,0,0),uarmR=(-36,0,0),thighL=(10,0,0),thighR=(16,0,0))
    c.action('windup2',{0:base,.3:u2,.8:u2}); c.action('hit2',{0:u2,.1:h2,.24:h2,.52:base})
    c.action('stagger',{0:base,.15:B(hips=(4,0,16),hips_at=(0,.05,-.16),chest=(10,14,-20),neck=(24,0,-24),head=(10,20,0),jaw=(34,0,0),uarmL=(-20,24,0),uarmR=(20,-20,0),thighL=(-24,0,14),shinL=(30,0,0),thighR=(12,0,-14)),.7:B(hips=(2,0,-12),hips_at=(0,.02,-.12),chest=(8,-10,14),neck=(20,0,22),jaw=(30,0,0)),1.2:base})
    c.action('flinch',{0:base,.06:B(hips=(-6,0,14),chest=(-6,0,14),neck=(-20,0,-30),jaw=(34,0,0),hips_at=(0,.06,-.06)),.28:base})
    fly=B(hips=(-30,60,0),hips_at=(0,0,.05),spine=(-14,0,0),chest=(-10,0,0),neck=(-20,0,20),jaw=(40,0,0),uarmL=(-50,0,0),farmL=(-40,0,0),uarmR=(-20,0,0),farmR=(-70,0,0),thighL=(40,0,0),shinL=(30,0,0),thighR=(10,0,0),shinR=(50,0,0)); ly=B(hips=(0,84,0),hips_at=(0,0,-.62),chest=(0,0,8),neck=(10,0,14),jaw=(30,0,0),uarmL=(-14,0,0),farmL=(-20,0,0),uarmR=(-30,0,0),farmR=(-10,0,0),thighL=(10,0,0),shinL=(20,0,0),thighR=(-14,0,0),shinR=(30,0,0),tail1=(0,0,0))
    c.action('air',{0:base,.12:fly,.3:{**fly,'hips':(-10,120,0)},.6:{**fly,'hips':(0,90,0)}}); c.action('down',{0:{**fly,'hips':(0,90,0)},.08:ly,.6:ly})
    cr=B(hips=(0,20,0),hips_at=(0,0,-.46),neck=(20,0,0),uarmL=(-70,0,0),farmL=(-60,0,0),uarmR=(-50,0,0),farmR=(-80,0,0),thighL=(-70,0,0),shinL=(100,0,0),footL=(-40,0,0),thighR=(-60,0,0),shinR=(96,0,0),footR=(-40,0,0)); c.action('getup',{0:ly,.35:cr,.8:base}); c.action('rise',{0:{**cr,'neck':(-30,0,0),'jaw':(40,0,0)},.4:{**cr,'neck':(-10,0,20)},.75:up,1.0:base}); c.action('die',{0:base,.2:fly,.45:ly,.8:ly})
def cranims(c): # the crawler lies flat and pulls itself along
    base={'hips':(78,0,0),'hips@':(0,.1,-.7),'spine':(-14,0,0),'chest':(-10,0,0),'neck':(-14,0,0),'head':(-34,0,0),'jaw':(18,0,0),'uarmL':(-120,-24,0),'farmL':(-52,0,0),'handL':(46,0,0),'uarmR':(-96,24,0),'farmR':(-70,0,0),'handR':(46,0,0),'thighL':(6,-8,0),'shinL':(4,0,0),'footL':(60,0,0),'thighR':(6,8,0),'shinR':(8,0,0),'footR':(60,0,0)}
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    a=B(hips=(78,0,12),spine=(-14,0,10),chest=(-10,0,8),head=(-34,0,-16),uarmL=(-158,-14,0),farmL=(-20,0,0),uarmR=(-66,28,0),farmR=(-70,0,0),thighL=(6,-8,14),thighR=(6,8,14)); b_=B(hips=(78,0,-12),spine=(-14,0,-10),chest=(-10,0,-8),head=(-34,0,16),uarmR=(-158,14,0),farmR=(-20,0,0),uarmL=(-66,-28,0),farmL=(-70,0,0),thighL=(6,-8,-14),thighR=(6,8,-14))
    c.action('walk',{0:a,.25:B(hips_at=(0,.1,-.64)),.5:b_,.75:B(hips_at=(0,.1,-.64)),1:a}); c.action('idle',{0:base,.8:B(chest=(-18,0,0),head=(-40,10,0),jaw=(28,0,0)),1.6:base})
    up=B(hips=(62,0,0),hips_at=(0,.22,-.72),spine=(-24,0,0),chest=(-20,0,0),head=(-20,0,0),jaw=(44,0,0),uarmL=(-70,-30,0),farmL=(-90,0,0),uarmR=(-70,30,0),farmR=(-90,0,0)); hit=B(hips=(70,0,0),hips_at=(0,-.3,-.5),spine=(-6,0,0),chest=(-4,0,0),head=(-40,0,0),jaw=(4,0,0),uarmL=(-168,-6,0),farmL=(-6,0,0),uarmR=(-168,6,0),farmR=(-6,0,0),handL=(10,0,0),handR=(10,0,0))
    c.action('windup',{0:base,.3:up,.8:up}); c.action('hit',{0:up,.09:hit,.3:hit,.55:base}); c.action('windup2',{0:base,.3:{**up,'chest':(-20,0,24)},.8:{**up,'chest':(-20,0,24)}}); c.action('hit2',{0:up,.1:hit,.24:hit,.52:base})
    c.action('stagger',{0:base,.15:B(hips=(70,20,0),chest=(-24,0,20),head=(-10,0,-30),jaw=(40,0,0)),.7:B(hips=(74,-12,0),chest=(-16,0,-14)),1.2:base}); c.action('flinch',{0:base,.06:B(chest=(-30,0,16),head=(-10,0,-24),hips_at=(0,.18,-.68)),.28:base})
    fly=B(hips=(30,60,0),hips_at=(0,0,-.3),spine=(-20,0,0),uarmL=(-120,-50,0),uarmR=(-90,50,0),thighL=(30,0,0),shinL=(30,0,0),jaw=(40,0,0)); ly=B(hips=(-88,0,0),hips_at=(0,.3,-.68),spine=(-3,0,0),chest=(-3,0,6),head=(4,0,34),jaw=(34,0,0),uarmL=(-20,-70,0),uarmR=(-20,70,0),thighL=(-10,0,10),thighR=(-20,0,-10),footL=(0,0,0),footR=(0,0,0))
    c.action('air',{0:base,.12:fly,.3:{**fly,'hips':(-40,60,0)},.6:{**fly,'hips':(-88,10,0)}}); c.action('down',{0:{**fly,'hips':(-88,10,0)},.08:ly,.6:ly}); c.action('getup',{0:ly,.4:B(hips=(20,60,0),hips_at=(0,.1,-.6)),.8:base}); c.action('rise',{0:B(hips=(50,0,0),hips_at=(0,.1,-1.0),uarmL=(-170,0,0),uarmR=(-120,0,0)),.4:B(hips=(56,0,0),hips_at=(0,.1,-.9),uarmL=(-120,0,0),uarmR=(-170,0,0)),1.0:base}); c.action('die',{0:base,.2:fly,.45:ly,.8:ly})
if __name__=='__main__':
    a=sys.argv[1:]; k=a[0]; fresh(); four=k in('fenhound','cragram','cinder')
    c=(beast(k) if four else build(k)).finish(decimate=float(a[1]))
    if four: qanims(c)
    elif k=='crawler': cranims(c)
    else: anims(c)
    if k=='strawman': c.action('dormant',{0:{'hips':(0,0,0),'uarmL':(0,-80,0),'uarmR':(0,80,0),'farmL':(0,-4,0),'farmR':(0,4,0),'head':(26,0,16),'handL':(0,-20,0),'handR':(0,20,0),'thighL':(0,4,0),'thighR':(0,-4,0),'spine':(0,0,0),'chest':(4,0,0)},1.5:{'hips':(0,0,0),'uarmL':(0,-80,0),'uarmR':(0,80,0),'farmL':(0,-4,0),'farmR':(0,4,0),'head':(28,0,12),'handL':(0,-20,0),'handR':(0,20,0),'thighL':(0,4,0),'thighR':(0,-4,0),'spine':(0,0,0),'chest':(4,0,0)}})
    if 'prev' in a:
        T='/tmp/w/p_'+k; f=.6 if four or k=='crawler' else .95; preview(c,T+'_a',((1.6,-3.0,1.5),(-2.8,-1.2,1.3)),'idle',0,(400,460),f); preview(c,T+'_h',((-2.2,-2.6,1.6),),'windup',.4,(400,460),f); preview(c,T+'_w',((2.6,-2.2,1.4),),'walk',0,(400,460),f)
    export(c,f'/tmp/w/{k}.glb')
