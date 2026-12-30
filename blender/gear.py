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
ITEMS={**{k:(f,'weapon') for k,f in dict(staff=staff,glaive=glaive,spade=spade_,hook=hook,maul=maul,tithe=tithe,tollham=tollham,anchor=anchor,pick=pick,scythe=scythe).items()},**{k:(f,'head') for k,f in dict(eelbone=eelbone,crown=crown,visor=visor,ramskull=ramskull,sackhood=sackhood).items()},**{k:(f,'uarmR') for k,f in dict(bogiron=bogiron,waxhide=waxhide,gravepl=gravepl).items()}}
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
            z=1.05 if bone=='weapon' else 1.85 if bone=='head' else 1.62
            preview(c,f'/tmp/g_{k}',((-3.2,-.55,1.2),) if bone=='weapon' else ((-.5,-1.3,z+.1),),None,0,(420,260) if bone=='weapon' else (260,260),z,45 if bone=='weapon' else 60)
    json.dump(out,open('/tmp/gear_'+('_'.join(only) or 'all')+'.json','w')); print({k:v['tris'] for k,v in out.items()})
