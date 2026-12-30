"""The lords of the northern road: Assayer Vael, Mother Ysmay and Lord Harrow. python bosses2.py <kind> <decimate> [prev]"""
import bosses as B0
from bosses import *
from foes import coat,sleeves,flatY,shaftY,mane,grad,wob
sin,cos,pi=math.sin,math.cos,math.pi; K01=lambda v:max(0,min(1,v)); BL=hexc(0x6a0a10); BLD=hexc(0x2a0407)
def tube(pts,n=8,ref=V((0,0,1))): return loft([(V(p),(r,r)) for p,r in pts],n,ref=ref)
def vael(): # the Assayer: a tall priest of the scales, crusted in salt
    random.seed(12); c=Char('vael'); w=1.12; c.warp=tall(1.26,.82,1.0); skeleton(c,1.0,w,((.21,1.42),(.32,1.12),(.38,.8)),.13); c.bone('cloak1',(0,.14,1.4),(0,.24,.95),'chest'); c.bone('cloak2',(0,.24,.95),(0,.32,.35),'cloak1'); c.bone('jaw',(0,-.05,1.58),(0,-.14,1.5),'head')
    SK=hexc(0xa88a72); SKD=hexc(0x4a3228); RO=hexc(0xf0e2cc); ROD=hexc(0x8a6248); RD=hexc(0x9a2f22); RDD=hexc(0x34100c); GO=hexc(0xd8a040); GD=hexc(0x5a3410); S=hexc(0xf6eee6); SP=hexc(0xd8a898); G=hexc(0x66f0e2)
    skin=lambda p:mix(SKD,SK,.35+.5*sin(p.x*31+p.z*23)**2); robe=lambda p:mix(ROD,RO,K(p.z,.15,1.2)); gold=lambda p:mix(GD,GO,.45+.5*sin(p.x*40+p.z*36+p.y*30))
    limbs(c,w,1.05,1.0,skin,robe,robe); torso(c,w,[(.88,0,.16,.13),(1.0,0,.145,.12),(1.14,.005,.14,.11),(1.26,0,.17,.13),(1.37,0,.2,.14),(1.44,.005,.18,.11),(1.49,.005,.09,.08)],robe,('hips','spine','chest','neck'))
    skirt(c,[(1.0,.17,.14,0),(.75,.23,.2,.0),(.45,.29,.27,.01),(.1,.36,.35,.02)],robe,26,(0,360),.1,.014,('hips','thighL','thighR','shinL','shinR'),3)
    # a stole of red cloth, front and back, stitched with weights
    for y,b in((-1,['hips','spine','chest','thighL','thighR']),(1,['cloak1','cloak2'])):
        for x in((-.09,.09) if y<0 else (0,)): c.add(*loft([((x,y*(.135 if y<0 else .14),1.42),(.05 if y<0 else .15,.012)),((x,y*.165,1.2),(.05 if y<0 else .19,.012)),((x*1.1,y*.18,.95),(.055 if y<0 else .24,.012)),((x*1.3,y*.27,.6),(.06 if y<0 else .3,.012)),((x*1.5,y*.36,.22),(.065 if y<0 else .34,.01))],8),lambda p:mix(RDD,RD,K(p.z,.2,1.3)),b,sub=0)
    c.add(*join(*[lathe([(.002,.0),(.03,.004),(.03,.014),(.002,.018)],(x*(1.1+.12*i),-.18-.03*i,1.12-.2*i),(0,-1,.1),10) for x in(-.09,.09) for i in range(5)]),gold,['spine','hips','thighL','thighR'],sub=0)
    for z,a,b in((1.02,.18,.155),(.97,.19,.165)): c.add(*lathe([(.96,-.02),(1.02,-.016),(1.02,.016),(.96,.02)],(0,0,0),(0,0,1),20)[0:0] or loft([((0,0,z+.018),(a-.01,b-.01)),((0,0,z+.014),(a+.006,b+.006)),((0,0,z-.014),(a+.006,b+.006)),((0,0,z-.018),(a-.01,b-.01))],20),gold,['hips','spine'],sub=0,smooth=False)
    # the yoke across the shoulders with a pan on each side: he is the scales
    c.add(*tube([((-.66,.08,1.5),.018),((-.4,.09,1.58),.03),((0,.1,1.6),.038),((.4,.09,1.58),.03),((.66,.08,1.5),.018)],9),gold,['chest'],sub=0)
    for k in(1,-1):
        b='pan'+('L' if k>0 else 'R'); c.bone(b,(k*.66,.08,1.48),(k*.66,.08,.9),'chest'); z=.92 if k>0 else 1.04
        c.add(*join(*[loft([((k*.66,.08,1.48),(.006,.006)),((k*.66+cos(a)*.15,.08+sin(a)*.15,z),(.006,.006))],4) for a in(.4,2.5,4.6)]),GD,[b],sub=0); c.add(*lathe([(.01,-.075),(.09,-.06),(.155,.0),(.165,.004),(.16,-.02),(.1,-.08),(.01,-.095)],(k*.66,.08,z),(0,0,1),16),gold,[b],sub=0)
        if k>0: c.add(*join(*[ell((k*.66+x,.08+y,z+h),(.045,.05,.055),8,6) for x,y,h in((-.05,.03,.02),(.05,.04,.02),(0,-.05,.02),(0,.0,.09))]),BONE,[b],sub=0)
        else: c.add(*ell((k*.66,.08,z+.03),(.07,.06,.075),9,7),BL,[b],sub=0); c.add(*ell((k*.66,.05,z+.05),(.03,.03,.04),7,5),hexc(0xff4a30),[b],sub=0,glow=True)
    I=[]
    for x,y,z,l,a,b in((.2,.04,1.46,.42,.3,.1),(.14,.1,1.47,.34,.0,.4),(.26,-.02,1.43,.28,.6,-.2),(-.2,.05,1.46,.36,-.3,.2),(-.27,.0,1.43,.26,-.6,-.1),(-.13,.1,1.47,.28,-.1,.5)): I.append(spike((x*w,y,z-.03),(x*w+a*l*.5,y+b*l*.5,z+l*.5),(x*w+a*l,y+b*l,z+l),.055,.9,4,4))
    c.add(*join(*I),lambda p:mix(SP,S,K(p.z,1.42,1.7)),['chest'],sub=0,smooth=False)
    # a blindfolded skull-thin face under a sun of blades
    hc=V((0,-.02,1.7)); head(c,hc,(.112,.13,.155),skin,eyes=G,er=.001); c.add(*loft([((cos(a)*.122,-.02+sin(a)*.14,1.71+.01*sin(a*3)),(.034,.012)) for a in[2*pi*i/18 for i in range(19)]],6,ref=V((0,0,1))),RD,['head'],sub=0)
    for k in(1,-1): c.add(*loft([((k*.045,-.158,1.69),(.013,.006)),((k*.047,-.162,1.63),(.009,.006)),((k*.044,-.15,1.55),(.006,.005)),((k*.043,-.14,1.49),(.001,.001))],5),G,['head'],sub=0,glow=True); c.add(*lock(((k*.04,.15,1.72),(k*.08,.24,1.6),(k*.1,.26,1.35),(k*.08,.26,1.1)),.03,.4),RD,['head','cloak1'],sub=0)
    c.add(*lathe([(.118,0),(.135,.02),(.14,.1),(.12,.16),(.03,.2)],(0,-.0,1.79),(0,.06,1),18),gold,['head'],sub=0,smooth=False); SU=[]
    for i in range(15): a=R(-32+244*i/14); l=.42 if i%2 else .3; q=V((cos(a),0,sin(a))); SU.append(spike(V((0,.06,1.84))+q*.12,V((0,.07,1.84))+q*(.12+l*.55),V((0,.08,1.84))+q*(.12+l),.05,.25,4,4))
    c.add(*join(*SU),lambda p:mix(GD,GO,K(math.hypot(p.x,p.z-1.84),.1,.45)),['head'],sub=0,smooth=False); c.add(*loft([((cos(a)*.21,.065,1.84+sin(a)*.21),(.014,.014)) for a in[R(-32+244*i/20) for i in range(21)]],6,ref=V((0,1,0))),gold,['head'],sub=0)
    B=[]
    for i in range(11): x=(i-5)*.02; B.append(lock(((x,-.12+x*x*4,1.58),(x*1.3,-.17+x*x*4,1.46),(x*1.2,-.18,1.28),(x*.7,-.17,1.06-.06*cos(i*1.9))),.018,.5))
    c.add(*join(*B),lambda p:mix(SP,S,K(p.z,1.05,1.5)),['jaw','chest'],sub=0)
    # rod with a block of salt on the end, big as a headstone
    gx,gy,gz=wbone(c); W=['weapon']; Y=lambda v:gy-v; c.add(*loft([((gx,Y(v),gz),(.026,.026)) for v in(-.85,-.3,.3,1.0)],9),gold,W,sub=0,smooth=False); 
    for v in(-.85,-.4,.2,.75): c.add(*lathe([(.024,-.03),(.042,-.02),(.042,.02),(.024,.03)],(gx,Y(v),gz),(0,-1,0),9),GD,W,sub=0,smooth=False)
    c.add(*boxm((gx,Y(1.18),gz),(.3,.42,.34)),lambda p:mix(SP,S,.6+.4*sin(p.x*21+p.y*17+p.z*25)),W,sub=0,smooth=False); [c.add(*boxm((gx,Y(v),gz),(.33,.05,.37)),gold,W,sub=0,smooth=False) for v in(1.03,1.34)]
    c.add(*join(*[spike((gx+x,Y(1.18+y),gz+z),(gx+x*1.7,Y(1.18+y*1.6),gz+z*1.7),(gx+x*2.3,Y(1.18+y*2.2),gz+z*2.4),.07,.9,4,4) for x,y,z in((.12,.1,.13),(-.12,.12,.12),(.1,.14,-.14),(-.13,-.05,-.13),(.14,-.1,.02),(0,.2,0),(-.02,.05,.17))]),S,W,sub=0,smooth=False); c.add(*join(*[spike((gx+x,Y(1.2),gz+z),(gx+x*1.6,Y(1.25),gz+z*1.6),(gx+x*2,Y(1.3),gz+z*2.1),.05,.9,4,4) for x,z in((.14,-.06),(-.14,.05))]),G,W,sub=0,smooth=False,glow=True)
    return c
def ysmay(): # the midwife: she unpicked the cocoons, then wore one
    random.seed(21); c=Char('ysmay'); w=.98; c.warp=tall(1.3,.82,1.0); skeleton(c,1.0,w,((.2,1.42),(.31,1.14),(.37,.84)),.12); c.bone('cloak1',(0,.12,1.38),(0,.2,.95),'chest'); c.bone('cloak2',(0,.2,.95),(0,.3,.3),'cloak1'); c.bone('jaw',(0,-.05,1.58),(0,-.14,1.5),'head')
    for s,k in(('L',1),('R',-1)): c.bone('wing'+s,(k*.05,.13,1.36),(k*.7,.22,1.5),'chest'); c.bone('hind'+s,(k*.05,.13,1.25),(k*.6,.24,1.0),'chest')
    SK=hexc(0xcfc4cc); SKD=hexc(0x6a5a72); FU=hexc(0xe8dccc); FD=hexc(0x7a6470); DR=hexc(0x5a2a5e); DD=hexc(0x1c0e26); G=hexc(0x8affcf); PK=hexc(0xf0508e); GO=hexc(0xffd070); WI=hexc(0xf0d8b0); WD=hexc(0x7a2a62)
    skin=lambda p:mix(SKD,SK,.45+.45*sin(p.x*27+p.z*21)**2); dr=lambda p:mix(DD,DR,K(p.z,.0,1.2)+.12*sin(math.atan2(p.y,p.x)*11))
    limbs(c,w,.92,.9,skin,dr,skin); torso(c,w,[(.88,0,.15,.12),(1.0,0,.115,.095),(1.1,.0,.105,.09),(1.24,0,.15,.12),(1.35,0,.175,.125),(1.43,.005,.155,.095),(1.48,.005,.08,.07)],dr,('hips','spine','chest','neck'))
    skirt(c,[(1.0,.13,.11,0),(.8,.21,.18,.0),(.5,.29,.27,.02),(.2,.38,.37,.05),(.02,.46,.46,.08)],dr,30,(0,360),.12,.014,('hips','thighL','thighR','shinL','shinR'),5)
    H=[] # hem of silk threads and a belt of small cocoons
    for i in range(40): a=2*pi*i/40; H.append(spike((cos(a)*.4,.07+sin(a)*.4,.16),(cos(a)*.47,.08+sin(a)*.47,.08),(cos(a)*(.52+.05*(i%3)),.08+sin(a)*(.52+.05*(i%2)),.0),.02,.6,4,4))
    c.add(*join(*H),FU,['hips','shinL','shinR'],sub=0,smooth=False)
    for i in range(9): a=R(190+20*i); c.add(*ell((cos(a)*.175,sin(a)*.16-.01,.93-.03*(i%2)),(.032,.032,.06),8,6),G if i%3==1 else FU,['hips'],sub=0,glow=i%3==1)
    # a great ruff of moth fur
    F=[]
    for i in range(170): a=random.uniform(0,2*pi); z=random.uniform(1.38,1.52); r=.12+.1*(1.52-z)/.14; F.append(spike((cos(a)*r*.8,sin(a)*r*.75,z),(cos(a)*r*1.4,sin(a)*r*1.3,z+.04),(cos(a)*r*1.75,sin(a)*r*1.6,z-.05+random.uniform(-.04,.05)),.03,.6,4,4))
    c.add(*join(*F),lambda p:mix(FD,FU,.5+.5*sin(p.x*47+p.y*51+p.z*39)),['chest','neck'],sub=0,smooth=False)
    hc=V((0,-.02,1.7)); head(c,hc,(.108,.125,.155),skin,eyes=G,er=.034,ex=.4,ez=.06); c.add(*join(*[ell((x,-.128+abs(x)*.2,1.79-.02*i),(.014,.011,.014),7,5) for i,x in enumerate((-.05,.05))],*[ell((k*.075,-.1,1.74),(.012,.01,.013),7,5) for k in(1,-1)]),G,['head'],sub=0,glow=True)
    c.add(*loft([((-.04,-.133,1.6),(.004,.004)),((0,-.146,1.592),(.01,.006)),((.04,-.133,1.6),(.004,.004))],6),PK,['head'],sub=0); HR=[]
    for i in range(20): a=R(-15+210*i/19); x,y=cos(a),sin(a); l=random.uniform(.5,.8); HR.append(lock(((x*.03,y*.03+.01,1.86),(x*.125,y*.14,1.84),(x*.15,y*.18+.02,1.6),(x*.17,y*.22+.05,1.8-l)),.03,.35))
    c.add(*join(*HR),lambda p:mix(hexc(0x4a3a52),hexc(0xd8ccd8),K(p.z,1.0,1.85)),['head','cloak1'],sub=0)
    for k in(1,-1): # feathered antennae, swept back like horns
        A=[(k*(.05+.34*t),-.05+.02*t+.26*t*t,1.84+.42*t-.2*t*t) for t in[i/13 for i in range(14)]]; c.add(*loft([(p,(.012-.0006*i,.012-.0006*i)) for i,p in enumerate(A)],6,ref=V((0,1,0))),FD,['head'],sub=0); c.add(*join(*[spike(p,(p[0]+k*q*.05,p[1]+.02,p[2]+q*.05),(p[0]+k*q*.09+k*.03,p[1]+.05,p[2]+q*.085),.013,1,3,3) for p in A[1:] for q in(1,-1)]),FU,['head'],sub=0,smooth=False)
    # four wings
    for s,k in(('L',1),('R',-1)):
        def wing(out,cx,cz,b,eyes,by):
            n=len(out); m=9; vs=[];fs=[]; Y=lambda x,z:by+.16*math.hypot(x-cx,z-cz)**1.4
            for j in range(m+1):
                t=j/m
                for i,(x,z) in enumerate(out): px,pz=cx+(x-cx)*t,cz+(z-cz)*t; vs.append(V((k*px,Y(px,pz)+.016*sin(i*2.1)*t,pz)))
            for j in range(m):
                for i in range(n-1): a=j*n+i; fs.append((a,a+1,a+n+1,a+n) if k>0 else (a+n,a+n+1,a+1,a))
            def col(p):
                x,z=abs(p.x),p.z; e=min(math.hypot(x-a,z-b_) for a,b_ in out)
                return WD if e<.075 else mix(hexc(0xa85a6a),WI,.5+.5*sin(math.hypot(x-cx,z-cz)*17))
            c.add(vs,fs,col,[b+s],sub=0,solid=.01)
            for x,z,er in eyes:
                for sg in(1,): [c.add(*ell((k*x,Y(x,z),z),(er*q,.022+h*1.5,er*q),18,6),C_,[b+s],sub=0,glow=g_) for q,h,C_,g_ in((1.7,0,PK,False),(1.3,.004,INK,False),(.8,.008,GO,True),(.36,.012,INK,False))]
            c.add(*join(*[loft([((k*(cx+(x-cx)*t),Y(cx+(x-cx)*t,cz+(z-cz)*t)-.012,cz+(z-cz)*t),(.014*(1.2-t),.014*(1.2-t))) for t in(.04,.35,.7,1)],4) for x,z in out[1:-1:2]]),WD,[b+s],sub=0)
        wing([(.08,1.44),(.3,1.72),(.62,2.02),(.98,2.2),(1.26,2.2),(1.34,2.04),(1.26,1.84),(1.14,1.66),(1.04,1.46),(.8,1.32),(.45,1.26),(.1,1.28)],.06,1.36,'wing',((.9,1.8,.12),),.14)
        wing([(.1,1.28),(.5,1.24),(.82,1.16),(.98,.98),(.96,.78),(.82,.62),(.8,.36),(.66,.2),(.56,.42),(.46,.66),(.28,.86),(.1,1.08)],.06,1.2,'hind',((.66,.88,.09),),.15)
    # shears as tall as a child, and a lantern of eggs in the other hand
    gx,gy,gz=wbone(c); W=['weapon']; Y=lambda v:gy-v; IR=hexc(0xb8b4c4); ID=hexc(0x3a3444)
    for q in(1,-1): c.add(*loft([((gx+q*.05*cos(a),Y(-.18+.11*sin(a)),gz+q*.075),(.014,.014)) for a in[2*pi*i/12 for i in range(13)]] if 0 else [((gx,Y(-.18+.12*sin(a)),gz+q*.1+.085*cos(a)),(.015,.015)) for a in[2*pi*i/12 for i in range(13)]],6,ref=V((1,0,0))),ID,W,sub=0); c.add(*loft([((gx,Y(-.06),gz+q*.07),(.018,.022)),((gx,Y(.25),gz+q*.02),(.022,.03))],7),ID,W,sub=0); vs=[V((gx+x,Y(v),gz+z)) for x in(.012+.004*q,-.012+.004*q) for v,z in((.22,q*-.01),(.4,q*.1),(.8,q*.13),(1.45,q*.045),(.6,q*.012))]; n=5; c.add(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],lambda p:mix(ID,IR,K(abs(p.z-gz),.0,.1)),W,sub=0,smooth=False)
    c.add(*lathe([(.05,-.03),(.05,.03),(.01,.035)],(gx,Y(.24),gz),(1,0,0),10),GO,W,sub=0); hx=.37*w; c.add(*tube([((hx,-.03,.8),.008),((hx,-.04,.68),.008)],5),ID,['handL'],sub=0); c.add(*join(*[ell((hx+x,-.04+y,.55+z),(.055,.055,.07),9,7) for x,y,z in((0,0,0),(.06,.02,.07),(-.06,.0,.06),(.01,-.06,.08),(0,.06,.05))]),G,['handL'],sub=0,glow=True); c.add(*join(*[loft([((hx+cos(a)*.03,-.04+sin(a)*.03,.68),(.007,.007)),((hx+cos(a)*.14,-.04+sin(a)*.14,.6),(.007,.007)),((hx+cos(a)*.1,-.04+sin(a)*.1,.47),(.007,.007)),((hx,-.04,.44),(.007,.007))],4) for a in[2*pi*i/6 for i in range(6)]]),ID,['handL'],sub=0)
    return c
def harrow(): # the lord who is owed a tenth, and has eaten it
    random.seed(31); c=Char('harrow'); w=1.78; c.warp=tall(1.06,1.02,1.0); skeleton(c,1.0,w,((.215,1.42),(.34,1.12),(.39,.76)),.17); c.bone('cloak1',(0,.26,1.4),(0,.38,.95),'chest'); c.bone('cloak2',(0,.38,.95),(0,.46,.3),'cloak1'); c.bone('jaw',(0,-.05,1.6),(0,-.16,1.52),'head')
    SK=hexc(0xc09a8c); SKD=hexc(0x6a3a3c); VE=hexc(0x8a1420); VD=hexc(0x2a060c); GO=hexc(0xe0a840); GD=hexc(0x5a3410); ER=hexc(0xe8dcc8); IR=hexc(0x8a8a96); ID=hexc(0x24222a); G=hexc(0xff3a28); GUM=hexc(0xa82a34)
    skin=lambda p:mix(SKD,SK,.4+.55*sin(p.x*13+p.z*17+sin(p.y*20))**2); ve=lambda p:mix(VD,VE,K(p.z,.1,1.2)); gold=lambda p:mix(GD,GO,.45+.5*sin(p.x*40+p.z*36+p.y*30))
    limbs(c,w,1.75,1.3,skin,ve,skin,lambda p:mix(ID,hexc(0x4a2a24),K(p.z,.0,.3)))
    torso(c,w,[(.8,0,.16,.2),(.92,-.05,.19,.3),(1.05,-.07,.2,.35),(1.18,-.05,.195,.32),(1.3,-.01,.205,.26),(1.42,.02,.2,.2),(1.5,.03,.13,.14),(1.56,.01,.08,.1)],skin,('hips','spine','chest','neck'))
    # the belly has its own mouth
    MC=V((0,-.36,1.06)); c.add(*ell((0,-.33,1.05),(.235,.1,.13),18,10,(-10,0,0)),BLD,['spine','hips'],sub=0); c.add(*ell((0,-.37,1.0),(.12,.08,.05),12,8,(-20,0,0)),GUM,['spine'],sub=0); c.add(*lock(((0,-.4,1.01),(.02,-.5,.96),(.05,-.53,.84),(.02,-.5,.72)),.07,.4),lambda p:mix(GUM,BL,K(1.0-p.z,0,.3)),['spine'],sub=0)
    c.add(*loft([((cos(a)*.25,-.33-.05*abs(sin(a))+.05*cos(a)**2,1.05+sin(a)*.14),(.034,.034)) for a in[2*pi*i/22 for i in range(23)]],7,ref=V((0,1,0))),GUM,['spine','hips'],sub=0); TT=[]
    for i in range(22): a=2*pi*(i+.5)/22; q=(cos(a)*.235,-.385+.05*cos(a)**2,1.05+sin(a)*.13); l=.09+.05*(i%3==0); TT.append(spike(q,(q[0]*.85,q[1]-.035,q[2]-sin(a)*l*.6),(q[0]*.68,q[1]-.03,q[2]-sin(a)*l*1.2),.034,.85,5,5))
    c.add(*join(*TT),BONE,['spine','hips'],sub=0); c.add(*ell((0,-.34,1.08),(.1,.04,.05),9,6),G,['spine'],sub=0,glow=True)
    skirt(c,[(.9,.34,.33,-.03),(.7,.4,.38,-.02),(.4,.46,.42,.0),(.14,.52,.48,.02)],ve,28,(150,390),.14,.02,('hips','thighL','thighR','shinL','shinR'),7)
    c.add(*loft([((0,-.05,.93),(.345,.33)),((0,-.05,.925),(.36,.345)),((0,-.05,.86),(.365,.35)),((0,-.05,.855),(.34,.33))],24),gold,['hips'],sub=0,smooth=False); c.add(*join(*[ell((cos(R(a))*.37,-.05+sin(R(a))*.355,.9),(.028,.028,.028),7,5) for a in range(200,341,20)]),G,['hips'],sub=0,glow=True)
    # a mantle of other people, trimmed with white fur
    c.add(*loft([((0,.2,1.47),(.36,.07)),((0,.3,1.25),(.46,.06)),((0,.36,.9),(.52,.06),lambda t:1+.05*sin(t*7)),((0,.44,.5),(.58,.06),lambda t:1+.07*sin(t*7)),((0,.5,.1),(.62,.05),lambda t:1+.09*sin(t*7))],22),lambda p:mix(VD,VE,K(p.z,.0,1.3)+.1*sin(p.x*22)),['chest','cloak1','cloak2'],sub=0)
    for x,z,r in((-.28,1.1,20),(.24,1.15,-15),(0,.82,5),(-.3,.55,-25),(.3,.6,18)): c.add(*join(ell((x,.36+(1.3-z)*.13+.035,z),(.085,.03,.11),10,7,(0,r,0))),SK,['cloak1','cloak2'],sub=0); c.add(*join(*[ell((x+q*.032,.455+(1.3-z)*.13,z+.02),(.018,.02,.022),6,5) for q in(1,-1)],ell((x,.45+(1.3-z)*.13,z-.045),(.022,.02,.032),6,5)),INK,['cloak1','cloak2'],sub=0)
    F=[]
    for i in range(150): a=random.uniform(0,2*pi); z=random.uniform(1.4,1.53); r=.2+.16*(1.53-z)/.13; F.append(spike((cos(a)*r*w*.52,.02+sin(a)*r*.72,z),(cos(a)*r*w*.7,.02+sin(a)*r*.95,z+.03),(cos(a)*r*w*.8,.02+sin(a)*r*1.1,z-.07),.05,.7,4,4))
    c.add(*join(*F),lambda p:mix(hexc(0x1a1418),ER,1 if sin(p.x*31+1)*sin(p.y*29+p.z*17)<.62 else 0),['chest','neck'],sub=0,smooth=False); chain(c,path([(-.3,-.12,1.46),(-.16,-.27,1.33),(0,-.31,1.27),(.16,-.27,1.33),(.3,-.12,1.46)],17),.02,GO,['chest']); c.add(*lathe([(.05,-.07),(.07,-.06),(.05,.02),(.03,.06),(.005,.07)],(0,-.33,1.2),(0,0,1),12),gold,['chest'],sub=0)
    # crown of table knives, a mouth that never closes
    hc=V((0,-.045,1.72)); head(c,hc,(.135,.145,.165),skin,eyes=G,er=.022); c.add(*ell((0,-.1,1.6),(.12,.1,.075),12,8),skin,['head','jaw'],sub=0); c.add(*ell((0,-.18,1.635),(.075,.035,.045),12,8),BLD,['jaw','head'],sub=0); c.add(*join(*[spike((x,-.205+abs(x)*.3,1.675),(x,-.215+abs(x)*.3,1.655),(x*.95,-.21+abs(x)*.3,1.63),.014,.9,4,4) for x in(-.055,-.033,-.011,.011,.033,.055)],*[spike((x,-.2+abs(x)*.3,1.6),(x,-.21+abs(x)*.3,1.62),(x*.95,-.205+abs(x)*.3,1.64),.014,.9,4,4) for x in(-.045,-.022,0,.022,.045)]),BONE,['head','jaw'],sub=0)
    c.add(*join(*[lock(((x,-.19+abs(x)*.3,1.61),(x*1.1,-.21,1.54),(x*1.1,-.22,1.46),(x,-.22,1.38-.05*(i%2))),.016,.6,5,4) for i,x in enumerate((-.05,-.015,.03,.06))]),BL,['jaw','chest'],sub=0)
    c.add(*lathe([(.138,-.03),(.155,-.025),(.155,.035),(.138,.04)],(0,-.035,1.83),(0,.06,1),20),gold,['head'],sub=0,smooth=False); KN=[]
    for i in range(11): a=2*pi*i/11-pi/2; q=V((cos(a)*.148,-.035+sin(a)*.155,1.85)); l=.34 if i==0 else .24+.05*(i%2); KN.append(spike(q,q+V((cos(a)*.05,sin(a)*.05,l*.6)),q+V((cos(a)*.08,sin(a)*.08,l)),.036,.3,4,4))
    c.add(*join(*KN),lambda p:mix(BL,IR,K(p.z,1.86,1.98)),['head'],sub=0,smooth=False)
    for s,k in(('L',1),('R',-1)):
        for i in range(3): c.add(*plate((k*(.4+.05*i),0,1.52-.07*i),(k*(.7+.12*i),-.1,.9-.25*i),(-k*.6,0,1),.19,.25,.07,ridge=.03),gold if i==0 else (lambda p:mix(ID,IR,K(p.z,1.2,1.5))),['uarm'+s,'chest'],sub=0,smooth=False,solid=.02)
        h=c.bones['hand'+s][0]; e=c.bones['farm'+s][0]; c.add(*join(*[loft([((e+(h-e)*t+V((cos(a)*.115,sin(a)*.12,0))),(.03,.014)) for a in[2*pi*j/12 for j in range(13)]],6,ref=V((0,0,1))) for t in(.55,.8)]),gold,['farm'+s],sub=0)
    # the carving knife of the house of Harrow
    gx,gy,gz=wbone(c); W=['weapon']; Y=lambda v:gy-v; c.add(*loft([((gx,Y(v),gz),(.034,.04)) for v in(-.34,-.1,.1,.3)],9),WOOD,W,sub=0,smooth=False); [c.add(*lathe([(.034,-.03),(.058,-.02),(.058,.02),(.034,.03)],(gx,Y(v),gz),(0,-1,0),10),gold,W,sub=0,smooth=False) for v in(-.34,.3)]
    O=[(.32,.1),(.5,.19),(1.5,.23),(1.68,.12),(1.6,.02),(1.64,-.2),(1.5,-.42),(1.1,-.46),(.62,-.4),(.44,-.2),(.32,-.06)]; n=len(O); vs=[]; cx,cz=1.0,-.1
    for x,k in((.026,.86),(.004,1),(-.004,1),(-.026,.86)): vs+=[V((gx+x,Y(cx+(v-cx)*(1-(1-k)*.5)),gz+cz+(z-cz)*k)) for v,z in O]
    c.add(vs,[tuple(range(n)),tuple(range(4*n-1,3*n-1,-1))]+[(e*n+i,(e+1)*n+i,(e+1)*n+(i+1)%n,e*n+(i+1)%n) for e in range(3) for i in range(n)],lambda p:mix(BL,IR,K(p.z,gz-.42,gz-.1)) if sin(p.y*17)+.6>0 else mix(ID,IR,.5),W,sub=0,smooth=False); c.add(*join(*[lathe([(.05,-.03),(.052,.03),(.001,.031)],(gx,Y(v),gz+.08),(1,0,0),10) for v in(.7,1.0,1.3)]),INK,W,sub=0)
    chain(c,[(-.34,-.12,.9),(-.36,-.24,.8),(-.36,-.27,.66),(-.35,-.26,.54)],.016,IR,['hips']); c.add(*ell((-.35,-.26,.45),(.085,.08,.1),9,7),SK,['hips'],sub=0); c.add(*join(*[ell((-.35+q*.032,-.335,.47),(.018,.014,.022),6,5) for q in(1,-1)],ell((-.35,-.335,.4),(.022,.014,.032),6,5)),INK,['hips'],sub=0); return c
B0.KIND.update(vael=vael,ysmay=ysmay,harrow=harrow)
def extra(c): # wings beat and scale pans swing in every clip
    import bpy
    return c
if __name__=='__main__':
    a=sys.argv[1:]; k=a[0]; fresh(); c=B0.KIND[k]().finish(decimate=float(a[1])); HU={'vael':7,'ysmay':3,'harrow':12}
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bosses.py')).read(); i=src.index('def anims(c):'); j=src.index('KIND={'); body=src[i:j].replace("hu={'ferryman':14,'wickmother':4,'crail':20}[k]; fat=k!='ferryman'","hu=HU[k]; fat=k=='harrow'")
    A0=c.action
    if k in('ysmay','vael'): # add beating wings, or swinging pans, on top of each pose
        def act(n,keys):
            ts=sorted(keys); T=max(ts[-1],.01); out={t:dict(p) for t,p in keys.items()}
            if k=='ysmay':
                base_=dict(keys[ts[0]]); fold={'roar':0,'die':1}.get(n,0); q=0
                for t in ts:
                    p=out[t]; w_=26*sin(t*5.2+.4) if n in('idle','walk') else (-34 if n.startswith('wind') or n=='roar' else 30 if n.startswith('hit') else 10); w_=62 if n=='die' and t>1 else w_
                    p.update({'wingL':(0,0,w_),'wingR':(0,0,-w_),'hindL':(0,0,w_*.8),'hindR':(0,0,-w_*.8)})
            else:
                for i_,t in enumerate(ts): r=14*sin(t*4+i_*1.7) if n!='idle' else 6*sin(t*3.14); out[t].update({'panL':(r,r*.5,0),'panR':(r*.8,-r*.6,0)})
            return A0(n,out)
        c.action=act
    exec(body); anims(c)
    if 'prev' in a:
        T='/tmp/w/b_'+k; preview(c,T+'_a',((0,-4.8,1.6),(3,3.2,1.9)),'idle',0,(460,560),1.1,48); preview(c,T+'_f',((.4,-1.9,2.0),),'idle',0,(460,560),1.7,55)
        for n,t in(('walk',0),('wind1',.9),('hit2',.2),('wind3',.9)): preview(c,T+'_'+n,((-2.9,-4.4,2.0),),n,t,(460,560),1.1,42)
    export(c,f'/tmp/w/{k}.glb')
