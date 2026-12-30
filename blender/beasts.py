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
