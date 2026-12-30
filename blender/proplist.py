# ---- shared: chests, bell shrine, gate, small goods
def chest(col,band,trim,k=1,kind=0):
    def base(p):
        w,d,h=1.15*k,.72*k,.5*k
        if kind==2: # cursed: black stone with teeth
            p.bx(0,0,h/2,w,d,h,col); [p.spk((x,-d/2-.02,h-.02),(x,-d/2-.06,h+.05),(x+rn(-.02,.02),-d/2-.03,h+.15),.045,0xd8ccb0) for x in [(-.5+i/9)*w*.92 for i in range(10)]]
        else: boards(p,-w/2,w/2,.04,h,-d/2,(col,mix(H(col),(0,0,0),.35)),.17,.06,False); [boards(q,-d/2,d/2,.04,h,0,(col,mix(H(col),(0,0,0),.3)),.17,.06,False) for a in(-1,1) for q in[p.at(a*w/2,0,0,pi/2)] if not p.M.append(p.M[-1]) and not p.M.pop() and not None] ; p.M=p.M[:1]; p.bx(0,0,h/2-.02,w*.95,d*.93,h*.9,0x20140d)
        for a in(-1,1):
            for b in(-1,1): p.bx(a*w/2,b*d/2,h/2,.12,.12,h+.03,band); p.bx(a*w/2*1.02,b*d/2*1.03,.05,.17,.17,.1,trim)
        p.bx(0,-d/2-.03,h-.03,w,.05,.07,band); p.bx(0,-d/2-.03,.07,w,.05,.07,band); p.bx(0,-d/2-.05,h-.1,.22,.07,.24,trim); p.lat([(.035,0),(.035,.03),(.01,.032)],0,-d/2-.085,h-.1,0x0c0a0a,8,(0,-1,0))
        g={0:0xffc45a,1:0xffd98a,2:0xc070ff}[kind]; p.bx(0,0,h-.015,w*.86,d*.8,.03,g,glow=1,ch=0); [p.rock(rn(-.4,.4)*w*.9,rn(-.3,.3)*d,h+.0,.075,(0xe8b84a,0xd89a30,0xf2d27a)[i%3],.6) for i in range(16)]
    def lid(p): # hinge at the back edge, y=0; lid runs forward
        w,d=1.19*k,.76*k; n=6; pts=[(-d/2+cos(pi*i/n)*d/2*-1*-1,sin(pi*i/n)*.3*k) for i in range(n+1)]
        for i in range(n):
            a,b=pts[i],pts[i+1]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); L=math.hypot(b[0]-a[0],b[1]-a[1]); an=math.atan2(b[1]-a[1],b[0]-a[0]); p.bx(0,m[0],m[1],w,L*1.05,.07,mix(H(col),(0,0,0),rn(0,.35)),an,ch=.015)
            for x in(-w/2+.04,0,w/2-.04): p.bx(x,m[0],m[1]+.0,.11,L*1.12,.11,band,an,ch=.015)
        for x in(-w/2+.03,w/2-.03): p.lat([(.001,-.03),(d/2*.96,-.03),(d/2*.96,.03),(.001,.03)],x,-d/2,0,mix(H(col),(0,0,0),.3),16,(1,0,0))
        p.bx(0,-d-.02,.02,.2,.06,.2,trim)
        if kind==2: [p.spk((x,-d,.0),(x,-d-.03,-.05),(x,-d-.01,-.13),.045,0xd8ccb0) for x in [(-.5+(i+.5)/9)*w*.9 for i in range(9)]]; p.lat([(.16,0),(.13,.06),(.01,.09)],0,-d*.72,.24,0xc070ff,12,(0,-.6,.8),1); p.bx(0,-d*.72-.05,.31,.03,.02,.2,0x120818,-.6,ch=0)
        if kind==1: p.rock(0,-d/2,.33,.09,0x52d0c0,1)
    return base,lid
for nm,a in dict(wood=(0x7a4f2c,0x3a3634,0x8a8078,1,0),bronze=(0x3f4a52,0xb07a38,0xe0b060,1.12,1),curse=(0x2a2233,0x4a4458,0x9a80b0,1.2,2)).items():
    b_,l_=chest(*a); B.setdefault('shared',{})['chest_'+nm]=b_; B['shared']['lid_'+nm]=l_
@prop('shared','shrine')
def _(p):
    st=(0x6a6a70,0x4c4c56); [p.bx(cos(a)*1.15,sin(a)*1.15,.12,.72,.62,.26,mix(H(st[0]),H(st[1]),rn(0,1)),0,0,a+pi/2) for a in [i/10*tau for i in range(10)]]; p.lat([(1.0,.0),(1.0,.36),(.92,.4),(.01,.4)],0,0,0,0x55555e,16)
    for a in(-1,1): p.bx(a*1.0,0,1.7,.28,.28,2.9,0x3a2a20); p.bx(a*1.0,0,.55,.42,.42,.4,st[0]); p.beam((a*1.0,0,2.35),(a*.45,0,3.02),.08,0x3a2a20); p.lantern(a*1.0,-.34,2.0,1.1,0xffb050); p.beam((a*1.0,0,2.35),(a*1.0,-.36,2.3),.035,0x1a1614)
    p.bx(0,0,3.1,2.9,.32,.26,0x3a2a20); 
    for s_ in(-1,1): [p.bx((i-3)*.44,s_*.34,3.42,.42,.86,.07,mix(H(0x4a5a5c),H(0x2f3c42),rn(0,1)),-s_*.55) for i in range(7)]
    p.bx(0,0,3.68,3.2,.14,.14,0x241a14)
@prop('shared','bell')
def _(p): p.bell(0,0,-1.3,.52,0xb57c34); p.lat([(.545,.1),(.56,.14),(.545,.18)],0,0,-1.3,0x7a4a1c,16); p.lat([(.36,.72),(.375,.76),(.35,.8)],0,0,-1.3,0x7a4a1c,16); p.beam((0,0,-.5),(0,0,0),.05,0x2a2422); p.lat([(.01,-.1),(.1,-.04),(.1,.04),(.01,.1)],0,0,-1.34,0x3a2c22,8); p.beam((0,0,-1.3),(0,0,-.8),.03,0x2a2422)
@prop('shared','gatepost')
def _(p):
    for a in(-1,1):
        with p.at(a*2.75,0,0):
            stonewall(p,1.15,3.5,1.15,(0x5e5c66,0x44434e),.5,.62,seed=a+4); p.bx(0,.55,3.62,1.4,1.4,.22,0x3a3942); p.spk((0,.55,3.7),(0,.55,4.1),(0,.55,4.7),.42,0x4a4954,1,4); p.lantern(0,-.22,2.3,1.5,0xff6a30); p.lat([(.3,-.05),(.33,0),(.3,.05)],0,-.04,1.3,0x9a7238,14,(0,1,0))
    with p.at(0,.55,0):
        for i in range(9):
            a0,a1=pi*i/9,pi*(i+1)/9; am=(a0+a1)/2; p.bx(-cos(am)*2.2,0,3.4+sin(am)*1.15,.82,.85,.5,mix(H(0x5e5c66),H(0x3c3b46),rn(0,1)),0,-(pi/2-am)*-1*.62 if 0 else (am-pi/2)*.62,0)
        p.bell(0,-.2,3.05,.42,0x8a5c28)
@prop('shared','gateleaf')
def _(p): # hinge at x=0, runs +x to 2.2
    boards(p,.03,2.17,.08,3.2,0,(0x4a3426,0x33241b),.27,.12); [p.bx(1.08,-.09,z,2.1,.06,.17,0x24242a) for z in(.5,1.65,2.8)]; [p.lat([(.05,0),(.03,.05),(.01,.055)],.2+i*.25,-.11,z,0x55555e,6,(0,-1,0)) for i in range(8) for z in(.5,1.65,2.8)]; p.lat([(.13,-.03),(.18,0),(.13,.03)],1.85,-.15,1.5,0xa87838,12,(0,1,0))
    with p.at(1.1,-.08,2.2): p.lat([(.01,-.02),(.3,-.02),(.3,.02),(.01,.02)],0,0,0,0x6a2020,16,(0,1,0)); p.bell(0,-.06,-.16,.15,0xe0a848)
@prop('shared','crate')
def _(p): crate(p,0,0,0,.85); 
@prop('shared','goods')
def _(p): crate(p,-.5,.1,0,.9,rz=.1); crate(p,.5,.25,0,.75,rz=-.2); crate(p,-.35,.12,.9,.6,(0x6a5236,0x4a3624),.4); barrel(p,.45,-.55,0,.32,.85)
@prop('shared','barrel')
def _(p): barrel(p,0,0,0,.4,1.05)
@prop('shared','barrels')
def _(p): barrel(p,-.45,0,0,.38,1.0); barrel(p,.42,.2,0,.4,1.05); barrel(p,.05,-.75,.36,.34,.95,rx=pi/2,rz=.3)
@prop('shared','lamp')
def _(p): p.lat([(.24,0),(.24,.1),(.12,.2),(.07,.3)],0,0,0,0x2a2a30,8); p.beam((0,0,.2),(0,0,2.5),.06,0x24201e); p.tube([(0,0,2.4),(.05,-.1,2.72),(.12,-.3,2.78),(.15,-.42,2.66)],.035,0x24201e); p.lantern(.15,-.42,2.42,1.4,0xffb457)
@prop('shared','lampblue')
def _(p): p.lat([(.24,0),(.24,.1),(.12,.2),(.07,.3)],0,0,0,0x2a2a34,8); p.beam((0,0,.2),(0,0,2.5),.06,0x24222c); p.tube([(0,0,2.4),(.05,-.1,2.72),(.12,-.3,2.78),(.15,-.42,2.66)],.035,0x24222c); p.lantern(.15,-.42,2.42,1.4,0x7ad8ff)
@prop('shared','brazier')
def _(p): [p.beam((cos(a)*.42,sin(a)*.42,0),(cos(a)*.16,sin(a)*.16,.95),.045,0x26242a) for a in(0.5,2.6,4.7)]; p.lat([(.12,.7),(.4,.92),(.46,1.12),(.38,1.12),(.3,.98),(.01,.94)],0,0,0,0x34303a,12); [p.rock(cos(i)*.2,sin(i)*.2,1.06,.13,0xff7a2a if i%2 else 0x2a1a14) for i in range(6)]; [p.spk((cos(i*2)*.12,sin(i*2)*.12,1.05),(cos(i*2)*.14,sin(i*2)*.1,1.4),(cos(i*2)*.03,0,1.7+.1*i),.16,(0xffa030,0xff6a18,0xffd070)[i%3],.9,5,1) for i in range(4)]
@prop('shared','graves')
def _(p): grave(p,-.6,0,.95,0x5c6068,.1,-.08); grave(p,.45,.25,1.1,0x4c5260,-.12,.05); grave(p,.1,-.6,.7,0x666a70,.3,-.2); [p.rock(rn(-1,1),rn(-.8,.6),.05,rn(.1,.2),0x4a4a50) for _ in range(5)]
@prop('shared','bones')
def _(p): 
    for i in range(3): x,y=rn(-.5,.5),rn(-.4,.4); p.rock(x,y,.15,.17,0xcfc4a8,1); [p.lat([(.045,0),(.01,.01)],x+a*.065,y-.15,.16,0x120e0c,6,(0,-1,.1)) for a in(-1,1)]
    [p.beam((x,y,.06),(x+cos(a)*.45,y+sin(a)*.45,.07),.035,0xc4b898) for x,y,a in [(rn(-.6,.4),rn(-.5,.5),rn(0,6)) for _ in range(6)]]
# ---- Stiltmere: fishing village
ST=(0x5c5046,0x43403e); TEAL=(0x3f6a68,0x2c4a50); RUST=(0x8a4a34,0x5e3430)
@prop('stilt','house1')
def _(p): house(p,4.6,3.4,2.5,ST,(0x46606a,0x2f434e,0x43403e),door=-.2,wins=((-1.5,1),(1.35,1)))
@prop('stilt','house2')
def _(p):
    house(p,5.6,3.6,2.4,(0x6a4a3a,0x4c362e),(0x7a4236,0x54302c,0x4c362e),door=1.1,wins=((-1.9,1),(-.5,1),(2.2,.8)))
    with p.at(-1.3,-1.1,2.1): boards(p,-1,1,.2,1.5,-.6,(0x6a4a3a,0x4c362e)); window(p,0,-.65,.85,.75,.75); [boards(q,-.6,.6,.2,1.5,0,(0x6a4a3a,0x4c362e)) for q in[p]] if 0 else None; p.M.append(p.M[-1]@Matrix.Rotation(pi/2,4,'Z')); roof(p,1.3,2.0,1.5,.95,(0x7a4236,0x54302c,0x4c362e),over=.25); p.M.pop()
@prop('stilt','house3')
def _(p):
    house(p,3.8,3.2,4.2,(0x4e5a5c,0x3a4448),(0x5a5046,0x40382f,0x3a4448),door=.0,wins=((-1.15,.95),(1.15,.95)),hh=1.9); [window(p,x,-1.66,3.4,.6,.75) for x in(-1.0,0,1.0)]; p.bx(0,-1.66,2.55,4.0,.2,.16,0x2a201a); p.bx(0,-2.0,2.3,1.5,.8,.08,0x46606a,.35)
@prop('stilt','boathouse')
def _(p):
    house(p,6.4,4,2.7,TEAL,(0x4a4640,0x34302c,0x2c4a50),door=2.4,wins=((-2.6,.8),),hh=2.1,chim=False); p.bx(-.4,-2.04,1.45,2.6,.1,2.4,0x120e0c); boards(p,-1.75,-.75,.3,2.6,-2.3,(0x5a4a3a,0x3f342a)); p.bx(-.4,-2.1,2.75,3,.2,.2,0x2a201a); [p.beam((x,-2.12,2.6),(x+.1,-2.16,1.6+rn(0,.5)),.02,0x8a7a58) for x in(-.3,0,.4,.7)]
@prop('stilt','boat')
def _(p):
    n=9
    for r in range(4):
        for a in(-1,1): p.tube([(( -1.7+3.4*i/n),a*(.12+.17*r)*max(.05,sin(pi*(i+.4)/(n+.8)))**.6*1.15,.12+.15*r+.45*abs(i/n-.5)**2*2) for i in range(n+1)],[.09]*(n+1),mix(H(0x5a6a62),H(0x3a4642),rn(0,1)),5)
    p.beam((-1.5,0,.1),(1.5,0,.1),.09,0x2a2420); [p.bx(x,0,.5,.22,1.1,.06,0x6a5238) for x in(-.7,.1,.8)]; p.beam((-1.1,-.7,.62),(1.2,.5,.66),.035,0x8a6a44); p.lantern(1.55,0,1.0,1.2,0xffb457)
@prop('stilt','netrack')
def _(p):
    for x in(-1.4,1.4): p.beam((x,-.25,0),(x,.1,2.1),.07,0x4a3a2a); p.beam((x,.45,0),(x,.1,2.1),.07,0x4a3a2a)
    p.beam((-1.7,.1,2.05),(1.7,.1,2.05),.06,0x5a4632)
    for i in range(13): x=-1.35+i*.225; p.tube([(x,.05,2.05),(x+.03,-.02,1.4),(x+.06*sin(i),-.06,.65+.18*sin(i*.9))],.017,0xa89468,4)
    for z in(1.8,1.55,1.3,1.05,.85): p.tube([(-1.35+i*.45,.0-.04*(2-z),z-.05*sin(i*1.4+z)) for i in range(7)],.017,0xa89468,4)
    [p.rock(-1.2+i*.48,-.04,.72+.15*sin(i),.085,0xc0563a) for i in range(6)]
@prop('stilt','fishrack')
def _(p):
    for x in(-1.1,1.1): p.beam((x,0,0),(x,0,1.9),.06,0x4a3a2a)
    for z in(1.85,1.15): 
        p.beam((-1.25,0,z),(1.25,0,z),.045,0x5a4632)
        for i in range(7): x=-.9+i*.3; c=pick(0x8a9aa0,0x6a7c86,0xa09a8a); p.add(ell((x,0,z-.27),(.075,.04,.19),6,6),c); p.spk((x,0,z-.44),(x,0,z-.5),(x,0,z-.56),.09,c,.3,4)
@prop('stilt','stall')
def _(p):
    p.bx(0,0,.85,2.7,1.0,.1,0x6a5038); boards(p,-1.3,1.3,.08,.82,-.45,(0x5a4632,0x43342a)); [p.beam((a*1.3,b*.5,0),(a*1.3,b*.5,2.3 if b<0 else 2.75),.055,0x3a2c22) for a in(-1,1) for b in(-1,1)]
    [p.bx(-1.45+(i+.5)*.29,-.12,2.6,.285,1.65,.05,(0x9a3a32,0xc8b898)[i%2],.32,ch=0) for i in range(10)]; [p.bx(-1.45+(i+.5)*.29,-.92,2.2,.27,.04,.3,(0x9a3a32,0xc8b898)[i%2],ch=0) for i in range(10)]
    for i in range(12): p.rock(rn(-1.1,1.1),rn(-.3,.3),.97,.12,pick(0xb0602c,0x7a8a3a,0x8a9aa0,0xc07a38))
@prop('stilt','well')
def _(p):
    [p.bx(cos(a)*.78,sin(a)*.78,.12+r*.27,.42,.3,.26,mix(H(0x6a6a68),H(0x4a4c50),rn(0,1)),0,0,a+pi/2) for r in range(3) for a in [(i+r*.5)/11*tau for i in range(11)]]; p.lat([(.7,.5),(.01,.5)],0,0,0,0x0c1c24,12); [p.beam((a*.85,0,.3),(a*.85,0,2.1),.08,0x3a2c22) for a in(-1,1)]; p.beam((-.95,0,1.75),(.95,0,1.75),.08,0x4a3a2a); p.beam((.1,0,1.7),(.1,0,1.1),.02,0x9a8a60); p.lat([(.13,0),(.17,.26),(.15,.26),(.12,.03)],.1,0,.85,0x5a4632,9)
    with p.at(0,0,2.05): roof(p,1.9,1.5,0,.7,(0x46606a,0x2f434e,0x43403e),over=.2)
@prop('stilt','edge')
def _(p): # quay edge 2.4 wide: piles, rope
    for x in(-1.2,0): p.beam((x,.15,-1.6),(x+rn(-.03,.03),.15,.75+rn(-.1,.1)),.13,mix(H(0x4a3e34),H(0x33302c),rn(0,1)),n=7); p.lat([(.145,0),(.15,.05),(.145,.1)],x,.15,.45,0x9a8a68,8)
    p.bx(0,.05,-.14,2.42,.26,.24,0x3a322a); p.tube([(-1.2,.12,.5),(-.6,.1,.28),(0,.12,.5),(.6,.1,.28),(1.2,.12,.5)],.032,0x9a8a68,5)
@prop('stilt','tree')
def _(p): tree(p,1.5,.2,0x3a322c,4,seed=4,bend=.6); p.lantern(.4,-.6,1.9,1.1,0xffb457)
# ---- Drowned causeway: sea road and wrecks
SEA=(0x7f97a0,0x5c7684)
@prop('causeway','parapet')
def _(p): stonewall(p,2.4,.85,.5,SEA,.4,.7,cap=0x8ea6ac,seed=5); [p.rock(rn(-1.1,1.1),.1,rn(.05,.3),.1,0x3f7a62,.6) for _ in range(5)]
@prop('causeway','broken')
def _(p): stonewall(p,2.4,1.0,.5,SEA,.36,.6,seed=9,brk=.75); [p.rock(rn(-1.1,1.1),rn(-.3,.1),.08,rn(.13,.24),pick(*SEA)) for _ in range(5)]
@prop('causeway','rocks')
def _(p): [p.rock(x,y,z,r,c,.8) for x,y,z,r,c in((-.6,.4,.2,.8,0x4e6a78),(.55,.5,.15,.65,0x5c7a86),(.1,0,.05,.42,0x46606e),(-1.0,-.1,0,.32,0x5c7a86))]; [p.spk((rn(-.6,.6),.1,.6),(rn(-.7,.7),-.1,.9),(rn(-.8,.8),-.2,1.15),.09,0xd06a5a,.6) for _ in range(5)]
@prop('causeway','coral')
def _(p):
    for i in range(9): a=i/9*tau; c=pick(0xd8705e,0xc0506a,0xe09a5a); b=V((cos(a)*.25,sin(a)*.25,0)); e=V((cos(a)*rn(.4,.75),sin(a)*rn(.4,.75),rn(.6,1.3))); p.tube([b,(b+e)/2+V((0,0,.12)),e],[.1,.075,.05],c,6); p.beam((b+e)/2,(b+e)/2+V((rn(-.3,.3),rn(-.3,.3),.35)),.05,c); 
    p.rock(0,0,.08,.45,0x4e6a78,.5)
@prop('causeway','statue')
def _(p): # drowned toll keeper, worn stone
    c=0x86a0a6; p.bx(0,0,.4,1.3,1.3,.8,0x5c7684); p.bx(0,0,.86,1.05,1.05,.16,0x6f8a94); p.lat([(.55,0),(.5,.5),(.36,1.1),(.38,1.5),(.3,1.75),(.14,1.85)],0,0,.9,c,12); p.add(ell((0,-.04,2.95),(.24,.27,.31),10,8),mix(H(c),(0,0,0),.12)); p.lat([(.34,-.3),(.36,0),(.25,.28),(.02,.42)],0,.05,2.98,c,12); p.tube([(-.36,-.05,2.5),(-.52,-.3,2.15),(-.2,-.5,2.05)],.12,c); p.tube([(.36,-.05,2.5),(.6,-.25,2.2),(.62,-.45,2.5)],.12,c); p.lantern(.62,-.5,2.35,1.7,0x7ad8ff); [p.rock(rn(-.5,.5),-.6,rn(.2,.9),.12,0x3f7a62,.5) for _ in range(6)]
@prop('causeway','arch')
def _(p):
    for a in(-1,1):
        with p.at(a*2.4,0,0): stonewall(p,1.2,3.2,1.2,SEA,.46,.6,seed=a+3)
    for i in range(10 if 1 else 9):
        am=pi*(i+.5)/10
        if i in(6,): continue
        p.bx(-cos(am)*2.35,.6,3.2+sin(am)*1.7,.8,1.1,.62,mix(H(SEA[0]),H(SEA[1]),rn(0,1)),0,am-pi/2)
    [p.rock(rn(-2.8,2.8),rn(-.3,.2),rn(.2,2.6),.16,0x3f7a62,.6) for _ in range(12)]
@prop('causeway','light')
def _(p): # lighthouse
    for r in range(12):
        z=r*.62; q=1.75-.075*r
        for i in range(14): a=(i+r*.5)/14*tau; p.bx(cos(a)*q,sin(a)*q,z+.31,.8*q/1.6,.4,.6,mix(H(0xb8c4c4 if (r//3)%2 else 0x9a4a42),H(0x8aa0a4 if (r//3)%2 else 0x743a38),rn(0,1)),0,0,a+pi/2,ch=.04)
    p.lat([(1.5,0),(1.55,.12),(1.1,.16),(1.0,.2)],0,0,7.4,0x3a464e,16); [p.beam((cos(a)*1.4,sin(a)*1.4,7.5),(cos(a)*1.4,sin(a)*1.4,8.1),.03,0x24303a) for a in [i/12*tau for i in range(12)]]; p.lat([(1.4,0),(1.43,.03),(1.4,.06)],0,0,8.05,0x24303a,16); p.lat([(.62,0),(.62,1.1)],0,0,7.5,0xaef0ff,10,glow=1); [p.beam((cos(a)*.7,sin(a)*.7,7.5),(cos(a)*.7,sin(a)*.7,8.65),.04,0x24303a) for a in [i/8*tau for i in range(8)]]; p.lat([(.95,0),(.5,.45),(.05,.8),(.02,1.1)],0,0,8.6,0x9a4a42,12)
    p.bx(0,-1.72,1.0,1.0,.3,2.0,0x2e241e); p.bx(0,-1.78,2.1,1.4,.3,.24,0x5c7684); [window(p,0,-1.5+.05*k,3.4+k*2,.42,.6,0xffcf80) for k in range(2)]
@prop('causeway','wreck')
def _(p): # broken hull lying over, ribs showing
    n=11
    for r in range(8):
        a=r/7*1.75-.15
        for i in range(n):
            if rn(0,1)<.18 and r>2: continue
            t0,t1=i/n,(i+1)/n; w=lambda t:1.55*max(.05,sin(pi*min(.98,t*.82+.1)))**.55
            q=lambda t:(-4.2+8.4*t,.9-cos(a)*w(t)*1.0*-1*.0-sin(a)*w(t)*.2-.1,sin(a)*w(t)*1.5+.6*(2*t-1)**2+.1) 
            A,b=q(t0),q(t1); y=lambda t:-cos(a)*w(t)*.9+.6; p.beam((A[0],y(t0),A[2]),(b[0],y(t1),b[2]),.17,mix(H(0x5a4a3c),H(0x36302c),rn(0,1)),n=5)
    for i in range(8): x=-3.3+i*.95; p.tube([(x,-.35,.1),(x+.05,-.75,1.1),(x,-.55,2.1),(x-.05,-.1,2.75+.3*sin(i))],[.13,.12,.1,.06],0x2e2824,6)
    p.beam((.3,.8,.6),(1.3,.4,6.0),.17,0x4a3a2e,.09,8); p.beam((-.5,.65,4.6),(2.8,.6,4.0),.08,0x4a3a2e); [p.add(([(-.3+i*.6,.62,4.5-i*.12),(.25+i*.6,.62,4.42-i*.12),(.3+i*.6,.5,2.9-i*.2+rn(-.3,.3)),(-.2+i*.6,.5,2.7-i*.2+rn(-.4,.3))],[(0,1,2,3),(3,2,1,0)]),mix(H(0xa89a80),H(0x6e6a60),rn(0,1))) for i in range(5)]
@prop('causeway','anchor')
def _(p):
    with p.at(0,0,.1,.3,1,0,.35): p.beam((0,0,0),(0,0,2.0),.1,0x3a444a); p.lat([(.2,-.05),(.26,0),(.2,.05)],0,0,2.2,0x3a444a,12,(0,1,0)); p.beam((-.55,0,1.75),(.55,0,1.75),.07,0x3a444a); p.tube([(-.85,0,.6),(-.6,0,.15),(0,0,-.05),(.6,0,.15),(.85,0,.6)],[.07,.11,.14,.11,.07],0x3a444a,8); [p.spk((a*.7,0,.45),(a*.85,0,.7),(a*.8,0,.98),.2,0x2e383e,.4,4) for a in(-1,1)]
    p.rock(.1,.1,0,.6,0x4e6a78,.4)
# ---- Lamp-oil works: foundry
BRK=(0x6a3a30,0x4a2c2a); IRON=0x33323a
@prop('works','wall')
def _(p): stonewall(p,2.4,3.0,.5,BRK,.3,.55,cap=0x3a3438,seed=2); p.bx(-1.1,-.06,1.5,.24,.2,3.0,IRON); p.bx(0,-.05,2.3,2.4,.12,.16,IRON); p.tube([(-1.2,-.2,1.25),(1.2,-.2,1.25)],.12,0x8a5a34,8); [p.lat([(.16,-.05),(.17,0),(.16,.05)],x,-.2,1.25,0x5a3a26,10,(1,0,0)) for x in(-.7,.6)]
@prop('works','wallb')
def _(p):
    stonewall(p,2.4,3.0,.5,BRK,.3,.55,cap=0x3a3438,seed=8); p.bx(0,-.03,1.05,1.3,.2,1.4,IRON); p.bx(0,-.12,1.0,.95,.08,1.05,0xff7a22,glow=1,ch=.02); [p.bx(x,-.18,1.0,.06,.06,1.1,0x1e1c20,ch=0) for x in(-.3,-.1,.1,.3)]; p.bx(0,-.14,1.85,1.5,.2,.16,0x24232a); p.bx(1.1,-.06,1.5,.24,.2,3.0,IRON)
@prop('works','low')
def _(p): [p.beam((x,.1,-.4),(x,.1,.95),.05,IRON) for x in(-1.2,0)]; [p.beam((-1.2,.1,z),(1.2,.1,z),.035,0x44424a) for z in(.5,.9)]; p.bx(0,.12,-.1,2.42,.3,.24,0x3a2e2e); p.bx(-.6,.06,.3,.9,.04,.3,(0xb08a30))
@prop('works','furnace')
def _(p):
    stonewall(p,3.6,2.6,2.2,BRK,.34,.6,seed=4); 
    for r in range(5): q=1.5-.22*r; [p.bx(cos(a)*q,1.1+sin(a)*q*.8,2.75+r*.36,.6,.4,.36,mix(H(BRK[0]),H(BRK[1]),rn(0,1)),0,0,a+pi/2,ch=.03) for a in [(i+r*.5)/12*tau for i in range(12)]]
    p.lat([(.62,0),(.5,2.4),(.62,2.45),(.62,2.65),(.4,2.65)],0,1.1,4.4,0x3a3034,12); p.lat([(.42,0),(.01,.01)],0,1.1,7.02,0xff8a30,10,glow=1)
    for i in range(7): a=pi*(i+.5)/7; p.bx(-cos(a)*.98,-.08,1.25+sin(a)*.75,.42,.3,.34,0x5a4a48,0,a-pi/2)
    p.bx(0,-.02,.95,1.7,.1,1.6,0xff7a22,glow=1,ch=.1); p.bx(0,-.05,.35,1.75,.12,.3,0xffc060,glow=1); [p.bx(x,-.14,.9,.08,.08,1.7,0x1e1c20,ch=0) for x in(-.6,-.2,.2,.6)]; [p.bx(a*1.7,-.1,1.3,.2,.2,2.6,IRON) for a in(-1,1)]; p.bx(0,-.1,2.55,3.7,.22,.2,IRON); p.tube([(1.5,-.1,1.9),(2.1,-.1,1.9),(2.2,-.1,1.6),(2.2,-.1,0)],.14,0x8a5a34,8)
@prop('works','vat')
def _(p):
    p.lat([(1.05,.35),(1.2,.6),(1.22,1.6),(1.3,1.65),(1.3,1.8),(1.12,1.8),(1.1,1.62)],0,0,0,0x4a4048,16); p.lat([(1.12,1.66),(.01,1.67)],0,0,0,0xff9a34,16,glow=1); [p.lat([(1.215,z),(1.25,z+.04),(1.25,z+.12),(1.215,z+.16)],0,0,0,0x8a5a34,16) for z in(.7,1.2)]; [p.bx(cos(a)*1.0,sin(a)*1.0,.22,.25,.25,.46,IRON) for a in(.8,2.3,3.9,5.5)]; [p.spk((cos(a)*1.24,sin(a)*1.24,1.75),(cos(a)*1.29,sin(a)*1.29,1.4),(cos(a)*1.29,sin(a)*1.29,.9),.09,0xffa840,1,5,1) for a in(4.2,5.0)]
@prop('works','pipes')
def _(p): p.tube([(-1.0,0,0),(-1.0,0,1.6),(-.8,0,1.85),(.6,0,1.85),(.85,0,1.6),(.85,0,0)],.17,0x8a5a34,9); p.tube([(-.45,.25,0),(-.45,.25,2.6),(.3,.25,2.6),(.3,.25,3.3)],.12,0x5a5a64,8); [p.lat([(.21,-.05),(.23,0),(.21,.05)],x,0,z,0x5a3a26,10) for x,z in((-1,.5),(.85,.5),(-1,1.3),(.85,1.2))]; p.lat([(.2,-.03),(.26,0),(.2,.03)],-.1,-.3,1.85,0xb03a2a,12,(0,1,0)); p.beam((-.1,-.3,1.85),(-.1,0,1.85),.04,0x2a2a2e); [p.beam((-.1+cos(a)*.22,-.3,1.85+sin(a)*.22),(-.1-cos(a)*.22,-.3,1.85-sin(a)*.22),.02,0xb03a2a) for a in(0,1.57)]
@prop('works','oil')
def _(p): barrel(p,-.42,0,0,.38,1.0,(0x4a4a54,0x34343c),0xa06a30,top=0xffa840); barrel(p,.45,.15,0,.38,1.0,(0x4a4a54,0x34343c),0xa06a30); barrel(p,.0,.1,1.0,.36,.95,(0x6a3a30,0x4a2a26),0xa06a30)
@prop('works','press')
def _(p): # great hammer over an anvil
    [p.bx(a*1.0,0,1.9,.34,.5,3.8,IRON) for a in(-1,1)]; p.bx(0,0,3.75,2.6,.62,.4,0x44424c); p.bx(0,0,2.6,.36,.36,2.0,0x8a8a94); p.bx(0,0,1.75,1.2,.8,.7,0x55525e); p.bx(0,0,.3,1.3,1.0,.6,0x3a3436); p.bx(0,0,.75,1.5,.6,.32,0x5a5a66); p.bx(.1,0,.95,.5,.3,.12,0xffa040,glow=1); [p.lat([(.45,-.06),(.5,0),(.45,.06)],a*1.22,0,3.0,0xa06a30,14,(1,0,0)) for a in(-1,1)]
@prop('works','cart')
def _(p): p.bx(0,0,.75,1.5,.95,.65,0x4a3a3a); p.bx(0,0,1.1,1.6,1.05,.1,IRON); [p.lat([(.01,-.05),(.3,-.05),(.3,.05),(.01,.05)],a*.5,b*.5,.3,0x24232a,12,(0,1,0)) for a in(-1,1) for b in(-1,1)]; [p.rock(rn(-.55,.55),rn(-.3,.3),1.15,rn(.15,.24),pick(0x2a2426,0x3a3032,0xc05a24)) for _ in range(9)]
# ---- Whispering reeds: farm
HAY=(0xc09a4a,0x94702e)
@prop('reeds','farmhouse')
def _(p): house(p,5.2,3.6,2.4,(0x9a8a6c,0x7a6a50),(0xb08a44,0x86642c,0x7a6a50),'thatch',door=.9,wins=((-1.5,1.1),(2.0,.8)),hh=2.0)
@prop('reeds','barn')
def _(p):
    house(p,6.6,4.4,3.0,(0x7a3226,0x54241f),(0x8a6a3c,0x604826,0x54241f),'thatch',door=2.6,wins=(),hh=2.4,chim=False); p.bx(-.5,-2.23,1.6,2.6,.1,2.5,0x140e0a); [boards(p,a-.62,a+.62,.3,2.85,-2.34,(0x8a3a2a,0x5a2620)) or p.beam((a-.6,-2.4,.4),(a+.6,-2.4,2.75),.06,0xc8b898) or p.beam((a+.6,-2.4,.4),(a-.6,-2.4,2.75),.06,0xc8b898) for a in(-2.35,1.35)]; [p.rock(-.5+rn(-.9,.9),-2.4,.4+rn(0,.3),.35,pick(*HAY)) for _ in range(7)]
@prop('reeds','mill')
def _(p):
    for r in range(11):
        q=2.0-.095*r
        for i in range(12): a=(i+.5*(r%2))/12*tau; p.bx(cos(a)*q,sin(a)*q,.3+r*.58,1.06*q/2,.4,.57,mix(H(0xa89a80 if r>2 else 0x6a645c),H(0x86785e if r>2 else 0x4e4a48),rn(0,1)),0,0,a+pi/2,ch=.03)
    for i in range(6): 
        q=1.35*(1-i/6.6); [p.bx(cos(a)*q,sin(a)*q,6.6+i*.34,.75*q+.12,.16,.5,mix(H(0x86642c),H(0x5e4420),rn(0,1)),.55*0,0,a+pi/2,ch=.02) for a in [j/12*tau for j in range(12)]]
    p.beam((0,-.5,6.7),(0,-1.75,6.75),.16,0x2e2218); p.bx(0,-2.0,1.15,1.05,.24,2.1,0x3a2618); window(p,0,-1.75,3.4,.6,.8); window(p,0,-1.5,5.2,.45,.6)
@prop('reeds','sails')
def _(p):
    p.lat([(.01,-.18),(.24,-.16),(.24,.1),(.01,.12)],0,0,0,0x3a2a1c,10,(0,1,0))
    for k in range(4):
        a=k*pi/2+.4; u=V((cos(a),0,sin(a))); w=V((-sin(a),0,cos(a))); p.beam(V((0,0,0)),u*4.1,.085,0x4a3624,.05); [p.beam(u*(1+i*.42),u*(1+i*.42)+w*.85,.03,0x5a4630) for i in range(8)]; p.beam(u*1+w*.85,u*3.95+w*.85,.03,0x5a4630)
        for i in range(7):
            if rn(0,1)<.2: continue
            q=[u*(1+i*.42)+V((0,.04,0)),u*(1.4+i*.42)+V((0,.04,0)),u*(1.4+i*.42)+w*.8+V((0,.04,0)),u*(1+i*.42)+w*.8+V((0,.04,0))]; p.add((q,[(0,1,2,3),(3,2,1,0)]),mix(H(0xb8a884),H(0x7e7058),rn(0,1)))
@prop('reeds','fence')
def _(p): [p.beam((x,.1,-.1),(x+rn(-.05,.05),.1,1.15+rn(-.1,.1)),.08,0x5a4430,.06) for x in(-1.2,0)]; [p.beam((-1.25,.05,z+rn(-.06,.06)),(1.25,.05,z+rn(-.06,.06)),.05,0x6a5238) for z in(.45,.9)]
@prop('reeds','hay')
def _(p):
    for k in range(5): q=1.05*(1-k*.17); [p.rock(cos(a)*q*.7,sin(a)*q*.7,.25+k*.38,.42*(1-k*.1),pick(*HAY,0xb08c40),.7) for a in [(i+.5*k)/7*tau for i in range(7)]]
    p.beam((.1,0,1.6),(.15,0,2.6),.04,0x5a4430); p.beam((.9,-.8,0),(.5,-.5,1.5),.035,0x6a5238); [p.spk((.5+x,-.5,1.45),(.47+x,-.48,1.62),(.45+x,-.46,1.8),.03,0x8a8a90) for x in(-.1,0,.1)]
@prop('reeds','bale')
def _(p): p.lat([(.01,-.55),(.62,-.55),(.66,-.4),(.66,.4),(.62,.55),(.01,.55)],0,0,.64,0xb08c40,14,(1,0,0)); [p.lat([(.665,x-.03),(.685,x),(.665,x+.03)],0,0,.64,0x6a4e28,14,(1,0,0)) for x in(-.3,.3)]; [p.lat([(q,.0),(q+.04,.015),(q+.08,0)],-.55,0,.64,0x7a5c2c,12,(-1,0,0)) for q in(.12,.3,.46)]
@prop('reeds','cart')
def _(p): p.bx(0,0,.9,2.2,1.1,.12,0x5a4430); [boards(p,-1.1,1.1,.95,1.4,b*.55,(0x6a5238,0x4a3826),.22,.05,False) for b in(-1,1)]; [p.lat([(.5,-.05),(.58,-.05),(.58,.05),(.5,.05)],-.2,b*.7,.58,0x3a2a1c,14,(0,1,0)) for b in(-1,1)]; [p.beam((-.2,b*.7,.58),(-.2+cos(a)*.52,b*.7,.58+sin(a)*.52),.035,0x4a3624) for b in(-1,1) for a in [i/8*tau for i in range(8)]]; [p.beam((1.0,b*.4,.9),(2.4,b*.35,.35),.05,0x5a4430) for b in(-1,1)]; [p.rock(rn(-.8,.8),rn(-.35,.35),1.25+rn(0,.25),.32,pick(0xd0702a,0xb8581e,0xc09a4a),.8) for _ in range(9)]
@prop('reeds','pumpkins')
def _(p): 
    for x,y,r in((-.45,0,.4),(.35,.2,.48),(.1,-.45,.28),(.85,-.3,.22)): [p.add(ell((x+cos(a)*r*.42,y+sin(a)*r*.42,r*.72),(r*.55,r*.55,r*.74),7,6),mix(H(0xd0702a),H(0xa04a18),rn(0,1))) for a in [i/7*tau for i in range(7)]]; p.beam((x,y,r*1.35),(x+.04,y,r*1.7),.04,0x4a5a2a)
@prop('reeds','tree')
def _(p): tree(p,1.6,.24,0x3e3026,4,(0xc86a28,0xa84a22,0xd89038),seed=6,lf=1.0)
@prop('reeds','deadtree')
def _(p): tree(p,1.7,.26,0x3a2e26,5,seed=9,bend=.6)
# ---- Sunken chapel: dungeon
CH=(0x6e668e,0x4e4870)
@prop('chapel','wall')
def _(p):
    stonewall(p,2.4,3.3,.6,CH,.46,.85,cap=0x84799e,seed=2); p.bx(-1.1,-.1,1.7,.34,.34,3.4,0x827a9c); p.bx(-1.1,-.12,.2,.5,.5,.4,0x5c5680); p.bx(-1.1,-.12,3.3,.5,.5,.26,0x928ab0)
@prop('chapel','niche')
def _(p):
    stonewall(p,2.4,3.3,.6,CH,.46,.85,cap=0x84799e,seed=5); p.bx(0,-.02,1.3,1.1,.12,1.5,0x18142a); [p.bx(-cos(a)*.66,-.06,2.05+sin(a)*.5,.3,.22,.24,0x928ab0,0,a-pi/2) for a in [pi*(i+.5)/6 for i in range(6)]]; [p.bx(a*.66,-.06,1.3,.2,.22,1.6,0x827a9c) for a in(-1,1)]; p.bx(0,-.14,.55,1.5,.36,.16,0x928ab0)
    for r in range(3): [p.rock(-.36+i*.24+(r%2)*.1,-.12,.74+r*.24,.125,0xcabfae,1) or [p.lat([(.03,0),(.01,.005)],-.36+i*.24+(r%2)*.1+b*.045,-.235,.74+r*.24,0x0c0a14,5,(0,-1,0)) for b in(-1,1)] for i in range(4-(r%2))]
    [p.candle(x,-.25,.62,h,.05,0xffc870) for x,h in((-.6,.2),(.6,.28),(.48,.14))]
@prop('chapel','glass')
def _(p):
    stonewall(p,2.4,1.0,.6,CH,.46,.85,seed=4); [p.bx(a*1.0,.3,2.3,.45,.6,2.7,mix(H(CH[0]),H(CH[1]),.3+.3*a)) for a in(-1,1)]; p.bx(0,.3,3.6,2.4,.66,.5,0x84799e)
    cs=(0xff7ab8,0x9a7aff,0x6ad0ff,0xffd080,0xc070ff)
    for i in range(4):
        for j in range(6): p.bx(-.58+i*.39,.1,1.2+j*.38,.36,.05,.35,cs[(i*2+j*3)%5],glow=1,ch=0,jit=.3)
    [p.bx(-.775+i*.39,.06,2.2,.05,.1,2.4,0x1c1828,ch=0) for i in range(5)]; [p.bx(0,.06,1.0+j*.38,1.6,.1,.04,0x1c1828,ch=0) for j in range(8)]
@prop('chapel','low')
def _(p): stonewall(p,2.4,.7,.5,CH,.35,.8,seed=6,brk=.35); [p.rock(rn(-1.1,1.1),rn(-.25,0),.08,rn(.1,.2),pick(*CH)) for _ in range(4)]
@prop('chapel','pillar')
def _(p): p.bx(0,0,.18,1.1,1.1,.36,0x5c5680); p.lat([(.46,.36),(.5,.46),(.38,.58),(.36,3.0),(.42,3.1),(.52,3.3),(.52,3.5)],0,0,0,0x827a9c,10); p.bx(0,0,3.6,1.15,1.15,.24,0x928ab0); [p.beam((cos(a)*.37,sin(a)*.37,.6),(cos(a)*.35,sin(a)*.35,3.0),.05,0x6e668e) for a in [i/10*tau for i in range(10)]]; [p.candle(cos(a)*.5,sin(a)*.5,.36,rn(.12,.3),.05) for a in(4.0,4.6,5.3)]
@prop('chapel','stump')
def _(p): p.bx(0,0,.18,1.1,1.1,.36,0x5c5680); p.lat([(.46,.36),(.5,.46),(.38,.58),(.36,1.2),(.2,1.45),(.01,1.3)],0,0,0,0x827a9c,10); p.lat([(.36,-.6),(.36,.6),(.01,.6)],1.0,-.2,.34,0x827a9c,10,(.9,.4,0)); p.lat([(.36,-.6),(.01,-.6)],1.0,-.2,.34,0x827a9c,10,(.9,.4,0))
@prop('chapel','tomb')
def _(p): p.bx(0,0,.12,2.3,1.25,.24,0x5c5680); p.bx(0,0,.5,2.05,1.0,.6,0x6e668e); p.bx(.05,0,.88,2.2,1.15,.18,0x928ab0,0,0,.05); [p.bx(-.75+i*.5,-.52,.5,.34,.06,.42,0x4e4870) for i in range(4)]; p.add(ell((-.6,0,1.0),(.17,.16,.14)),0xa8a0c0); p.add(ell((.15,0,1.0),(.62,.24,.13)),0xa8a0c0); p.beam((-.35,0,1.13),(.75,0,1.13),.035,0xc4bcd8); [p.candle(x,-.4,.97,.16,.05) for x in(-.95,.98)]
@prop('chapel','coffins')
def _(p):
    for x,a,c in((-.45,.15,0x4a3630),(.5,-.1,0x3c2e34)):
        with p.at(x,0,.05,a,1,-.32): v=[(-.24,0,0),(-.4,0,1.35),(-.25,0,2.0),(.25,0,2.0),(.4,0,1.35),(.24,0,0)]; p.add(([(X,-.17,Z) for X,_,Z in v]+[(X,.17,Z) for X,_,Z in v],[(0,1,2,3,4,5),(11,10,9,8,7,6)]+[(i,i+6,(i+1)%6+6,(i+1)%6) for i in range(6)]),c); [p.bx(0,-.19,z,.6 if z<1.6 else .5,.04,.07,0x8a7a50) for z in(.35,1.1,1.75)]; p.bell(0,-.2,1.25,.12,0xb08a4a)
@prop('chapel','mourner')
def _(p): c=0x8a82a8; p.bx(0,0,.45,1.0,1.0,.9,0x5c5680); p.lat([(.5,0),(.44,.5),(.3,1.0),(.33,1.4),(.2,1.65)],0,0,.9,c,12); p.lat([(.3,-.28),(.33,0),(.23,.28),(.02,.4)],0,-.05,2.72,c,12,(0,-.35,1)); p.add(ell((0,-.27,2.6),(.17,.12,.2)),0x18142a); [p.tube([(a*.33,0,2.25),(a*.42,-.3,1.95),(a*.06,-.45,2.1)],.1,c) for a in(-1,1)]; [p.spk((a*.25,.2,2.2),(a*.9,.4,2.9),(a*1.2,.45,1.9),.4,0x746c94,.2,4) for a in(-1,1)]
@prop('chapel','candles')
def _(p): [p.candle(rn(-.6,.6),rn(-.4,.4),0,rn(.12,.5),rn(.05,.09)) for _ in range(12)]; p.lat([(.8,0),(.7,.03),(.01,.04)],0,0,0,0xb8a888,10)
@prop('chapel','pew')
def _(p): p.bx(0,0,.45,2.0,.5,.09,0x4a3430); p.bx(0,.25,.85,2.0,.08,.75,0x54403a,-.12); [p.bx(a*.95,.05,.5,.1,.6,1.0,0x3a2826) for a in(-1,1)]
@prop('chapel','tree')
def _(p): tree(p,1.6,.25,0x3a3248,4,(0xd87ab0,0xb8609a,0xe89ac4),seed=3,lf=.95)
# ---- Bellfounder's Crag: frozen mountain
CR=(0x5e6a7a,0x434e5e)
@prop('crag','cliff')
def _(p): cliff(p,2.4,4.6,2,CR,seed=1)
@prop('crag','cliffb')
def _(p): cliff(p,2.4,5.6,2,CR,seed=6,ice=5)
@prop('crag','cliffc')
def _(p): cliff(p,2.4,3.9,2,CR,seed=11)
@prop('crag','low')
def _(p): [p.rock(x,y,.05,r,pick(*CR),.7) or p.rock(x,y,r*.42,r*.72,0xdfe8f4,.4) for x,y,r in((-.85,.25,.5),(-.1,.35,.42),(.75,.2,.52))]
@prop('crag','pine')
def _(p): pine(p,1.0)
@prop('crag','pinebig')
def _(p): pine(p,1.45)
@prop('crag','boulder')
def _(p): p.rock(0,0,.55,1.05,CR[0],.8); p.rock(0,.05,1.05,.75,0xdfe8f4,.35); p.rock(.95,-.4,.2,.42,CR[1]); p.rock(-.8,-.55,.1,.3,CR[1])
@prop('crag','ice')
def _(p): [p.spk((x,y,-.1),(x*1.2,y*1.2,h*.5),(x*1.5,y*1.4,h),w,c,.8,5,g) for x,y,h,w,c,g in((0,.1,2.3,.42,0x8accf0,1),(-.45,0,1.5,.3,0x6ab0dc,0),(.5,-.1,1.7,.32,0x7cc0e8,0),(.2,-.4,1.0,.22,0x9adcfa,1),(-.3,-.4,.8,.2,0x6ab0dc,0))]; p.rock(0,0,0,.7,0xdfe8f4,.3)
@prop('crag','mine')
def _(p):
    with p.at(-2.6,.1): cliff(p,2.6,4.6,2,CR,seed=21)
    with p.at(2.6,.1): cliff(p,2.6,4.9,2,CR,seed=22)
    with p.at(0,.4,2.7): cliff(p,3.2,3.0,2,CR,seed=23)
    p.bx(0,.35,1.35,2.7,.2,2.9,0x0a0c12); [p.beam((a*1.35,-.1,0),(a*1.15,-.1,2.7),.2,0x4a3a2c,n=7) for a in(-1,1)]; p.bx(0,-.1,2.8,3.4,.42,.38,0x54422f); p.bx(0,-.12,3.03,3.5,.5,.12,0xdfe8f4); p.lantern(0,-.3,2.3,1.5,0xffa840); [p.beam((a*.4,-1.4,.03),(a*.4,.3,.03),.04,0x3a3a42) for a in(-1,1)]; [p.bx(0,-1.3+i*.4,.01,1.2,.16,.06,0x4a3a2c) for i in range(4)]
@prop('crag','hammer')
def _(p): # the great founding hammer, stuck in the ground
    with p.at(0,0,0,.2,1,0,.22): p.beam((0,0,0),(0,0,4.2),.2,0x4a3a2c,.17,8); [p.lat([(.21,0),(.24,.05),(.21,.1)],0,0,z,0xa87838,10) for z in(.8,1.4,2.0,2.6)]; p.bx(0,0,4.2,2.3,1.15,1.15,0x4c5462); [p.bx(a*1.0,0,4.2,.34,1.3,1.3,0x6a7484) for a in(-1,1)]; p.bx(0,-.6,4.2,.6,.06,.6,0xffa040,glow=1,ry=pi/4); p.bx(0,0,4.82,2.1,1.0,.16,0xdfe8f4)
    [p.rock(cos(a)*.75,sin(a)*.65,.05,.35,pick(*CR)) for a in [i/7*tau for i in range(7)]]
@prop('crag','bigbell')
def _(p): p.bell(0,0,0,1.55,0x7a5a34); [p.lat([(r,z),(r+.04,z+.05),(r,z+.1)],0,0,0,0xa87838,18) for r,z in((1.58,.25),(1.08,1.0))]; p.rock(.3,.2,2.2,.75,0xdfe8f4,.3); p.spk((.9,-1.25,.05),(.7,-1.22,.7),(.95,-1.0,1.5),.09,0x120d0a,.3,4); [p.rock(cos(a)*1.6,sin(a)*1.5,.02,.32,0xdfe8f4,.4) for a in [i/9*tau for i in range(9)]]
@prop('crag','scaffold')
def _(p): [p.beam((a*1.3,b*.5,0),(a*1.3,b*.5,3.6),.07,0x54422f) for a in(-1,1) for b in(-1,1)]; [boards(p,-1.5,1.5,z,z+.08,0,(0x6a5238,0x4a3a2a),.3,1.2,False) for z in(1.6,3.0)]; p.beam((-1.3,-.5,.1),(1.3,-.5,1.6),.05,0x54422f); p.beam((1.3,-.5,1.7),(-1.3,-.5,3.0),.05,0x54422f); p.beam((.9,0,3.0),(.9,0,4.4),.08,0x54422f); p.beam((.9,0,4.3),(2.3,-.3,4.6),.07,0x54422f); p.beam((2.3,-.3,4.6),(2.3,-.3,2.4),.02,0x9a8a68); p.bx(2.3,-.3,2.1,.6,.6,.55,0x5e6a7a); p.bx(0,0,3.1,2.8,1.0,.08,0xdfe8f4)
@prop('crag','tent')
def _(p):
    for a in(-1,1):
        for i in range(6): y=-1.1+i*.4; p.add(([(0,y,1.75),(0,y+.42,1.75-.02),(a*1.35,y+.42,0),(a*1.4,y,0)],[(0,1,2,3),(3,2,1,0)]),mix(H(0x7a5a44),H(0x56443c),rn(0,1)))
    p.add(([(-1.3,1.25,0),(1.3,1.25,0),(0,1.25,1.72)],[(0,1,2),(2,1,0)]),0x3a2e2a); p.beam((0,-1.2,0),(0,-1.2,1.95),.045,0x3a2c22); p.beam((0,-1.2,1.78),(0,1.3,1.78),.05,0x3a2c22); p.rock(.3,.1,1.65,.5,0xdfe8f4,.25)
# ---- Toll House: walled courtyard for the Long Night
TW=(0x5c5a68,0x403f4c)
@prop('tower','wall')
def _(p): stonewall(p,2.4,2.6,.8,TW,.46,.85,seed=3); [p.bx(x,.4,2.95,.7,.85,.7,mix(H(TW[0]),H(TW[1]),rn(0,1))) for x in(-.8,.4)]; p.rock(.4,.3,3.3,.35,0xdfe8f4,.3)
@prop('tower','wallb')
def _(p): stonewall(p,2.4,2.6,.8,TW,.46,.85,seed=7); [p.bx(x,.4,2.95,.7,.85,.7,mix(H(TW[0]),H(TW[1]),rn(0,1))) for x in(-.8,.4)]; [p.add(([(-.45+i*.3,-.06,2.35),(-.15+i*.3,-.06,2.35),(-.15+i*.3,-.09,.75+(i%2)*.25),(-.45+i*.3,-.08,.75+((i+1)%2)*.25)],[(0,1,2,3),(3,2,1,0)]),0x7a2028) for i in range(3)]; p.bx(0,-.08,2.4,1.15,.08,.08,0x2a2018); p.bell(0,-.12,1.45,.2,0xd8a040)
@prop('tower','low')
def _(p): stonewall(p,2.4,.75,.6,TW,.38,.8,cap=0x6e6c7a,seed=9); p.rock(.2,.3,.92,.6,0xdfe8f4,.18)
@prop('tower','tollhouse')
def _(p):
    with p.at(0,.0,0): stonewall(p,6.4,5.2,3.4,TW,.5,.95,seed=12)
    for x in(-3.2,3.2):
        for r in range(15): [p.bx(x+cos(a)*1.15,.6+sin(a)*1.15,.25+r*.5,.72,.36,.48,mix(H(TW[0]),H(TW[1]),rn(0,1)),0,0,a+pi/2,ch=.04) for a in [(i+.5*(r%2))/10*tau for i in range(10)]]
        p.lat([(1.6,0),(1.0,1.2),(.3,2.4),(.02,3.0)],x,.6,7.5,0x33404e,12); window(p,x,-.62,5.2,.45,.8)
    with p.at(0,1.7,0): roof(p,6.0,3.4,5.2,2.2,(0x3f4e5c,0x2a3642,0x33404e))
    p.bx(0,-.08,1.5,2.3,.2,3.0,0x2e2018); boards(p,-1.1,1.1,.05,2.9,-.2,(0x4a3426,0x33241b),.3); [p.bx(0,-.28,z,2.2,.06,.16,0x24242a) for z in(.6,1.5,2.4)]; [p.bx(-cos(a)*1.45,-.12,2.7+sin(a)*1.0,.5,.4,.4,0x6e6c7a,0,a-pi/2) for a in [pi*(i+.5)/7 for i in range(7)]]; [window(p,x,-.05,4.4,.6,.8) for x in(-1.6,0,1.6)]; [p.lantern(a*1.75,-.3,2.0,1.5,0xffa840) for a in(-1,1)]
# ---- The Pale: salt desert
SA=(0xf2e6da,0xd8bcaa); SR=(0xc89478,0x94644c); BN=(0xe0d2b4,0xb8a27e)
def crys(p,L,g=0): [p.spk((x,y,-.1),(x+(h*lx)*.5,y+(h*ly)*.5,h*.5),(x+h*lx,y+h*ly,h),w,c,.85,4,gl) for x,y,h,w,lx,ly,c,gl in L]
@prop('pale','cliff')
def _(p): cliff(p,2.4,4.4,2,SR,snow=0xf8eee4,seed=31)
@prop('pale','cliffb')
def _(p): cliff(p,2.4,5.4,2,SR,snow=0xf8eee4,seed=36); crys(p,[(-.7,-.1,1.5,.26,-.2,-.25,0x7adcd4,1),(-.4,-.2,1.0,.2,.1,-.3,0xf4ece2,0),(.8,-.15,1.2,.24,.2,-.2,0xf4ece2,0)])
@prop('pale','cliffc')
def _(p): cliff(p,2.4,3.6,2,SR,snow=0xf8eee4,seed=41)
@prop('pale','low')
def _(p): [p.rock(x,y,.05,r,pick(*SR),.6) or p.rock(x,y,r*.32,r*.8,0xf8eee4,.4) for x,y,r in((-.85,.25,.46),(-.1,.35,.38),(.75,.2,.5))]; crys(p,[(.2,.1,.7,.14,.1,-.2,0xf4ece2,0),(-.5,.1,.55,.12,-.3,-.1,0xe8c8bc,0)])
@prop('pale','spire')
def _(p): # wind-carved pillar of salt
    for i in range(9): z=i*.46; r=.72-.05*i+.16*sin(i*1.9); p.rock(.12*sin(i*.8),.05*cos(i),z+.2,max(.26,r),(SA[0],0xe8c4b4,SA[1])[i%3],.62)
    p.rock(.2,0,4.35,.62,0xf8f0e8,.5); [p.rock(cos(a)*.85,sin(a)*.8,.02,rn(.2,.34),pick(*SA),.6) for a in(0.4,1.9,3.3,5.1)]
@prop('pale','crystal')
def _(p): crys(p,[(0,.05,2.2,.36,.05,.02,0x6ae0d6,1),(-.4,0,1.5,.28,-.25,0,0xf6eee6,0),(.45,-.05,1.7,.3,.22,-.05,0xf6e4dc,0),(.15,-.4,1.0,.22,.1,-.35,0x8aeee4,1),(-.3,-.4,.8,.2,-.2,-.3,0xf6eee6,0),(.7,.3,.9,.2,.4,.2,0xf0d4c8,0)]); p.rock(0,0,0,.7,0xf6eee6,.3)
@prop('pale','ribs')
def _(p): # something enormous died here; you can walk under it
    for i in range(6):
        y=-3.4+i*1.36; h=3.5-.28*abs(i-2.2); w=2.75-.2*abs(i-2)
        for a in(-1,1):
            if (i,a) in((4,1),): p.tube([(a*w,y,-.3),(a*w*1.08,y,h*.35),(a*w*.98,y+.1,h*.55)],[.24,.21,.1],BN[0],7); continue
            p.tube([(a*w*.96,y,-.3),(a*w*1.12,y,h*.35),(a*w*.86,y+.05,h*.75),(a*.45,y+.1,h),(a*.2,y+.1,h+.02)],[.24,.23,.18,.13,.1],mix(H(BN[0]),H(BN[1]),rn(0,.7)),7)
        p.bx(0,y+.1,h+.08,.5,.86,.42,mix(H(BN[0]),H(BN[1]),rn(0,.6)),rx=(i-2.2)*.08,ch=.12); p.spk((0,y+.1,h+.2),(0,y+.2,h+.55),(0,y+.34,h+.95),.16,BN[1],.5,5)
@prop('pale','skull')
def _(p): # the head it belonged to
    p.add(ell((0,.55,1.15),(1.05,1.15,1.0),14,10),lambda q:mix(H(BN[0]),H(BN[1]),.5+.5*sin(q.x*7+q.z*9))); p.add(loft([((0,-.1,.95),(.85,.62)),((0,-.9,.72),(.62,.46)),((0,-1.7,.52),(.46,.34)),((0,-2.1,.42),(.2,.16))],12,ref=V((0,0,1))),lambda q:mix(H(BN[0]),H(BN[1]),.5+.5*sin(q.x*9+q.y*6)))
    for a in(-1,1): p.add(ell((a*.62,-.32,1.28),(.3,.2,.27),10,7),0x1a100c); p.rock(a*.62,-.42,1.28,.11,0x5ae8dc); p.add(ell((a*.17,-2.0,.62),(.07,.1,.09),7,5),0x1a100c); p.tube([(a*.75,.5,1.75),(a*1.45,.55,2.3),(a*1.9,.1,2.7),(a*1.95,-.5,2.75)],[.24,.2,.13,.03],0xa08a66,7); [p.spk((a*(.52-.045*i),-.9-i*.27,.46),(a*(.55-.045*i),-.93-i*.27,.2),(a*(.52-.045*i),-.9-i*.27,-.08),.12,BN[0],.8,5) for i in range(5)]
    p.rock(.8,1.2,.1,.8,0xf0dcc8,.35); p.rock(-.9,.9,.05,.9,0xf0dcc8,.3)
@prop('pale','wagon')
def _(p): # caravan wagon, half sunk
    with p.at(0,0,-.12,0,1,.0,.07):
        boards(p,-1.7,1.7,.62,1.2,-.72,(0x8a5a3a,0x5e3a28),.4); boards(p,-1.7,1.7,.62,1.2,.72,(0x8a5a3a,0x5e3a28),.4); p.bx(0,0,.66,3.4,1.44,.1,0x4a3022); [p.bx(a*1.72,0,.95,.08,1.44,.62,0x5e3a28) for a in(-1,1)]
        for a in(-1,1):
            for b in(-1,1): p.lat([(.06,-.07),(.13,-.06),(.13,.06),(.06,.07)],a*1.15,b*.92,.5,0x3a2a22,8,(0,1,0)); p.lat([(.46,-.05),(.54,-.05),(.54,.05),(.46,.05),(.46,-.05)],a*1.15,b*.92,.5,0x3a2a22,16,(0,1,0)); [p.beam((a*1.15,b*.92,.5),(a*1.15+cos(t)*.48,b*.92,.5+sin(t)*.48),.03,0x5e3a28,n=5) for t in[i/8*tau for i in range(8)]]
        for i in range(8): # torn canvas over hoops
            x=-1.6+i*.42; Q=[(cos(pi*j/8)*.86,.9+sin(pi*j/8)*1.25) for j in range(9)]; c=(0xb04a30,0xe8d0a8)[i%2]
            if i in(5,): p.tube([(x,y,z+.3) for y,z in Q],.035,0x3a2a22,5); continue
            v=[(x-.21,y*1.02,z+.34+.04*sin(j)) for j,(y,z) in enumerate(Q)]+[(x+.21,y*1.02,z+.34+.04*sin(j+1)) for j,(y,z) in enumerate(Q)]; p.add((v,[(j,j+1,j+10,j+9) for j in range(8)]+[(j+9,j+10,j+1,j) for j in range(8)]),c)
        p.lantern(-1.85,-.4,1.5,1.1,0xffb050); barrel(p,2.2,.3,.05,.3,.8); p.beam((1.7,-.3,.6),(3.0,-.5,.25),.05,0x5e3a28); p.beam((1.7,.3,.6),(3.0,.1,.25),.05,0x5e3a28)
    p.rock(-1.3,1.0,.0,.9,0xf0dcc8,.3); p.rock(1.2,-1.0,-.05,.6,0xf0dcc8,.3)
@prop('pale','tentp')
def _(p): # nomad tent in faded stripes
    n=16
    for i in range(n):
        a,b=i/n*tau,(i+1)/n*tau
        if i in(11,12): continue
        c=(0xa8402c,0xe6cfa8,0x2f6a70,0xe6cfa8)[i%4]; w=lambda t,r,z:(cos(t)*r,sin(t)*r*.9,z); L=[(1.95,0),(1.85,1.15),(1.0,1.95),(.12,2.9)]
        for (r0,z0),(r1,z1) in zip(L,L[1:]): p.add(([w(a,r0,z0),w(b,r0,z0),w(b,r1,z1),w(a,r1,z1)],[(0,1,2,3),(3,2,1,0)]),c)
        p.spk(w((a+b)/2,1.9,1.18),w((a+b)/2,1.98,.95),w((a+b)/2,1.95,.75),.2,c,.2,4)
    p.beam((0,0,0),(0,0,3.3),.06,0x4a3022); p.spk((0,0,3.3),(.35,0,3.25),(.8,.05,3.1),.16,0xa8402c,.2,4); p.bx(0,-1.2,.03,1.5,1.2,.05,0x7a2c24); p.lantern(0,-.4,1.7,1.3,0xffb050); [p.beam((cos(a)*1.9,sin(a)*1.7,1.1),(cos(a)*2.6,sin(a)*2.4,0),.018,0x8a7a5a,n=4) for a in(.5,2.6,3.7,5.7)]
@prop('pale','saltblocks')
def _(p):
    for r,(n,m) in enumerate(((3,2),(2,2),(2,1))):
        for i in range(n):
            for j in range(m): p.bx((i-(n-1)/2)*.62+rn(-.04,.04),(j-(m-1)/2)*.62,.25+r*.5,.58,.58,.48,mix(H(SA[0]),H(SA[1]),rn(0,1)),0,0,rn(-.08,.08))
    p.bx(1.35,-.2,.24,.58,.58,.48,SA[0],rz=.5); p.beam((.95,-.7,0),(.6,-.35,1.5),.04,0x5a4030); p.bx(.6,-.35,1.5,.5,.12,.14,0x4a4a52,ry=.2)
@prop('pale','scales')
def _(p): # the old weighing scales, big enough for a person
    p.lat([(1.1,0),(1.1,.22),(.8,.3),(.4,.5),(.18,.8),(.14,3.6),(.24,3.7),(.1,3.9)],0,0,0,0x9a7038,14); p.rock(0,0,4.0,.2,0x6ae0d6)
    with p.at(0,0,3.6,0,1,0,.14):
        p.tube([(-2.1,0,-.05),(-1,0,.16),(0,0,.1),(1,0,.16),(2.1,0,-.05)],[.07,.1,.14,.1,.07],0x9a7038,8)
    for a,z,h in((-1,1.55,3.9),(1,.75,3.25)):
        [p.beam((a*2.06,0,h-.05),(a*2.06+cos(t)*.72,sin(t)*.72,z),.02,0x5a4630,n=4) for t in(.5,2.6,4.7)]; p.lat([(.01,-.22),(.5,-.16),(.8,.04),(.84,.04),(.52,-.22),(.01,-.28)],a*2.06,0,z,0x9a7038,16)
    [p.rock(-2.06+rn(-.35,.35),rn(-.3,.3),1.5,.14,0xe0d2b4,1) for _ in range(5)]; [p.rock(2.06+rn(-.4,.4),rn(-.4,.4),.78,.2,SA[0]) for _ in range(7)]
@prop('pale','thorn')
def _(p): tree(p,1.2,.15,0x5a4438,4,seed=14,bend=.75); [p.rock(rn(-.6,.6),rn(-.6,.6),.02,.22,pick(*SA),.5) for _ in range(4)]
@prop('pale','obelisk')
def _(p):
    with p.at(0,0,0,0,1,0,.05): p.bx(0,0,.2,1.3,1.3,.4,SR[1]); p.add(([(a*.42,b*.42,.4) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]+[(a*.27,b*.27,3.7) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]+[(0,0,4.3)],[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(i+4,(i+1)%4+4,8) for i in range(4)]),SR[0]); [p.bx(0,-.42+.014*i*2.2,1.0+i*.45,.3 if i%2 else .14,.03,.09,0x6ae0d6,glow=1,ch=0) for i in range(6)]
    p.rock(.5,.4,.0,.6,0xf0dcc8,.35)
@prop('pale','palm')
def _(p): # dead palm
    P_=[(0,0,-.1),(.12,0,1.0),(.32,.05,2.0),(.62,.05,3.0),(1.0,0,3.8)]; p.tube(P_,[.24,.2,.17,.15,.13],0x7a5a44,8); [p.lat([(.2-.012*i,0),(.25-.012*i,.08),(.19-.012*i,.14)],.02+.0062*i**2,.02,i*.31,0x5e4434,8) for i in range(12)]
    for i in range(9): a=i/9*tau; p.spk((1.0,0,3.8),(1.0+cos(a)*.8,sin(a)*.8,3.95-.1*(i%2)),(1.0+cos(a)*1.35,sin(a)*1.35,2.9-.4*(i%3)),.2,pick(0x9a7a4a,0x7a5a3a,0xb0905a),.15,4)
# ---- Mothwood: fungus forest
BK=(0x4a3c40,0x2e2430); CAPS=(0xc04a86,0x3ab8a8,0x8a5ad0,0xe08a5a)
def shroom(p,x,y,h,r,cap,rz=0,lean=.0,gill=0x6affd8,seed=1,spots=True): # stalk, skirt, glowing gills, spotted cap
    with p.at(x,y,0,rz,1,0,lean):
        p.tube([(0,0,-.1),(.05*h*.2,0,h*.35),(-.04*h*.2,.02,h*.7),(0,0,h)],[r*.24,r*.17,r*.15,r*.2],0xcdbcc4,9); p.lat([(r*.16,.06),(r*.42,-.1),(r*.4,-.13),(r*.15,.0)],0,0,h*.72,0xe8dce0,12)
        p.lat([(r*.2,0),(r*.92,.06*r)],0,0,h+.02,gill,18,glow=1); [p.beam((cos(a)*r*.2,sin(a)*r*.2,h),(cos(a)*r*.93,sin(a)*r*.93,h+.05*r),.012+.01*r,mix(H(gill),(0,0,0),.55),n=4) for a in [i/14*tau for i in range(14)]]
        p.lat([(r*.92,.04*r),(r*1.03,.1*r),(r*.98,.26*r),(r*.75,.5*r),(r*.4,.66*r),(.01,.72*r)],0,0,h,lambda q:mix(H(cap),mix(H(cap),(0,0,0),.55),.5+.5*sin(math.atan2(q.y,q.x)*5+q.z*3)),18)
        if spots:
            for i in range(9): a=i*2.4; t=.25+.07*i; zz=.72*r*(1-t**2.4)*.98; p.rock(cos(a)*r*t,sin(a)*r*t,h+zz,.1*r*(1.2-.5*t),0xf4e8dc,.5)
@prop('moth','trunk')
def _(p):
    for i in range(5): x=-1.05+i*.52+rn(-.08,.08); r=rn(.3,.46); p.tube([(x,rn(.3,.6),-.2),(x+rn(-.1,.1),.5,1.6),(x+rn(-.2,.2),.6,3.3),(x+rn(-.3,.3),.7,4.7+rn(-.3,.5))],[r*1.3,r,r*.85,r*.6],mix(H(BK[0]),H(BK[1]),rn(0,1)),8); p.spk((x,.3,.35),(x+rn(-.3,.3),-.1,.2),(x+rn(-.5,.5),-.5,-.05),.2,BK[1],.7,5)
    [p.rock(rn(-1.1,1.1),rn(.1,.3),rn(.4,2.6),rn(.14,.26),pick(0x3a6a50,0x2f5a4c),.7) for _ in range(9)]
@prop('moth','trunkb')
def _(p):
    p.tube([(0,.7,-.2),(.05,.7,1.5),(-.1,.8,3.4),(.1,.9,5.2)],[1.05,.82,.74,.6],BK[0],11); [p.spk((cos(a)*.7,.7+sin(a)*.7,.6),(cos(a)*1.1,.7+sin(a)*1.1,.3),(cos(a)*1.5,.7+sin(a)*1.4,-.1),.3,BK[1],.7,5) for a in(3.4,4.1,4.9,5.7)]
    for i,(x,z,r) in enumerate(((-.5,1.1,.5),(.35,1.6,.58),(-.3,2.3,.46),(.45,2.9,.4),(-.1,3.4,.3))): p.lat([(.01,.13*r),(r*.7,.12*r),(r,0),(r*.96,-.07),(.1,-.1)],x,.12,z,CAPS[3] if i%2 else CAPS[0],14); p.lat([(.1,-.105),(r*.94,-.075)],x,.12,z,0x6affd8,14,glow=1)
@prop('moth','low')
def _(p):
    for i in range(4): x=-1.0+i*.62; p.tube([(x-.35,.2,-.1),(x,.15,.3+.1*sin(i*3)),(x+.35,.2,.24),(x+.7,.25,-.1)],[.13,.15,.13,.1],mix(H(BK[0]),H(BK[1]),rn(0,1)),7)
    shroom(p,-.5,-.05,.4,.22,CAPS[1],spots=False); shroom(p,.35,-.1,.55,.27,CAPS[0],spots=False); p.rock(.9,.2,.1,.35,0x3a6a50,.6)
@prop('moth','shroom1')
def _(p): shroom(p,0,0,4.0,1.9,CAPS[0],lean=.05); shroom(p,.8,-.55,1.2,.5,CAPS[0],lean=.2); shroom(p,-.75,-.3,.8,.36,CAPS[0],lean=-.2)
@prop('moth','shroom2')
def _(p): shroom(p,0,.1,2.9,1.35,CAPS[1],lean=-.07,gill=0xb8ff9a); shroom(p,-.95,-.2,1.7,.75,CAPS[1],lean=-.18,gill=0xb8ff9a); shroom(p,.8,-.4,1.1,.5,CAPS[1],lean=.18,gill=0xb8ff9a)
@prop('moth','shroom3')
def _(p): shroom(p,0,0,3.3,2.3,CAPS[2],lean=.03,gill=0xffa8e0); shroom(p,1.0,-.5,.9,.45,CAPS[2],lean=.15,gill=0xffa8e0)
@prop('moth','caps')
def _(p): [shroom(p,x,y,h,r,c,lean=l,gill=g,spots=False) for x,y,h,r,c,l,g in((0,.1,.95,.42,CAPS[3],.05,0xffd07a),(-.5,-.1,.6,.3,CAPS[3],-.2,0xffd07a),(.45,-.15,.5,.26,CAPS[3],.25,0xffd07a),(.1,-.5,.34,.18,CAPS[3],.1,0xffd07a),(-.35,.45,.7,.3,CAPS[3],-.1,0xffd07a))]
@prop('moth','cocoon')
def _(p): # someone wrapped up for later
    p.tube([(1.0,.2,-.1),(1.1,.2,1.6),(.75,.15,2.9),(0,.1,3.35),(-.3,.05,3.2)],[.2,.16,.13,.1,.05],BK[0],7); W=0xd8d0c8
    p.lat([(.03,1.45),(.09,1.4),(.24,1.15),(.36,.65),(.33,.15),(.17,-.2),(.02,-.3)],-.1,.05,1.35,lambda q:mix(H(W),H(0x9a8a94),.5+.5*sin(q.z*34+math.atan2(q.y,q.x)*2)),14); [p.tube([(-.1+cos(a)*.35,.05+sin(a)*.35,1.6+i*.17),(-.1+cos(a+1.4)*.36,.05+sin(a+1.4)*.36,1.7+i*.17),(-.1+cos(a+2.8)*.34,.05+sin(a+2.8)*.34,1.62+i*.17)],.02,0xf4ecea,4) for i,a in enumerate((0,1.7,3.6,5,.8,2.6))]
    p.add(ell((-.1,-.24,2.25),(.13,.12,.16),9,7),0x8a7a72); [p.add(ell((-.1+a*.05,-.345,2.28),(.03,.02,.035),6,5),0x100a0c) for a in(-1,1)]; p.add(ell((-.1,-.34,2.18),(.035,.02,.05),6,5),0x100a0c); p.tube([(-.1,.05,2.8),(-.25,.05,3.2)],.03,0xf4ecea,4); p.tube([(.2,-.2,1.75),(.42,-.35,1.35),(.44,-.32,1.0)],[.05,.04,.02],0x8a7a72,6)
@prop('moth','hut')
def _(p): # the midwife's house, grown inside a stump
    p.lat([(2.35,-.1),(1.95,.5),(1.75,1.6),(1.8,2.8),(1.9,3.2)],0,0,0,lambda q:mix(H(BK[0]),H(BK[1]),.5+.5*sin(math.atan2(q.y,q.x)*17+sin(q.z*3))),22); [p.spk((cos(a)*1.7,sin(a)*1.7,.9),(cos(a)*2.5,sin(a)*2.5,.4),(cos(a)*3.2,sin(a)*3.2,-.1),.42,BK[1],.7,6) for a in(.3,1.2,2.2,3.1,3.8,5.6)]
    shroom(p,0,0,3.0,2.9,CAPS[0],spots=True); shroom(p,1.9,.3,4.2,.9,CAPS[3],lean=.15,gill=0xffd07a); p.bx(-.25,-1.86,1.0,1.0,.16,1.9,0x5a3a2a,ch=.08); p.lat([(.5,-.1),(.56,0),(.5,.1)],-.25,-1.82,1.9,0x6a4a36,14,(0,1,0)); window(p,.95,-1.62,1.9,.6,.6,0xffc060); window(p,-1.25,-1.45,2.0,.45,.5,0xffc060); p.lantern(.5,-2.05,1.7,1.2,0xffc060); [p.bx(-.25+rn(-.1,.1),-2.3-i*.5,.03,.8,.4,.1,0x5a5058,rz=rn(-.2,.2)) for i in range(3)]
@prop('moth','eggs')
def _(p):
    for i in range(13): a=i*2.4; r=.16*math.sqrt(i); s=rn(.2,.3); p.add(ell((cos(a)*r*1.7,sin(a)*r*1.5,s*.7),(s*.75,s*.75,s*1.05),9,7),(0xffe0a0 if i%3==0 else 0xe8d8c4),1 if i%3==0 else 0)
    for i in range(12): a=i/12*tau; p.tube([(cos(a)*.3,sin(a)*.3,.3),(cos(a)*.8,sin(a)*.75,.12),(cos(a)*1.15,sin(a)*1.1,.01)],[.05,.035,.015],0xd8d0d8,4)
@prop('moth','log')
def _(p):
    with p.at(0,0,.55,.0,1,0,pi/2): p.lat([(.42,-1.7),(.56,-1.66),(.6,0),(.52,1.7),(.4,1.66),(.4,-1.7)],0,0,0,lambda q:mix(H(BK[0]),H(BK[1]),.5+.5*sin(math.atan2(q.y,q.x)*13)),14)
    [p.rock(x,rn(-.2,.2),1.05,.3,0x3a6a50,.5) for x in(-1,-.2,.7)]; shroom(p,.3,-.62,.5,.24,CAPS[1],spots=False,gill=0xb8ff9a); shroom(p,-.7,-.6,.66,.3,CAPS[1],spots=False,gill=0xb8ff9a); shroom(p,1.1,-.1,1.4,.3,CAPS[1],spots=False,gill=0xb8ff9a)
@prop('moth','glowlamp')
def _(p): p.tube([(0,0,-.1),(.08,0,1.0),(-.02,0,2.0),(-.25,-.12,2.6),(-.55,-.25,2.6)],[.11,.08,.07,.05,.03],BK[0],7); p.tube([(-.55,-.25,2.6),(-.56,-.26,2.35)],.015,0xd8d0d8,4); p.add(ell((-.56,-.26,2.15),(.17,.17,.23),10,8),0x9affc8,1); p.lat([(.17,.12),(.19,.05),(.16,.2),(.02,.27)],-.56,-.26,2.15,0x3a2c34,10); p.rock(.1,0,.05,.26,0x3a6a50,.6)
@prop('moth','cradle')
def _(p): # a row of cradles, all rocking, none of them for children
    p.bx(0,0,.45,1.5,.72,.1,0x5a3a2e); [p.bx(0,a*.38,.68,1.5,.07,.5,0x6a4636) for a in(-1,1)]; [p.bx(a*.76,0,.78,.07,.78,.72,0x6a4636) for a in(-1,1)]; [p.tube([(a*.55,-.6,.28),(a*.55,-.3,.08),(a*.55,0,.03),(a*.55,.3,.08),(a*.55,.6,.28)],.05,0x3a241c,6) for a in(-1,1)]; p.add(ell((0,0,.7),(.6,.3,.2),10,7),0xd8d0c8); p.add(ell((-.45,0,.82),(.15,.14,.13),8,6),0x8a7a72); [p.add(ell((-.5,a*.05-.02,.93),(.03,.03,.02),6,5),0x6affd8,1) for a in(-1,1)]
@prop('moth','deadtree2')
def _(p): tree(p,1.9,.26,BK[0],4,seed=22,bend=.55); [p.spk((x,y,z),(x,y,z-.35),(x+.03,y,z-.8),.05,0xd8d0d8,.4,4) for x,y,z in((.6,-.3,2.6),(-.5,-.2,2.7),(.1,-.5,3.0))]
# ---- Redgate: the city that eats
RB=(0x6a5054,0x42323a); RW=0xff3a28; MEAT=(0x9a2a2c,0x6a1418,0xc8605a)
def carcass(p,x,y,z,k=1,man=False): # hung by the feet
    p.tube([(x,y,z+.45*k),(x+.04,y,z+.28*k),(x+.1*k,y,z+.2*k),(x+.02,y,z+.14*k)],.022*k,0x8a8a92,5)
    if man:
        for a in(-1,1): p.tube([(x+a*.05*k,y,z+.12*k),(x+a*.09*k,y,z-.35*k),(x+a*.1*k,y,z-.8*k)],[.05*k,.075*k,.1*k],MEAT[2],7); p.tube([(x+a*.17*k,y,z-1.35*k),(x+a*.25*k,y-.02,z-1.7*k),(x+a*.2*k,y-.05,z-2.05*k)],[.06*k,.05*k,.035*k],MEAT[2],6)
        p.tube([(x,y,z-.75*k),(x,y,z-1.05*k),(x,y,z-1.4*k)],[.15*k,.13*k,.18*k],MEAT[0],9); p.bx(x,y-.13*k,z-1.05*k,.05*k,.05*k,.6*k,0x3a0608,ch=.01); [p.bx(x,y-.13*k,z-(.9+.11*i)*k,.24*k,.05*k,.03*k,0xd8c0a8,ch=0) for i in range(4)]; p.add(ell((x,y,z-1.62*k),(.1*k,.11*k,.14*k),8,6),MEAT[2])
    else:
        p.lat([(.03,.15),(.09,.05),(.2,-.35),(.26,-.75),(.2,-1.1),(.06,-1.22)] if k==1 else [(a*k,b*k) for a,b in((.03,.15),(.09,.05),(.2,-.35),(.26,-.75),(.2,-1.1),(.06,-1.22))],x,y,z,MEAT[0],9); p.bx(x,y-.22*k,z-.62*k,.14*k,.08*k,.7*k,0x3a0608,ch=.02); [p.bx(x,y-.25*k,z-(.38+.13*i)*k,.3*k,.05*k,.035*k,0xd8c0a8,ch=0) for i in range(5)]
@prop('red','wall')
def _(p): # row of narrow houses, windows lit red
    stonewall(p,2.4,1.5,1.4,RB,.5,.8,seed=3); boards(p,-1.2,1.2,1.5,4.6,.0,(0x5a3a3a,0x3a262a),.3); [p.bx(x,-.04,3.0,.16,.18,3.2,0x1e1416) for x in(-1.15,0,1.15)]; p.bx(0,-.05,1.55,2.5,.22,.2,0x1e1416); p.bx(0,-.05,3.1,2.5,.2,.16,0x1e1416); window(p,-.58,-.05,2.4,.5,.75,RW); window(p,.58,-.05,3.75,.5,.7,RW); window(p,.58,-.05,2.4,.5,.75,0x2a0a0c)
    for i in range(3): [p.bx((j-2)*.5,.35-.0+i*.35,4.7+i*.32,.48,.55,.08,mix(H(0x4a2a30),H(0x2e1c24),rn(0,1)),.72) for j in range(5)]
@prop('red','wallb')
def _(p): # butcher's front
    stonewall(p,2.4,.9,1.4,RB,.45,.8,seed=9); p.bx(0,.5,1.9,2.4,.1,2.2,0x1a0c0e); [p.bx(a*1.12,0,2.2,.24,.4,3.2,0x2a1a1c) for a in(-1,1)]; p.bx(0,-.02,3.2,2.5,.5,.4,0x5a1418); p.bx(0,-.1,2.75,2.2,.08,.07,0x55555e); carcass(p,-.62,-.02,2.4,.85); carcass(p,0,.05,2.4,.8,True); carcass(p,.62,-.02,2.4,.85); boards(p,-1.2,1.2,3.4,4.7,.05,(0x5a3a3a,0x3a262a),.3); window(p,0,0,4.05,.7,.6,RW)
    [p.bx(-1.08+(i+.5)*.27,-.42,2.98,.26,.85,.05,(0x8a1a20,0xc8b0a0)[i%2],.4,ch=0) for i in range(8)]; p.rock(-.4,-.1,.95,.16,MEAT[0]); p.rock(.35,-.08,.95,.2,MEAT[2]); p.bx(0,-.06,.92,2.2,.34,.07,0x4a3a3c)
@prop('red','low')
def _(p): # railings, and what is left on them
    stonewall(p,2.4,.35,.4,RB,.3,.6,seed=5); [p.beam((-1.05+i*.3,.18,.3),(-1.05+i*.3,.18,1.3),.028,0x24202a,n=5) for i in range(8)]; [p.spk((-1.05+i*.3,.18,1.3),(-1.05+i*.3,.18,1.42),(-1.05+i*.3,.18,1.6),.06,0x3a343e,.6,4) for i in range(8)]; [p.beam((-1.2,.18,z),(1.2,.18,z),.03,0x24202a,n=5) for z in(.5,1.2)]; p.add(ell((.15,.16,1.52),(.15,.17,.19),9,7),0xb08a78); [p.add(ell((.15+a*.055,.01,1.55),(.03,.02,.03),6,5),0x100608) for a in(-1,1)]; p.add(ell((.15,.0,1.44),(.04,.02,.035),6,5),0x3a0608); p.bx(.15,.1,1.22,.09,.06,.3,0x7a0a12,ch=.02)
def rhouse(p,w,d,h,seed,wins,door): # crooked town house, jettied upper floor
    random.seed(seed); stonewall(p.at(0,-d/2),w,1.9,d,RB,.38,.6,seed=seed); p.M.pop(); W=(0x6a4444,0x42282c); up=.28
    boards(p,-w/2-.1,w/2+.1,1.9,h,-d/2-up,W); boards(p,-w/2,w/2,1.9,h,d/2,W,w=.5); [boards(q,-d/2-up,d/2,1.9,h,0,W,w=.34) or p.M.pop() for x in(-w/2-.08,w/2+.08) for q in[p.at(x,0,0,pi/2)]]
    p.bx(0,-d/2-up,1.95,w+.4,.24,.24,0x1e1416); p.bx(0,-d/2-up-.02,(h+1.9)/2,w+.3,.12,.16,0x1e1416); [p.bx(x,-d/2-up-.03,(h+1.9)/2,.16,.14,h-1.8,0x1e1416) for x in(-w/2-.05,0,w/2+.05)]; [p.beam((a*w*.48,-d/2-up-.05,2.1),(a*.15,-d/2-up-.05,(h+1.9)/2),.06,0x1e1416) for a in(-1,1)]
    [window(p,x,-d/2-up-.06,z,.6,.85,RW if lit else 0x2a0c10) for x,z,lit in wins]; p.bx(door,-d/2-.04,.95,.95,.12,1.85,0x3a1a1c); p.bx(door,-d/2-.12,1.0,.5,.03,.06,0x8a8a92); p.lat([(.55,-.08),(.62,0),(.55,.08)],door,-d/2-.02,1.75,0x5a484c,12,(0,1,0)); [p.bx(door+.12*i,-d/2-.115,1.2-.18*i,.1,.02,.5,0x8a0a12,ry=.3*i,ch=0) for i in(-1,0,1)]
    roof(p,w+.2,d+up,h,d*.72,(0x5a2c34,0x34202a,0x3a262a)); p.bx(w*.3,.2,h+d*.6,.55,.55,1.6,0x4a3a40)
@prop('red','houser1')
def _(p): rhouse(p,3.8,3.2,4.6,4,((-1.0,3.95,1),(1.0,3.95,0),(-1.0,2.6,1),(1.0,2.6,1)),-.9); p.beam((1.9,-1.9,3.4),(2.9,-2.1,3.4),.04,0x24202a); p.lantern(2.8,-2.1,3.05,1.5,RW)
@prop('red','houser2')
def _(p):
    rhouse(p,4.8,3.4,3.7,8,((-1.6,2.85,1),(0,2.85,1),(1.6,2.85,0)),1.3); [p.bx(-1.9+(i+.5)*.3,-2.35,1.98,.28,1.1,.05,(0x8a1a20,0xc8b0a0)[i%2],.42,ch=0) for i in range(8)]; p.bx(-.75,-2.0,.85,2.3,.5,.1,0x4a3a3c); p.bx(-.75,-2.0,.42,2.1,.4,.8,0x4a2426); [p.rock(-1.5+i*.4,-2.0,.98,rn(.12,.2),pick(*MEAT)) for i in range(5)]; carcass(p,-1.5,-2.35,1.75,.55); carcass(p,-.2,-2.35,1.75,.55)
@prop('red','meatstall')
def _(p):
    [p.beam((a*1.3,b*.5,0),(a*1.3,b*.5,2.5),.055,0x2a1a1c) for a in(-1,1) for b in(-1,1)]; p.bx(0,-.1,.85,2.7,1.0,.12,0x5a4240); boards(p,-1.3,1.3,.05,.8,-.55,(0x5a2a2a,0x3a1a1c)); p.bx(0,.0,2.35,2.7,.07,.07,0x55555e); [carcass(p,x,.05,2.0,.62,m) for x,m in((-.95,0),(-.35,1),(.3,0),(.9,1))]
    [p.bx(-1.45+(i+.5)*.29,-.1,2.72,.285,1.7,.05,(0x8a1a20,0x3a1a1e)[i%2],.26,ch=0) for i in range(10)]; [p.rock(rn(-1.1,1.1),rn(-.4,.1),.98,rn(.1,.19),pick(*MEAT)) for _ in range(9)]; p.bx(.8,-.35,.96,.36,.03,.2,0xb0b0ba,rz=.4,ry=.1); p.lantern(-1.3,-.72,2.0,1.1,RW)
@prop('red','hookrack')
def _(p): [p.beam((a*1.5,b*.45,0),(a*1.5,0,3.0),.08,0x2a1a1c) for a in(-1,1) for b in(-1,1)]; p.beam((-1.75,0,2.95),(1.75,0,2.95),.09,0x3a2426); [carcass(p,x,0,2.4,k,m) for x,k,m in((-1.0,.9,1),(-.3,.95,0),(.4,.92,1),(1.05,.8,0))]; p.lat([(.95,0),(.8,.03),(.01,.035)],0,0,0,0x7a0a12,14)
@prop('red','guillotine')
def _(p): p.bx(0,.2,.55,2.0,2.6,.16,0x4a2c2a); [p.beam((a*.85,b,0),(a*.85,b,.5),.1,0x2a1a1c) for a in(-1,1) for b in(-.9,1.3)]; [p.bx(a*.55,0,2.5,.18,.22,3.9,0x3a2022) for a in(-1,1)]; p.bx(0,0,4.45,1.6,.3,.24,0x2a1618); p.add(([(-.45,0,3.7),(.45,0,4.05),(.45,0,3.35),(-.45,0,3.05),(-.45,.05,3.7),(.45,.05,4.05),(.45,.05,3.35),(-.45,.05,3.05)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(3,2,6,7)]),0xb0b4c0); p.bx(0,.02,4.0,.95,.16,.3,0x4a4a52); p.bx(0,0,1.0,.95,.2,.75,0x4a2c2a); p.lat([(.17,-.12),(.17,.12)],0,0,1.05,0x120608,14,(0,1,0)); p.bx(0,.95,.95,.55,1.6,.1,0x5a3a34); p.lat([(.34,0),(.4,.42),(.34,.42),(.3,.06)],0,-.85,.62,0x5a4030,12); [p.rock(a*.13,-.85+b*.1,1.02,.15,0xb08a78,1) for a,b in((-1,0),(1,.5),(0,-1))]; p.bx(0,-.45,.65,.6,.8,.03,0x8a0a12,ch=0)
@prop('red','cage')
def _(p): # still occupied
    p.tube([(1.1,.1,-.1),(1.1,.1,3.6),(.8,.1,3.95),(0,.1,4.0)],[.13,.1,.09,.07],0x2a1a1c,7); p.beam((1.1,.1,2.9),(.4,.1,3.95),.05,0x2a1a1c); p.tube([(0,.1,4.0),(0,.05,3.4)],.025,0x5a545e,4); n=9
    [p.tube([(cos(a)*.1,sin(a)*.1,3.4),(cos(a)*.44,sin(a)*.44,3.05),(cos(a)*.48,sin(a)*.48,2.2),(cos(a)*.44,sin(a)*.44,1.45)],.024,0x3a343e,5) for a in[i/n*tau for i in range(n)]]; [p.lat([(r-.02,-.03),(r+.02,0),(r-.02,.03)],0,0,z,0x3a343e,14) for z,r in((1.45,.46),(2.2,.5),(3.0,.47))]; p.lat([(.44,0),(.01,.02)],0,0,1.44,0x3a343e,14)
    p.add(ell((.05,-.05,2.62),(.13,.15,.16),9,7),0xd8c8a8); [p.add(ell((.05+a*.05,-.19,2.64),(.035,.02,.035),6,5),0x0c0608) for a in(-1,1)]; p.tube([(.05,.05,2.45),(0,.1,2.0),(0,.0,1.6)],.05,0xc8b898,6); [p.tube([(.05-.17,0,2.35-i*.12),(.05,-.16,2.3-i*.12),(.05+.17,0,2.35-i*.12)],.022,0xc8b898,4) for i in range(4)]; p.tube([(.18,-.05,2.35),(.42,-.45,2.1),(.38,-.75,2.25)],.03,0xc8b898,5)
@prop('red','fountain')
def _(p): # it used to be water
    p.lat([(1.9,0),(1.95,.5),(1.85,.62),(1.65,.62),(1.62,.4),(.01,.38)],0,0,0,0x6a5a60,24); p.lat([(1.63,.47),(.01,.48)],0,0,0,0x9a0a14,24); p.lat([(.5,.4),(.3,.8),(.24,1.6),(.9,1.9),(.95,2.0),(.8,2.0),(.2,1.86)],0,0,0,0x5a4a52,16); p.lat([(.8,1.96),(.01,1.97)],0,0,0,0xb0101a,16)
    p.lat([(.24,1.9),(.17,2.5),(.24,2.9),(.13,3.1)],0,0,0,0x5a4a52,10); p.add(ell((0,-.02,3.3),(.24,.26,.3),10,8),0x6a5a60); [p.spk((a*.12,0,3.45),(a*.3,0,3.7),(a*.32,-.1,3.95),.07,0x5a4a52,.8,5) for a in(-1,1)]; p.add(ell((0,-.23,3.2),(.08,.07,.1),7,5),0x140608); [p.tube([(cos(a)*.88,sin(a)*.88,1.98),(cos(a)*1.08,sin(a)*1.08,1.75),(cos(a)*1.14,sin(a)*1.14,.48)],[.05,.045,.06],0xb0101a,5) for a in[i/7*tau+.3 for i in range(7)]]; p.tube([(0,-.28,3.2),(0,-.5,3.0),(0,-.56,1.98)],[.04,.035,.05],0xb0101a,5)
@prop('red','redlamp')
def _(p): p.lat([(.24,0),(.24,.1),(.12,.2),(.07,.3)],0,0,0,0x2a2228,8); p.beam((0,0,.2),(0,0,2.9),.06,0x241a1e); p.tube([(0,0,2.8),(-.3,-.05,3.0),(-.6,-.1,2.85)],.035,0x241a1e); p.tube([(0,0,2.8),(.3,-.05,2.7),(.5,-.1,2.55)],.03,0x241a1e); [p.lat([(.08,.22*k),(.2*k,.14*k),(.25*k,0),(.2*k,-.14*k),(.08,-.22*k)],x,-.1,z,RW,12,glow=1) or p.lat([(.1,.2*k),(.1,.28*k),(.02,.3*k)],x,-.1,z,0x1e1416,8) or p.spk((x,-.1,z-.2*k),(x,-.1,z-.4*k),(x,-.1,z-.62*k),.05,0xc89a3a,.6,4) for x,z,k in((-.6,2.5,1),(.5,2.28,.75))]
@prop('red','bodycart')
def _(p):
    p.bx(0,0,.72,2.2,1.1,.12,0x4a2c2a); [boards(p,-1.1,1.1,.75,1.15,y,(0x5a3634,0x3a2022)) for y in(-.55,.55)]; [p.lat([(.38,-.05),(.46,-.05),(.46,.05),(.38,.05),(.38,-.05)],a*.5,b*.68,.45,0x2a1a1c,14,(0,1,0)) for a in(-1,1) for b in(-1,1)]; [p.beam((a*.5+cos(t)*.42,b*.68,.45+sin(t)*.42),(a*.5-cos(t)*.42,b*.68,.45-sin(t)*.42),.03,0x4a2c2a,n=5) for a in(-1,1) for b in(-1,1) for t in(0,.8,1.6,2.4)]
    for i in range(5): x=-.75+i*.36; p.tube([(x,-.75,1.0+.05*i),(x+.05,-.3,1.32),(x,.3,1.35),(x+.1,.7,1.1)],[.06,.11,.15,.1],pick(0x9a7a6a,0x7a5a5a,0xb08a78,0x5a3a42),7); p.add(ell((x+.12,.75,1.05),(.12,.14,.13),8,6),0xa88474)
    p.tube([(-.6,-.6,1.1),(-.65,-.8,.8),(-.6,-.82,.45)],[.05,.045,.03],0xb08a78,6); [p.beam((1.1,a*.35,.72),(2.1,a*.35,.45),.045,0x3a2022) for a in(-1,1)]
@prop('red','bloodvat')
def _(p): p.lat([(.8,.1),(.95,.5),(1.0,1.2),(1.06,1.25),(1.06,1.36),(.92,1.36),(.9,1.2)],0,0,0,0x4a3436,16); p.lat([(.92,1.22),(.01,1.23)],0,0,0,0xa00c16,16); [p.lat([(.98,z),(1.03,z+.04),(1.03,z+.1),(.98,z+.14)],0,0,0,0x3a343e,16) for z in(.4,.95)]; p.tube([(.3,-.1,1.25),(.45,-.2,1.6),(.7,-.35,1.7)],[.06,.05,.03],0xb08a78,6); p.bx(.2,-.98,.7,.1,.06,.9,0x8a0a12,ch=.02)
