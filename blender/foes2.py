"""The dead of the northern road: Saltbound, Saltmaw, Sporeling, Gravemoth, Hookling and Flenser. python foes2.py <kind> <decimate> [prev]"""
import foes as F0
from foes import *
sin,cos,pi=math.sin,math.cos,math.pi; BLD=hexc(0x6a0a10); BLDD=hexc(0x2a0407)
def shard(x,y,z,l,lx,ly,w=.05): return spike((x,y,z),(x+lx*l*.5,y+ly*l*.5,z+l*.5),(x+lx*l,y+ly*l,z+l),w,.9,4,4)
def saltbound(c,w,skin): # dried out in the pans, and grown over
    CL=hexc(0xb89a76); CD=hexc(0x4e3626); S=hexc(0xf4ece4); SP=hexc(0xd8a898); G=hexc(0x66f0e2); RD=hexc(0x8a2f24)
    B=[]
    for z,r,q in((.72,.17,.2),(.9,.175,-.25),(1.06,.14,.22),(1.2,.17,-.2),(1.33,.19,.25)): # burial wrappings
        B.append(loft([((cos(a)*r*w,.0+sin(a)*r*.8,z+q*.22*cos(a)),(.03,.006)) for a in[2*pi*i/16 for i in range(17)]],6,ref=V((0,0,1))))
    for s in(1,-1):
        for i in range(4): t=.2+i*.24; x=s*(.2+.15*t)*w; B.append(loft([((x+cos(a)*.047,sin(a)*.05,1.36-.56*t+.02*cos(a+i)),(.026,.007)) for a in[2*pi*j/9 for j in range(10)]],5,ref=V((0,0,1))))
        for i in range(3): B.append(loft([((s*.1*w+cos(a)*.078,sin(a)*.08,.62-.18*i+.03*cos(a+i)),(.03,.007)) for a in[2*pi*j/9 for j in range(10)]],5,ref=V((0,0,1))))
    c.add(*join(*B),lambda p:mix(CD,CL,.55+.45*sin(p.x*40+p.z*33)),['hips','spine','chest','uarmL','farmL','uarmR','farmR','thighL','shinL','thighR','shinR'],sub=0)
    # a head cloth wound twice and left to fly
    for z,r in((1.8,.148),(1.75,.155),(1.86,.125)): c.add(*loft([((cos(a)*r,-.01+sin(a)*(r+.012),z+.02*sin(a*2)),(.042,.03)) for a in[2*pi*i/16 for i in range(17)]],7,ref=V((0,0,1))),lambda p:mix(hexc(0x3a120e),RD,.5+.5*sin(p.x*30+p.z*44)),['head'],sub=0)
    c.add(*lathe([(.13,0),(.1,.07),(.01,.1)],(0,0,1.86),(0,.1,1),12),RD,['head'],sub=0)
    c.add(*loft([((.06,.14,1.78),(.06,.014)),((.1,.26,1.68),(.075,.012)),((.12,.32,1.42),(.085,.012)),((.09,.36,1.12),(.07,.01)),((.05,.34,.92),(.02,.006))],6),lambda p:mix(hexc(0x3a120e),RD,K01((p.z-.9)*1.2)),['head','chest'],sub=0)
    c.add(*loft([((-.13,-.08,1.62),(.02,.05)),((-.07,-.155,1.575),(.02,.055)),((0,-.175,1.565),(.02,.06)),((.07,-.155,1.575),(.02,.055)),((.13,-.08,1.62),(.02,.05))],6,ref=V((0,0,1))),lambda p:mix(CD,CL,.5+.4*sin(p.x*60)),['head'],sub=0)
    I=[]
    for x,y,z,l,a,b in((.24,.0,1.4,.42,.35,0),(.18,.07,1.42,.3,.1,.35),(.29,-.04,1.36,.26,.7,-.1),(.26,.08,1.34,.3,.5,.4),(.1,.12,1.36,.34,-.1,.5),(-.02,.13,1.25,.3,.0,.7),(-.13,.11,1.36,.26,-.3,.6),(-.24,.03,1.4,.2,-.5,.1),(.05,.13,1.1,.2,.1,.9)): I.append(shard(x*w,y,z,l,a,b,.052))
    c.add(*join(*I),lambda p:mix(SP,S,K01((p.z-1.38)*3.4)),['chest','spine','uarmL','uarmR'],sub=0,smooth=False)
    c.add(*join(shard(.21*w,.03,1.38,.24,.6,-.5,.045),shard(.0,.13,1.18,.2,.3,.9,.04)),G,['chest','spine'],sub=0,smooth=False,glow=True)
    for s,k in(('L',1),('R',-1)): # each arm ends in a blade of salt
        hx,hz=k*.343*w,.79; l=1.0 if k<0 else .72; O=[(-.05,-.03),(-.05,.05),(.2*l,.075),(.42*l,.03),(.74*l,-.04),(.45*l,-.06),(.22*l,-.05)]
        flatY(c,hx,hz-.03,O,.02,lambda p:mix(SP,S,K01((-p.y)*2.2)),G,['hand'+s],.7); c.add(*join(*[shard(hx,.03-.05*i,hz-.02,.1+.03*(i%2),k*.5,.4,.03) for i in range(3)]),S,['hand'+s],sub=0,smooth=False)
    c.add(*join(*[spike((x,-.13,.98),(x*1.1,-.16,.8),(x*1.2,-.15,.56-.05*(i%3)),.05,.3,4) for i,x in enumerate((-.1,-.03,.04,.11))]),RD,['hips'],sub=0)
def sporeling(c,w,skin): # the wood took root in them
    ST=hexc(0xd8c4b8); SD=hexc(0x5a4450); CP=hexc(0xc83a7e); CPD=hexc(0x4a1236); G=hexc(0x7affc0); GR=hexc(0x2f5a48); GD=hexc(0x142a26)
    hc=(0,.03,1.86); gl=lambda p:mix(hexc(0x1f8a6a),G,.5+.5*sin(math.atan2(p.y-.03,p.x)*22))
    c.add(*lathe([(.08,-.0),(.2,.0),(.375,.03),(.4,.055)],hc,(.05,.12,1),26),gl,['head'],sub=0,glow=True)
    c.add(*lathe([(.4,.05),(.43,.045),(.435,.075),(.39,.17),(.28,.27),(.14,.33),(.01,.35)],hc,(.05,.12,1),26),lambda p:mix(CPD,CP,K01((p.z-1.86)*3.2+.25*sin(math.atan2(p.y,p.x)*6))),['head'],sub=0)
    c.add(*join(*[ell((cos(a)*r*1.02+.012,.05+sin(a)*r,1.86+h),(s,s,s*.5),7,5) for a,r,h,s in((.3,.3,.265,.045),(1.4,.22,.31,.038),(2.5,.31,.25,.05),(3.6,.2,.32,.04),(4.4,.33,.2,.05),(5.3,.27,.265,.042),(0,.03,.35,.04))]),ST,['head'],sub=0)
    c.add(*join(*[lock(((x,-.13+abs(x)*.5,1.88),(x*1.05,-.165+abs(x)*.5,1.76),(x*1.1,-.17+abs(x)*.5,1.6-.05*sin(i*2)),(x*1.05,-.15+abs(x)*.5,1.42-.07*(i%3))),.013,.5,5,4) for i,x in enumerate((-.13,-.1,-.075,.08,.11,.14))]),SD,['head'],sub=0)
    # belly full of spores
    c.add(*ell((0,-.075,1.07),(.125*w,.1,.15),12,9),lambda p:mix(GR,G,K01(.2+(.17-(p-V((0,-.17,1.09))).length)*7)),['spine'],sub=0,glow=True)
    c.add(*join(*[loft([((x,-.12-.05*cos(x*9),1.22),(.014,.014)),((x*1.25,-.185+abs(x)*.5,1.08),(.012,.012)),((x*.9,-.12,.94),(.014,.014))],5) for x in(-.1,-.055,0,.055,.1)]),SD,['spine'],sub=0)
    M=[];L=[]
    for bone,x,y,z,r,dx,dy in(('uarmL',.25,.02,1.33,.12,1,.2),('uarmL',.28,.02,1.22,.09,1,-.1),('farmL',.33,.02,1.02,.08,1,.3),('uarmR',-.25,.03,1.35,.14,-1,.2),('uarmR',-.29,.0,1.2,.08,-1,-.2),('thighR',-.17,-.02,.76,.09,-1,-.3),('shinL',.17,.0,.42,.08,1,-.2),('spine',.03,.13,1.24,.15,.1,1),('spine',-.06,.12,1.08,.12,-.2,1),('chest',.08,.12,1.38,.12,.3,1)):
        l=math.hypot(dx,dy); o=(x*w+dx/l*r*.35,y+dy/l*r*.35,z); c.add(*lathe([(.01,-.004),(r,.004),(r*1.04,.018),(r*.6,.045),(.01,.055)],o,(dx*.15,dy*.15,1),12),lambda p:mix(CPD,CP,K01(.4+.5*sin(p.x*50+p.y*40))),[bone],sub=0); c.add(*lathe([(.02,-.012),(r*.94,-.002)],o,(dx*.15,dy*.15,1),12),G,[bone],sub=0,glow=True)
    MO=[]
    for i in range(26): a=R(i*360/26); MO.append(spike((cos(a)*.13*w,sin(a)*.1,.98),(cos(a)*.17*w,sin(a)*.15,.85),(cos(a)*.18*w,sin(a)*.16,.6+.07*(i%4)),.03,.4,4))
    c.add(*join(*MO),lambda p:mix(GD,GR,K01((p.z-.55)*2.2)),['hips','thighL','thighR'],sub=0,smooth=False)
    for s,k in(('L',1),('R',-1)): c.add(*join(*[spike((k*.346*w,-.05+i*.032,.76),(k*.37*w,-.06+i*.036,.6),(k*.34*w,-.08+i*.04,.45-.03*(i%2)),.022,.8,5) for i in range(4)]),SD,['hand'+s],sub=0,smooth=False)
def hookling(c,w,skin): # flayed for a debt, and sent to collect
    ME=hexc(0xb03a34); MD=hexc(0x4a0c10); FA=hexc(0xe0c0a0); IR=hexc(0x8a8a94); ID=hexc(0x2a282e); SK_=hexc(0xc8a084); G=hexc(0xff4a30)
    fib=lambda p:mix(MD,ME,.5+.5*sin(p.x*90+sin(p.z*20)*2+p.y*60))
    # bare muscle over the trunk and arms
    c.add(*loft([((0,0,.94),(.15*w,.115)),((0,0,1.06),(.125*w,.1)),((0,0,1.2),(.155*w,.125)),((0,-.004,1.33),(.195*w,.142)),((0,.004,1.42),(.19*w,.11)),((0,0,1.47),(.08,.07))],16,n=2.2),lambda p:mix(fib(p),FA,.8 if abs(sin(p.z*26+abs(p.x)*14))>.965 else 0),['hips','spine','chest'],sub=0)
    for s,k in(('L',1),('R',-1)):
        X=lambda v:k*v*w; c.add(*loft([((X(.15),0,1.4),(.06,.066)),((X(.21),0,1.37),(.08,.082)),((X(.25),.008,1.26),(.058,.062)),((X(.288),.014,1.15),(.042,.044)),((X(.298),.01,1.08),(.052,.056)),((X(.32),-.002,.97),(.038,.042)),((X(.336),-.01,.89),(.03,.034))],10),fib,['chest','uarm'+s,'farm'+s],sub=0)
        c.add(*loft([((k*.09*w,0,.9),(.1*w,.106)),((k*.1*w,-.004,.7),(.084*w,.088)),((k*.1*w,-.008,.52),(.066,.07)),((k*.1*w,.012,.36),(.06,.07)),((k*.103*w,.016,.2),(.04,.044))],10),fib,['hips','thigh'+s,'shin'+s],sub=0)
    # a sack for a face, sewn shut, with the eyes burned through
    c.add(*loft([((0,0,1.46),(.1,.1)),((0,-.005,1.53),(.125,.135)),((0,-.02,1.66),(.145,.165)),((0,-.01,1.78),(.14,.155)),((0,.01,1.88),(.09,.1)),((.02,.04,1.96),(.035,.035)),((.05,.07,2.03),(.05,.05))],14),lambda p:mix(hexc(0x4a3226),SK_,.6+.4*sin(p.x*70)*sin(p.z*70)) if not(p.y<-.1 and p.z<1.66 and sin(p.x*60+p.z*20)>.3) else mix(BLD,SK_,.35),['head'],sub=0)
    c.add(*loft([((cos(a)*.115,-.0+sin(a)*.12,1.5),(.016,.016)) for a in[2*pi*i/12 for i in range(13)]],5,ref=V((0,0,1))),ROPE,['head'],sub=0)
    for k in(1,-1): c.add(*ell((k*.052,-.165,1.71),(.026,.014,.03),8,6),G,['head'],sub=0,glow=True)
    c.add(*loft([((-.07,-.165,1.6),(.006,.006)),((0,-.18,1.59),(.006,.006)),((.07,-.165,1.6),(.006,.006))],4),INK,['head'],sub=0); c.add(*join(*[boxm((x,-.178+abs(x)*.12,1.6),(.007,.01,.045),(0,x*200,0)) for x in(-.055,-.03,0,.03,.055)]),INK,['head'],sub=0,smooth=False)
    # hooks through the back, chains hanging, a cleat of iron round the neck
    H=lambda x,y,z,s,k: loft([((x,y,z+.22*s),(.014,.014)),((x,y,z),(.016,.016)),((x+k*.03*s,y-.04*s,z-.08*s),(.015,.015)),((x+k*.02*s,y-.13*s,z-.09*s),(.013,.013)),((x,y-.17*s,z+.0*s),(.009,.009)),((x,y-.16*s,z+.06*s),(.001,.001))],6)
    for x,z in((-.11,1.36),(.1,1.38),(.0,1.2)): c.add(*join(H(x,.24,z,1.0,1)),IR,['chest','spine'],sub=0,smooth=False); chain(c,[(x,.24,z+.22),(x*1.3,.32,z+.12),(x*1.5,.33,z-.12),(x*1.4,.27,z-.34)],.012,ID,['chest','spine'])
    c.add(*lathe([(.09,-.03),(.125,-.026),(.125,.026),(.09,.03)],(0,0,1.47),(0,0,1),14),ID,['neck','chest'],sub=0,smooth=False)
    AP=[((x,-.13-.02*cos(x*8),z),(0,0)) for z in(.98,.5) for x in(-.13,-.045,.045,.13)]; c.add(*loft([((0,-.01,.99),(.16*w,.13)),((0,-.02,.8),(.18*w,.15)),((0,-.02,.6),(.19*w,.16),lambda t:1+.1*sin(t*9))],14,arc=(196,344)),lambda p:mix(BLDD,hexc(0x8a5a44),K01((p.z-.62)*2.4)),['hips','thighL','thighR'],solid=.012)
    for s,k in(('L',1),('R',-1)):
        hx,hz=k*.343*w,.78; B=['hand'+s]; shaftY(c,hx,hz,-.02,.02,.05,ROPE,B); q=1.3 if k<0 else 1.0
        c.add(*loft([((hx,-.02,hz),(.02,.02)),((hx,-.2*q,hz+.01),(.021,.021)),((hx,-.36*q,hz-.01),(.021,.022)),((hx,-.47*q,hz-.1*q),(.02,.022)),((hx,-.42*q,hz-.22*q),(.018,.02)),((hx,-.28*q,hz-.24*q),(.013,.015)),((hx,-.2*q,hz-.17*q),(.002,.002))],7),lambda p:mix(IR,BLD,K01((hz-.06-p.z)*7)),B,sub=0,smooth=False)
def flenser(c,w,skin): # Flenser: works the floor
    AP=hexc(0x9a7a60); AD=hexc(0x3a2018); IR=hexc(0x6a6a74); ID=hexc(0x222026); G=hexc(0xff5a30); PI=hexc(0xb8786a)
    fat=lambda p:mix(hexc(0x5a3430),PI,.55+.35*sin(p.x*17+p.z*13)); 
    c.add(*loft([((0,0,.88),(.2*w,.19)),((0,-.03,1.0),(.225*w,.25)),((0,-.04,1.12),(.225*w,.265)),((0,-.02,1.26),(.215*w,.22)),((0,0,1.38),(.215*w,.165)),((0,.01,1.46),(.12,.1))],18,n=2.2),fat,['hips','spine','chest'],sub=0)
    for s,k in(('L',1),('R',-1)): X=lambda v:k*v*w; c.add(*loft([((X(.15),0,1.41),(.085,.09)),((X(.205),0,1.38),(.115,.115)),((X(.25),.008,1.25),(.092,.096)),((X(.288),.014,1.13),(.075,.078)),((X(.302),.01,1.05),(.086,.088)),((X(.325),-.002,.95),(.066,.07)),((X(.338),-.01,.87),(.048,.056))],11),fat,['chest','uarm'+s,'farm'+s],sub=0); c.add(*join(*[loft([((X(.29+.017*i)+cos(a)*(.09-.007*i),.005+sin(a)*(.092-.007*i),1.07-.05*i),(.012,.012)) for a in[2*pi*j/10 for j in range(11)]],5,ref=V((0,0,1))) for i in range(4)]),ID,['farm'+s],sub=0,smooth=False)
    vs=[];fs=[] # long apron, wet to the hem
    for j in range(9):
        t=j/8; z=1.38-1.1*t
        for i in range(11): a=R(205+130*i/10); rx=(.2 if z>1.2 else .245+.02*sin(t*5))*w*(.72+.28*min(1,t*3)); ry=.21+.09*sin(min(1,t*1.9)*pi*.6)+.02*t; vs.append(V((cos(a)*rx*1.12,sin(a)*ry-.03,z-(.05*abs(((i*.37)%1)*2-1) if j==8 else 0))))
    for j in range(8):
        for i in range(10): a=j*11+i; fs.append((a,a+1,a+12,a+11))
    c.add(vs,fs,lambda p:mix(mix(AD,AP,K01((p.z-.25)*1.1)),BLD,.9 if sin(p.x*15+1.5)*sin(p.z*11+p.x*5)+.9*K01(.95-p.z)>.5 else .12),['hips','spine','chest','thighL','thighR'],solid=.018)
    c.add(*loft([((0,-.03,1.03),(.235*w,.262)),((0,-.03,1.025),(.248*w,.28)),((0,-.03,.965),(.248*w,.28)),((0,-.03,.96),(.232*w,.262))],20),ID,['hips','spine'],sub=0,smooth=False)
    for i,x in enumerate((-.16,-.05,.06,.17)): # tools and a trophy on the belt
        if i==2: c.add(*ell((x,-.33,.88),(.075,.07,.09),9,7),hexc(0xc0a088),['hips'],sub=0); c.add(*join(*[ell((x+q*.028,-.395,.9),(.018,.012,.02),6,5) for q in(-1,1)],ell((x,-.39,.845),(.02,.014,.026),6,5)),INK,['hips'],sub=0); continue
        c.add(*boxm((x,-.31,.92),(.03,.03,.1)),WOOD_,['hips'],sub=0,smooth=False); c.add(*boxm((x,-.315,.78),(.07 if i==0 else .03,.012,.2)),IR,['hips'],sub=0,smooth=False)
    # iron boar mask
    c.add(*lathe([(.12,-.14),(.165,-.11),(.18,0),(.165,.11),(.1,.18),(.01,.2)],(0,0,1.7),(0,.05,1),14),lambda p:mix(ID,IR,.4+.5*K01((p.z-1.56)*3)),['head'],sub=0,smooth=False)
    c.add(*loft([((0,-.12,1.665),(.11,.1)),((0,-.22,1.645),(.082,.075)),((0,-.29,1.635),(.076,.07)),((0,-.3,1.635),(.06,.055))],12,ref=V((0,0,1))),lambda p:mix(ID,IR,.6),['head'],sub=0,smooth=False)
    for k in(1,-1):
        c.add(*ell((k*.03,-.302,1.64),(.018,.012,.024),7,5),INK,['head'],sub=0); c.add(*boxm((k*.075,-.155,1.75),(.055,.03,.022),(0,k*-16,0)),G,['head'],sub=0,glow=True); c.add(*spike((k*.075,-.22,1.6),(k*.12,-.31,1.62),(k*.125,-.33,1.76),.03,1,6,6),BONE,['head'],sub=0)
        c.add(*spike((k*.13,.0,1.82),(k*.22,-.0,1.9),(k*.25,-.06,1.84),.07,.35,6),IR,['head'],sub=0,smooth=False)
        c.add(*join(*[lathe([(.012,-.008),(.012,.008),(.001,.012)],(k*(.05+.03*i),-.17+.03*i,1.83),(0,-1,.3),6) for i in range(3)]),BONED,['head'],sub=0,smooth=False)
    c.add(*loft([((k_,.0,1.45),(.03,.03)) for k_ in(-.2,-.1,0,.1,.2)],6),ID,['chest'],sub=0); chain(c,[(-.2*w,-.1,1.42),(-.08,-.22,1.3),(.06,-.24,1.24),(.19*w,-.12,1.4)],.017,IR,['chest'])
    for s,k,l in(('R',-1,1.25),('L',1,.95)): # one cleaver for joints, one for the rest
        hx,hz=k*.343*w,.79; B=['hand'+s]; shaftY(c,hx,hz,-.12,.2,.024,WOOD_,B); O=[(.18,-.03),(.2,.08),(.26*l,.12),(.72*l,.12),(.76*l,.08),(.74*l,-.24*l),(.3*l,-.26*l),(.2,-.1)]; flatY(c,hx,hz,O,.014,lambda p:mix(ID,IR,.55+.4*sin(p.y*23+p.z*31)) if p.z>hz-.13*l+.03*sin(p.y*30) else mix(BLD,IR,.2),hexc(0xd8d4d8),B,.9); c.add(*lathe([(.02,-.02),(.032,0),(.02,.02)],(hx,-.66*l,hz+.06),(1,0,0),8),INK,B,sub=0)
WOOD_=hexc(0x4a2c1c)
KINDS.update({
 'brine':dict(w=.95,col=(0xc09a78,0x5a3a2a,0xb8946c,0x5a402c),eye=0x66f0e2,fit=saltbound),
 'sporeling':dict(w=1.0,col=(0x8a9a80,0x3a4a48,0x4a3a4a,0x1c1622),eye=0x7affc0,fit=sporeling),
 'hookling':dict(w=.92,col=(0xb03a34,0x4a0c10,0x4a2a26,0x1c0c0c),eye=0xff4a30,fit=hookling),
 'flenser':dict(w=1.42,col=(0xb8786a,0x5a3430,0x3a2a2c,0x161012),eye=0xff5a30,fit=flenser)})
def saltmaw(kind='saltmaw'): # a burrowing lizard, plated in salt; same bones as the hounds
    random.seed(8); c=Char(kind); b=c.bone; t=1.7
    b('root',(0,0,0),(0,0,.2)); b('hips',(0,.4,.5),(0,.2,.5),'root'); b('spine',(0,.2,.5),(0,-.08,.5),'hips'); b('chest',(0,-.08,.5),(0,-.36,.5),'spine'); b('neck',(0,-.36,.5),(0,-.54,.54),'chest'); b('head',(0,-.54,.54),(0,-1.1,.5),'neck'); b('jaw',(0,-.6,.47),(0,-1.08,.42),'head'); b('tail1',(0,.42,.5),(0,.85,.4),'hips'); b('tail2',(0,.85,.4),(0,1.35,.24),'tail1')
    for s,k in(('L',1),('R',-1)):
        b('uarm'+s,(k*.2,-.3,.48),(k*.36,-.26,.34),'chest'); b('farm'+s,(k*.36,-.26,.34),(k*.4,-.32,.1),'uarm'+s); b('hand'+s,(k*.4,-.32,.1),(k*.42,-.44,.03),'farm'+s)
        b('thigh'+s,(k*.18,.36,.48),(k*.36,.3,.34),'hips'); b('shin'+s,(k*.36,.3,.34),(k*.4,.42,.12),'thigh'+s); b('foot'+s,(k*.4,.42,.12),(k*.42,.3,.03),'shin'+s)
    SK=hexc(0xb07a58); SD=hexc(0x4a2c22); BE=hexc(0xe0c0a0); S=hexc(0xf6eee6); SP=hexc(0xd8a898); G=hexc(0x66f0e2); MO=hexc(0x7a1a20)
    skin=lambda p:mix(mix(SD,SK,K01(.4+.6*sin(p.x*34+sin(p.y*30))*sin(p.y*38))),BE,K01((.42-p.z)*4)); T=['hips','spine','chest']
    c.add(*loft([((0,1.38,.22),(.015,.015)),((0,1.1,.3),(.05,.05)),((0,.8,.4),(.1,.09)),((0,.52,.48),(.17,.14)),((0,.3,.5),(.235,.18)),((0,.05,.51),(.25,.195)),((0,-.2,.51),(.245,.19)),((0,-.38,.52),(.19,.16)),((0,-.56,.54),(.16,.13))],16,ref=V((0,0,1))),skin,T+['neck','tail1','tail2'])
    P=[] # plates down the back
    for i in range(15):
        y=-.42+i*.115; w=.17*(1-abs(i-5)/13); z=.69-.0025*(i-4)**2-(.022*(i-8) if i>8 else 0)
        for q in(-1,0,1): P.append(spike((q*w*1.15,y-.03,z-abs(q)*.06),(q*w*1.5,y+.05,z+.06-abs(q)*.03),(q*w*1.7,y+.15,z+(.17 if q==0 else .1)*(1-abs(i-5)/16)-abs(q)*.03),.075,.55,4,4))
    c.add(*join(*P),lambda p:mix(SP,S,K01((p.z-.55)*4)),T+['tail1','tail2','neck'],sub=0,smooth=False)
    c.add(*join(*[shard(x,y,z,l,a,b_,.045) for x,y,z,l,a,b_ in((.1,-.1,.64,.3,.3,.4),(-.12,.05,.64,.26,-.4,.5),(.04,.2,.66,.32,.1,.6))]),G,T,sub=0,smooth=False,glow=True)
    for s,k in(('L',1),('R',-1)):
        c.add(*loft([((k*.14,-.3,.5),(.1,.1)),((k*.27,-.28,.44),(.085,.085)),((k*.37,-.27,.33),(.062,.066)),((k*.395,-.3,.2),(.05,.052)),((k*.405,-.33,.08),(.056,.056))],9),skin,['chest','uarm'+s,'farm'+s,'hand'+s]); c.add(*loft([((k*.12,.36,.5),(.11,.12)),((k*.27,.34,.44),(.1,.1)),((k*.37,.31,.33),(.07,.074)),((k*.395,.37,.2),(.05,.052)),((k*.405,.4,.08),(.056,.056))],9),skin,['hips','thigh'+s,'shin'+s,'foot'+s])
        for bone,y in(('hand',-.4),('foot',.33)): c.add(*ell((k*.415,y,.045),(.075,.085,.042),8,6),skin,[bone+s],sub=0); c.add(*join(*[spike((k*.415+(i-1.5)*.045,y-.05,.045),(k*.415+(i-1.5)*.06,y-.14,.06),(k*.415+(i-1.5)*.066,y-.21,.0),.02,.9,5) for i in range(4)]),S,[bone+s],sub=0,smooth=False)
    # shovel head: a wide flat skull, jaws full of salt teeth
    c.add(*loft([((0,-.5,.56),(.17,.13)),((0,-.64,.58),(.2,.12)),((0,-.8,.555),(.185,.085)),((0,-.98,.525),(.16,.06)),((0,-1.1,.505),(.11,.045)),((0,-1.14,.5),(.03,.02))],14,ref=V((0,0,1))),lambda p:mix(skin(p),S,K01((p.z-.6)*8)*.6),['head'])
    c.add(*loft([((0,-.56,.46),(.15,.05)),((0,-.76,.435),(.17,.045)),((0,-.96,.425),(.145,.036)),((0,-1.07,.425),(.09,.028)),((0,-1.1,.425),(.02,.01))],12,ref=V((0,0,1))),lambda p:mix(BE,SK,.3),['jaw']); c.add(*ell((0,-.78,.478),(.13,.27,.02),10,6),MO,['jaw'],sub=0)
    U=[];D=[]
    for i in range(9):
        t=i/8; y=-.68-.4*t; x=.172-.07*t**2
        for k in(1,-1): U.append(spike((k*x,y,.52),(k*x*1.05,y-.01,.47),(k*x,y-.02,.4 if i%2 else .43),.022,.9,4,4)); D.append(spike((k*x*.86,y+.02,.44),(k*x*.9,y+.02,.49),(k*x*.86,y,.545 if i%3==0 else .52),.018,.9,4,4))
    c.add(*join(*U),S,['head'],sub=0,smooth=False); c.add(*join(*D),S,['jaw'],sub=0,smooth=False)
    for k in(1,-1):
        c.add(*ell((k*.13,-.68,.655),(.036,.04,.03),9,7),G,['head'],sub=0,glow=True); c.add(*join(spike((k*.1,-.62,.66),(k*.15,-.7,.7),(k*.17,-.8,.66),.05,.5,5),*[spike((k*(.15+.02*i),-.58+.05*i,.6-.03*i),(k*(.24+.02*i),-.5+.05*i,.63-.04*i),(k*(.32+.02*i),-.38+.05*i,.64-.05*i),.045,.6,4) for i in range(3)]),S,['head'],sub=0,smooth=False); c.add(*ell((k*.05,-1.1,.545),(.016,.02,.012),6,5),INK,['head'],sub=0)
    return c
def lanims(c): # low and side to side
    base={'hips':(0,0,0),'hips@':(0,0,-.02),'spine':(0,0,0),'chest':(0,0,0),'neck':(-4,0,0),'head':(4,0,0),'jaw':(8,0,0),'uarmL':(0,0,0),'farmL':(0,0,0),'handL':(0,0,0),'uarmR':(0,0,0),'farmR':(0,0,0),'handR':(0,0,0),'thighL':(0,0,0),'shinL':(0,0,0),'footL':(0,0,0),'thighR':(0,0,0),'shinR':(0,0,0),'footR':(0,0,0),'tail1':(-4,0,0),'tail2':(-4,0,0)}
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    st=lambda s:B(hips=(0,0,16*s),spine=(0,0,-14*s),chest=(0,0,-16*s),neck=(-4,0,8*s),head=(4,0,8*s),tail1=(-4,0,-30*s),tail2=(-4,0,-26*s),uarmL=(-34*s,0,30*s),uarmR=(34*s,0,30*s),thighL=(34*s,0,-26*s),thighR=(-34*s,0,-26*s),farmL=(0,-20*max(0,s),0),farmR=(0,20*max(0,-s),0))
    c.action('walk',{0:st(1),.25:B(hips_at=(0,0,.01)),.5:st(-1),.75:B(hips_at=(0,0,.01)),1:st(1)}); c.action('idle',{0:base,.8:B(head=(-6,0,14),jaw=(20,0,0),tail1=(-4,0,16),tail2=(-4,0,22)),1.6:base})
    up=B(hips=(-16,0,0),hips_at=(0,.14,.02),spine=(-10,0,0),chest=(-12,0,0),neck=(-16,0,0),head=(-10,0,0),jaw=(46,0,0),tail1=(14,0,0),tail2=(10,0,0),uarmL=(-20,-20,0),uarmR=(-20,20,0)); hit=B(hips=(4,0,0),hips_at=(0,-.34,.05),neck=(8,0,0),head=(10,0,0),jaw=(0,0,0),uarmL=(-50,0,20),uarmR=(-50,0,-20),thighL=(44,0,0),thighR=(44,0,0),tail1=(-10,0,0))
    c.action('windup',{0:base,.3:up,.8:up}); c.action('hit',{0:up,.09:hit,.25:hit,.5:base}); sw=lambda s:B(hips=(0,0,44*s),spine=(0,0,22*s),chest=(0,0,14*s),neck=(0,0,-30*s),jaw=(24,0,0),tail1=(4,0,46*s),tail2=(4,0,50*s)); c.action('windup2',{0:base,.3:sw(1),.8:sw(1)}); c.action('hit2',{0:sw(1),.12:sw(-1),.26:sw(-1.1),.55:base})
    c.action('stagger',{0:base,.15:B(hips=(0,24,10),hips_at=(0,.06,-.06),neck=(-20,0,-24),jaw=(40,0,0)),.7:B(hips=(0,-14,-8),hips_at=(0,.02,-.06),neck=(10,0,20),jaw=(30,0,0)),1.2:base}); c.action('flinch',{0:base,.06:B(hips=(0,12,10),neck=(-20,0,-20),jaw=(36,0,0),hips_at=(0,.08,0)),.28:base})
    fly=B(hips=(-30,80,0),hips_at=(0,0,.1),neck=(-20,0,20),jaw=(44,0,0),tail1=(-20,0,20),uarmL=(-40,-20,0),uarmR=(-30,30,0),thighL=(40,0,0),thighR=(20,0,0)); ly=B(hips=(0,172,0),hips_at=(0,0,-.2),neck=(10,0,14),jaw=(34,0,0),uarmL=(-14,-40,0),uarmR=(-30,40,0),thighL=(10,-40,0),thighR=(-14,40,0),tail1=(0,0,14),tail2=(0,0,20))
    c.action('air',{0:base,.12:fly,.3:{**fly,'hips':(-10,140,0)},.6:{**fly,'hips':(0,176,0)}}); c.action('down',{0:{**fly,'hips':(0,176,0)},.08:ly,.6:ly}); c.action('getup',{0:ly,.4:B(hips=(0,60,0),hips_at=(0,0,.05)),.8:base}); c.action('die',{0:base,.2:fly,.45:ly,.8:ly})
    dn=B(hips=(-50,0,0),hips_at=(0,.1,-.9),neck=(-10,0,0),jaw=(50,0,0)); c.action('rise',{0:dn,.35:{**dn,'hips@':(0,0,-.3)},.6:up,1.0:base}); c.action('dive',{0:base,.2:B(hips=(-30,0,0),hips_at=(0,0,.15),jaw=(10,0,0)),.5:B(hips=(60,0,0),hips_at=(0,-.2,-.6)),.7:B(hips=(70,0,0),hips_at=(0,-.2,-1.6))})
def gravemoth(kind='gravemoth'): # wings on the arm bones, a skull on its back
    random.seed(3); c=Char(kind); b=c.bone; Z=1.25
    b('root',(0,0,0),(0,0,.2)); b('hips',(0,.12,Z-.06),(0,.04,Z),'root'); b('spine',(0,.04,Z),(0,-.06,Z+.04),'hips'); b('chest',(0,-.06,Z+.04),(0,-.2,Z+.08),'spine'); b('neck',(0,-.2,Z+.08),(0,-.28,Z+.09),'chest'); b('head',(0,-.28,Z+.09),(0,-.46,Z+.05),'neck'); b('jaw',(0,-.4,Z+.0),(0,-.46,Z-.1),'head'); b('tail1',(0,.14,Z-.08),(0,.42,Z-.24),'hips'); b('tail2',(0,.42,Z-.24),(0,.66,Z-.46),'tail1')
    for s,k in(('L',1),('R',-1)):
        b('uarm'+s,(k*.08,-.06,Z+.08),(k*.55,-.1,Z+.12),'chest'); b('farm'+s,(k*.55,-.1,Z+.12),(k*1.0,-.12,Z+.14),'uarm'+s); b('hand'+s,(k*1.0,-.12,Z+.14),(k*1.3,-.1,Z+.14),'farm'+s)
        b('thigh'+s,(k*.07,.0,Z-.06),(k*.16,-.06,Z-.26),'hips'); b('shin'+s,(k*.16,-.06,Z-.26),(k*.14,.0,Z-.5),'thigh'+s); b('foot'+s,(k*.14,.0,Z-.5),(k*.14,-.08,Z-.58),'shin'+s)
    FU=hexc(0xd8cbb4); FD=hexc(0x5a4a4c); WI=hexc(0xe8d2ac); WD=hexc(0x6a3a5a); G=hexc(0x8affcf); PK=hexc(0xe0508a); GO=hexc(0xffd070)
    c.add(*loft([((0,.7,Z-.5),(.01,.01)),((0,.6,Z-.4),(.055,.055)),((0,.42,Z-.24),(.1,.1)),((0,.24,Z-.13),(.12,.12)),((0,.08,Z-.03),(.105,.11)),((0,-.08,Z+.04),(.15,.15)),((0,-.22,Z+.08),(.12,.12)),((0,-.3,Z+.09),(.07,.07))],14,ref=V((0,0,1))),lambda p:mix(FD,FU,.5+.5*sin(p.y*52)) if p.y>.12 else mix(FD,FU,.7),['hips','spine','chest','tail1','tail2'])
    F=[]
    for i in range(90): a=random.uniform(0,2*pi); q=random.uniform(-.28,.06); r=.135; x,z=cos(a)*r,sin(a)*r; F.append(spike((x*.8,q,Z+.05+z*.8),(x*1.3,q-.01,Z+.05+z*1.3),(x*1.55,q+random.uniform(-.04,.1),Z+.04+z*1.5),.034,.6,4,4))
    c.add(*join(*F),lambda p:mix(FD,FU,.5+.5*sin(p.x*60+p.z*50+p.y*40)),['chest','spine','neck'],sub=0,smooth=False)
    # the mark on its back really is a skull
    c.add(*ell((0,-.05,Z+.215),(.075,.095,.045),10,8),BONE,['chest'],sub=0); c.add(*boxm((0,.045,Z+.205),(.07,.06,.04)),BONE,['chest'],sub=0); c.add(*join(*[ell((k*.032,-.02,Z+.25),(.02,.024,.014),7,5) for k in(1,-1)],*[boxm((x,.06,Z+.226),(.006,.05,.01)) for x in(-.02,0,.02)]),INK,['chest'],sub=0)
    c.add(*ell((0,-.37,Z+.08),(.095,.1,.09),11,8),FU,['head'],sub=0)
    for k in(1,-1):
        c.add(*ell((k*.072,-.42,Z+.09),(.05,.055,.06),10,8),G,['head'],sub=0,glow=True); A=[(k*(.04+.24*t),-.42-.26*t+.1*t*t,Z+.16+.2*t-.1*t*t) for t in[i/9 for i in range(10)]]; c.add(*loft([(p,(.009,.009)) for p in A],5),FD,['head'],sub=0); c.add(*join(*[spike(p,(p[0]+k*q*.05,p[1]-.05,p[2]+.0),(p[0]+k*q*.08,p[1]-.08,p[2]-.01),.008,1,3,3) for p in A[2:] for q in(1,-1)]),FU,['head'],sub=0,smooth=False)
    c.add(*loft([((0,-.45,Z+.03),(.02,.02)),((0,-.52,Z-.04),(.014,.014)),((0,-.52,Z-.14),(.01,.01)),((0,-.46,Z-.2),(.003,.003))],6),PK,['jaw'],sub=0)
    for s,k in(('L',1),('R',-1)):
        def wing(out,cx,cy,zf,eye,er): # fan of rows from the body to the rim
            n=len(out); vs=[];fs=[];m=6
            for j in range(m+1):
                t=j/m
                for i,(x,y) in enumerate(out): px=cx+(x-cx)*t; py=cy+(y-cy)*t; vs.append(V((k*px,py,zf(px,py)+.012*sin(i*2.1)*t)))
            for j in range(m):
                for i in range(n-1): a=j*n+i; fs.append((a,a+1,a+n+1,a+n) if k>0 else (a+n,a+n+1,a+1,a))
            def col(p):
                x,y=abs(p.x),p.y; d=math.hypot(x-eye[0],y-eye[1]); e=min(math.hypot(x-a,y-b) for a,b in out)
                if e<.05: return WD
                return mix(WD,WI,.45+.4*sin(math.hypot(x,y)*26)+.15*sin(math.atan2(y,x+.01)*26))
            c.add(vs,fs,col,['uarm'+s,'farm'+s,'hand'+s,'chest'],sub=0,solid=.008); e=(k*eye[0],eye[1],zf(*eye)+.016)
            for dz,sg in((0,1),): [c.add(*ell((e[0],e[1],e[2]+dz*.5-.008),(er*q,er*q,.02+h*1.5),14,6),C_,['uarm'+s,'farm'+s],sub=0,glow=g_) for q,h,C_,g_ in((1.7,0,PK,False),(1.25,.004,INK,False),(.75,.008,GO,True))]
            c.add(*join(*[loft([((k*(cx+(x-cx)*t),cy+(y-cy)*t,zf(cx+(x-cx)*t,cy+(y-cy)*t)+.008),(.009*(1.2-t),.009*(1.2-t))) for t in(.05,.4,.75,1)],4) for x,y in out[1:-1:2]]),FD,['uarm'+s,'farm'+s,'hand'+s],sub=0)
        zf=lambda x,y:Z+.09+.06*sin(min(1.3,x)*1.6)
        wing([(.1,-.12),(.4,-.34),(.8,-.5),(1.15,-.52),(1.34,-.42),(1.3,-.22),(1.16,-.04),(1.08,.12),(.86,.2),(.55,.18),(.2,.12)],.08,-.02,zf,(.86,-.2),.1)
        wing([(.12,.04),(.5,.12),(.84,.22),(.96,.42),(.88,.62),(.72,.7),(.7,.94),(.56,.98),(.46,.72),(.28,.5),(.1,.22)],.08,.06,lambda x,y:Z+.05+.03*sin(x*2)-.05*y,(.62,.42),.075)
        c.add(*join(loft([((k*.06,0,Z-.05),(.022,.022)),((k*.16,-.06,Z-.26),(.015,.015)),((k*.14,.0,Z-.5),(.011,.011)),((k*.14,-.09,Z-.6),(.003,.003))],5),*[loft([((k*.07,-.12-.05*i,Z-.02),(.018,.018)),((k*(.22-.04*i),-.2-.08*i,Z-.16),(.013,.013)),((k*(.18-.05*i),-.26-.1*i,Z-.36),(.003,.003))],5) for i in range(2)]),FD,['thigh'+s,'shin'+s,'foot'+s,'chest'],sub=0)
    return c
def manims(c): # always in the air
    base={'hips':(4,0,0),'hips@':(0,0,0),'spine':(0,0,0),'chest':(0,0,0),'neck':(0,0,0),'head':(6,0,0),'jaw':(0,0,0),'uarmL':(0,-8,0),'farmL':(0,-4,0),'handL':(0,0,0),'uarmR':(0,8,0),'farmR':(0,4,0),'handR':(0,0,0),'thighL':(0,0,0),'shinL':(0,0,0),'footL':(0,0,0),'thighR':(0,0,0),'shinR':(0,0,0),'footR':(0,0,0),'tail1':(0,0,0),'tail2':(0,0,0)}
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    fl=lambda u,l,dz=0,**k:B(uarmL=(0,-u,0),uarmR=(0,u,0),farmL=(0,-l,0),farmR=(0,l,0),handL=(0,-l*.6,0),handR=(0,l*.6,0),hips_at=(0,0,dz),**k)
    U=fl(58,8,-.1); D=fl(-34,-18,.1)
    c.action('walk',{0:U,.09:D,.2:U,.29:D,.4:U,.49:D,.6:U} if 0 else {0:U,.11:D,.24:U}); c.action('idle',{0:U,.14:fl(-26,-14,.08),.32:U})
    up=lambda e:fl(74+e,14,.35,hips=(-34,0,0),head=(20,0,0),jaw=(-40,0,0),tail1=(30,0,0),tail2=(20,0,0),thighL=(-30,0,0),thighR=(-30,0,0)); hit=fl(-50,-10,-.45,hips=(34,0,0),head=(-20,0,0),tail1=(-20,0,0))
    c.action('windup',{0:base,.2:up(0),.35:fl(30,-10,.4,hips=(-34,0,0),head=(20,0,0)),.5:up(0),.65:fl(30,-10,.42,hips=(-36,0,0),head=(20,0,0)),.8:up(6)}); c.action('hit',{0:up(6),.1:hit,.24:{**hit,'uarmL':(0,40,0),'uarmR':(0,-40,0)},.5:base}); c.action('windup2',{0:base,.3:up(0),.8:up(8)}); c.action('hit2',{0:up(8),.1:hit,.24:hit,.5:base})
    c.action('stagger',{0:base,.12:fl(20,30,-.3,hips=(10,30,0)),.3:fl(-20,-10,-.4,hips=(-10,-24,0)),.5:fl(40,20,-.35,hips=(6,20,0)),.7:fl(-10,-10,-.4,hips=(0,-16,0)),.95:fl(40,10,-.2),1.2:base}); c.action('flinch',{0:base,.06:fl(50,20,-.14,hips=(-20,24,0)),.28:base})
    fly=fl(70,30,.1,hips=(-60,60,0)); ly=fl(6,4,-1.12,hips=(2,176,0),thighL=(-60,0,0),thighR=(-50,0,0),tail1=(-20,0,0))
    c.action('air',{0:base,.12:fly,.3:{**fly,'hips':(-20,130,0)},.6:{**ly,'hips@':(0,0,-.5)}}); c.action('down',{0:{**ly,'hips@':(0,0,-.7)},.08:ly,.3:{**ly,'uarmL':(0,20,0),'uarmR':(0,-20,0)},.6:ly}); c.action('getup',{0:ly,.35:fl(60,10,-.8,hips=(0,60,0)),.5:fl(-30,-10,-.4),.8:base}); c.action('die',{0:base,.2:fly,.45:ly,.8:ly})
    c.action('rise',{0:fl(84,0,-1.0),.3:fl(-20,-10,-.7),.45:fl(60,10,-.5),.6:fl(-34,-10,-.2),.8:U,1.0:base})
if __name__=='__main__':
    a=sys.argv[1:]; k=a[0]; fresh(); q={'saltmaw':(saltmaw,lanims),'gravemoth':(gravemoth,manims)}.get(k)
    c=(q[0]() if q else build(k)).finish(decimate=float(a[1])); (q[1] if q else anims)(c)
    if 'prev' in a:
        T='/tmp/w/p_'+k; f=.5 if k=='saltmaw' else .95; preview(c,T+'_a',((1.6,-3.0,1.5),(-2.8,-1.2,1.3)),'idle',0,(400,460),f); preview(c,T+'_h',((-2.2,-2.6,1.6),),'windup',.4,(400,460),f); preview(c,T+'_w',((2.6,-2.2,1.4),),'walk',0,(400,460),f); preview(c,T+'_t',((0,-1.2,4.2),),'idle',0,(400,460),f)
    export(c,f'/tmp/w/{k}.glb')
