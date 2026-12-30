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
