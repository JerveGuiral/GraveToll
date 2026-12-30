import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
COAT=hexc(0x23252e);COATD=hexc(0x121319);LEATH=hexc(0x3a2a24);LEATHD=hexc(0x1c1513);STEEL=hexc(0x59616e);STEELD=hexc(0x2c313b);EDGE=hexc(0xaab4c0);BRZ=hexc(0x9c6a34);BRZD=hexc(0x4f3320);CRIM=hexc(0x8f1420);CRIMD=hexc(0x420a12);SKIN=hexc(0xd9b49c);HAIR=hexc(0x15161d);HAIRL=hexc(0x3d4658);INK=hexc(0x08070a);EMBER=hexc(0xff7a2a);EMBERL=hexc(0xffc46a)
def edge(lo,hi,ax=2,c0=STEELD,c1=STEEL): return lambda p:mix(c0,c1,max(0,min(1,(p[ax]-lo)/(hi-lo))))
def face():
    hc=V((0,-.012,1.68)); hr=(.118,.146,.172)
    def tap(q):
        z=q.z; f=1
        if z<0: f=1-.46*(-z)**1.35
        q=V((q.x*f,q.y*(1-.12*max(0,-z)),q.z))
        if q.y<0: q.y*=.92
        if z<0 and q.y<0: q.z-=.09*(-q.y)
        return q
    brush=[((0,-.95,-.12),.17,(0,-.24,-.05)),((0,-.92,.08),.13,(0,-.1,0)),((.36,-.85,.0),.25,(0,.17,0)),((.34,-.88,.2),.24,(0,-.1,-.05)),((.56,-.68,-.16),.26,(.05,-.09,.02)),((.5,-.6,-.48),.3,(-.06,.05,0)),((0,-.75,-.88),.24,(0,-.16,-.05)),((.62,-.25,-.55),.34,(.03,0,-.03)),((0,-.88,-.5),.14,(0,-.03,0))]
    return (hc,hr,*sculpt(hc,hr,brush,4,tap))
def build():
    random.seed(11); c=Char('maren'); skeleton(c); c.warp=tall(1.17,.79,1.07)
    def padd(*a,**k): c.tag='plate'; o=c.add(*a,**k); c.tag=None; return o
    b=c.bone; b('weapon',(-.385,-.02,.9),(-.385,-.3,.9),'handR'); b('cape1',(0,.1,1.4),(0,.17,1.05),'chest'); b('cape2',(0,.17,1.05),(0,.24,.62),'cape1'); b('tail1',(0,.13,1.78),(0,.27,1.66),'head'); b('tail2',(0,.27,1.66),(0,.33,1.32),'tail1')
    b('skirtF',(0,-.1,.98),(0,-.15,.6),'hips'); b('skirtB',(0,.1,.98),(0,.16,.6),'hips')
    for s,k in(('L',1),('R',-1)):
        T=['thigh'+s,'shin'+s]
        c.add(*loft([((k*.08,0,.96),(.09,.1)),((k*.092,0,.84),(.092,.1)),((k*.1,-.008,.68),(.074,.082)),((k*.102,-.014,.54),(.058,.064)),((k*.102,.004,.44),(.056,.066)),((k*.103,.014,.32),(.052,.062)),((k*.104,.016,.14),(.036,.042))],12),COAT,['hips']+T)
        # tall boots with stacked shin plates, knee spike, thigh plate
        c.add(*loft([((k*.102,.004,.47),(.062,.07)),((k*.102,.006,.4),(.066,.074)),((k*.103,.014,.29),(.06,.069)),((k*.104,.018,.15),(.045,.05)),((k*.105,.015,.08),(.048,.058)),((k*.105,0,.045),(.045,.064))],12),lambda p:mix(LEATHD,LEATH,min(1,p.z*2.4)),['shin'+s])
        c.add(*loft([((k*.105,.08,.05),(.03,.03)),((k*.105,.04,.055),(.045,.048)),((k*.107,-.04,.05),(.047,.048)),((k*.111,-.12,.036),(.047,.034)),((k*.113,-.18,.026),(.034,.022)),((k*.113,-.225,.02),(.008,.008))],10,ref=V((0,0,1))),lambda p:LEATHD if p.z<.02 or p.y>-.1 else STEELD,['foot'+s,'shin'+s])
        for i,(z,w,h) in enumerate(((.47,.058,.17),(.36,.054,.15),(.255,.046,.14))): padd(*plate((k*.102,-.062+i*.006,z),(k*.08,-1,.12),(0,0,1),w,h,.022),edge(z-h,z),['shin'+s],sub=0,smooth=False,solid=.008)
        padd(*plate((k*.102,-.07,.6),(0,-1,.25),(0,0,1),.05,.13,.03,ridge=.03),edge(.46,.6,2,BRZD,BRZ),['shin'+s,'thigh'+s],sub=0,smooth=False,solid=.01)
        padd(*plate((k*.165,-.045,.93),(k*1,-.55,.05),(0,0,1),.078,.24,.028),edge(.69,.93),['thigh'+s],sub=0,smooth=False,solid=.01); padd(*plate((k*.172,-.05,.86),(k*1,-.55,.05),(0,0,1),.06,.25,.028),edge(.6,.86),['thigh'+s],sub=0,smooth=False,solid=.01)
        for z in(.76,.71): c.add(*loft([((k*.098,-.004,z+.011),(.08,.088)),((k*.098,-.004,z+.009),(.088,.096)),((k*.098,-.004,z-.009),(.087,.095)),((k*.098,-.004,z-.011),(.078,.086))],12),LEATH,['thigh'+s],sub=0)
    # torso: black undersuit, plated chest, bare throat
    c.add(*loft([((0,0,.86),(.125,.1)),((0,0,.95),(.15,.112)),((0,0,1.07),(.112,.09)),((0,-.006,1.2),(.14,.11)),((0,-.012,1.32),(.175,.125)),((0,0,1.4),(.172,.1)),((0,.006,1.45),(.1,.075)),((0,.006,1.48),(.054,.055))],16,n=2.3),lambda p:COATD,['hips','spine','chest'])
    c.add(*loft([((0,.012,1.42),(.055,.056)),((0,.006,1.5),(.046,.05)),((0,-.002,1.6),(.05,.055))],10),SKIN,['neck','chest','head'])
    for k in(1,-1):
        padd(*plate((k*.072,-.1,1.415),(k*.42,-1,.2),(k*-.12,0,1),.078,.2,.03),edge(1.2,1.42),['chest'],sub=0,smooth=False,solid=.01)
        for i in range(3): padd(*plate((k*.05,-.105+i*.006,1.225-i*.062),(k*.4,-1,0),(k*-.3,0,1),.056,.1,.016),edge(1.0,1.24,2,STEELD,STEEL),['spine','chest'],sub=0,smooth=False,solid=.007)
    padd(*plate((0,-.132,1.4),(0,-1,.1),(0,0,1),.03,.13,.02),edge(1.25,1.4,2,BRZD,BRZ),['chest'],sub=0,smooth=False,solid=.01)
    # long split coat, torn to points
    c.add(*loft([((0,0,.95),(.165,.13)),((0,0,1.07),(.128,.108)),((0,-.002,1.2),(.155,.126)),((0,-.004,1.32),(.19,.137)),((0,0,1.4),(.19,.12)),((0,.014,1.46),(.118,.094)),((0,.03,1.53),(.1,.095)),((0,.034,1.585),(.118,.11))],18,arc=(128,412),n=2.3),lambda p:COAT,['hips','spine','chest'],solid=.012)
    for arc in((124,205),(202,272),(268,338),(335,416)):
        a0,a1=arc; n=10; vs=[];fs=[]; R0=[(1.0,.162,.128),(.9,.2,.168),(.74,.248,.215),(.58,.29,.262),(.44,.325,.3)]
        for j,(z,rx,ry) in enumerate(R0):
            for i in range(n+1):
                a=R(a0+(a1-a0)*i/n); t=j/4; f=1+.035*t*math.sin(i*2.1+a0); zz=z-(t**3)*(.13*abs(((i*.37+a0*.013)%1)*2-1)+.1*math.sin(math.pi*i/n)); vs.append(V((math.cos(a)*rx*f,-math.sin(a)*ry*f+.045*t,zz)))
        for j in range(4):
            for i in range(n): q=j*(n+1)+i; fs.append((q,q+1,q+n+2,q+n+1))
        c.add(vs,fs,lambda p:mix(CRIMD,COAT,min(1,max(0,(p.z-.42)/.16))),['skirtB','hips'],solid=.01)
    # crossed belts, hanging sash, handbell of old bronze
    for z,rx,ry,col in((1.02,.158,.13,LEATH),(.97,.17,.14,LEATHD)): c.add(*loft([((0,0,z+.02),(rx-.012,ry-.012)),((0,0,z+.017),(rx,ry)),((0,0,z-.017),(rx+.003,ry+.003)),((0,0,z-.02),(rx-.012,ry-.012))],18),col,['hips','spine'],sub=0)
    padd(*plate((0,-.142,1.045),(0,-1,0),(0,0,1),.04,.1,.018),edge(.95,1.04,2,BRZD,BRZ),['hips','spine'],sub=0,smooth=False,solid=.01)
    st=[(.17,-.09,1.36),(.08,-.152,1.24),(-.02,-.14,1.13),(-.12,-.112,1.02)]; c.add(*loft([(p,(.014,.008)) for p in st],6),LEATH,['chest','spine','hips'])
    for x,l,cc in((-.03,.44,CRIM),(.03,.36,CRIMD)): c.add(*loft([((x,-.13,.97),(.034,.008)),((x*1.6,-.165,.86),(.046,.009)),((x*2,-.185,.7),(.05,.009)),((x*2.2,-.19,.97-l),(.036,.007)),((x*3.2,-.19,.9-l),(.003,.003))],8),lambda p,cc=cc:mix(CRIMD,cc,min(1,max(0,(p.z-.5)*2.4))),['hips','skirtF'])
    c.add(*lathe([(.008,.1),(.02,.095),(.034,.07),(.04,.03),(.056,-.005),(.06,-.016),(.048,-.012),(.03,.03)],(.215,-.05,.85),(.15,0,1)),BRZ,['hips']); c.add(*ell((.212,-.05,.832),(.016,.016,.018),8,6),EMBER,['hips'],sub=0,glow=True); c.add(*lathe([(.006,0),(.006,.07)],(.226,-.05,.94),seg=6),LEATHD,['hips'],sub=0)
    # arms
    for s,k in(('L',1),('R',-1)):
        A=['uarm'+s,'farm'+s]
        c.add(*loft([((k*.15,0,1.4),(.05,.06)),((k*.198,0,1.38),(.07,.074)),((k*.24,.005,1.29),(.055,.06)),((k*.285,.013,1.17),(.043,.046)),((k*.31,.01,1.09),(.045,.047)),((k*.345,-.006,.99),(.034,.036)),((k*.36,-.01,.95),(.03,.032))],12),lambda p:COAT,['chest']+A)
        for z,x in((1.25,.253),(1.215,.267)): c.add(*loft([((k*(x-.004),.006,z+.01),(.05,.054)),((k*(x-.003),.006,z+.008),(.058,.062)),((k*(x+.003),.008,z-.008),(.057,.061)),((k*(x+.004),.008,z-.01),(.048,.052))],10),LEATH,['uarm'+s],sub=0)
        # gauntlet: overlapping ridged plates and an elbow point
        c.add(*loft([((k*.305,.01,1.11),(.046,.048)),((k*.31,.01,1.1),(.054,.056)),((k*.335,-.002,1.02),(.048,.05)),((k*.357,-.009,.96),(.04,.042)),((k*.362,-.01,.945),(.047,.049)),((k*.364,-.01,.935),(.03,.032))],10),lambda p:STEELD,['farm'+s],smooth=False,sub=0)
        for i in range(3): t=i/3; padd(*plate((k*(.322+.046*t),-.022-.012*t,1.12-.055*i),(k*.8,-.75,.25),(k*-.3,0,1),.04-.004*i,.1,.02,ridge=.02),edge(.9,1.12),['farm'+s],sub=0,smooth=False,solid=.007)
        c.add(*spike((k*.295,.03,1.15),(k*.32,.09,1.17),(k*.335,.14,1.22),.03,.8),STEEL,['farm'+s],sub=0,smooth=False)
        x=k*.375; H=['hand'+s]
        c.add(*loft([((k*.36,-.01,.955),(.026,.03)),((x,-.012,.925),(.03,.042)),((x+k*.004,-.014,.89),(.03,.045)),((x+k*.004,-.012,.865),(.02,.034))],10),LEATHD,H)
        padd(*plate((x+k*.024,-.012,.94),(k*1,0,.2),(0,0,1),.034,.07,.012),STEEL,H,sub=0,smooth=False,solid=.006)
        for i in range(4):
            y=-.05+i*.024; c.add(*loft([((x+k*.022,y,.888),(.0125,.0125)),((x+k*.02,y,.862),(.014,.0125)),((x-k*.006,y,.848),(.0135,.0125)),((x-k*.026,y,.862),(.012,.011)),((x-k*.026,y,.88),(.008,.008))],6),LEATHD,H,sub=0)
        c.add(*loft([((x-k*.012,-.045,.925),(.012,.012)),((x-k*.026,-.066,.9),(.013,.012)),((x-k*.02,-.07,.872),(.009,.009))],6),LEATHD,H,sub=0)
    # left shoulder: four sharp overlapping plates; right: one small plate
    for i in range(4):
        padd(*plate((.185+.028*i,-.005,1.475-.042*i),(.75+.1*i,-.12,.95-.24*i),(-.6,0,1),.105-.007*i,.15,.04,ridge=.022),edge(1.25,1.47,2,STEELD,STEEL) if i else edge(1.38,1.5,2,BRZD,BRZ),['uarmL','chest'],sub=0,smooth=False,solid=.011)
    for y,l in((-.05,.1),(.0,.14),(.05,.1)): padd(*spike((.2,y,1.47),(.25,y,1.51),(.25+l*.6,y*1.4,1.5+l),.02,.9),BRZ,['uarmL','chest'],sub=0,smooth=False)
    for i in range(2): padd(*plate((-.19-.026*i,-.005,1.455-.045*i),(-.8,-.12,.8-.3*i),(.6,0,1),.08,.13,.03),edge(1.3,1.46),['uarmR','chest'],sub=0,smooth=False,solid=.01)
    # torn crimson mantle
    c.tag='cape'
    vs=[];fs=[];nu,nv=22,10
    for j in range(nv):
        t=j/(nv-1)
        for i in range(nu):
            u=i/(nu-1); a=R(8+164*u); w=.15+.2*t**.8; fold=(.008+.05*t)*math.sin(u*19+.6); tear=.24*abs(((u*5.3+.2)%1)*2-1)+.1*math.sin(u*31)
            vs.append(V((math.cos(a)*(w+fold)*1.05,.03+math.sin(a)*(.085+.17*t+fold)+.05*t,1.475-t*.78-(t**4)*tear)))
    for j in range(nv-1):
        for i in range(nu-1): a=j*nu+i; fs.append((a,a+1,a+nu+1,a+nu))
    c.add(vs,fs,lambda p:mix(CRIMD,CRIM,min(1,max(0,(p.z-.55)/.7))),['chest','cape1','cape2'],solid=.009)
    n=16; vs=[];fs=[]
    for i in range(n):
        a=2*math.pi*i/n; k=1+.07*math.sin(a*3+1)
        for j in range(6): p=2*math.pi*j/6; rr=.092*k+.032*math.cos(p); vs.append(V((math.cos(a)*rr*1.15,.01+math.sin(a)*rr,1.485+.02*math.sin(a)+.034*math.sin(p))))
    for i in range(n):
        for j in range(6): fs.append((i*6+j,((i+1)%n)*6+j,((i+1)%n)*6+(j+1)%6,i*6+(j+1)%6))
    c.add(vs,fs,CRIM,['chest','neck'])
    c.tag=None
    # head: lean adult face, narrow burning eyes, cracked-bell half mask
    hc,hr,hv,hf=face()
    h=c.add(hv,hf,lambda p:SKIN,['head'],sub=0); bv=bvh_of(h); F=['head']
    # a closed mouth, seen when the mask is off
    mo=lambda x,z:(x,z); c.add(*decal(bv,(0,1.598),[(x*.034,1.598+z) for x,z in((-1,.0),(-.4,.0035),(0,.0015),(.4,.0035),(1,.0),(.4,-.004),(0,-.005),(-.4,-.004))],.0015),hexc(0x5a2a26),F,sub=0,front=True)
    c.tag='mask'; ctr=hc+V((0,.02,-.02)); mk=[i for i,p in enumerate(hv) if (p.z-hc.z)/hr[2]<-.13-.12*abs(p.x/hr[0])+.1*(abs(p.x/hr[0])>.5)*(abs(p.x/hr[0])-.5)*4 and p.y<.03]; ms=set(mk); mp={o:i for i,o in enumerate(mk)}
    c.add([hv[i]+(hv[i]-ctr).normalized()*.0085 for i in mk],[tuple(mp[i] for i in f) for f in hf if all(i in ms for i in f)],lambda p:mix(BRZD,BRZ,min(1,max(0,(p.z-1.53)/.12))),F,sub=0,solid=.006)
    P=lambda x,z:(hc.x+x*hr[0],hc.z+z*hr[2]); bm_=bvh_of(c.parts[-1][0])
    for k in(1,-1):
        for i in range(3): x0=.2+.13*i; c.add(*decal(bm_,P(k*x0,-.47),[P(k*(x0+a),-.47+z) for a,z in((-.03,.09-.02*i),(.035,.1-.02*i),(.02,-.1),(-.035,-.08))],.004),INK,F,sub=0,front=True)
    c.tag=None
    for k in(1,-1):
        ex,ez=.37,.035; E=lambda a,z:P(k*(ex+a),ez+z)
        c.add(*decal(bv,E(0,.0),[E(a,z) for a,z in((-.24,-.06),(-.1,.045),(.08,.085),(.27,.085),(.18,-.0),(.02,-.05),(-.12,-.065))],.0015),hexc(0x2a1a18),F,sub=1,front=True)
        c.add(*decal(bv,E(.02,.012),[E(.02+.085*math.cos(t),.012+.058*math.sin(t)) for t in[i*math.pi/6 for i in range(12)]],.003),EMBER,F,sub=0,front=True,glow=True)
        c.add(*decal(bv,E(.02,.014),[E(.02+.03*math.cos(t),.014+.03*math.sin(t)) for t in[i*math.pi/3 for i in range(6)]],.0045),EMBERL,F,sub=0,front=True,glow=True)
        def strip(line,w,eps,col):
            vs=[];fs=[]
            for i,(a,z) in enumerate(line):
                t=w*math.sin(math.pi*(.18+.8*i/(len(line)-1)))
                for d in(-t,t): x,zz=E(a,z+d); vs.append(project(bv,x,zz,eps))
            for i in range(len(line)-1): fs.append((2*i,2*i+1,2*i+3,2*i+2))
            c.add(vs,fs,col,F,sub=1,solid=.005)
        strip([(-.27,-.07),(-.12,.05),(.08,.1),(.27,.105),(.38,.15)],.034,.0035,INK); strip([(-.29,.09),(-.12,.165),(.1,.245),(.36,.29)],.042,.005,HAIR)
        c.add(*ell((k*.116,.012,1.675),(.014,.028,.04),8,6,(0,k*12,0)),SKIN,F)
    # hair: sharp swept-back blades
    hg=lambda p:mix(HAIR,HAIRL,max(0,min(1,math.sin(p.x*95+p.y*30+p.z*20)*.5+.1)))
    cv,cf=sculpt(hc+V((0,.014,.01)),(.128,.156,.178),[],3); keep=[i for i,p in enumerate(cv) if p.z>1.775 or p.y>.005+max(0,(1.68-p.z)*.35)]; ks=set(keep); mp={o:i for i,o in enumerate(keep)}
    c.add([cv[i] for i in keep],[tuple(mp[i] for i in f) for f in cf if all(i in ks for i in f)],lambda p:HAIR,F,sub=0,solid=.01)
    L=[]
    for x0,z0,x1,y1,z1,x2,y2,z2,w in((.03,1.85,.0,-.2,1.9,-.085,-.2,1.725,.038),(.04,1.85,.05,-.2,1.9,.03,-.205,1.735,.026),(.05,1.845,.11,-.18,1.88,.135,-.165,1.68,.036),(.06,1.84,.16,-.12,1.85,.165,-.12,1.58,.034),(.0,1.85,-.08,-.18,1.9,-.15,-.15,1.66,.04),(-.04,1.84,-.15,-.12,1.86,-.165,-.12,1.55,.034),(.02,1.855,.0,-.16,1.94,-.03,-.215,1.79,.024)): L.append(spike((x0,-.05,z0),(x1,y1,z1),(x2,y2,z2),w,.45))
    for k in(1,-1):
        for i in range(6):
            z=1.86-.045*i; L.append(spike((k*(.035+.016*i),-.02+.014*i,z),(k*(.15+.012*i),.03,z+.06-.02*i),(k*(.2+.015*(i%3)),.2+.03*((i*7)%3),z+.07-.075*i),.044,.5))
    for i in range(5): x=(i-2)*.045; L.append(spike((x,.03,1.855),(x*1.6,.1,1.95),(x*2.6,.24+.03*(i%2),1.95-.02*abs(i-2)),.042,.5))
    for i in range(5): x=(i-2)*.05; L.append(spike((x,.1,1.72),(x*1.4,.24,1.72),(x*2.2,.27,1.54-.03*(i%2)),.046,.5))
    c.add(*join(*L),hg,F,sub=0,smooth=True)
    c.add(*lathe([(.026,-.03),(.038,-.026),(.036,.026),(.024,.03)],(0,.15,1.8),(0,.8,.45),10),BRZ,['head'],sub=0)
    T=[spike((dx*.4,.15,1.8),(dx*1.5+ex*.4,.38,1.84),(ex,.36+abs(ex)*.6,ez),w,.6,5,9) for dx,ex,ez,w in((0,0,1.02,.05),(.02,.09,1.2,.036),(-.02,-.1,1.14,.036),(.01,.05,1.08,.034),(-.01,-.05,1.28,.034),(0,.02,1.34,.03))]
    c.add(*join(*T),hg,['tail1','tail2'],sub=0)
    return c
def anims(c):
    # x: arm forward is negative, body lean forward is positive. z: right side is negative
    base={'hips':(0,0,-18),'hips@':(0,0,-.045),'spine':(6,0,4),'chest':(4,0,4),'neck':(-2,0,4),'head':(-4,0,6),'thighL':(-26,0,10),'shinL':(30,0,0),'footL':(-6,0,0),'thighR':(12,0,-8),'shinR':(20,0,0),'footR':(-22,0,0),
      'uarmL':(-10,-6,-14),'farmL':(-46,0,0),'uarmR':(8,14,0),'farmR':(-44,0,0),'handR':(0,0,0),'weapon':(28,0,-14),'cape1':(6,0,0),'cape2':(6,0,0),'tail1':(0,0,0),'tail2':(0,0,0),'skirtB':(6,0,0),'skirtF':(-6,0,0)}
    B=lambda **k:{**base,**{a.replace('_at','@'):v for a,v in k.items()}}
    c.action('idle',{0:base,.7:B(hips_at=(0,0,-.06),spine=(8,0,4),chest=(6,0,4),uarmL=(-7,-8,-14),uarmR=(10,16,0),cape1=(9,0,3),cape2=(10,0,3),tail2=(6,0,5)),1.4:base})
    po=B(hips=(4,0,16),spine=(8,0,-4),chest=(4,0,-8),neck=(4,0,-4),head=(-8,-4,-10),hips_at=(0,0,-.09),thighL=(-40,0,14),shinL=(44,0,0),footL=(-4,0,0),thighR=(16,0,-20),shinR=(24,0,0),footR=(-18,0,0),uarmR=(-14,30,-20),farmR=(-26,0,0),weapon=(44,0,-78),uarmL=(-6,-24,6),farmL=(-54,0,0),cape1=(30,0,-10),cape2=(24,0,-14),tail1=(14,0,-10),tail2=(34,0,-20),skirtB=(24,0,-6))
    c.action('pose',{0:po,1.2:{**po,'cape1':(40,0,-14),'cape2':(34,0,-20),'tail2':(48,0,-30),'chest':(7,0,-8),'skirtB':(32,0,-8)},2.4:po})
    def run(s,up):
        L,Rr=('L','R') if s>0 else('R','L'); k={'hips':(8,0,-9*s),'hips@':(0,0,-.03 if not up else .035),'spine':(12,0,6*s),'chest':(8,0,9*s),'neck':(-8,0,-3*s),'head':(-10,0,-3*s),'cape1':(38,0,4*s),'cape2':(28,0,6*s),'tail1':(18,0,0),'tail2':(34,0,8*s),'skirtB':(34,0,0),'skirtF':(-22 if not up else 6,0,0)}
        if not up: k.update({'thigh'+L:(-58,0,0),'shin'+L:(28,0,0),'foot'+L:(-8,0,0),'thigh'+Rr:(34,0,0),'shin'+Rr:(48,0,0),'foot'+Rr:(34,0,0)})
        else: k.update({'thigh'+L:(-8,0,0),'shin'+L:(24,0,0),'foot'+L:(0,0,0),'thigh'+Rr:(-34,0,0),'shin'+Rr:(100,0,0),'foot'+Rr:(20,0,0)})
        a=26*s if not up else 6*s
        k.update({'uarmL':(a*1.3,-6,0),'farmL':(-72,0,0),'uarmR':(26-a*.4,20,0),'farmR':(-34,0,0),'weapon':(4,0,-22)}); return k
    c.action('run',{0:run(1,0),.13:run(1,1),.26:run(-1,0),.39:run(-1,1),.52:run(1,0)})
    # slashes: arm yaw sweeps, weapon lined up with the arm
    def sl(yaw,body,lean,arm=-78,w=86,fw=0): return B(hips=(4,0,body*.5),spine=(8+lean,0,body*.5),chest=(6,0,body*.7),head=(-6,0,-body*.9),uarmR=(arm,0,yaw),farmR=(-12,0,0),weapon=(w-22,0,0),uarmL=(24,-20,-20),farmL=(-60,0,0),thighL=(-46,0,6),shinL=(46,0,0),thighR=(30,0,-10),shinR=(16,0,0),hips_at=(0,-fw,-.1),cape1=(20,0,-body*.4),cape2=(22,0,-body*.7),tail2=(10,0,-body*.8),skirtB=(18,0,0))
    c.action('slash1',{0:sl(-95,-38,0,-70),.07:sl(-60,-20,4),.13:sl(35,26,8,-80,92,.1),.2:sl(75,40,8,-74,96,.12),.38:base})
    c.action('slash2',{0:sl(72,38,4,-84),.07:sl(40,20,6),.13:sl(-50,-22,6,-72,92,.1),.2:sl(-98,-40,2,-66,92,.1),.38:base})
    d=B(hips=(26,0,-10),spine=(18,0,0),chest=(10,0,-6),neck=(-16,0,0),head=(-22,0,6),hips_at=(0,0,-.16),thighL=(-84,0,0),shinL=(62,0,0),thighR=(38,0,0),shinR=(12,0,0),footR=(40,0,0),uarmR=(-146,0,6),farmR=(-4,0,0),weapon=(96,0,0),uarmL=(66,-18,0),farmL=(-20,0,0),cape1=(62,0,0),cape2=(26,0,0),tail1=(40,0,0),tail2=(36,0,0),skirtB=(58,0,0),skirtF=(-30,0,0))
    c.action('dash',{0:d,.2:{**d,'cape2':(34,0,8)}})
    ch=B(hips=(4,0,-40),spine=(8,0,-22),chest=(6,0,-22),head=(-6,0,62),hips_at=(0,0,-.17),thighL=(-60,0,16),shinL=(70,0,0),thighR=(14,0,-22),shinR=(48,0,0),uarmR=(-58,0,-88),farmR=(-30,0,0),weapon=(84,0,0),uarmL=(-62,0,-34),farmL=(-52,0,0))
    c.action('charge',{0:base,.18:ch,.9:{**ch,'hips@':(0,0,-.2),'spine':(12,0,-28),'cape2':(12,0,8)}})
    def sp(z): return B(hips=(6,0,z),spine=(8,0,16),chest=(4,0,18),head=(-4,0,10),hips_at=(0,0,-.12),thighL=(-46,0,16),shinL=(52,0,0),thighR=(24,0,-16),shinR=(28,0,0),uarmR=(-84,0,-46),farmR=(-4,0,0),weapon=(72,0,0),uarmL=(-60,0,60),farmL=(-20,0,0),cape1=(48,0,-14),cape2=(30,0,-20),tail2=(50,0,-20),skirtB=(46,0,0),skirtF=(-40,0,0))
    c.action('spin',{0:sp(-60),.08:sp(20),.16:sp(110),.24:sp(200),.32:sp(280),.4:sp(330),.56:{**base,'hips':(0,0,342)}})
    # combo finishers: a lunging thrust and an overhead cleave
    th=lambda arm,w,z,fw:B(hips=(8,0,z),spine=(10,0,z*.4),chest=(6,0,z*.5),head=(-14,0,-z*1.2),uarmR=(arm,0,-z*.9),farmR=(-6 if fw else -86,0,0),weapon=(w,0,0),uarmL=(40,-24,0) if fw else (-70,0,20),farmL=(-30,0,0),thighL=(-72,0,0) if fw else (-20,0,8),shinL=(58,0,0) if fw else (40,0,0),thighR=(44,0,-6),shinR=(6,0,0),footR=(34,0,0),hips_at=(0,-.14 if fw else .06,-.2 if fw else -.12),cape1=(46 if fw else 8,0,0),cape2=(34 if fw else 6,0,0),skirtB=(40 if fw else 10,0,0))
    c.action('slash3',{0:th(34,62,-34,0),.08:th(20,66,-30,0),.14:th(-92,74,16,1),.26:th(-92,74,16,1),.46:base})
    def ov(lean,arm,w,dz,k): return B(hips=(lean*.4,0,-6),spine=(lean*.35,0,0),chest=(lean*.3,0,0),head=(-lean*.6,0,0),uarmR=(arm,0,14),farmR=(-20,0,0),weapon=(w,0,0),uarmL=(arm+6,0,-26),farmL=(-34,0,0),hips_at=(0,-.05*k,dz),thighL=(-30-34*k,0,6),shinL=(40+18*k,0,0),thighR=(12+24*k,0,-8),shinR=(26,0,0),footR=(18*k,0,0),cape1=(10+44*k,0,0),cape2=(8+30*k,0,0),tail2=(20+30*k,0,0),skirtB=(10+34*k,0,0))
    c.action('slash4',{0:ov(-14,-120,30,-.03,0),.12:ov(-22,-176,-6,.04,0),.2:ov(58,-58,34,-.26,1),.36:ov(60,-54,34,-.27,1),.6:base})
    air_={**ov(-26,-184,-14,.0,0),'thighL':(-86,0,8),'shinL':(96,0,0),'thighR':(-24,0,-10),'shinR':(84,0,0),'cape1':(64,0,0),'cape2':(40,0,0),'skirtB':(50,0,0),'tail1':(40,0,0)}
    c.action('leap',{0:{**ov(34,-20,20,-.3,.3)},.12:air_,.42:{**air_,'spine':(-18,0,0)},.52:ov(62,-56,32,-.32,1),.86:ov(60,-52,32,-.33,1),1.1:base})
    cy=lambda z:B(hips=(10,0,z),spine=(10,0,14),chest=(4,0,16),head=(-10,0,10),hips_at=(0,0,-.2),thighL=(-58,0,24),shinL=(70,0,0),thighR=(30,0,-24),shinR=(44,0,0),uarmR=(-82,0,-50),farmR=(-2,0,0),weapon=(66,0,0),uarmL=(-70,0,76),farmL=(-10,0,0),cape1=(66,0,-24),cape2=(34,0,-30),tail1=(40,0,-20),tail2=(50,0,-20),skirtB=(62,0,0),skirtF=(-56,0,0))
    c.action('cyclone',{0:cy(0),.08:cy(90),.16:cy(180),.24:cy(270),.32:cy(360)})
    cs=lambda arm,yaw,b_,w:B(hips=(4,0,b_*.6),spine=(8,0,b_*.5),chest=(4,0,b_*.6),head=(-8,0,-b_*1.2),uarmR=(arm,0,yaw),farmR=(-10,0,0),weapon=(w,0,0),uarmL=(20,-30,0),farmL=(-40,0,0),hips_at=(0,-.04,-.14),thighL=(-50,0,8),shinL=(52,0,0),thighR=(30,0,-12),shinR=(20,0,0),cape1=(34,0,-b_*.4),cape2=(28,0,-b_*.6),skirtB=(28,0,0))
    c.action('cast',{0:cs(-20,-80,-44,60),.12:cs(-10,-84,-50,60),.2:cs(-96,20,30,74),.28:cs(-138,46,44,70),.42:cs(-134,48,44,70),.62:base})
    up_=B(hips=(-6,0,0),spine=(-8,0,0),chest=(-12,0,0),neck=(-8,0,0),head=(-18,0,0),hips_at=(0,0,.03),thighL=(-8,0,12),shinL=(6,0,0),thighR=(4,0,-12),shinR=(4,0,0),uarmR=(-172,14,0),farmR=(-6,0,0),weapon=(8,0,0),uarmL=(-20,-60,0),farmL=(-30,0,0),cape1=(50,0,0),cape2=(44,0,8),tail1=(40,0,0),tail2=(60,0,0),skirtB=(44,0,0),skirtF=(-36,0,0))
    c.action('ult',{0:ov(40,-40,30,-.3,.3),.3:up_,.78:{**up_,'hips@':(0,0,.06),'cape2':(60,0,-8)},.94:ov(64,-54,32,-.34,1),1.3:ov(62,-50,32,-.34,1),1.6:base})
    c.action('flinch',{0:base,.06:B(hips=(-10,0,-26),spine=(-14,0,-10),chest=(-12,0,-12),head=(-6,0,26),uarmL=(-60,-20,0),uarmR=(10,34,0),hips_at=(0,.06,-.1),cape1=(-6,0,0)),.3:base})
    c.action('ring',{0:base,.14:B(uarmL=(-150,-10,10),farmL=(-30,0,0),handL=(-20,0,0),head=(-16,0,12)),.24:B(uarmL=(-140,-10,10),farmL=(-20,0,0),handL=(34,0,0),head=(-16,0,12)),.34:B(uarmL=(-150,-10,10),farmL=(-30,0,0),handL=(-24,0,0),head=(-16,0,12)),.56:base})
    c.action('win',{0:base,.4:up_,1.4:{**up_,'cape1':(58,0,6),'cape2':(56,0,-10)},2.4:up_})
    dn=B(hips=(-86,0,0),hips_at=(0,.35,-.78),spine=(-4,0,0),chest=(-4,0,8),neck=(0,0,10),head=(6,0,28),thighL=(-6,0,14),shinL=(24,0,0),thighR=(-22,0,-12),shinR=(46,0,0),uarmL=(-10,-62,0),farmL=(-16,0,0),uarmR=(-6,58,0),farmR=(-12,0,0),weapon=(10,0,-50),cape1=(4,0,0),cape2=(0,0,0),tail1=(-30,0,0),tail2=(-20,0,0),skirtB=(0,0,0),skirtF=(0,0,0))
    c.action('die',{0:base,.25:B(hips=(-22,0,-10),hips_at=(0,.08,-.2),spine=(-14,0,0),chest=(-12,0,0),head=(-20,0,0),thighL=(-60,0,8),shinL=(80,0,0),thighR=(-20,0,-8),shinR=(70,0,0),uarmL=(-60,-40,0),uarmR=(-40,40,0)),.7:dn,1:dn})
    # ---- bow, daggers and wand ----
    # side on, the bow arm straight ahead and the other hand at the cheek (k: 1 drawn, 0 let go), aimed e degrees up
    def aim(e,k,dz=0,b_=58): return B(hips=(0,0,b_*.55),spine=(-e*.12+4,0,b_*.25),chest=(-e*.16,0,b_*.2),neck=(0,0,-b_*.35),head=(-e*.3-2,0,-b_*.6),hips_at=(0,0,-.08+dz),uarmR=(-88-e*.72,0,-b_*.98),farmR=(-4,0,0),weapon=(2,0,0),uarmL=(-74-e*.6,0,-20+58*k),farmL=(-128+34*(1-k),0,0) if k else (-40,0,0),thighL=(-22,0,20),shinL=(26,0,0),thighR=(8,0,-24),shinR=(18,0,0),cape1=(16+20*(1-k),0,-8),cape2=(14+18*(1-k),0,-8),tail2=(14,0,-10),skirtB=(14,0,0))
    c.action('shoot1',{0:aim(0,.35),.09:aim(0,1),.13:aim(0,1,-.01),.17:aim(2,0,.01),.27:aim(1,0),.44:base})
    c.action('shoot2',{0:aim(0,.3,-.05),.09:aim(-4,1,-.12),.13:aim(-4,1,-.13),.17:aim(-2,0,-.1),.27:aim(-1,0,-.1),.44:base})
    c.action('draw',{0:base,.2:aim(-3,.8,-.12),.9:{**aim(-3,1.08,-.17),'cape2':(24,0,4)}})
    c.action('loose',{0:aim(-3,1.05,-.16),.05:aim(0,0,-.12),.2:aim(2,0,-.1),.42:base})
    c.action('skyshot',{0:base,.16:aim(58,1,-.1),.26:aim(60,1.06,-.12),.31:aim(62,0,-.04),.6:aim(58,0,-.04),.8:base})
    # daggers: short, close, always moving; q is which hand leads
    def stab(q,z,fw):
        O=B(hips=(10,0,z),spine=(12,0,z*.4),chest=(6,0,z*.5),head=(-16,0,-z*1.3),hips_at=(0,-.1*fw,-.2),thighL=(-64,0,4) if q>0 else (6,0,10),shinL=(58,0,0) if q>0 else (34,0,0),thighR=(30,0,-8) if q>0 else (-62,0,-4),shinR=(18,0,0) if q>0 else (60,0,0),footR=(20,0,0) if q>0 else (-4,0,0),cape1=(26+20*fw,0,0),cape2=(20+18*fw,0,0),skirtB=(30,0,0),tail2=(30,0,0))
        hit=((-90,0,-z*1.9*q),(-6,0,0)); back=((10,-18*1,-14) if q>0 else (14,14,14),(-96,0,0)); a,b=(hit,back)
        r,l=(a,b) if q>0 else (b,a); O.update({'uarmR':(r[0][0],r[0][1],r[0][2] if q>0 else -r[0][2]),'farmR':r[1],'uarmL':(l[0][0],l[0][1],l[0][2]),'farmL':l[1],'weapon':(84,0,0) if q>0 else (30,0,-10),'handL':(84,0,0) if q<0 else (30,0,0)}); return O
    rd=B(hips=(8,0,0),spine=(12,0,0),chest=(6,0,0),head=(-14,0,0),hips_at=(0,0,-.16),uarmR=(-4,16,-12),farmR=(-92,0,0),uarmL=(-10,-16,12),farmL=(-88,0,0),weapon=(40,0,0),handL=(40,0,0),thighL=(-40,0,10),shinL=(48,0,0),thighR=(16,0,-10),shinR=(34,0,0))
    c.action('stab1',{0:rd,.05:stab(1,26,.6),.09:stab(1,34,1),.15:stab(1,32,1),.28:base}); c.action('stab2',{0:rd,.05:stab(-1,-26,.6),.09:stab(-1,-34,1),.15:stab(-1,-32,1),.28:base})
    xx=lambda o,f:B(hips=(10*f,0,0),spine=(16*f-6,0,0),chest=(12*f-8,0,0),head=(-14*f,0,0),hips_at=(0,-.12*f,-.14-.1*f),uarmR=(-84,0,-78+118*o),uarmL=(-84,0,78-118*o),farmR=(-14,0,0),farmL=(-14,0,0),weapon=(78,0,0),handL=(78,0,0),thighL=(-30-44*f,0,8),shinL=(40+22*f,0,0),thighR=(10+26*f,0,-8),shinR=(26,0,0),cape1=(20+30*f,0,0),cape2=(16+24*f,0,0),skirtB=(20+30*f,0,0))
    c.action('stab3',{0:rd,.07:xx(1.05,0),.12:xx(.5,.8),.17:xx(-.12,1),.27:xx(-.16,1),.44:base})
    fl=lambda z:B(hips=(16,0,z),spine=(14,0,10),chest=(8,0,8),head=(-14,0,6),hips_at=(0,0,-.24),thighL=(-66,0,22),shinL=(84,0,0),thighR=(20,0,-26),shinR=(58,0,0),uarmR=(-78,0,-74),farmR=(-10,0,0),weapon=(80,0,0),uarmL=(-78,0,84),farmL=(-10,0,0),handL=(80,0,0),cape1=(62,0,-20),cape2=(34,0,-26),tail2=(56,0,-20),skirtB=(58,0,0),skirtF=(-50,0,0))
    c.action('flurry',{0:fl(0),.06:fl(90),.12:fl(180),.18:fl(270),.24:fl(360)})
    tk=lambda k:B(hips=(6,0,-34+70*k),spine=(8,0,-10+20*k),chest=(4,0,-10+22*k),head=(-8,0,40-84*k),hips_at=(0,0,-.14),uarmL=(-86,0,86-110*k),farmL=(-70+62*k,0,0),handL=(60,0,0),uarmR=(20,24,-10),farmR=(-50,0,0),thighL=(-40,0,8),shinL=(44,0,0),thighR=(22,0,-12),shinR=(24,0,0),cape1=(30,0,-10*k),cape2=(26,0,-20*k),skirtB=(26,0,0))
    c.action('toss',{0:tk(0),.09:tk(-.12),.17:tk(.8),.26:tk(1.05),.46:base})
    # wand: a flick from the shoulder, and a two-beat conductor's stroke
    wd=lambda arm,yaw,b_,w,l:B(hips=(2,0,b_*.5),spine=(4,0,b_*.4),chest=(2,0,b_*.4),head=(-6,0,-b_*1.1),uarmR=(arm,0,yaw),farmR=(-22,0,0),weapon=(w,0,0),uarmL=(-20-l*20,-26,0),farmL=(-40-l*30,0,0),hips_at=(0,0,-.07),thighL=(-26,0,10),shinL=(30,0,0),thighR=(14,0,-10),shinR=(18,0,0),cape1=(16,0,-b_*.3),cape2=(16,0,-b_*.5),skirtB=(14,0,0))
    c.action('zap1',{0:wd(-128,-40,-26,0,1),.07:wd(-140,-46,-30,-10,1),.14:wd(-84,-14,14,70,0),.24:wd(-80,-10,16,74,0),.44:base})
    c.action('zap2',{0:wd(-70,58,30,40,1),.07:wd(-74,68,34,30,1),.14:wd(-86,-24,-12,72,0),.24:wd(-84,-30,-16,74,0),.44:base})
    c.action('chant',{0:wd(-120,-10,0,10,2),.12:wd(-168,0,0,0,3),.3:{**wd(-170,6,0,0,3),'hips@':(0,0,-.03)},.38:wd(-70,-8,6,76,2),.56:wd(-66,-8,6,78,2),.76:base})
    # sword: standing behind the blade, waiting for the first blow
    gd=B(hips=(4,0,-30),spine=(8,0,-10),chest=(6,0,-8),head=(-6,0,44),hips_at=(0,0,-.2),uarmR=(-62,0,34),farmR=(-74,0,0),weapon=(-26,0,40),uarmL=(-66,0,-24),farmL=(-70,0,0),thighL=(-58,0,18),shinL=(68,0,0),thighR=(18,0,-22),shinR=(50,0,0),cape1=(20,0,0),cape2=(20,0,0),skirtB=(20,0,0))
    c.action('guard',{0:base,.1:gd,1.4:{**gd,'hips@':(0,0,-.22),'cape2':(28,0,6)}})
if __name__=='__main__':
    fresh(); c=build().finish(); anims(c); a=sys.argv[1:]
    if 'prev' in a:
        preview(c,'/tmp/m_a',((0,-3.6,1.3),(2.4,2.6,1.6)),'idle',0); preview(c,'/tmp/m_f',((.35,-1.1,1.72),),'idle',0,(420,420),1.68,70); 
        for n,t in(('run',0),('slash1',.13),('dash',.1),('charge',.5)): preview(c,'/tmp/m_'+n,((-2.4,-3.6,1.8),),n,t,(420,420),.9,48)
    bpy.ops.wm.save_as_mainfile(filepath='/tmp/maren.blend'); export(c,'/tmp/maren.glb')
