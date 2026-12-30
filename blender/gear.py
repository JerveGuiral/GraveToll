"""Weapons and armour that Maren can equip. Each piece hangs from one bone of Maren's rig. python gear.py -> /tmp/gear.json"""
import sys,os,json,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import maren as mm, bosses as bb
from maren import COAT,COATD,LEATH,LEATHD,STEEL,STEELD,EDGE,BRZ,BRZD,CRIM,CRIMD,INK,EMBER,EMBERL
from bosses import IRON,IROND,RUST,RUSTD,BONE,BONED,ROPE,WOOD,WOODD,TEAL,WAX,WAXD,lamp,candle,spade,path,chain
gx,gz=-.379,.872; W=['weapon']; K=bb.K
def blank(n):
    c=Char(n); skeleton(c); c.warp=tall(1.17,.79,1.07); c.bone('weapon',(-.385,-.02,.9),(-.385,-.3,.9),'handR'); return c
def shaft(c,a,b,r=.0155,col=LEATHD): c.add(*lathe([(r*.7,a),(r,a+.01),(r,b),(r*.7,b+.01)],(gx,0,gz),(0,-1,0),8),col,W,sub=0)
def bands(c,ys,r=.021,col=BRZ):
    for y in ys: c.add(*lathe([(r*.74,-.014),(r,-.009),(r,.009),(r*.74,.014)],(gx,-y,gz),(0,-1,0),8),col,W,sub=0,smooth=False)
def flat(c,out,th,face,edge,rim=.82,mid=None,glow=False):
    """flat blade from an outline of (forward, up) points: bevelled edge all round"""
    n=len(out); cy=sum(p[0] for p in out)/n; cz=sum(p[1] for p in out)/n; vs=[]
    for x,k in((th,rim),(.002,1),(-.002,1),(-th,rim)): vs+=[V((gx+x,-(cy+(y-cy)*(1-(1-k)*.35)),gz+cz+(z-cz)*k)) for y,z in out]
    o=c.add(vs,[tuple(range(n)),tuple(range(4*n-1,3*n-1,-1))]+[(e*n+i,(e+1)*n+i,(e+1)*n+(i+1)%n,e*n+(i+1)%n) for e in range(3) for i in range(n)],face,W,sub=0,smooth=False)
    ca=o.data.color_attributes['Col'].data
    for i in range(n,3*n): ca[i].color=(*edge,1)
def zig(c,pts,w,col,off):
    m=len(pts)
    for sx in(1,-1): c.add([V((gx+sx*off,-y,gz+z+w)) for y,z in pts]+[V((gx+sx*off,-y,gz+z-w)) for y,z in pts],[(i,i+1,m+i+1,m+i) for i in range(m-1)],col,W,sub=0,solid=.004,glow=True)
def glaive(c): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'glaive.inc')).read(),{**mm.__dict__,'c':c})
def staff(c): shaft(c,-.9,1.0,.018,WOOD); bands(c,(-.86,-.4,.12,.5,.94),.024,LEATH)
def spade_(c): spade(c,gx,lambda v:-v-.05,gz,W,.98,BRZ); zig(c,[(.98,.02),(1.05,-.03),(1.12,.03),(1.2,-.02),(1.3,.02),(1.38,0)],.006,EMBER,.026)
def hook(c):
    shaft(c,-.86,1.0,.0165,WOODD); bands(c,(-.8,-.3,-.1,.1,.5,.9),.023,RUST)
    out=[]; N=15
    for i in range(N): t=i/(N-1); out.append((.94+.34*math.sin(t*2.5),.1-.95*t+.12*math.sin(t*3.1)))
    inn=[(y-.15*(1-t**1.5)*math.cos(t*1.2)-.0,z-.045*(1-t)) for (y,z),t in[(out[i],i/(N-1)) for i in range(N-2,-1,-1)]]
    flat(c,out+inn,.013,lambda p:mix(hexc(0x1d2a2e),hexc(0x4d6468),K(p.z,gz-.6,gz+.2)),hexc(0xcfe8e6),.9)
    c.add(*spike((gx,-.96,gz+.08),(gx,-1.0,gz+.2),(gx,-1.2,gz+.3),.034,.5),IRON,W,sub=0,smooth=False)
    lamp(c,(gx,-.72,gz-.03),.62,TEAL,W); 
def maul(c):
    shaft(c,-.7,.98,.021,IROND); bands(c,(-.68,-.2,.16,.6,.86),.031,BRZ); cy=-1.12
    c.add(*ell((gx,cy,gz),(.09,.13,.09),12,8),lambda p:mix(EMBERL,EMBER,K((p-V((gx,cy,gz))).length,.09,.13)),W,sub=0,glow=True); M=[]
    for i in range(8):
        a=math.pi/4*i; M.append(loft([((gx+math.cos(a)*r,-v,gz+math.sin(a)*r),(.013,.013)) for v,r in((.94,.03),(1.0,.1),(1.12,.125),(1.24,.1),(1.32,.03))],5)); M.append(spike((gx+math.cos(a)*.115,cy,gz+math.sin(a)*.115),(gx+math.cos(a)*.17,cy,gz+math.sin(a)*.17),(gx+math.cos(a)*.24,cy-.03,gz+math.sin(a)*.24),.028,.9))
    c.add(*join(*M),lambda p:mix(IROND,IRON,.5+.5*math.sin(p.y*40)),W,sub=0,smooth=False)
    for v,r in((.94,.05),(1.12,.135),(1.31,.045)): c.add(*lathe([(r-.022,-.016),(r+.006,-.012),(r+.006,.012),(r-.022,.016)],(gx,-v,gz),(0,-1,0),14),RUST,W,sub=0,smooth=False)
    c.add(*spike((gx,-1.3,gz),(gx,-1.4,gz),(gx,-1.54,gz),.036,1),IRON,W,sub=0,smooth=False)
def tithe(c):
    shaft(c,-.42,.2,.017,CRIMD); bands(c,(-.4,-.2,.0,.17),.023,BRZ); c.add(*ell((gx,.44,gz),(.03,.03,.03),8,6),BRZ,W,sub=0)
    for s in(1,-1): c.add(*spike((gx,-.21,gz),(gx,-.24,gz+s*.09),(gx,-.33,gz+s*.17),.03,.6),BRZ,W,sub=0,smooth=False)
    out=[(.2,.045),(.5,.062),(.62,.05),(.66,.075),(1.0,.085),(1.4,.07),(1.64,-.045),(1.4,-.075),(1.0,-.085),(.96,-.055),(.9,-.085),(.5,-.075),(.2,-.05)]
    flat(c,out,.014,lambda p:mix(hexc(0x23222c),hexc(0x4b4a58),K(-p.y,.2,1.5)),hexc(0xeef2f8),.62); zig(c,[(.3,0),(.5,.012),(.62,-.012),(.8,.012),(1.0,-.012),(1.2,.008),(1.4,-.01)],.004,hexc(0xff3a3a),.0155)
def tollham(c):
    shaft(c,-.8,.94,.02,LEATHD); bands(c,(-.78,-.3,-.1,.1,.4,.7),.028,BRZ); o=V((gx,-1.0,gz))
    pr=[(.02,-.17),(.075,-.165),(.105,-.13),(.12,-.04),(.135,.06),(.175,.15),(.2,.19),(.196,.205),(.16,.19),(.11,.1)]; c.add(*lathe([(r*.95,h*1.15) for r,h in pr],o+V((0,0,.02)),(0,0,-1),18),lambda p:mix(BRZD,hexc(0xb47c3e),K(p.z,gz-.25,gz+.2)),W,sub=0)
    for h,r in((-.1,.112),(.09,.146)): c.add(*lathe([(r-.012,-.012),(r+.01,-.008),(r+.01,.008),(r-.012,.012)],o+V((0,0,.02-h*1.15)),(0,0,1),18),BRZ,W,sub=0,smooth=False)
    c.add(*ell(o+V((0,0,-.2)),(.05,.05,.06),10,6),EMBER,W,sub=0,glow=True); c.add(*boxm(o+V((0,.0,.0)),(.075,.3,.07)),IROND,W,sub=0,smooth=False)
    c.add(*spike(o+V((0,0,.2)),o+V((0,0,.28)),o+V((0,-.05,.42)),.045,.8),IRON,W,sub=0,smooth=False)
def shell(c,test,grow,col,solid=.008):
    hc,hr,hv,hf=mm.face(); ctr=hc+V((0,.02,-.02)); mk=[i for i,p in enumerate(hv) if test((p.x/hr[0],(p.y-hc.y)/hr[1],(p.z-hc.z)/hr[2]))]; mp={o:i for i,o in enumerate(mk)}
    return c.add([hv[i]+(hv[i]-ctr).normalized()*grow for i in mk],[tuple(mp[i] for i in f) for f in hf if all(i in mp for i in f)],col,['head'],sub=0,solid=solid),hc,hr
def eelbone(c):
    o,hc,hr=shell(c,lambda q:q[2]<-.2-.1*abs(q[0])+.5*max(0,abs(q[0])-.55) and q[1]<.2,.012,lambda p:mix(BONED,hexc(0xe0d6b8),K(p.z,1.5,1.66))); F=['head']; T=[]
    for i in range(7): x=(i-3)*.0155; T.append(spike((x,-.158+x*x*7,1.632),(x*1.02,-.17+x*x*7,1.605),(x*1.0,-.166+x*x*7,1.572),.0085,.8)); T.append(spike((x+.0075,-.15+x*x*7,1.545),(x+.0075,-.164+x*x*7,1.57),(x+.0075,-.162+x*x*7,1.596),.0075,.8))
    c.add(*join(*T),hexc(0xf0e8d0),F,sub=0,smooth=False)
    for k in(1,-1):
        for i in range(3): c.add(*spike((k*.1,.0+.03*i,1.6+.03*i),(k*(.16+.01*i),.02+.05*i,1.6+.04*i),(k*(.2+.02*i),.09+.07*i,1.66+.06*i),.02,.6),BONED,F,sub=0,smooth=False)
def crown(c):
    c.add(*loft([((math.cos(a)*.142,.002+math.sin(a)*.172,1.79-.02*math.sin(a)),(.016,.012)) for a in[2*math.pi*i/20 for i in range(21)]],6,ref=V((0,0,1))),BRZ,['head'],sub=0,smooth=False)
    for i in range(9): a=R(150+240*i/8); candle(c,(math.cos(a)*.14,.002+math.sin(a)*.17,1.79-.02*math.sin(a)),.07+.1*(1-abs(i-4)/4),.0165,['head'])
    for i in range(12): a=R(160+220*i/11); x,y=math.cos(a)*.146,math.sin(a)*.176; c.add(*loft([((x,y,1.79),(.014,.014)),((x*1.03,y*1.03,1.75-.02*(i%3)),(.008,.008)),((x*1.03,y*1.03,1.735-.02*(i%3)),(.012,.012)),((x*1.03,y*1.03,1.72-.02*(i%3)),(.002,.002))],6),WAX,['head'],sub=0)
def visor(c):
    o,hc,hr=shell(c,lambda q:q[2]<.32-.15*abs(q[0]) and q[1]<.1,.014,lambda p:mix(IROND,IRON,K(p.z,1.5,1.76)),.01); bv=bvh_of(o); F=['head']
    for k in(1,-1):
        c.add(*decal(bv,(k*.044,1.688),[(k*(.044+a),1.688+z) for a,z in((-.034,-.007),(-.03,.004),(.03,.016),(.04,.006),(.03,-.008))],.003),EMBERL,F,sub=0,front=True,glow=True)
        for i in range(4): x=.012+.018*i; c.add(*decal(bv,(k*x,1.59),[(k*x+a,1.59+z) for a,z in((-.0035,.028-.004*i),(.0035,.028-.004*i),(.0035,-.024+.004*i),(-.0035,-.024+.004*i))],.0025),INK,F,sub=0,front=True)
        c.add(*spike((k*.1,-.05,1.74),(k*.2,-.08,1.82),(k*.19,-.12,1.98),.034,.8,6,7),lambda p:mix(BRZD,BRZ,K(p.z,1.75,1.95)),F,sub=0,smooth=False)
    c.add(*plate((0,-.165,1.79),(0,-1,.2),(0,0,1),.028,.15,.012),lambda p:BRZ,F,sub=0,smooth=False,solid=.008)
S=['uarmR','chest']; 
def slab(c,n,w0,h0,bul,lo,hi):
    for i in range(n): c.add(*plate((-.185-.03*i,-.005,1.48-.045*i),(-(.75+.1*i),-.12,.95-.24*i),(.6,0,1),w0-.007*i,h0,bul,ridge=.022),lambda p:mix(lo,hi,K(p.z,1.24,1.48)),S,sub=0,smooth=False,solid=.012)
def bogiron(c):
    slab(c,4,.115,.17,.045,RUSTD,RUST)
    for i in range(9): y=(i-4)*.026; l=.2+.09*math.cos(i*1.9); c.add(*spike((-.2,y,1.47),(-.25,y*1.4,1.56),(-.24-l*.7,y*2.6,1.52+l),.017,.8),mix(hexc(0x3a2f1e),hexc(0x8a7648),(i%3)/2),S,sub=0,smooth=False)
def waxhide(c):
    c.add(*ell((-.215,0,1.445),(.1,.11,.065),12,8,(0,-20,0)),lambda p:mix(WAXD,WAX,K(p.z,1.36,1.5)),S)
    for x,y,h,r in((-.2,-.05,.12,.02),(-.235,.02,.08,.023),(-.185,.045,.15,.018)): candle(c,(x,y,1.5),h,r,S)
    for i in range(7): a=math.pi*2*i/7; x,y=-.22+math.cos(a)*.095,math.sin(a)*.105; l=.08+.1*((i*.618)%1); c.add(*loft([((x,y,1.45),(.02,.02)),((x*1.02,y*1.06,1.4),(.02,.02)),((x*1.02,y*1.08,1.4-l),(.014,.014)),((x*1.02,y*1.08,1.385-l),(.003,.003))],6),WAX,S)
def gravepl(c):
    slab(c,3,.12,.18,.045,IROND,IRON); P=[(-.075,-.09),(-.075,.07),(-.05,.11),(0,.125),(.05,.11),(.075,.07),(.075,-.09)]; n=len(P); o=V((-.265,-.0,1.55)); M=Euler((0,R(-24),0)).to_matrix()
    vs=[o+M@V((x,y,z)) for x in(.022,-.022) for y,z in P]; c.add(vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],lambda p:mix(hexc(0x2e363e),hexc(0x7d8892),K(p.z,1.45,1.66)),S,sub=0,smooth=False)
    c.add(*[(lambda q:([o+M@v for v in q[0]],q[1]))(join(boxm((-.024,0,.02),(.01,.018,.11)),boxm((-.024,0,.04),(.01,.07,.018))))][0],EMBER,S,sub=0,glow=True)
def anchor(c):
    shaft(c,-.78,1.2,.023,IROND); bands(c,(-.3,-.1,.1,.32),.03,ROPE); bands(c,(.62,.98),.034,RUST)
    M=[loft([((gx,.78-.0+math.cos(a)*.075+.07,gz+math.sin(a)*.075),(.014,.014)) for a in[2*math.pi*i/12 for i in range(13)]],6,ref=V((1,0,0)))]; c.add(*join(*M),RUST,W,sub=0,smooth=False)
    N=13; out=[]; inn=[]
    for i in range(N): a=-1.32+2.64*i/(N-1); out.append((.86+.42*math.cos(a),.42*math.sin(a))); w=.12-.035*abs(a); inn.append((.86+(.42-w)*math.cos(a)-.0,(.42-w)*math.sin(a)))
    flat(c,out+inn[::-1],.026,lambda p:mix(hexc(0x20282e),hexc(0x4e5c62),K(-p.y,.9,1.3)),hexc(0xb8c8cc),.9)
    for s in(1,-1): flat(c,[(.99,s*.33),(.8,s*.5),(.93,s*.52),(1.12,s*.42)][::s],.02,IRON,hexc(0xd4e4e4),.8)
    c.add(*spike((gx,-.52,gz-.24),(gx,-.52,gz),(gx,-.52,gz+.24),.03,1),WOODD,W,sub=0,smooth=False); c.add(*spike((gx,-.52,gz+.24),(gx,-.52,gz),(gx,-.52,gz-.24),.03,1),WOODD,W,sub=0,smooth=False)
    for i in range(6): c.add(*ell((gx+.02*(i%2),-.7-.07*i,gz-.028),(.02,.026,.012),6,5),TEAL if i%3==0 else hexc(0x5f8a72),W,sub=0,glow=i%3==0)
def pick(c):
    shaft(c,-.8,1.06,.02,WOOD); bands(c,(-.76,-.25,-.05,.15),.026,LEATH); bands(c,(.78,.9),.03,BRZ)
    N=11; up=[]; lo=[]
    for i in range(N): t=-1+2*i/(N-1); w=.055*(1-abs(t))**.7; y=1.0-.2*t*t; up.append((y+w,.5*t)); lo.append((y-w,.5*t))
    flat(c,up+lo[::-1],.024,lambda p:mix(hexc(0x2a323c),hexc(0x6a7886),K(abs(p.z-gz),0,.5)),hexc(0xe6f0fa),.8)
    c.add(*boxm((gx,-1.0,gz),(.075,.13,.13)),IROND,W,sub=0,smooth=False); zig(c,[(1.0,-.3),(1.01,-.2),(.98,-.12)],.008,hexc(0x8fd8ff),.028); zig(c,[(1.0,.3),(1.01,.2),(.98,.12)],.008,hexc(0x8fd8ff),.028)
def scythe(c):
    shaft(c,-.92,1.16,.0175,WOODD); bands(c,(-.88,-.3,-.12,.5,.7,.95),.024,ROPE); c.add(*spike((gx,-.2,gz),(gx,-.2,gz+.07),(gx,-.2,gz+.16),.02,1),WOOD,W,sub=0,smooth=False)
    N=16; out=[]; inn=[]
    for i in range(N): t=i/(N-1); a=.02+1.75*t; r=.62+.1*t; o=(.56+r*math.cos(a),-.06+r*math.sin(a)*1.12); w=.125*(1-t)**.75+.004; out.append(o); inn.append((.56+(r-w)*math.cos(a),-.06+(r-w)*math.sin(a)*1.12))
    flat(c,out+inn[::-1],.012,lambda p:mix(hexc(0x2a2420),hexc(0x6e6458),K(p.z,gz,gz+.7)),hexc(0xfff0cc),.9)
    c.add(*boxm((gx,-1.14,gz),(.05,.09,.1)),RUSTD,W,sub=0,smooth=False)
    for i in range(3): c.add(*spike((gx,-1.0+.05*i,gz-.02),(gx+.01,-.98+.05*i,gz-.12),(gx+.03,-.95+.05*i,gz-.24-.04*i),.014,.3),CRIM,W,sub=0,smooth=False)
def ramskull(c):
    o,hc,hr=shell(c,lambda q:q[2]>-.35-.3*max(0,.4-abs(q[0])) and q[1]<.25,.014,lambda p:mix(BONED,hexc(0xe6dcc0),K(p.z,1.58,1.82))); bv=bvh_of(o); F=['head']
    c.add(*spike((0,-.13,1.74),(0,-.2,1.66),(0,-.215,1.56),.062,.7,8,7),lambda p:mix(BONED,hexc(0xe6dcc0),K(p.z,1.55,1.75)),F,sub=0,smooth=False)
    for k in(1,-1):
        c.add(*decal(bv,(k*.05,1.7),[(k*(.05+a),1.7+z) for a,z in((-.03,-.012),(-.014,.018),(.02,.016),(.034,-.004),(.01,-.022))],.003),INK,F,sub=0,front=True); c.add(*decal(bv,(k*.05,1.698),[(k*(.05+a),1.698+z) for a,z in((-.014,-.004),(0,.008),(.014,.002),(0,-.009))],.006),hexc(0x8fe0ff),F,sub=0,front=True,glow=True)
        L=[]
        for i in range(17): t=i/16; a=1.9-5.4*t; r=.125*(1-t*.62); L.append(((k*(.1+.05*t+.09*t*t),.05-math.cos(a)*r*-1,1.74+math.sin(a)*r),(.042*(1-t)**.6+.004,.042*(1-t)**.6+.004)))
        c.add(*loft(L,8,ref=V((k,0,0))),lambda p:mix(hexc(0x4a3a2c),hexc(0x9c8464),.5+.5*math.sin(p.z*150+p.y*120)),F,sub=0,smooth=False)
def sackhood(c):
    o,hc,hr=shell(c,lambda q:q[2]>-1.1,.022,lambda p:mix(hexc(0x6e5636),hexc(0xb8965e),K(p.z+.02*math.sin(p.x*90),1.5,1.86))); bv=bvh_of(o); F=['head']
    for k in(1,-1): c.add(*decal(bv,(k*.046,1.68),[(k*(.046+a),1.68+z) for a,z in((-.028,-.016),(-.02,.014),(.012,.024),(.034,.008),(.012,-.02))],.003),INK,F,sub=0,front=True); c.add(*decal(bv,(k*.046,1.68),[(k*(.046+a),1.68+z) for a,z in((-.014,-.006),(0,.01),(.016,.002),(0,-.01))],.006),hexc(0xffa030),F,sub=0,front=True,glow=True)
    for i in range(7): x=(i-3)*.02; z=1.572+.006*abs(i-3)**1.5; c.add(*decal(bv,(x,z),[(x-.003,z-.017),(x+.004,z-.015),(x+.003,z+.016),(x-.004,z+.015)],.004),INK,F,sub=0,front=True)
    c.add(*decal(bv,(0,1.572),[(-.066,1.584),(0,1.576),(.066,1.584),(.066,1.578),(0,1.569),(-.066,1.578)],.0035),INK,F,sub=0,front=True)
    c.add(*spike((0,.02,1.84),(.01,.05,1.93),(.05,.13,1.97),.06,1,7,6),hexc(0x9c7c4c),F,sub=0,smooth=False)
    c.add(*loft([((math.cos(a)*.108,.012+math.sin(a)*.125,1.475),(.014,.014)) for a in[2*math.pi*i/18 for i in range(19)]],6,ref=V((0,0,1))),ROPE,F,sub=0,smooth=False)
    for i in range(9): a=R(200+140*i/8); c.add(*spike((math.cos(a)*.105,.012+math.sin(a)*.12,1.47),(math.cos(a)*.14,.012+math.sin(a)*.16,1.43),(math.cos(a)*.15,.012+math.sin(a)*.17,1.36-.03*(i%2)),.012,.5),hexc(0xd8b058),F,sub=0,smooth=False)
# ---- the lighter kinds: swords, a scythe, paired daggers, bows and wands ----
def grip(c,a,b,r,col,wrap=BRZ,g=(gx,gz),B=W):
    x,z=g; c.add(*lathe([(r*.8,a),(r,a+.012),(r*.92,(a+b)/2),(r,b-.012),(r*.8,b)],(x,0,z),(0,-1,0),9),col,B,sub=0)
    for i in range(5): y=a+(b-a)*(i+.7)/5.4; c.add(*lathe([(r*.8,-.008),(r*1.13,-.004),(r*1.13,.004),(r*.8,.008)],(x,-y,z),(0,-1,0.12*(i%2*2-1)),9),wrap,B,sub=0,smooth=False)
def verger(c): # a tall sword for keeping order in a chapel: bell-shaped pommel, rope guard, blood groove
    grip(c,-.3,.12,.02,LEATHD,BRZD); c.add(*lathe([(.012,-.0),(.03,.01),(.036,.03),(.03,.055),(.046,.085),(.048,.095),(.0,.1)],(gx,.3,gz),(0,1,0),12),BRZ,W,sub=0)
    for s in(1,-1):
        c.add(*loft([((gx,-.14+.0,gz),(.026,.026)),((gx,-.15,gz+s*.1),(.02,.022)),((gx,-.19,gz+s*.19),(.016,.018)),((gx,-.27,gz+s*.235),(.02,.02)),((gx,-.31,gz+s*.24),(.004,.004))],7,ref=V((1,0,0))),BRZ,W,sub=0,smooth=False); c.add(*ell((gx,-.2,gz+s*.2),(.026,.03,.026),7,5),BRZD,W,sub=0)
    out=[(.16,.062),(.24,.07),(.3,.056),(.9,.05),(1.32,.042),(1.5,.0),(1.32,-.042),(.9,-.05),(.3,-.056),(.24,-.07),(.16,-.062)]
    flat(c,out,.013,lambda p:mix(hexc(0x3a4450),hexc(0x8c9cac),K(-p.y,.2,1.4)),hexc(0xf6fbff),.5); zig(c,[(.24,0),(.5,.004),(.8,-.004),(1.08,.0)],.0065,hexc(0x7fd0ff),.0145)
    flat(c,[(.12,.05),(.21,.03),(.21,-.03),(.12,-.05)],.022,BRZD,BRZ,.8)
def fenscythe(c): # bent shaft, one long hooked blade in cold iron, rags and a small bell
    P=[(-.86,-.1),(-.4,-.02),(0,0),(.45,-.02),(.85,.05),(1.12,.16)]
    c.add(*loft([((gx,-y,gz+z),(.0185,.0185)) for y,z in P],8,ref=V((1,0,0))),WOODD,W,sub=0); bands(c,(-.12,.1),.025,ROPE)
    c.add(*boxm((gx,-1.12,gz+.16),(.06,.1,.12),(20,0,0)),IROND,W,sub=0,smooth=False)
    N=18; out=[]; inn=[]
    for i in range(N): t=i/(N-1); a=.12+2.0*t; r=.74+.04*t; w=.17*(1-t)**.8+.004; out.append((.42+r*math.cos(a),.1+r*math.sin(a)*1.18)); inn.append((.42+(r-w)*math.cos(a),.1+(r-w)*math.sin(a)*1.18))
    flat(c,out+inn[::-1],.013,lambda p:mix(hexc(0x1c222c),hexc(0x586878),K(p.z,gz,gz+.8)),hexc(0xd6f4ff),.88)
    for i in range(3): c.add(*spike((gx,-(1.17-.0*i),gz+.2-.02*i),(gx,-1.26-.03*i,gz+.12-.05*i),(gx,-1.36-.02*i,gz-.0-.08*i),.022,.5),IRON,W,sub=0,smooth=False)
    zig(c,[(1.1,.3),(1.06,.46),(1.0,.58),(.9,.7)],.007,hexc(0x9ff0ff),.0145)
    c.add(*lathe([(.0,0),(.014,.004),(.02,.03),(.034,.055),(.036,.062)],(gx,-.9,gz+.02),(0,0,-1),9),BRZ,W,sub=0)
    for i in range(4): c.add(*spike((gx,-.98+.05*i,gz+.05),(gx+.01,-.96+.05*i,gz-.07),(gx+.03,-.93+.05*i,gz-.2-.05*(i%2)),.018,.3),CRIMD,W,sub=0,smooth=False)
def pair(f): # the same piece for either hand
    def go(k,B):
        def h(c):
            global gx,gz; o=(gx,gz)
            if k<0: gx=.379
            globals()['W']=B; f(c); gx,gz=o; globals()['W']=['weapon']
        return h
    return go(1,['weapon']),go(-1,['handL'])
def nails_(c): # square iron coffin nails, as long as a forearm
    grip(c,-.12,.1,.019,CRIMD,LEATHD,(gx,gz),W); c.add(*lathe([(.0,0),(.05,.006),(.055,.022),(.03,.036),(.018,.04)],(gx,.16,gz),(0,-1,0),8),IRON,W,sub=0,smooth=False)
    c.add(*boxm((gx,-.115,gz),(.055,.03,.13)),RUSTD,W,sub=0,smooth=False)
    flat(c,[(.12,.045),(.3,.052),(.5,.036),(.74,.0),(.5,-.036),(.3,-.052),(.12,-.045)],.02,lambda p:mix(hexc(0x30343c),hexc(0x868e98),K(-p.y,.1,.7)),hexc(0xffe6e2),.42); zig(c,[(.18,0),(.34,.004),(.5,0)],.006,hexc(0xff4a3a),.022)
def fangs_(c): # curved like the jaw they came from
    grip(c,-.12,.1,.019,hexc(0x1f3c40),hexc(0x57c4b4),(gx,gz),W); c.add(*ell((gx,.14,gz),(.026,.03,.026),8,6),BONE,W,sub=0)
    out=[];inn=[];N=12
    for i in range(N): t=i/(N-1); y=.1+.62*t; z=.2*t**1.9; w=.062*(1-t)**.65+.003; out.append((y,z+w*.6)); inn.append((y+.02*t,z-w))
    flat(c,out+inn[::-1],.017,lambda p:mix(hexc(0x9a8a62),hexc(0xeee4c6),K(-p.y,.1,.6)),hexc(0xfffff4),.72); zig(c,[(.16,0),(.32,.02),(.46,.07)],.006,hexc(0x3affd8),.019)
    for i in range(4): c.add(*spike((gx,-.2-.1*i,gz-.045+.03*i*i*.3),(gx,-.23-.1*i,gz-.085+.03*i*i*.3),(gx,-.27-.1*i,gz-.1+.03*i*i*.3),.012,.6),BONED,W,sub=0,smooth=False)
nails,nailsL=pair(nails_); fangs,fangsL=pair(fangs_)
def bow_(c,span,curl,face,edge,th=.02,w0=.05):
    """limbs run forward and back from the hand; the string is on the upper side, so a raised arm holds it upright"""
    T=[]
    for s in(1,-1):
        out=[];inn=[];N=14
        for i in range(N): t=i/(N-1); y=s*(.07+span*t); z=-.03-.13*math.sin(t*2.3)+curl*max(0,t-.62)**1.4*-1.6+.36*t*t; w=w0*(1-t)**.55+.012; out.append((y,z-w*.55)); inn.append((y,z+w*.45))
        flat(c,(out+inn[::-1])[::s],th,face,edge,.78); T.append((y,z))
    c.add(*loft([((gx,-T[0][0],gz+T[0][1]),(.0055,.0055)),((gx,-T[1][0],gz+T[1][1]),(.0055,.0055))],5),hexc(0xf2ead2),W,sub=0,glow=True); return T
def turned(c): # half a turn about the limbs, which puts the string behind the hand
    for ob,B in c.parts:
        if B!=W: continue
        for v in ob.data.vertices: v.co.x=2*gx-v.co.x; v.co.z=2*gz-v.co.z
def reedbow(c):
    grip(c,-.09,.09,.024,LEATH,BRZD); T=bow_(c,.78,1,lambda p:mix(hexc(0x3a2616),hexc(0x8a5c30),K(abs(p.y),0,.8)),hexc(0xd8a45c))
    for y in(-.42,-.2,.2,.42): z=-.03-.13*math.sin((abs(y)-.07)/.78*2.3)+.36*((abs(y)-.07)/.78)**2; c.add(*boxm((gx,-y,gz+z),(.052,.03,.06)),ROPE if abs(y)>.3 else BRZ,W,sub=0,smooth=False)
    for s in(1,-1): c.add(*spike((gx,-s*T[0][0]*.98,gz+T[0][1]),(gx,-s*(T[0][0]+.05),gz+T[0][1]+.02),(gx,-s*(T[0][0]+.1),gz+T[0][1]-.05),.022,.8),BRZ,W,sub=0,smooth=False)
    turned(c)
def ribbow(c): # two ribs of something that did not stay buried
    grip(c,-.1,.1,.028,CRIMD,BONE); T=bow_(c,.92,1.6,lambda p:mix(hexc(0x8c7c58),hexc(0xe8dcba),K(abs(p.y),0,.8)),hexc(0xfff8e4),.026,.075)
    for s in(1,-1):
        for i in range(3): t=.18+.2*i; y=s*(.07+.92*t); z=-.03-.13*math.sin(t*2.3)+.36*t*t; c.add(*spike((gx,-y,gz+z-.02),(gx,-y-s*-.02,gz+z-.1),(gx,-y+s*.05,gz+z-.19+.03*i),.026,.7),BONED,W,sub=0,smooth=False)
        zig(c,[(s*(.07+.92*t),-.045-.13*math.sin(t*2.3)+.36*t*t) for t in(.1,.22,.34,.46,.58)],.008,hexc(0xb070ff),.0285)
    c.add(*ell((gx,0,gz-.075),(.034,.05,.04),10,7),hexc(0xb070ff),W,sub=0,glow=True); turned(c)
def wickwand(c): # a crooked root with a flame that will not go out
    P=[(-.2,0),(0,0),(.22,.015),(.42,-.01),(.58,.03),(.7,.02)]; c.add(*loft([((gx,-y,gz+z),(.026-.012*i/5,.026-.012*i/5)) for i,(y,z) in enumerate(P)],8,ref=V((1,0,0))),lambda p:mix(WOODD,WOOD,.5+.5*math.sin(p.y*46+p.z*30)),W,sub=0); bands(c,(-.12,-.02,.08),.032,BRZ)
    for i in range(5): a=2*math.pi*i/5; c.add(*spike((gx+math.cos(a)*.012,-.66,gz+.02+math.sin(a)*.012),(gx+math.cos(a)*.11,-.8,gz+.02+math.sin(a)*.11),(gx+math.cos(a)*.035,-1.0,gz+.02+math.sin(a)*.035),.024,.8),WOODD,W,sub=0,smooth=False)
    c.add(*spike((gx,-.72,gz+.02),(gx,-.84,gz+.02),(gx,-1.04,gz+.02),.115,1,9,8),lambda p:mix(EMBERL,EMBER,K(-p.y,.78,1.0)),W,sub=0,glow=True); c.add(*lathe([(.02,0),(.05,.01),(.055,.03),(.02,.045)],(gx,-.64,gz+.02),(0,-1,0),10),WAX,W,sub=0)
def choirwand(c): # a silver tuning fork holding a caught voice
    grip(c,-.2,.14,.024,hexc(0x2b2446),hexc(0xc8d4e8)); c.add(*ell((gx,.23,gz),(.034,.04,.034),8,6),hexc(0xa56bff),W,sub=0,glow=True); SI=lambda p:mix(hexc(0x5c6880),hexc(0xdce8f8),K(-p.y,.1,1.0))
    c.add(*lathe([(.02,.14),(.036,.17),(.018,.22),(.018,.44),(.034,.48),(.016,.52)],(gx,0,gz),(0,-1,0),10),SI,W,sub=0)
    for s in(1,-1): c.add(*loft([((gx,-.5,gz),(.02,.02)),((gx,-.56,gz+s*.11),(.02,.02)),((gx,-.72,gz+s*.16),(.019,.02)),((gx,-.96,gz+s*.13),(.016,.018)),((gx,-1.12,gz+s*.17),(.004,.004))],8,ref=V((1,0,0))),SI,W,sub=0,smooth=False); c.add(*spike((gx,-.62,gz+s*.15),(gx,-.6,gz+s*.22),(gx,-.52,gz+s*.3),.02,.6),SI,W,sub=0,smooth=False)
    c.add(*ell((gx,-.78,gz),(.075,.085,.075),12,9),lambda p:mix(hexc(0xf2e4ff),hexc(0xa56bff),K((p-V((gx,-.78,gz))).length,.0,.085)),W,sub=0,glow=True)
    c.add(*loft([((gx+math.cos(a)*.115,-.78+math.sin(a)*.03,gz+math.sin(a)*.115),(.007,.007)) for a in[2*math.pi*i/20 for i in range(21)]],5),hexc(0xffd68a),W,sub=0,smooth=False)
# ---- from the northern road ----
def saltedge(c): # a blade grown from one crystal, held in caravan brass
    grip(c,-.28,.1,.021,hexc(0x9a2f22),BRZ); c.add(*boxm((gx,.31,gz),(.05,.06,.06),(45,0,0)),hexc(0x66f0e2),W,sub=0,smooth=False,glow=True)
    c.add(*loft([((gx+math.cos(a)*.03,-.14,gz+math.sin(a)*.13),(.016,.016)) for a in[2*math.pi*i/18 for i in range(19)]],6,ref=V((0,1,0))),BRZ,W,sub=0,smooth=False)
    flat(c,[(.13,.05),(.3,.085),(.42,.06),(.7,.1),(.9,.07),(1.2,.085),(1.52,-.02),(1.22,-.06),(1.0,-.035),(.72,-.085),(.5,-.05),(.3,-.075),(.13,-.05)],.026,lambda p:mix(hexc(0xc08a80),hexc(0xfff2ec),K(-p.y,.1,1.2)),hexc(0xffffff),.35); zig(c,[(.22,0),(.5,.01),(.8,.0),(1.1,.01),(1.35,0)],.008,hexc(0x66f0e2),.02)
    for y,z,l in((.2,.07,.2),(.24,-.07,.17),(.34,.06,.12)): c.add(*spike((gx,-y,gz+z*.6),(gx,-y-l*.4,gz+z*1.7),(gx,-y-l,gz+z*2.2),.028,.7,4,4),hexc(0xf6dcd4),W,sub=0,smooth=False)
def shears_(c): # one half of a pair of midwife's shears in each hand
    c.add(*loft([((gx,.13+.085*math.sin(a),gz+.075*math.cos(a)),(.014,.014)) for a in[2*math.pi*i/16 for i in range(17)]],6,ref=V((1,0,0))),hexc(0x5a4a6a),W,sub=0); grip(c,-.06,.12,.018,hexc(0x5a2a5e),hexc(0xe8dccc),(gx,gz),W)
    flat(c,[(.12,.04),(.3,.075),(.62,.055),(.92,-.03),(.6,-.03),(.3,-.035),(.12,-.03)],.014,lambda p:mix(hexc(0x4a4658),hexc(0xb8b4cc),K(-p.y,.1,.8)),hexc(0xfff4ff),.72); zig(c,[(.2,.015),(.4,.022),(.62,.01)],.006,hexc(0xff6ab0),.0155); c.add(*lathe([(.03,-.02),(.03,.02),(.004,.024)],(gx,-.17,gz),(1,0,0),9),hexc(0xffd070),W,sub=0)
shears,shearsL=pair(shears_)
def mothwand(c): # a cocoon on a silver branch, and something inside it is nearly ready
    P=[(-.22,.01),(0,0),(.25,-.015),(.48,.02),(.62,0)]; c.add(*loft([((gx,-y,gz+z),(.024-.002*i,.024-.002*i)) for i,(y,z) in enumerate(P)],8,ref=V((1,0,0))),lambda p:mix(hexc(0x3a2c40),hexc(0xa898b0),.5+.5*math.sin(p.y*40)),W,sub=0); bands(c,(-.12,.0,.12),.03,hexc(0xe8dccc))
    c.add(*ell((gx,-.86,gz),(.085,.2,.085),12,10),lambda p:mix(hexc(0xeafff6),hexc(0x40c89a),.5+.5*math.sin(p.y*60)),W,sub=0,glow=True)
    for i in range(6): a=2*math.pi*i/6; c.add(*loft([((gx+math.cos(a+t*1.6)*r,-y,gz+math.sin(a+t*1.6)*r),(.009,.009)) for t,(r,y) in enumerate(((.02,.62),(.085,.72),(.105,.86),(.08,1.0),(.012,1.1)))],5),hexc(0xe8dccc),W,sub=0)
    for s in(1,-1): flat(c,[(.6,s*.02),(.7,s*.14),(.86,s*.32),(1.02,s*.36),(.98,s*.22),(.84,s*.1)][::s],.008,lambda p:mix(hexc(0x7a2a62),hexc(0xf0d8b0),K(abs(p.z-gz),.05,.25)),hexc(0xff8ac0),.8)
def cleaver(c): # the carving knife of the house of Harrow
    shaft(c,-.55,.45,.022,WOODD); bands(c,(-.5,-.3,-.1,.1,.4),.032,BRZ); c.add(*lathe([(.045,-.02),(.06,0),(.04,.05),(.0,.06)],(gx,.56,gz),(0,1,0),9),BRZ,W,sub=0)
    flat(c,[(.42,.05),(.52,.12),(1.36,.15),(1.46,.06),(1.42,-.02),(1.46,-.18),(1.34,-.32),(1.0,-.36),(.66,-.3),(.54,-.12),(.42,-.05)],.026,lambda p:mix(hexc(0x7a1018),hexc(0x8c8c98),K(p.z,gz-.3,gz+.02)),hexc(0xffe8e0),.82)
    for y in(.68,.92,1.16): c.add(*lathe([(.036,-.028),(.036,.028),(.002,.029)],(gx,-y,gz+.07),(1,0,0),9),INK,W,sub=0)
    zig(c,[(.62,-.05),(.8,-.09),(1.0,-.05),(1.2,-.1),(1.34,-.06)],.008,hexc(0xff3a28),.0275)
    for i in range(3): c.add(*spike((gx,-.44,gz+.03*i-.03),(gx+.02,-.4,gz-.1-.04*i),(gx+.03,-.34+.04*i,gz-.26-.05*i),.02,.4),CRIMD,W,sub=0,smooth=False)
def gorehook(c): # a hook for the gutters, on a long pole
    P=[(-.86,-.0),(0,0),(.7,.0),(1.05,.05)]; c.add(*loft([((gx,-y,gz+z),(.02,.02)) for y,z in P],8,ref=V((1,0,0))),hexc(0x3a2024),W,sub=0); bands(c,(-.84,-.14,.12,.6,.9),.028,IRON)
    N=20; out=[]; inn=[]
    for i in range(N): t=i/(N-1); a=-.3+2.75*t; r=.62-.12*t; w=.16*(1-t)**.7*(.45+t)+.004; out.append((.5+r*math.cos(a),.08+r*math.sin(a)*1.12)); inn.append((.5+(r-w)*math.cos(a),.08+(r-w)*math.sin(a)*1.12))
    flat(c,out+inn[::-1],.016,lambda p:mix(hexc(0x5a0c14),hexc(0x7c7c88),K(p.z,gz+.1,gz+.65)),hexc(0xffd8d0),.86)
    for i in range(4): t=.2+.13*i; a=-.3+2.75*t; r=.62-.12*t; q=lambda k,d=0:(gx,-(.5+(r+k)*math.cos(a+d)),gz+.08+(r+k)*math.sin(a+d)*1.12); c.add(*spike(q(-.03),q(.06),q(.13,.16),.032,.7,5,5),IRON,W,sub=0,smooth=False)
    zig(c,[(1.02,.2),(.98,.36),(.88,.5),(.74,.6)],.008,hexc(0xff3a28),.0175); chain(c,[(gx,-.62,gz+.02),(gx+.01,-.64,gz-.12),(gx,-.7,gz-.26),(gx,-.72,gz-.38)],.013,IRON,W); c.add(*spike((gx,-.72,gz-.38),(gx,-.8,gz-.48),(gx,-.9,gz-.4),.02,.6),IRON,W,sub=0,smooth=False)
def sinewbow(c): # iron limbs, and a string nobody has asked about
    grip(c,-.1,.1,.027,hexc(0x3a2024),IRON); T=bow_(c,.84,1.3,lambda p:mix(hexc(0x7a1a20),hexc(0x54545e),K(abs(p.y),0,.7)),hexc(0xd8d0d0),.024,.062)
    for s in(1,-1):
        for t in(.22,.55): y=s*(.07+.84*t); z=-.03-.13*math.sin(t*2.3)+.36*t*t; c.add(*boxm((gx,-y,gz+z),(.062,.05,.085)),IROND,W,sub=0,smooth=False)
        c.add(*spike((gx,-s*T[0][0]*.98,gz+T[0][1]),(gx,-s*(T[0][0]+.07),gz+T[0][1]),(gx,-s*(T[0][0]+.12),gz+T[0][1]-.12),.03,.8),IRON,W,sub=0,smooth=False); zig(c,[(s*(.07+.84*t),-.03-.13*math.sin(t*2.3)+.36*t*t) for t in(.08,.2,.34,.46)],.007,hexc(0xff5a28),.0265)
    turned(c)
def sunmask(c):
    o,hc,hr=shell(c,lambda q:q[2]<.36-.1*abs(q[0]) and q[1]<.0,.018,lambda p:mix(BRZD,BRZ,K(p.z,1.52,1.8)),.01); bv=bvh_of(o); F=['head']
    for k in(1,-1): c.add(*decal(bv,(k*.046,1.69),[(k*(.046+a),1.69+z) for a,z in((-.03,-.004),(0,.008),(.036,.004),(.0,-.012))],.004),hexc(0x66f0e2),F,sub=0,front=True,glow=True); c.add(*decal(bv,(k*.05,1.63),[(k*(.05+a),1.63+z) for a,z in((-.006,.03),(.006,.03),(.0,-.05))],.004),hexc(0x66f0e2),F,sub=0,front=True,glow=True)
    for i in range(11): a=R(-20+220*i/10); q=V((math.cos(a),0,math.sin(a))); l=.2 if i%2 else .13; o_=V((0,-.045,1.69)); c.add(*spike(o_+q*.125,o_+q*(.13+l*.5),o_+q*(.13+l),.03,.3,4,4),BRZ,F,sub=0,smooth=False)
    c.add(*lathe([(.0,.03),(.022,.022),(.03,.0)],(0,-.17,1.77),(0,-1,.2),10),hexc(0x9a2f22),F,sub=0,front=True)
def muzzle(c):
    o,hc,hr=shell(c,lambda q:q[2]<.1 and q[1]<.1,.016,lambda p:mix(LEATHD,hexc(0x6a2a26),K(p.z,1.5,1.7)),.01); bv=bvh_of(o); F=['head']
    c.add(*spike((0,-.12,1.62),(0,-.2,1.6),(0,-.26,1.58),.075,.75,9,7),lambda p:mix(LEATHD,hexc(0x7a3028),K(-p.y,.1,.26)),F,sub=0,smooth=False)
    for y,r in((-.16,.076),(-.21,.062)): c.add(*loft([((math.cos(a)*r,y,1.605+math.sin(a)*r),(.009,.012)) for a in[2*math.pi*i/14 for i in range(15)]],5,ref=V((0,1,0))),IRON,F,sub=0,smooth=False)
    for i in range(6): x=(i-2.5)*.02; c.add(*spike((x,-.235+abs(x)*.7,1.6),(x,-.255+abs(x)*.7,1.57),(x,-.25+abs(x)*.7,1.53-.02*(i%2)),.012,.8,4,4),BONE,F,sub=0,smooth=False)
    for k in(1,-1): c.add(*spike((k*.09,.0,1.8),(k*.13,.0,1.92),(k*.1,.02,2.02),.05,.7,5,5),hexc(0x4a1c1c),F,sub=0,smooth=False); c.add(*decal(bvh_of(c.parts[0][0]) if 0 else bv,(k*.05,1.62),[(k*(.05+a),1.62+z) for a,z in((-.01,.02),(.02,.02),(.02,-.02),(-.01,-.02))],.004),hexc(0xff3a28),F,sub=0,front=True,glow=True)
def butcherpl(c):
    slab(c,3,.125,.18,.045,hexc(0x4a1216),hexc(0x9a2a2a)); 
    for i in range(3): y=(i-1)*.075; c.add(*loft([((-.2,y,1.44),(.011,.011)),((-.22,y,1.54),(.011,.011)),((-.27,y,1.6),(.011,.011)),((-.34,y,1.585),(.011,.011)),((-.36,y,1.53),(.009,.009)),((-.32,y,1.5),(.002,.002))],5,ref=V((0,1,0))),IRON,S,sub=0,smooth=False)
    
ITEMS={**{k:(f,'weapon') for k,f in dict(staff=staff,glaive=glaive,spade=spade_,hook=hook,maul=maul,tithe=tithe,tollham=tollham,anchor=anchor,pick=pick,scythe=scythe,verger=verger,fenscythe=fenscythe,nails=nails,fangs=fangs,reedbow=reedbow,ribbow=ribbow,wickwand=wickwand,choirwand=choirwand,saltedge=saltedge,shears=shears,mothwand=mothwand,cleaver=cleaver,gorehook=gorehook,sinewbow=sinewbow).items()},**{k:(f,'head') for k,f in dict(eelbone=eelbone,crown=crown,visor=visor,ramskull=ramskull,sackhood=sackhood,sunmask=sunmask,muzzle=muzzle).items()},**{k:(f,'uarmR') for k,f in dict(bogiron=bogiron,waxhide=waxhide,gravepl=gravepl,butcherpl=butcherpl).items()},**dict(nailsL=(nailsL,'handL'),fangsL=(fangsL,'handL'),shearsL=(shearsL,'handL'))}
def dump(c,bone):
    me=c.ob.data; mw=c.ob.matrix_world; col=me.color_attributes['Col'].data; me.calc_loop_triangles(); cn=me.corner_normals; key={}; P=[];N=[];C=[];I=[]
    enc=lambda x:int(round(255*max(0,min(1,(1.055*x**(1/2.4)-.055) if x>.0031308 else 12.92*x))))
    for t in me.loop_triangles:
        g=1 if me.materials[t.material_index].name.startswith('glow') else 0
        for l in t.loops:
            v=me.loops[l].vertex_index; n=cn[l].vector; p=me.vertices[v].co; q=col[v].color; n8=tuple(int(round(127*a)) for a in(n.x,n.z,-n.y)); k=(v,n8,g)
            if k not in key: key[k]=len(P)//3; P+=[p.x,p.z,-p.y]; N+=n8; C+=[enc(q[0]),enc(q[1]),enc(q[2]),255*g]
            I.append(key[k])
    b=lambda a,t:base64.b64encode(np.array(a,t).tobytes()).decode(); return dict(bone=bone,p=b(P,'<f4'),n=b(N,'i1'),c=b(C,'u1'),i=b(I,'<u2'),tris=len(I)//3)
if __name__=='__main__':
    out={}; only=[x for x in sys.argv[1:] if x!='prev']
    for k,(f,bone) in ITEMS.items():
        if only and k not in only: continue
        fresh(); random.seed(5); c=blank(k); f(c); c.finish(); out[k]=dump(c,bone)
        if 'prev' in sys.argv:
            z=1.05 if bone in('weapon','handL') else 1.85 if bone=='head' else 1.62
            preview(c,f'/tmp/g_{k}',((-3.2,-.55,1.2),) if bone in('weapon','handL') else ((-.5,-1.3,z+.1),),None,0,(420,260) if bone in('weapon','handL') else (260,260),z,45 if bone in('weapon','handL') else 60)
    json.dump(out,open('/tmp/gear_'+('_'.join(only) or 'all')+'.json','w')); print({k:v['tris'] for k,v in out.items()})
