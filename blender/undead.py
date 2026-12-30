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
def build(kind):
    reed=kind=='reedback'; wk=kind=='wick'; random.seed(9 if reed else 5); c=Char(kind); w=1.3 if reed else .95; c.warp=tall(1.08 if reed else 1.15,.86 if reed else .8,1.0); skeleton(c,1.0,w,((.2,1.4),(.29,1.14),(.34,.88)),.13)
    SK=hexc(0x6f7768 if reed else 0x74868a); SKD=hexc(0x373c36 if reed else 0x35454d); CL=hexc(0x3f372b if reed else 0x343b45); CLD=hexc(0x1c1814 if reed else 0x171b22)
    if wk: SK=hexc(0x7d6a58); SKD=hexc(0x3a2a24); CL=hexc(0x5a3522); CLD=hexc(0x1d110d)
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
    for k in(1,-1): c.add(*ell((k*.043,-.112,1.692),(.0185,.016,.0125),8,6,(0,k*-16,0)),hexc(0xffb24a) if wk else GLOW,F,sub=0,glow=True); c.add(*ell((k*.116,.0,1.68),(.012,.024,.034),6,5,(0,k*14,0)),skin,F)
    te=[];tb=[]
    for i in range(7): a=(i-3)/3; te.append(boxm((a*.045,-.128+.024*a*a,1.578),(.0125,.012,.026)))
    for i in range(6): a=(i-2.5)/2.5; tb.append(boxm((a*.04,-.122+.024*a*a,1.545),(.0125,.012,.022)))
    c.add(*join(*te),BONE,F,sub=0); c.add(*join(*tb),BONE,['jaw'],sub=0)
    c.add(*loft([((-.088,.0,1.6),(.02,.014)),((-.082,-.045,1.55),(.024,.016)),((-.05,-.1,1.522),(.024,.018)),((0,-.12,1.515),(.024,.02)),((.05,-.1,1.522),(.024,.018)),((.082,-.045,1.55),(.024,.016)),((.088,.0,1.6),(.02,.014))],8,ref=V((0,0,1))),skin,['jaw'])
    c.add(*ell((0,-.055,1.55),(.058,.06,.03),10,6),mix(PIT,FLESH,.4),['jaw'],sub=0)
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
if __name__=='__main__':
    a=sys.argv[1:]; k=a[0]; fresh(); c=build(k).finish(decimate=float(a[1])); anims(c)
    if 'prev' in a:
        T='/tmp/u_'+k; preview(c,T+'_a',((0,-3.6,1.3),(2.4,2.6,1.6)),'idle',0); preview(c,T+'_f',((.3,-1.3,1.72),),'idle',0,(420,420),1.55,60)
        for n,t in(('walk',0),('windup',.4),('hit',.12),('stagger',.1)): preview(c,T+'_'+n,((-2.2,-3.4,1.7),),n,t,(420,420),.9,52)
    export(c,f'/tmp/{k}.glb')
