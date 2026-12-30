"""The Reedmarsh as a night diorama, rendered in Blender for the game's map screen.
usage: worldmap.py out.png [width] [samples]   also writes out.json with where each place lands on the picture (percent)"""
import bpy, math, random, sys, json
import numpy as np
from mathutils import Matrix, Euler, Vector, noise
OUT=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 1200; SPP=int(sys.argv[3]) if len(sys.argv)>3 else 24
random.seed(5); rn=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
PL={'stilt':(4.0,6.2),'causeway':(8.9,10.4),'works':(14.0,6.6),'reeds':(17.6,11.6),'chapel':(21.6,6.8),'tower':(9.6,3.0),'crag':(4.0,13.2)}
def hx(h): return tuple(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92 for c in((h>>16)&255,(h>>8)&255,h&255))
# ---------- one mesh per material, built from simple shapes ----------
class B:
    def __init__(s): s.v=[];s.f=[];s.c=[];s.n=0
    def add(s,vs,fs,col,M=None):
        if M is not None: vs=[M@Vector(v) for v in vs]
        s.v+=[tuple(v) for v in vs]; s.f+=[tuple(i+s.n for i in f) for f in fs]; k=rn(.86,1.12); s.c+=[tuple(x*k for x in col)]*len(fs); s.n+=len(vs)
def M(x,y,z,rx=0,ry=0,rz=0,sx=1,sy=1,sz=1): return Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@Matrix.Diagonal((sx,sy,sz,1))
BOXV=[(a,b,c) for a in(-.5,.5) for b in(-.5,.5) for c in(-.5,.5)]; BOXF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def ring(n,prof):
    v=[];f=[]
    for r,z in prof: v+=[(math.cos(i/n*math.tau)*r,math.sin(i/n*math.tau)*r,z) for i in range(n)]
    for k in range(len(prof)-1): f+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]; return v,f
wood,glow,metal,stone,oil=B(),B(),B(),B(),B()
def box(b,col,x,y,z,sx,sy,sz,rx=0,ry=0,rz=0): b.add(BOXV,BOXF,hx(col),M(x,y,z,rx,ry,rz,sx,sy,sz))
def cyl(b,col,x,y,z,r,h,rx=0,ry=0,rz=0,top=1,n=8): b.add(*ring(n,[(1,-.5),(top,.5)]),hx(col),M(x,y,z,rx,ry,rz,r,r,h))
def beam(b,col,p,q,r=.03):
    p,q=Vector(p),Vector(q); d=q-p; b.add(*ring(5,[(1,0),(.8,1)]),hx(col),Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Diagonal((r,r,d.length,1)))
def gable(b,col,x,y,z,sx,sy,h,rz=0,over=.12): # pitched roof, ridge along x
    a,c=sx/2+over,sy/2+over; b.add([(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-a*.94,0,h),(a*.94,0,h)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],hx(col),M(x,y,z,0,0,rz))
def spire(b,col,x,y,z,s,h,rx=0,ry=0,rz=0): b.add([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0),(0,0,h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],hx(col),M(x,y,z,rx,ry,rz))
BELL=[(.0,1.5),(.3,1.48),(.5,1.36),(.6,1.12),(.64,.8),(.72,.45),(.9,.15),(1.02,.02),(.98,-.04),(.8,.05)]
def bell(x,y,z,s,rx=0,ry=0): metal.add(*ring(20,[(max(r,.01),h) for r,h in BELL][::-1]),hx(0xb57a3c),M(x,y,z,rx,ry,0,s,s,s))
LIGHTS=[]
def light(x,y,z,col,e,r=.12): LIGHTS.append((x,y,z,col,e,r))
def lantern(x,y,z0,h=.7,col=0xffa040,e=14):
    beam(wood,0x2a221c,(x,y,z0-.1),(x+rn(-.03,.03),y,z0+h),.022); beam(wood,0x2a221c,(x,y,z0+h),(x+.14,y,z0+h),.016); box(glow,col,x+.14,y,z0+h-.1,.07,.07,.11); light(x+.14,y-.08,z0+h-.1,col,e,.04)
def tree(x,y,z,s,b=wood):
    def grow(p,d,l,r,n):
        q=p+d*l; beam(b,0x1d1a1a,p,q,r)
        if n:
            for _ in range(2 if n>2 else 3): grow(q,(d+Vector((rn(-.8,.8),rn(-.8,.8),rn(-.1,.55)))).normalized(),l*rn(.6,.82),r*.62,n-1)
    grow(Vector((x,y,z-.05)),Vector((rn(-.18,.18),rn(-.18,.18),1)).normalized(),.34*s,.05*s,4)
# ---------- six biomes ----------
BIO={'stilt':(0x33422e,2.3),'causeway':(0x2f6f6c,2.6),'works':(0x17110f,2.7),'reeds':(0xa87a26,3.0),'chapel':(0x5c4a92,2.7),'tower':(0xdce8fa,2.7),'crag':(0x4e5c74,3.1)}
def bio(x,y): # which biome a spot belongs to, and how strongly
    b=max(((1.45-math.hypot(x-PL[k][0],(y-PL[k][1])*1.25)/r*1.3,k) for k,(c,r) in BIO.items())); return b[1],max(0,min(1,b[0]+noise.noise((x*1.7,y*1.7,31.))*.35))
# ---------- land ----------
ISL=[(3.6,14.0,3.2,2.1),(4.0,6.0,2.3,1.55),(8.7,10.2,2.4,1.25),(14.0,6.3,2.5,1.75),(17.6,11.3,2.9,1.6),(21.6,6.4,2.3,1.8),(9.6,2.8,2.5,1.45),(17.6,1.5,3.0,1.0),(13.6,3.0,.8,.45),(12.2,9.6,.7,.4),(19.3,9.0,.8,.4),(6.3,5.0,.6,.35),(3.2,1.6,1.7,.8),(2.6,11.6,2.1,1.0),(12.9,14.0,2.6,.9),(23.4,12.4,1.6,1.1),(22.8,1.7,1.6,.9),(-2.5,8,1.8,2),(27,9,1.6,2),(27,3,1.5,1.2),(-2,3,1.4,1.2)]
PEAKS=[(3.1,15.2,1.7,2.5),(4.9,15.0,1.25,1.7),(1.5,14.8,1.3,1.5),(6.1,14.7,.9,.9),(2.2,13.6,.8,.6),(.3,15.4,1.1,1.1)]
def MT(x,y): # the mountain
    h=0
    for a,b,r,t in PEAKS:
        d=math.hypot(x-a,(y-b)*1.15)/r
        if d<1: k=1-d; h=max(h,t*(k**1.25)*(1+.35*noise.ridged_multi_fractal((x*1.3,y*1.3,5.),1.,2.,4,1.,2.)*.35-.2)+noise.noise((x*4,y*4,1.))*.09*k)
    return max(0,h)
def H(x,y):
    h=-1.
    for cx,cy,a,b in ISL:
        d=math.hypot((x-cx)/a,(y-cy)/b); h=max(h,1-d)
    n=noise.noise((x*.9,y*.9,1.3))*.30+noise.noise((x*2.3,y*2.3,4.))*.13+noise.noise((x*6,y*6,9.))*.035
    t=(h*.95+n*.85); return max(-.6,min(.34,t*.62))+ (noise.noise((x*3.4,y*3.4,2.))*.05 if t>.1 else 0)+MT(x,y)
def terrain():
    nx,ny=560,330; xs=np.linspace(-6,31,nx); ys=np.linspace(-3,18,ny); v=[(x,y,H(x,y)) for y in ys for x in xs]
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    me=bpy.data.meshes.new('land'); me.from_pydata(v,[],f); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); mud,moss,hi,sand=map(hx,(0x241e18,0x2f4229,0x55683f,0x45392a)); cols=[]
    for x,y,z in v:
        k=min(1,max(0,(z-.02)/.10)); g=noise.noise((x*2.1,y*2.1,7.))*.5+.5; c=[m+(s-m)*max(0,min(1,(z+.02)/.05)) for m,s in zip(mud,sand)]; t=[m+(h-m)*g for m,h in zip(moss,hi)]; c=[p+(q-p)*k for p,q in zip(c,t)]
        w=0
        for px,py in PL.values(): w=max(w,1-math.hypot(x-px,(y-py)*1.3)/1.15) # trodden ground around each place
        w=max(0,min(1,w*1.6+noise.noise((x*3,y*3,3.))*.4)); bk,bw=bio(x,y); c=[p+(q-p)*w*(.75 if bk in('stilt',) else .3) for p,q in zip(c,hx(0x57483a))]; v_=.8+.4*g; c=[p+(q*v_-p)*bw*(.92 if z>-.05 else .5) for p,q in zip(c,hx(BIO[bk][0]))]; 
        if bk=='crag' and z>.3: # bare rock with snow lying where it is flat enough
            s_=max(0,min(1,(z-.55+noise.noise((x*3.,y*3.,8.))*.5)*2.2)); sl=abs(H(x+.07,y)-H(x-.07,y))+abs(H(x,y+.07)-H(x,y-.07)); s_*=max(.0,min(1,1.55-sl*3.4)); c=[p+(q-p)*.8 for p,q in zip(c,hx(0x3a4456))]; c=[p+(q-p)*s_ for p,q in zip(c,hx(0xdfe9fa))]
        cols+=[*c,1]
    a.data.foreach_set('color',cols); me.polygons.foreach_set('use_smooth',[True]*len(f)); return link(me,mat('land',rough=.95))
def link(me,m):
    o=bpy.data.objects.new(me.name,me); sc.collection.objects.link(o); me.materials.append(m); return o
def mat(name,rough=.8,metal=0,emit=0,col=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; p=n.nodes.get('Principled BSDF')
    if col: p.inputs['Base Color'].default_value=(*col,1)
    else:
        a=n.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; n.links.new(a.outputs[0],p.inputs['Base Color'])
        if emit: n.links.new(a.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; return m
def flush(b,name,m,smooth=False):
    me=bpy.data.meshes.new(name); me.from_pydata(b.v,[],b.f); a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); cols=[]
    for f,c in zip(b.f,b.c): cols+=[*c,1]*len(f)
    a.data.foreach_set('color',cols); 
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(b.f))
    return link(me,m)
G=lambda x,y:max(.0,H(x,y))
# ---------- Stiltmere ----------
def hut(x,y,s,rz,roof=0x5d5136,lit=True):
    c,n=math.cos(rz),math.sin(rz); P=lambda u,v:(x+(u*c-v*n)*s,y+(u*n+v*c)*s); z=.62*s
    for u in(-.42,0,.42):
        for v in(-.32,.32): p=P(u,v); beam(wood,0x241d18,(p[0]+rn(-.03,.03),p[1],-.3),(*p,z),.03*s)
    box(wood,0x3b3027,x,y,z,1.2*s,.95*s,.05*s,0,0,rz); box(wood,0x54412f,x,y,z+.27*s,.95*s,.7*s,.5*s,0,0,rz); gable(wood,roof,x,y,z+.5*s,.95*s,.7*s,.42*s,rz,.14*s)
    for k in range(9): # thatch strips
        u=-.55+k*.137
        for v in(-1,1): a=P(u,v*.5); b=P(u,0); beam(wood,0x7a6a44 if k%2 else 0x4e4430,(*a,z+.47*s),(*b,z+.93*s),.02*s)
    for u in(-.24,.22): p=P(u,-.36); box(glow,0xffa03c,*p,z+.27*s,.17*s,.03*s,.2*s,0,0,rz)
    p=P(.0,-.62); light(p[0],p[1],z+.25*s,0xff9438,24*s*s,.1); beam(wood,0x3b3027,(*P(.36,-.48),z),(*P(.36,-.95),-.05),.035*s)
x,y=PL['stilt']
for dx,dy,s,r in[(-1.15,.35,.85,.25),(.0,.95,1.05,-.05),(1.2,.5,.9,-.3),(-1.9,-.5,.7,.7),(1.95,-.35,.72,-.7),(-.8,1.75,.7,.1),(.95,1.75,.75,-.2)]: hut(x+dx,y+dy,s,r)
def walk(a,b,z=.24,w=.3):
    a,b=Vector((*a,z)),Vector((*b,z)); d=b-a; n=int(d.length/.11); r=math.atan2(d.y,d.x)
    for i in range(n+1):
        if rn(0,1)<.07: continue
        p=a+d*(i/n); box(wood,0x5b4a38 if i%3 else 0x443627,p.x,p.y,z+rn(-.012,.012),.085,w,.03,rn(-.05,.05),0,r+rn(-.06,.06))
        if i%5==0:
            for q in(-1,1): beam(wood,0x241d18,(p.x-math.sin(r)*q*w/2,p.y+math.cos(r)*q*w/2,-.3),(p.x-math.sin(r)*q*w/2,p.y+math.cos(r)*q*w/2,z+rn(.02,.16)),.02)
walk((x-2.4,y-.95),(x+2.6,y-.8)); walk((x+.1,y-.8),(x+.1,y+.5)); walk((x+.1,y-.85),(x+.5,y-2.3)); lantern(x-.35,y-.75,.24); lantern(x+1.35,y-.7,.24); lantern(x+.65,y-2.2,.24)
def boat(x,y,r,s=1,col=0x3d2f24,roll=0):
    prof=[(-1,0,.12),(-.7,.2,.03),(-.2,.28,0),(.35,.27,0),(.8,.17,.04),(1.05,0,.16)]; v=[];f=[]
    for a,w,z in prof: v+=[(a,-w,z+.2),(a,-w*.6,z),(a,w*.6,z),(a,w,z+.2)]
    for i in range(5): f+=[(i*4+k,i*4+4+k,i*4+5+k,i*4+1+k) for k in range(3)]
    f2=[t[::-1] for t in f]; wood.add(v,f+f2,hx(col),M(x,y,-.03,roll,0,r,.62*s,.62*s,.62*s)); box(wood,0x54412f,x,y,.07*s,.08*s,.3*s,.02,roll,0,r)
boat(x+.95,y-2.2,.5); boat(x-1.5,y-1.7,-.3,.9); boat(x-2.9,y+.4,1.2,.8)
bell(x+2.5,y-1.35,.02,.34,.35,-.5)
# ---------- Drowned Causeway ----------
x,y=PL['causeway']
for i in range(17):
    X=x-4.0+i*.5; Y=y+.28*math.sin(i*.45)+.1; gone=i in(8,9); tilt=.35 if i==7 else -.3 if i==10 else rn(-.03,.03); z=.42-(.28 if i in(7,10) else 0)
    if gone: box(stone,0x59656c,X,Y-.1+rn(-.3,.3),.0,.4,.5,.16,rn(-.5,.5),rn(-.5,.5),rn(0,3)); continue
    box(stone,0x6a767d,X,Y,z,.49,.72,.14,0,tilt,.12*math.cos(i*.45)); 
    if i%2==0: box(stone,0x4d585f,X,Y,.05,.22,.62,.85); box(stone,0x59656c,X,Y,.32,.34,.68,.1)
    for q in(-1,1):
        if rn(0,1)<.72: box(stone,0x7b878d,X,Y+q*.33,z+.13,.44,.07,.14,0,tilt+rn(-.05,.05),0)
for i in(0,4,12,16): X=x-4+i*.5; lantern(X,y+.28*math.sin(i*.45)-.2,.5,.55,0x58ffe0,13)
for X in(x-1.0,x+1.75): box(stone,0x5a666d,X,y+.1,.75,.34,.34,1.1); spire(stone,0x343f47,X,y+.1,1.3,.24,.42); box(glow,0x58ffe0,X,y-.08,1.02,.1,.03,.18)
boat(x+.45,y-1.0,.25,1.25,0x2c2a28); beam(wood,0x2a221c,(x+.95,y-.9,.1),(x+1.0,y-.9,.95),.022); box(glow,0x58ffe0,x+1.05,y-.92,.82,.09,.09,.13); light(x+1.05,y-1.05,.82,0x58ffe0,22,.05); cyl(wood,0x1d2b2c,x+.35,y-1.02,.34,.1,.5,top=.5); cyl(wood,0x8b7a4a,x+.35,y-1.02,.64,.2,.09,top=.08)
# ---------- Lamp-oil Works ----------
x,y=PL['works']
box(stone,0x4c3a32,x+.1,y+.75,.55,2.3,1.1,1.0); gable(wood,0x33262a,x+.1,y+.75,1.05,2.3,1.1,.55)
box(stone,0x43322c,x-1.45,y+.45,.42,.9,.9,.75); gable(wood,0x33262a,x-1.45,y+.45,.8,.9,.9,.4,1.57)
for k in range(5): box(glow,0xff9a35,x-.75+k*.42,y+.19,.6,.2,.03,.36)
box(glow,0xff7a22,x+.1,y+.19,.28,.0,.0,.0)
for dx,dy,h,r in[(-.65,1.35,2.5,.2),(.25,1.6,3.0,.24),(1.05,1.3,2.2,.19)]:
    cyl(stone,0x5a4038,x+dx,y+dy,h/2,r,h,top=.72,n=14); cyl(stone,0x2a201e,x+dx,y+dy,h-.1,r*.92,.16,n=14); cyl(oil,0xff5a10,x+dx,y+dy,h+.02,r*.6,.05,n=12); light(x+dx,y+dy-.2,h+.25,0xff6a20,16,.1)
for dx,dy,s in[(-1.5,-.75,.36),(-.55,-.95,.42),(1.55,-.35,.46),(2.0,.55,.36)]:
    cyl(wood,0x4a3024,x+dx,y+dy,.05+.55*s,s,1.1*s,n=18); cyl(metal,0x3a2a22,x+dx,y+dy,.05+.3*s,s*1.04,.1*s,n=18); cyl(metal,0x3a2a22,x+dx,y+dy,.05+.92*s,s*1.04,.1*s,n=18); cyl(oil,0xf06a0c,x+dx,y+dy,.05+1.08*s,s*.88,.05*s,n=18); light(x+dx,y+dy-.1,.35+1.1*s,0xff6a10,9,.2)
for _ in range(26): a,b=rn(-1.9,2.2),rn(-1.5,.0); cyl(wood,random.choice((0x6e4a2e,0x5a3a26)),x+a,y+b,G(x+a,y+b)+.08,.075,.17,n=8,rx=random.choice((0,0,1.57)),rz=rn(0,3))
beam(wood,0x2a201c,(x-.55,y-.95,.55),(x-.4,y+.2,.8),.04); beam(wood,0x2a201c,(x+1.55,y-.35,.6),(x+1.0,y+.3,.85),.04)
# ---------- Whispering Reeds ----------
x,y=PL['reeds']; reed=B()
def blade(b,X,Y,h,col,w=.02):
    z=max(-.1,H(X,Y)); a=rn(0,6.3); l=rn(.05,.28)*h; dx,dy=math.cos(a)*l,math.sin(a)*l; r=rn(0,3.1); u,v=math.cos(r)*w,math.sin(r)*w
    b.add([(X-u,Y-v,z),(X+u,Y+v,z),(X+dx*.3-u,Y+dy*.3-v,z+h*.55),(X+dx*.3+u,Y+dy*.3+v,z+h*.55),(X+dx,Y+dy,z+h)],[(0,1,3,2),(2,3,4)],hx(col))
n=0
while n<9000:
    X,Y=x+random.gauss(0,1.5),y+random.gauss(0,.78); d=math.hypot((X-x+.05)/1.0,(Y-y+.45)/.62)
    if d<1.0 or abs(X-x)>3.1 or Y<y-1.1 and abs(X-x)<.5: continue
    blade(reed,X,Y,rn(.65,1.35),random.choice((0xd8a63c,0xe8c25a,0xb8842a,0x9a6a24))); n+=1
for i,(dx,dy,s) in enumerate([(-.6,.1,1),(.62,.15,.9),(0,.62,1.15)]): # straw figures
    X,Y=x+dx,y+dy-.1; beam(wood,0x2c281a,(X,Y,0),(X+rn(-.05,.05),Y,1.15*s),.03); beam(wood,0x2c281a,(X-.33*s,Y,.85*s),(X+.33*s,Y,.9*s),.025); cyl(wood,0x8a7a48,X,Y,.62*s,.2*s,.55*s,top=.45); cyl(wood,0xa39358,X,Y,1.12*s,.1*s,.18*s); cyl(wood,0x4d4326,X,Y,1.27*s,.19*s,.14*s,top=.1)
lantern(x-.95,y-.75,.15,.75,0xd8ff70,16); lantern(x+.95,y-.7,.15,.75,0xd8ff70,16); light(x,y,1.2,0xc8e070,28,.4)
# ---------- Sunken Chapel ----------
x,y=PL['chapel']
sk=(.05,-.07,.12); box(stone,0x656c7c,x-.55,y+.85,.5,2.0,1.05,1.05,*sk); gable(wood,0x2d3340,x-.57,y+.84,1.02,2.0,1.05,.75,.12)
box(stone,0x747b8b,x+.85,y+.95,1.05,.78,.78,2.3,.04,.09,.1); spire(wood,0x272d3a,x+.95,y+.93,2.2,.5,1.35,.04,.09,.1)
box(stone,0x14121c,x+.88,y+.55,1.75,.36,.06,.5,.04,.09,.1); bell(x+.9,y+.6,1.52,.17); beam(metal,0xb57a3c,(x+1.07,y+.9,3.5),(x+1.09,y+.9,3.85),.02); beam(metal,0xb57a3c,(x+.96,y+.9,3.7),(x+1.2,y+.9,3.72),.02)
for k in range(4): box(glow,0xff5a30 if k!=1 else 0xffb050,x-1.25+k*.44,y+.3-.05*k*.2,.58,.16,.04,.46,*sk)
for k in range(5): box(stone,0x596070,x-1.45+k*.46,y+.25,.4,.09,.2,.85,.18,0,.12)
box(stone,0x14121c,x+.8,y+.52,.42,.34,.06,.62,.04,.09,.1); light(x-.5,y-.1,.6,0xff5a30,46,.25); light(x+.85,y+.3,.5,0xff8a40,16,.1)
for i in range(58):
    a,b=rn(-2.1,2.0),rn(-1.7,.05)
    if H(x+a,y+b)<.03 or abs(a-.4)<.25: continue
    stone.add([(-.09,-.025,0),(.09,-.025,0),(.09,-.025,.2),(.045,-.025,.27),(-.045,-.025,.27),(-.09,-.025,.2),(-.09,.025,0),(.09,.025,0),(.09,.025,.2),(.045,.025,.27),(-.045,.025,.27),(-.09,.025,.2)],[(0,1,2,3,4,5),(11,10,9,8,7,6),(0,6,7,1),(1,7,8,2),(2,8,9,3),(3,9,10,4),(4,10,11,5),(5,11,6,0)],hx(random.choice((0x7e8794,0x646d7a,0x8d94a0))),M(x+a,y+b,G(x+a,y+b)-.02,rn(-.2,.2),rn(-.25,.25),rn(-.3,.3),*(rn(.8,1.35),)*3))
    if i%4==0: cyl(stone,0xd8c49c,x+a+.12,y+b-.06,G(x+a,y+b)+.04,.022,.08); box(glow,0xffb040,x+a+.12,y+b-.06,G(x+a,y+b)+.11,.022,.022,.05); 
    if i%9==0: light(x+a+.12,y+b-.1,.25,0xffa040,3.5,.03)
for a in(-1.9,-1.0,1.35,2.0): beam(metal,0x1c1a22,(x+a,y-1.55,0),(x+a,y-1.55,.55),.025)
# ---------- Toll House ----------
x,y=PL['tower']
cyl(stone,0x6b6358,x,y+.75,.95,.62,2.0,top=.8,n=8); cyl(stone,0x544d45,x,y+.75,1.98,.62,.12,n=8)
for i in range(8): # the open bell room, partly broken
    a=i/8*math.tau+.39; h=.75 if i not in(5,6) else .3; beam(stone,0x6b6358,(x+math.cos(a)*.46,y+.75+math.sin(a)*.46,2.0),(x+math.cos(a)*.46,y+.75+math.sin(a)*.46,2.0+h),.07)
wood.add([(-.62,-.62,0),(.62,-.62,0),(.62,.62,0),(-.62,.62,0),(-.1,.1,.95)],[(1,2,4),(2,3,4),(3,0,4)],hx(0xd4e0f2),M(x,y+.75,2.72,.03,.05,.4)); bell(x,y+.72,2.12,.3,.12,.16)
box(stone,0x5d554b,x-1.1,y+.55,.38,1.35,.85,.7); gable(wood,0xdfe9f8,x-1.1,y+.55,.72,1.35,.85,.5); box(stone,0x5d554b,x+1.0,y+.45,.33,1.0,.75,.6); gable(wood,0xdfe9f8,x+1.0,y+.45,.62,1.0,.75,.42)
for dx in(-1.45,-1.05,-.75): box(glow,0xffa848,x+dx,y+.11,.42,.16,.03,.24)
box(glow,0xffa848,x+.85,y+.06,.36,.2,.03,.22); box(glow,0xffa848,x,y+.12,1.3,.13,.05,.32); box(wood,0x2a1c16,x,y+.13,.32,.34,.06,.6)
light(x-1.05,y-.15,.5,0xffa040,30,.12); light(x+.9,y-.15,.45,0xffa040,18,.1); light(x,y+.3,2.35,0xffb050,20,.1)
for i in range(6): a=i/6*3.1; beam(wood,0x3a2418,(x+.1+math.cos(a)*.16,y-.65+math.sin(a)*.16,.12),(x+.1-math.cos(a)*.1,y-.65-math.sin(a)*.1,.32),.03)
cyl(glow,0xff7a20,x+.1,y-.65,.3,.12,.3,top=.1,n=6); light(x+.1,y-.75,.5,0xff7a24,34,.12); lantern(x-.75,y-.95,.2); lantern(x+1.2,y-.75,.2)
for i in range(12): a=i/12*math.tau; X,Y=x+1.55*math.cos(a),y-.3+1.15*math.sin(a)
for _ in range(26): # snowy pines and ice
    a,b=x+rn(-2.6,2.6),y+rn(-1.7,1.5)
    if H(a,b)<.05 or math.hypot(a-x,(b-y)*1.2)<1.55: continue
    for k in range(3): cyl(wood,0xe6effb if k else 0x9ab0c0,a,b,G(a,b)+.12+k*.14,.17-k*.045,.2,top=.12,n=7)
ice_=B()
for _ in range(70):
    a,b=x+rn(-3.4,3.4),y+rn(-2.6,2.4)
    if H(a,b)<-.05: r=rn(.08,.3); ice_.add([(math.cos(i/7*math.tau)*r*rn(.7,1.1),math.sin(i/7*math.tau)*r*rn(.6,1),0) for i in range(7)],[tuple(range(7))],hx(0xc8dcf2),M(a,b,.014,0,0,rn(0,6)))
x,y=PL['works']
for _ in range(34): # veins and pools of burning oil
    a,b=x+rn(-2.7,2.7),y+rn(-1.9,1.5); g=rn(0,6)
    if math.hypot(a-x,(b-y)*1.2)<1.1: continue
    for k in range(random.randint(4,11)):
        z=max(.015,H(a,b)+.015); r=rn(.035,.075); oil.add([(math.cos(i/7*math.tau)*r*1.5,math.sin(i/7*math.tau)*r,0) for i in range(7)],[tuple(range(7))],hx(random.choice((0xff5a10,0xff8a20,0xffb040))),M(a,b,z,0,0,g)); a+=math.cos(g)*.095; b+=math.sin(g)*.095; g+=rn(-.7,.7)
    if _%4==0: light(a,b,.3,0xff5a14,9,.15)
x,y=PL['chapel']
for _ in range(80): # coral and drowned crystal
    a,b=x+rn(-2.8,2.8),y+rn(-1.9,1.6); c=random.choice((0xd84a8a,0x8a5aff,0x3ac0e0,0xff8a5a))
    if math.hypot(a-x,(b-y)*1.2)<1.35: continue
    z=max(-.02,H(a,b))
    for k in range(5): g=rn(0,6.28); q=rn(.08,.26); beam(wood,c,(a,b,z),(a+math.cos(g)*q*.6,b+math.sin(g)*q*.6,z+q),.018)
    if _%7==0: light(a,b,.35,c,7,.1)
light(x-1.6,y-1.0,.8,0x8a6aff,26,.3); light(x+1.7,y-.9,.8,0x4ac8ff,22,.3)
x,y=PL['causeway']; light(x-2.2,y-.8,.9,0x3affe8,24,.3); light(x+2.4,y-.8,.9,0x3affe8,24,.3)
x,y=PL['reeds']; light(x-1.7,y-.9,1.2,0xffc050,34,.3); light(x+1.8,y-.9,1.2,0xffc050,34,.3)
# ---------- Bellfounder's Crag: the frozen foundry at the foot of the mountain ----------
def cragged(x,y):
    z=G(x,y); return z
CX,CY=PL['crag']; z=cragged(CX,CY)
box(stone,0x59667a,CX,CY+.1,z+.32,1.25,.72,.64); gable(wood,0xd2ddec,CX,CY+.1,z+.64,1.25,.72,.42,0,.1); box(glow,0xff9a3a,CX-.02,CY-.27,z+.24,.34,.03,.36); light(CX,CY-.5,z+.3,0xff8a30,16,.1)
cyl(stone,0x4c586a,CX+.48,CY+.25,z+.85,.15,.95,top=.8); light(CX+.48,CY+.25,z+1.4,0xff8a30,7,.06); cyl(glow,0xff7a26,CX+.48,CY+.25,z+1.33,.09,.04)
for a in(-1,1): beam(wood,0x2a241f,(CX-1.15+a*.34,CY-.1,cragged(CX-1.15,CY-.1)-.1),(CX-1.15+a*.12,CY-.1,z+1.15),.045)
beam(wood,0x2a241f,(CX-1.5,CY-.1,z+1.1),(CX-.8,CY-.1,z+1.1),.05); bell(CX-1.15,CY-.1,z+.5,.3)
box(stone,0x616e82,CX+1.15,CY-.15,z+.14,.5,.36,.28,0,0,.3); bell(CX+1.15,CY-.15,z+.28,.2,.5)
for i in range(9): u=i/8; xx=CX+.2+u*1.7; yy=CY-.55+math.sin(u*3)*.12; lantern(xx,yy,G(xx,yy),.42,0xffa040,3) if i%4==0 else box(wood,0x3b3027,xx,yy,G(xx,yy)+.03,.2,.3,.05,0,0,rn(-.3,.3))
for _ in range(34):
    xx,yy=rn(.8,6.9),rn(12.2,13.9)
    if math.hypot(xx-CX,yy-CY)>1.35 and G(xx,yy)>.06:
        zz=G(xx,yy); s_=rn(.5,.95)
        for q in range(4): cyl(wood,0x2c3f3c if q%2 else 0xc4d2e4,xx,yy,zz+(.18+q*.17)*s_,(.24-.05*q)*s_,.24*s_,top=.15,n=7)
        cyl(wood,0x2a211b,xx,yy,zz+.05,.03,.2)
# ---------- the drowned graveyard in the south-east, waiting for a later chapter ----------
bell(18.6,1.75,.2,.42,.5,.55)
for i in range(15): a,b=rn(15.6,20.2),rn(1.0,2.2); H(a,b)>.06 and box(stone,random.choice((0x6b7580,0x545f69)),a,b,G(a,b)+.1,.17,.05,.27,rn(-.3,.3),rn(-.3,.3),rn(-.5,.5))
hut(16.4,2.0,.8,.35,0x3d382c); lantern(17.3,1.2,.15)
for a,b,c in((15.6,2.2,2.6),(19.4,2.2,3.2),(20.0,1.5,2.4),(12.4,14.1,3.0),(14.2,14.2,2.6),(11.7,7.6,2.2),(23.2,12.6,3.2),(24.0,8.0,2.6),(19.2,9.1,2.2),(6.3,5.1,2.0),(11.7,2.9,2.4),(3.0,1.7,3.0),(22.9,1.8,3.2)): tree(a,b,G(a,b),c)
# ---------- scatter ----------
for _ in range(60):
    X,Y=rn(-2,27),rn(0,15.4)
    if H(X,Y)<.05 or min(math.hypot(X-a,(Y-b)*1.1) for a,b in PL.values())<1.85: continue
    z_=rn(1.6,3.0)
    if bio(X,Y)[0]!='crag': tree(X,Y,G(X,Y),z_)
k=0
while k<9000: # reeds along every shore
    X,Y=rn(-4,29),rn(-1,16); h=H(X,Y)
    if -.16<h<.07:
        k+=1; bk,bw=bio(X,Y)
        if bk=='works' and bw>.3: continue
        blade(reed,X,Y,rn(.16,.48),random.choice({'reeds':(0xd8a63c,0xb8862c,0xe8c060),'tower':(0xd8e4f4,0xa8b8d0,0xf2f8ff),'chapel':(0x8a5ac8,0x5a6ad8,0xc85a9a),'causeway':(0x2f8a7a,0x3fa088,0x1f6a68)}.get(bk if bw>.3 else '',(0x5d7446,0x7d8a52,0x46583a,0x8f8a55))),.014)
for _ in range(260):
    X,Y=rn(-3,28),rn(-1,16); h=H(X,Y)
    if -.1<h<.15: r=rn(.05,.17); stone.add(*ring(7,[(.5,-.4),(1,0),(.8,.45),(.3,.65)]),hx({'tower':0xd8e4f6,'works':0x241a17,'chapel':0x5a5490}.get(bio(X,Y)[0],random.choice((0x56636b,0x46525a,0x6b777d)))),M(X,Y,max(h,-.02),rn(-.3,.3),rn(-.3,.3),rn(0,3),r*rn(.8,1.5),r,r*.8))
for _ in range(26): X,Y=rn(-2,27),rn(0,15); (H(X,Y)<-.2) and beam(wood,0x1d1a18,(X,Y,-.2),(X+rn(-.1,.1),Y+rn(-.1,.1),rn(.15,.45)),.035)
for X,Y in((12.0,8.7),(11.6,4.7),(6.6,4.3),(16.3,8.8),(19.6,9.0),(6.2,8.4)): lantern(X,Y,-.05,.6,0xffa040,7)
# lily pads
pad=B()
for _ in range(420):
    X,Y=rn(-3,28),rn(-1,16)
    if H(X,Y)<-.12 and noise.noise((X*.6,Y*.6,20.))>.05: a=rn(.05,.13); pad.add([(0,0,0)]+[(math.cos(i/9*5.7)*a,math.sin(i/9*5.7)*a,0) for i in range(10)],[(0,i,i+1) for i in range(1,10)],hx(random.choice((0x3f6a45,0x55784a,0x2f5240))),M(X,Y,.012,0,0,rn(0,6)))
# ---------- build ----------
terrain(); flush(wood,'wood',mat('wood',.85)); flush(stone,'stone',mat('stone',.9)); flush(metal,'metal',mat('metal',.38,.85)); flush(glow,'glow',mat('glow',.8,0,2.6)); flush(oil,'oil',mat('oil',.4,0,1.5)); flush(reed,'reed',mat('reed',.8)); flush(pad,'pad',mat('pad',.45)); flush(ice_,'ice',mat('ice',.3))
w=bpy.data.meshes.new('water'); w.from_pydata([(-30,-20,0),(55,-20,0),(55,40,0),(-30,40,0)],[],[(0,1,2,3)]); wm=mat('water',.13,0,0,hx(0x0c2029)); link(w,wm); t=wm.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.2; nz.inputs['Detail'].default_value=4; tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,2.6,1); bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.24; bu.inputs['Distance'].default_value=.1
t.links.new(tc.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],nz.inputs['Vector']); t.links.new(nz.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
for x_,y_,z_,c,e,r in LIGHTS: l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=hx(c); l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=(x_,y_,z_); sc.collection.objects.link(o)
s=bpy.data.lights.new('moon','SUN'); s.energy=2.6; s.color=(.62,.78,1); s.angle=.03; o=bpy.data.objects.new('moon',s); o.rotation_euler=Euler((math.radians(38),math.radians(-34),0)); sc.collection.objects.link(o)
sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; bg=sc.world.node_tree.nodes.get('Background') or sc.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.06,.11,.17,1); bg.inputs[1].default_value=.9
# thin fog that thickens with distance
fv=bpy.data.meshes.new('fog'); a,b,c_,d,e_,f_=-20,45,-6,26,-.2,1.6; fv.from_pydata([(a,c_,e_),(b,c_,e_),(b,d,e_),(a,d,e_),(a,c_,f_),(b,c_,f_),(b,d,f_),(a,d,f_)],[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); fm=bpy.data.materials.new('fog'); fm.use_nodes=True; nt=fm.node_tree; nt.nodes.clear(); vo=nt.nodes.new('ShaderNodeVolumePrincipled'); vo.inputs['Color'].default_value=(.55,.7,.85,1); vo.inputs['Density'].default_value=.028; ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(vo.outputs[0],ou.inputs['Volume']); link(fv,fm)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); sc.collection.objects.link(co); sc.camera=co; cd.lens=54; T=Vector((12.75,7.3,0)); co.location=T+Vector((0,-25.5,24.5)); co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=5; cy.volume_bounces=0; cy.sample_clamp_indirect=4
sc.render.resolution_x=W; sc.render.resolution_y=int(W*.6); sc.render.resolution_percentage=100; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.75; sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wc
json.dump({k:[round(wc(sc,co,Vector((a,b-.95 if k!='causeway' else b-.55,.1))).x*100,2),round((1-wc(sc,co,Vector((a,b-.95 if k!='causeway' else b-.55,.1))).y)*100,2)] for k,(a,b) in PL.items()},open(OUT.replace('.png','.json'),'w'))
if '--noblend' not in sys.argv: bpy.ops.wm.save_as_mainfile(filepath='/tmp/worldmap.blend')
bpy.ops.render.render(write_still=True); print('done',open(OUT.replace('.png','.json')).read())
