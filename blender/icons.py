"""Every interface icon in Gravetoll, modelled and rendered in Blender.
usage: icons.py outdir size samples [name ...]"""
import bpy, math, random, sys, os
from mathutils import Vector, Euler, Matrix, noise
OUT=sys.argv[1]; SZ=int(sys.argv[2]); SPP=int(sys.argv[3]); ONLY=sys.argv[4:]; os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; pi=math.pi; tau=math.tau; sin,cos=math.sin,math.cos; rn=random.uniform
def hx(h): return tuple(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92 for c in((h>>16)&255,(h>>8)&255,h&255))
MATS={}
def mat(name,col,rough=.5,metal=0,emit=0,wear=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*hx(col),1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    if emit: p.inputs['Emission Color'].default_value=(*hx(col),1); p.inputs['Emission Strength'].default_value=emit; p.inputs['Base Color'].default_value=(0,0,0,1)
    if wear: # scratches and dents
        n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=7; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=wear; b.inputs['Distance'].default_value=.06; tc=t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'],n.inputs['Vector']); t.links.new(n.outputs[0],b.inputs['Height']); t.links.new(b.outputs[0],p.inputs['Normal'])
        r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.62; c=hx(col); r.color_ramp.elements[0].color=(*[q*.42 for q in c],1); r.color_ramp.elements[1].color=(*c,1); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],p.inputs['Base Color'])
    MATS[name]=m; return m
mat('bronze',0xe8a04e,.3,.92,0,.35); mat('bronzeD',0x9a5a24,.42,.9,0,.4); mat('gold',0xffc860,.22,.95,0,.15); mat('iron',0x5c6470,.42,.85,0,.45); mat('dark',0x2a2f38,.5,.7,0,.35); mat('steel',0xd0dae4,.2,.95,0,.2); mat('bone',0xe9dcb8,.62,0,0,.3); mat('boneD',0xb89f74,.7,0,0,.35)
mat('leather',0x8a4e28,.6,0,0,.45); mat('leatherD',0x4e2b18,.65,0,0,.4); mat('wood',0x7a5230,.65,0,0,.5); mat('red',0xb3161c,.45,0,0,.2); mat('blood',0x9c0a10,.14,0); mat('cloth',0x7e1420,.8,0,0,.3); mat('paper',0xe8d3a2,.8,0,0,.22); mat('ink',0x24160e,.8); mat('black',0x07080a,.9); mat('stone',0x8b95a0,.85,0,0,.6); mat('stoneD',0x566069,.9,0,0,.6); mat('teal',0x1f6a66,.4,.2)
mat('hot',0xff6a12,.5,0,1.5); mat('hot2',0xffc04a,.5,0,1.7); mat('hot3',0xfff0b8,.5,0,1.6); mat('soul',0x2fe6c6,.5,0,1.15); mat('soul2',0xc9fff2,.5,0,1.35); mat('ice',0x7fd4ff,.18,.1,.55); mat('ice2',0xe6f8ff,.2,.0,.9); mat('violet',0xa56bff,.4,0,1.1); mat('storm',0x9fe8ff,.4,0,1.6); mat('green',0xb8ff5a,.4,0,1.2); mat('wheat',0xe9b23c,.55,0,0,.2); mat('water',0x2a86a8,.12,.1); mat('moon',0xff4a36,.6,0,1.0)
def ob(me,m,smooth=True,bev=0,loc=(0,0,0),rot=(0,0,0),sc_=(1,1,1),seg=2,sub=0):
    o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); me.materials.append(MATS[m]); o.location=loc; o.rotation_euler=rot; o.scale=(sc_,)*3 if isinstance(sc_,(int,float)) else sc_
    if hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.6; b.harden_normals=False
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    return o
def P(pts,z,d,m,bev=.03,**k): # a flat shape with thickness, facing the viewer
    n=len(pts); a=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); pts=pts if a>0 else pts[::-1]
    me=bpy.data.meshes.new('p'); me.from_pydata([(x,y,z) for x,y in pts]+[(x,y,z+d) for x,y in pts],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); return ob(me,m,False,bev,**k)
def BX(x,y,z,sx,sy,sz,m,rot=(0,0,0),bev=.03): me=bpy.data.meshes.new('b'); v=[(a*sx/2,b*sy/2,c*sz/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); return ob(me,m,False,bev,(x,y,z),rot)
def T(pts,r,m,closed=False,rad=None,nurbs=True): # a tube through points
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; c.resolution_u=8; c.use_fill_caps=True; s=c.splines.new('NURBS' if nurbs else 'POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*(p if len(p)==3 else(*p,0)),1); s.points[i].radius=rad[i] if rad else 1
    s.use_cyclic_u=closed; s.use_endpoint_u=not closed; s.order_u=3 if nurbs else 2; c.materials.append(MATS[m]); o=bpy.data.objects.new('t',c); sc.collection.objects.link(o); return o
def LA(prof,m,loc=(0,0,0),rot=(0,0,0),s=1,n=40): # turned on a lathe around Y
    v=[];f=[]
    for r,y in prof: v+=[(cos(i/n*tau)*r,y,sin(i/n*tau)*r) for i in range(n)]
    for k in range(len(prof)-1): f+=[(k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n,k*n+(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); me.validate(); import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); return ob(me,m,True,0,loc,rot,s)
def S(x,y,z,sx,sy,sz,m,rot=(0,0,0),lump=0,seg=28):
    import bmesh; b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=1)
    if lump:
        for q in b.verts: q.co*=1+lump*noise.noise(q.co*2.2)
    me=bpy.data.meshes.new('s'); b.to_mesh(me); return ob(me,m,True,0,(x,y,z),rot,(sx,sy,sz))
def TO(x,y,z,R,r,m,rot=(0,0,0),sy=1): return T([(x+R*cos(i/20*tau),y+R*sy*sin(i/20*tau),z) for i in range(20)],r,m,True) if rot==(0,0,0) else turn(T([(R*cos(i/20*tau),R*sy*sin(i/20*tau),0) for i in range(20)],r,m,True),(x,y,z),rot)
def turn(o,loc,rot): o.location=loc; o.rotation_euler=rot; return o
def arc(R,a0,a1,n=24,cx=0,cy=0): return [(cx+R*cos(a0+(a1-a0)*i/n),cy+R*sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def moonP(R,r,off,a0,a1,cx=0,cy=0,dir=0,n=26): # crescent between two arcs
    o=arc(R,a0,a1,n); ends=[o[0],o[-1]]; inn=[]
    for i in range(1,n): t=i/n; w=sin(t*pi)**.8; a=a0+(a1-a0)*t; q=R-w*(R-r)*off; inn.append((q*cos(a),q*sin(a)))
    p=o+inn[::-1]; c,s=cos(dir),sin(dir); return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in p]
def move(pts,x=0,y=0,s=1,r=0): c,n=cos(r),sin(r); return [(x+s*(a*c-b*n),y+s*(a*n+b*c)) for a,b in pts]
BELL=[(.0,.92),(.2,.92),(.36,.84),(.44,.68),(.48,.42),(.54,.1),(.64,-.2),(.8,-.42),(.86,-.52),(.84,-.6),(.72,-.58),(.6,-.4)]
def bell(x,y,z,s,m='bronze',rot=(0,0,0),crack=True,clap=True):
    q=Matrix.Translation((x,y,z))@Euler(rot).to_matrix().to_4x4()@Matrix.Scale(s,4); p0=set(sc.objects)
    LA(BELL,m); T([(-.13,.9,0),(-.15,1.12,0),(0,1.24,0),(.15,1.12,0),(.13,.9,0)],.055,m)
    for y_,r in((-.32,.735),(.52,.475),(.62,.468)): TO(0,y_,0,r,.028,'bronzeD',(pi/2,0,0))
    if clap: S(0,-.68,.12,.17,.17,.17,'iron')
    if crack: T([(.1,-.55,.88),(.17,-.3,.76),(.03,-.08,.66),(.13,.14,.58),(.0,.34,.54),(.07,.56,.5)],.034,'hot2',rad=[1.5,1.2,1.1,.9,.7,.2],nurbs=False); T([(.03,-.08,.66),(-.17,-.0,.6),(-.24,.13,.52)],.024,'hot',rad=[1,.8,.2],nurbs=False); T([(.13,.14,.58),(.27,.22,.47)],.02,'hot',rad=[1,.2],nurbs=False)
    for o in set(sc.objects)-p0: o.matrix_world=q@o.matrix_basis
def group(f,x=0,y=0,z=0,s=1,r=(0,0,0)):
    p0=set(sc.objects); f(); q=Matrix.Translation((x,y,z))@Euler(r).to_matrix().to_4x4()@Matrix.Scale(s,4)
    for o in set(sc.objects)-p0: o.matrix_basis=q@o.matrix_basis
def flameP(s=1,k=0): # flame outline
    L=[(0,-.62),(.3,-.55),(.46,-.3),(.44,-.02),(.3,.2),(.33,.42),(.14,.3),(.1,.56),(-.05,.95),(-.13,.52),(-.3,.3),(-.33,.5),(-.44,.18),(-.49,-.12),(-.44,-.4),(-.26,-.57)]; return smooth([(x*s,y*s) for x,y in L],3)
def smooth(p,it=2):
    for _ in range(it): q=[]; n=len(p); [q.extend([(p[i][0]*.75+p[(i+1)%n][0]*.25,p[i][1]*.75+p[(i+1)%n][1]*.25),(p[i][0]*.25+p[(i+1)%n][0]*.75,p[i][1]*.25+p[(i+1)%n][1]*.75)]) for i in range(n)]; p=q
    return p
def flame(x,y,z,s,c=('hot','hot2','hot3')):
    P(move(flameP(),x,y,s),z,.1*s,c[0],.05*s); P(move(flameP(.66),x,y-.14*s,s),z+.1*s,.08*s,c[1],.04*s); P(move(flameP(.36),x,y-.3*s,s),z+.18*s,.06*s,c[2],.03*s)
def skull(x=0,y=0,z=0,s=1,m='bone',eyes='hot2',rot=(0,0,0),jaw=True):
    def f():
        S(0,.2,0,.62,.6,.62,m,lump=.05); S(0,-.12,.12,.47,.34,.46,m); 
        for q in(-1,1):
            S(q*.25,.04,.5,.185,.2,.16,'black',(0,0,q*-.2)); S(q*.44,-.12,.3,.16,.13,.18,m)
            if eyes: S(q*.25,.03,.6,.06,.065,.05,eyes)
        P([(0,-.12),(.09,-.3),(0,-.26),(-.09,-.3)],.56,.06,'black',0); BX(0,-.4,.3,.5,.22,.34,m,bev=.08)
        for i in range(5): BX(-.2+i*.1,-.5,.42,.085,.16,.12,m,bev=.025)
        if jaw: S(0,-.72,.18,.33,.16,.3,m); [BX(-.17+i*.085,-.6,.42,.07,.11,.1,m,bev=.02) for i in range(5)]
    group(f,x,y,z,s,rot)
def sword(L=1.6,w=.2,m='steel',grip='leather',guard='bronze'): # points up from the origin
    h=L; P([(-w/2,0),(w/2,0),(w*.44,h*.72),(0,h),(-w*.44,h*.72)],-.035,.07,m,.034); BX(0,h*.36,.04,.03,h*.66,.012,'iron',bev=0); P([(-.3,-.02),(-.26,.09),(0,.05),(.26,.09),(.3,-.02),(0,-.09)],-.08,.16,guard,.03); T([(0,-.05,0),(0,-.42,0)],.065,grip,nurbs=False); S(0,-.5,0,.1,.1,.1,guard)
def glaive(): P(move([(-.06,-.1),(.08,-.1),(.2,.15),(.3,.5),(.22,.95),(-.02,1.25),(.08,.9),(.06,.55),(-.06,.2)],0,.2),-.04,.08,'steel',.035); BX(0,.08,0,.2,.16,.16,'bronze'); T([(0,.1,0),(0,-1.5,0)],.055,'wood',nurbs=False); S(0,-1.52,0,.09,.12,.09,'bronze')
def soulwisp(x,y,z,s):
    P(move(smooth([(0,-.5),(.3,-.42),(.42,-.12),(.3,.18),(.12,.4),(.2,.85),(-.08,.6),(-.28,.25),(-.42,-.1),(-.3,-.42)],3),x,y,s),z,.1,'soul',.05); P(move(smooth([(0,-.4),(.18,-.32),(.24,-.1),(.1,.14),(.02,.4),(-.12,.15),(-.24,-.1),(-.18,-.32)],3),x,y,s),z+.1,.06,'soul2',.03)
def star(R=.95,r=.42,m='gold',z=-.1,d=.18,b=.07,n=5): P([((R if i%2==0 else r)*sin(i*pi/n),(R if i%2==0 else r)*cos(i*pi/n)) for i in range(2*n)],z,d,m,b)
def rays(n,r0,r1,w,m,z=-.2,ph=0,alt=1): [P(move([(-w,r0),(w,r0),(0,r1*(1 if i%2 else alt))],r=i/n*tau+ph),z,.05,m,.012) for i in range(n)]
def drop(x,y,z,s,m): P(move(smooth([(0,.95),(.3,.3),(.5,-.1),(.42,-.52),(0,-.72),(-.42,-.52),(-.5,-.1),(-.3,.3)],3),x,y,s),z-.12*s,.26*s,m,.12*s,seg=4)
def shield(m='iron',e='bronze'): o=[(-.72,.75),(0,.9),(.72,.75),(.7,.0),(.45,-.55),(0,-.95),(-.45,-.55),(-.7,0)]; o=smooth(o,1); P(o,-.1,.12,e,.05); P(move(o,0,0,.82),.0,.1,m,.06)
def heart(m,s=1,z=-.15,d=.3): L=[]; [L.append((.062*16*sin(t)**3*.95,.062*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))*.95+.12)) for t in[i/40*tau for i in range(40)]]; P(move(L,s=s),z,d,m,.13*s,seg=4)
def anvil(): P([(-.95,.3),(-.55,.42),(.75,.42),(.75,.12),(.35,.0),(.25,-.32),(.5,-.5),(.5,-.66),(-.5,-.66),(-.5,-.5),(-.25,-.32),(-.3,.02),(-.6,.1)],-.22,.44,'iron',.05)
def grave(m='stone'): P([(-.52,-.75),(.52,-.75),(.52,.3)]+arc(.52,0,pi,12,0,.3)[1:-1]+[(-.52,.3)],-.14,.28,m,.06); BX(0,.36,.17,.09,.5,.06,'stoneD',bev=.01); BX(0,.44,.17,.32,.09,.06,'stoneD',bev=.01)
def hand(m='boneD'):
    BX(0,-.35,0,.62,.6,.22,m,bev=.1)
    for x,a,h in((-.25,.16,.62),(-.08,.05,.76),(.09,-.05,.72),(.25,-.17,.56)): T([(x,-.1,0),(x-sin(a)*h*.55,-.1+h*.55,.06),(x-sin(a)*h*1.0,-.1+h,.0)],.085,m,rad=[1,1,.7])
    T([(.26,-.45,0),(.5,-.25,.08),(.58,.05,.04)],.095,m,rad=[1.1,1,.7]); BX(0,-.75,0,.5,.3,.2,'leatherD',bev=.06)
def feather(): pass
I={}
def ic(f): I[f.__name__]=f; return f
# ---------- skills ----------
@ic
def crescent():
    for k,(m,z,w) in enumerate((('hot',-.12,1),('hot2',0,.72),('hot3',.08,.4))): P(moonP(1.0-.03*k,1.0-.62*w,1,-1.25,1.45,-.28,-.05,.35),z,.08,m,.03)
    P(moonP(.72,.6,1,-1.0,1.1,-.42,-.1,.35),-.2,.05,'hot',.01)
    group(lambda:sword(1.5,.2),-.72,-.66,.2,.86,(0,0,-.8))
@ic
def leap():
    group(glaive,-.02,.62,.15,.86,(0,0,pi))
    P([(-.95,-.62),(-.6,-.5),(-.3,-.62),(0,-.42),(.3,-.6),(.62,-.48),(.95,-.64),(.6,-.86),(.1,-.96),(-.5,-.88)],-.2,.16,'stoneD',.04)
    rays(1,0,0,0,'hot'); 
    for a,l in((1.15,.8),(.72,.66),(-1.15,.8),(-.72,.66),(.32,.62),(-.32,.62)): P(move([(-.09,0),(.09,0),(0,l)],sin(-a)*-.12,-.6,1,-a),-.08,.07,'hot' if abs(a)>.5 else 'hot2',.015)
    for x,y,s in((-.7,.0,.1),(.72,.08,.12),(.45,.42,.07),(-.42,.42,.08)): S(x,y,.1,s,s,s,'stone',lump=.5,seg=8)
@ic
def cyclone():
    for i in range(3):
        a=i*tau/3; P(moonP(.98,.55,1,-.2,1.75,0,0,a),-.1,.07,'hot',.02); P(moonP(.93,.74,1,.2,1.65,0,0,a),-.02,.07,'hot2',.02); P(moonP(.55,.38,1,-.1,1.6,0,0,a+.8),-.05,.06,'hot2',.015)
    for i in range(3): group(lambda:P([(-.06,.1),(.12,.12),(.24,.5),(.05,.92),(.05,.5)],0,.08,'steel',.03),0,0,.1,.95,(0,0,-i*tau/3+.6))
    S(0,0,.15,.17,.17,.17,'bronze')
@ic
def toll():
    rays(12,.5,1.12,.09,'hot',-.6,.13,.82); bell(0,-.08,0,.88)
@ic
def raise_():
    soulwisp(-.42,.32,-.35,.62); soulwisp(.46,.26,-.35,.55); soulwisp(.02,.72,-.45,.5)
    def f(): bell(0,-.1,0,.7,crack=False); T([(0,.72,0),(0,1.25,0)],.1,'wood',nurbs=False); S(0,1.32,0,.13,.11,.13,'bronze')
    group(f,.02,-.24,.1,.86,(0,0,-.32))
# ---------- map buttons ----------
@ic
def armory():
    skull(0,-.02,.1,.6,'iron','hot2',jaw=False); P(moonP(.44,.28,1,.3,pi-.3,0,.18),.42,.12,'bronze',.03)
    group(lambda:sword(2.2,.24),-.86,-.86,-.28,1,(0,0,-.785)); group(lambda:sword(2.2,.24),.86,-.86,-.34,1,(0,0,.785))
@ic
def upgrade():
    group(anvil,0,-.3,0,.92,(.25,-.2,0)); 
    def h(): BX(0,.0,0,.75,.38,.38,'steel',bev=.05); BX(-.34,0,0,.12,.42,.42,'iron'); T([(0,-.1,0),(0,-1.1,0)],.075,'wood',nurbs=False)
    group(h,.12,.62,.25,.82,(0,0,.62)); 
    for x,y,a in((-.45,.32,.9),(-.68,.52,1.1),(-.6,.2,1.35),(-.3,.6,.4),(.62,.22,-1.1)): P(move([(-.035,0),(.035,0),(0,.3)],x,y,1,a),.2,.05,'hot2',.01)
@ic
def bag():
    P(smooth([(-.5,.42),(.5,.42),(.86,-.1),(.8,-.75),(.4,-.92),(-.4,-.92),(-.8,-.75),(-.86,-.1)],2),-.3,.55,'leather',.16,seg=4); P(smooth([(-.62,.5),(.62,.5),(.66,.05),(.3,-.22),(0,-.32),(-.3,-.22),(-.66,.05)],2),.22,.12,'leatherD',.05); BX(0,-.2,.38,.22,.26,.1,'bronze',bev=.04); S(0,-.24,.44,.05,.05,.03,'black')
    T([(-.45,.42,0),(-.5,.86,0),(0,1.0,0),(.5,.86,0),(.45,.42,0)],.075,'leatherD'); BX(-.58,-.66,.27,.3,.3,.08,'bronzeD',bev=.03); BX(.58,-.66,.27,.3,.3,.08,'bronzeD',bev=.03)
@ic
def bounty():
    group(lambda:(P([(-.6,.8),(-.2,.86),(.2,.8),(.62,.85),(.58,.1),(.64,-.5),(.5,-.86),(.1,-.78),(-.3,-.88),(-.62,-.76),(-.56,-.1)],-.06,.05,'paper',.012),skull(0,.22,.0,.4,'boneD',None,jaw=False),[BX(x,y,.0,w,.055,.02,'ink',bev=0) for x,y,w in((0,-.22,.8),(0,-.38,.8),(-.14,-.54,.5))]),0,0,0,1,(0,0,-.09))
    S(.38,-.62,.08,.2,.2,.09,'red',lump=.2); S(.38,-.62,.16,.1,.1,.03,'cloth'); S(0,.76,.1,.09,.09,.09,'iron')
@ic
def shop():
    T([(0,-.9,0),(0,.72,0)],.07,'bronzeD',nurbs=False); S(0,.82,0,.12,.14,.12,'bronze'); LA([(0,.12),(.12,.1),(.4,0),(.46,-.08),(0,-.1)],'bronze',(0,-.86,0)); T([(-.76,.42,0),(-.35,.62,0),(0,.6,0),(.35,.58,0),(.76,.66,0)],.055,'bronze')
    for x,y in((-.72,-.32),(.72,-.06)):
        for d in(-.26,.26): T([(x,y+.74,0),(x+d,y+.05,.05)],.014,'iron',nurbs=False)
        LA([(0,-.16),(.2,-.13),(.32,0),(.34,.06),(.3,.05),(0,-.04)],'bronze',(x,y,0),(.35,0,0))
    for x,y in((-.82,-.2),(-.68,-.16),(-.72,-.08)): LA([(0,.04),(.13,.04),(.14,0),(0,-.0)],'gold',(x,y,.05),(.5,0,rn(-.3,.3)))
    S(.72,.06,.02,.13,.15,.12,'bone')
@ic
def journal():
    def f():
        P([(-.62,-.82),(.58,-.82),(.58,.82),(-.62,.82)],-.2,.09,'leather',.03); P([(-.54,-.75),(.52,-.75),(.52,.75),(-.54,.75)],-.12,.2,'paper',.01); P([(-.62,-.82),(.6,-.82),(.6,.82),(-.62,.82)],.08,.09,'leather',.035); BX(-.6,0,0,.16,1.66,.36,'leatherD',bev=.06)
        for x,y in((.46,.68),(.46,-.68)): BX(x,y,.17,.26,.26,.07,'bronze',bev=.03)
        for y in(.45,-.45): BX(-.6,y,.03,.2,.1,.4,'bronze',bev=.03)
        bell(.02,-.1,.19,.36,'gold',crack=False,clap=False); BX(.6,0,0,.1,.24,.36,'bronze')
        P([(.1,-.75),(.26,-.75),(.26,-1.05),(.18,-.98),(.1,-1.05)],-.04,.03,'red',.005)
    group(f,0,.04,0,.96,(-.12,.3,.1))
@ic
def menu():
    n=9; p=[]
    for i in range(n):
        for a,r in((-.16,.68),(-.11,.95),(.11,.95),(.16,.68)): p.append((r*cos(i/n*tau+a),r*sin(i/n*tau+a)))
    P(p,-.14,.24,'iron',.045); LA([(.0,.14),(.42,.14),(.48,.08),(.5,-.05)],'bronze',(0,0,.06),(pi/2,0,0)); LA([(0,.06),(.24,.06),(.24,-.1)],'black',(0,0,.17),(pi/2,0,0)); TO(0,0,.2,.25,.04,'gold')
    for i in range(6): S(.36*cos(i*tau/6),.36*sin(i*tau/6),.2,.045,.045,.04,'gold')
@ic
def back(): P([(-.82,0),(-.02,.78),(.2,.56),(-.12,.2),(.8,.2),(.8,-.2),(-.12,-.2),(.2,-.56),(-.02,-.78)],-.12,.24,'bronze',.07)
@ic
def pause(): [P([(x-.2,-.72),(x+.2,-.72),(x+.2,.72),(x-.2,.72)],-.12,.24,'bronze',.07) for x in(-.36,.36)]
@ic
def lock(): P(smooth([(-.62,.15),(.62,.15),(.62,-.8),(-.62,-.8)],1),-.2,.4,'iron',.08); T([(-.38,.1,0),(-.38,.55,0),(-.26,.86,0),(.26,.86,0),(.38,.55,0),(.38,.1,0)],.1,'steel'); S(0,-.22,.2,.14,.14,.05,'black'); P([(-.05,-.25),(.05,-.25),(.09,-.56),(-.09,-.56)],.17,.06,'black',0); [S(x,y,.2,.06,.06,.05,'bronze') for x in(-.46,.46) for y in(0,-.66)]
@ic
def star_(): star(); star(.55,.24,'hot2',.04,.05,.02)
@ic
def raid(): group(lambda:sword(1.9,.24),-.74,-.74,-.1,1,(0,0,-.785)); group(lambda:sword(1.9,.24),.74,-.74,-.24,1,(0,0,.785)); S(0,.0,.1,.13,.13,.1,'hot2')
@ic
def full():
    for a in range(4): group(lambda:P([(.3,.86),(.86,.86),(.86,.3),(.66,.3),(.66,.52),(.32,.18),(.18,.32),(.52,.66),(.3,.66)],-.08,.16,'bronze',.04),r=(0,0,a*pi/2))
@ic
def person(): S(0,.35,0,.34,.4,.34,'bone'); P(smooth([(-.8,-.85),(.8,-.85),(.62,-.2),(.25,-.02),(-.25,-.02),(-.62,-.2)],2),-.2,.4,'cloth',.1); P(moonP(.46,.3,1,.1,pi-.1,0,.42),.1,.3,'iron',.05); bell(0,-.5,.25,.24,'gold',crack=False,clap=False)
# ---------- talents and numbers ----------
@ic
def edge(): group(lambda:sword(1.9,.34,'steel','leather','gold'),-.68,-.68,0,.98,(.0,.25,-.785)); P(moonP(.95,.82,1,-.5,1.7,-.08,-.08,.2),-.35,.04,'hot',.01)
@ic
def quick():
    P(smooth([(-.15,.75),(.25,.75),(.25,.0),(.45,-.25),(.88,-.36),(.9,-.62),(-.15,-.62),(-.2,-.1)],2),-.2,.4,'leather',.08); BX(.38,-.68,0,1.12,.12,.42,'leatherD',bev=.04); BX(.05,.62,0,.5,.16,.46,'bronze',bev=.04)
    for i,(y,l) in enumerate(((.42,.55),(.1,.72),(-.22,.6),(-.54,.4))): P([(-.3,y+.07),(-.3,y-.07),(-.3-l,y+.02)],-.1,.06,'hot2' if i%2 else 'hot',.012)
@ic
def keen():
    P(smooth([(-.98,0),(-.4,.5),(.4,.5),(.98,0),(.4,-.5),(-.4,-.5)],2),-.15,.16,'bronze',.05); P(move(smooth([(-.98,0),(-.4,.5),(.4,.5),(.98,0),(.4,-.5),(-.4,-.5)],2),s=.8),-.05,.1,'bone',.04); S(0,0,.05,.36,.36,.16,'hot'); S(0,0,.14,.16,.3,.1,'black'); S(.12,.14,.24,.06,.06,.03,'hot3')
@ic
def exec_(): group(lambda:(P([(-.1,.0),(.1,.0),(.1,.12),(.72,.28),(.8,.62),(.66,.95),(.1,.78),(.1,.9),(-.1,.9)],-.07,.14,'steel',.05),T([(0,.95,0),(0,-1.1,0)],.075,'wood',nurbs=False),S(0,-1.12,0,.1,.1,.1,'bronze'),BX(0,.45,0,.26,.5,.2,'bronze')),-.1,.05,0,.92,(0,0,.32)); drop(.52,-.42,.1,.3,'blood'); drop(.3,-.75,.1,.18,'blood')
@ic
def loud():
    bell(-.12,-.02,0,.74,crack=False); [T([(.62+.22*i,.4+.12*i,.1),(.76+.26*i,0,.1),(.62+.22*i,-.4-.12*i,.1)],.05,'hot2' if i==0 else 'hot',rad=[.3,1,.3]) for i in range(2)]
@ic
def echo(): soulwisp(0,-.05,.05,.82); [TO(0,-.12,-.2,r,.035,'soul') for r in(.72,.94)]
@ic
def light():
    P(smooth([(-.05,-.95),(.3,-.4),(.42,.2),(.3,.75),(.02,1.0),(-.26,.7),(-.32,.15),(-.2,-.4)],3),-.04,.07,'bone',.03,rot=(0,0,-.5)); T([(-.46,-.82,.06),(.0,0,.1),(.46,.84,.06)],.028,'boneD',rad=[1.6,1,.3]); T([(-.7,-.55,-.1),(-.2,-.72,-.1),(.5,-.6,-.1)],.03,'soul',rad=[.2,1,.2]); T([(.0,-.9,-.1),(.4,-.9,-.1),(.8,-.72,-.1)],.03,'soul',rad=[.2,1,.2])
@ic
def rope():
    n=60
    for k in range(2): T([(.56*cos(t)+.09*cos(t)*cos(7*t+k*pi),-.12+.56*sin(t)+.09*sin(t)*cos(7*t+k*pi),.1*sin(7*t+k*pi)) for t in[i/n*tau for i in range(n)]],.1,'wheat' if k else 'boneD',True)
    T([(0,.45,.1),(.06,.75,.1),(-.05,1.0,.05)],.11,'wheat'); S(0,.46,.12,.2,.14,.2,'cloth')
@ic
def blood(): heart('blood',.95); T([(-.42,.42,.18),(-.55,.2,.2),(-.5,.0,.2)],.05,'hot3',rad=[.4,1,.3]); P(moonP(.9,.72,1,-2.5,-.7,0,.08),-.3,.06,'hot',.01)
@ic
def skin(): shield(); T([(0,.7,.12),(0,-.72,.12)],.04,'bronze',nurbs=False); T([(-.5,.12,.12),(.5,.12,.12)],.04,'bronze',nurbs=False); S(0,.12,.14,.17,.17,.1,'gold')
@ic
def warm(): group(hand,0,-.16,0,.95); flame(0,.42,.25,.52,('soul','soul2','soul2'))
@ic
def breath():
    for y,l,r in((.35,.35,.28),(-.05,.55,.34),(-.45,.2,.22)): T([(-.95,y,0),(-.2,y+.02,0),(l,y,0),(l+r,y+r*.55,0),(l+r*.5,y+r*1.1,0),(l-.02,y+r*.75,0),(l+.1,y+r*.42,0)],.075,'ice2',rad=[.2,1,1,1,1,.8,.3])
@ic
def soul(): soulwisp(0,-.12,0,1.08); [S(x,y,.05,.06,.06,.06,'soul2') for x,y in((.55,.5),(-.55,.35),(.42,.82))]
@ic
def skull_(): skull(0,.1,0,1.02)
@ic
def skull3(): skull(-.5,.28,-.3,.56,'boneD'); skull(.5,.28,-.3,.56,'boneD'); skull(0,-.16,.1,.72)
@ic
def crown():
    P([(-.75,-.5),(.75,-.5),(.92,.5),(.46,.06),(.24,.78),(0,.16),(-.24,.78),(-.46,.06),(-.92,.5)],-.1,.22,'gold',.05); BX(0,-.52,.02,1.6,.24,.34,'bronze',bev=.05); [S(x,y,.05,.09,.09,.09,'gold') for x,y in((-.92,.56),(-.24,.84),(.24,.84),(.92,.56))]; [S(x,-.52,.2,.08,.08,.05,'moon') for x in(-.45,0,.45)]
@ic
def horned():
    skull(0,-.08,0,.88,'bone','moon')
    for q in(-1,1): T([(q*.42,.3,0),(q*.82,.42,.05),(q*.98,.78,.1),(q*.72,1.08,.12)],.17,'boneD',rad=[1.1,.95,.6,.08])
@ic
def smash(): grave(); T([(-.4,.75,.16),(-.1,.3,.17),(-.24,.0,.17),(.14,-.3,.17),(.02,-.7,.17)],.04,'hot2',nurbs=False,rad=[.5,1,1,1,.4]); [S(x,y,.1,s,s,s,'stone',lump=.5,seg=8) for x,y,s in((.78,.62,.14),(.84,.2,.09),(-.76,.5,.12),(-.82,-.78,.14),(.74,-.78,.17))]
@ic
def combo(): [P(moonP(1.05,.86,1,-.62,.62,-.66,0,a),.05*i,.07,m,.02) for i,(a,m) in enumerate(((.75,'hot'),(-.05,'hot2'),(-.8,'hot')))]; [P(moonP(1.05,.9,1,-.55,.55,.62,0,pi+a),-.1,.06,'steel',.02) for a in(.5,-.5)]
@ic
def air(): [P(move([(-.42,0),(0,.44),(.42,0),(.42,-.24),(0,.18),(-.42,-.24)],0,y,s),0,.12,m,.04) for y,s,m in((.42,1.25,'hot2'),(-.06,1.25,'hot'),(-.54,1.25,'bronzeD'))]
@ic
def alone(): LA([(0,-.75),(.5,-.75),(.56,-.6),(.24,-.52),(.24,.22),(.2,.26),(0,.24)],'bone',(0,-.12,0)); flame(0,.5,-.05,.52)
@ic
def banner():
    T([(-.62,1.0,0),(-.62,-1.0,0)],.065,'wood',nurbs=False); S(-.62,1.0,0,.1,.12,.1,'gold'); P([(-.6,.86),(.0,.78),(.4,.9),(.9,.8),(.66,.38),(.9,-.02),(.4,.08),(0,-.04),(-.6,.06)],-.04,.1,'red',.02); bell(-.02,.34,.08,.26,'gold',crack=False,clap=False)
@ic
def crowd(): [soulwisp(x,y,z,s) for x,y,z,s in((-.55,.12,-.2,.6),(.55,.12,-.2,.6),(0,-.1,.05,.86))]
@ic
def burst(): star(1.0,.34,'hot',-.12,.08,.03,8); star(.66,.24,'hot2',-.02,.08,.03,8); S(0,0,.08,.2,.2,.1,'hot3')
@ic
def horn(): T([(-.8,-.5,0),(-.3,-.62,0),(.2,-.35,0),(.5,.1,0),(.72,.62,.05)],.3,'boneD',rad=[.28,.42,.62,.85,1.25]); TO(-.28,-.6,0,.15,.04,'bronze',(0,1.5,0)); TO(.42,-.0,0,.27,.045,'bronze',(1.2,.6,0)); S(.76,.74,.08,.3,.16,.2,'black',(0,0,-.35))
@ic
def hourglass():
    LA([(0,.72),(.5,.7),(.48,.42),(.12,.04),(.12,-.04),(.48,-.42),(.5,-.7),(0,-.72)],'ice'); [LA([(0,.07),(.64,.07),(.66,0),(.64,-.07),(0,-.07)],'bronze',(0,y,0)) for y in(.8,-.8)]; [T([(x,.8,z),(x,-.8,z)],.05,'bronze',nurbs=False) for x,z in((-.55,.1),(.55,.1))]; S(0,-.5,.3,.34,.2,.2,'hot2')
# ---------- omens ----------
@ic
def moon(): S(0,0,-.1,.84,.84,.4,'moon',lump=.03); [S(x,y,.24,s,s,.06,'cloth') for x,y,s in((-.3,.3,.18),(.28,-.1,.13),(-.12,-.4,.1),(.35,.42,.09))]; drop(.42,-.86,.2,.28,'blood'); drop(-.3,-.98,.2,.18,'blood')
@ic
def wind(): breath()
@ic
def tide():
    P(smooth([(-1,-.8),(1,-.8),(1,-.25),(.62,.05),(.3,.0),(.42,.38),(.1,.72),(-.38,.66),(-.72,.28),(-.95,-.2)],3),-.15,.25,'water',.07); T([(.34,.02,.14),(.5,.36,.14),(.14,.74,.14),(-.4,.68,.14),(-.76,.28,.14),(-.98,-.2,.14)],.07,'soul',rad=[.4,1,1.2,1,.8,.3]); T([(-.7,-.42,.14),(-.2,-.28,.14),(.3,-.45,.14),(.85,-.3,.14)],.05,'soul2',rad=[.3,1,1,.3]); S(.52,.62,.1,.07,.07,.07,'soul2')
@ic
def lantern():
    LA([(0,.16),(.2,.14),(.5,-.02),(.5,-.1),(0,-.1)],'bronze',(0,.56,0)); LA([(0,.08),(.5,.08),(.54,0),(.5,-.12),(0,-.12)],'bronze',(0,-.72,0)); [T([(.44*cos(a),.5,.44*sin(a)),(.44*cos(a),-.7,.44*sin(a))],.04,'bronzeD',nurbs=False) for a in(.5,1.57,2.64,3.9,5.5)]; flame(0,-.12,.0,.56); TO(0,.88,0,.2,.045,'bronze')
# ---------- the six biomes ----------
@ic
def rain(): drop(0,.12,0,.82,'water'); T([(-.2,.0,.16),(-.26,-.2,.16),(-.12,-.34,.14)],.045,'ice2',rad=[.4,1,.3]); [TO(0,-.7,-.2,r,.04,'ice',(1.15,0,0)) for r in(.5,.9)]
@ic
def storm_(): P([(.18,1.0),(-.5,.02),(-.08,.05),(-.36,-.98),(.56,.22),(.1,.2),(.48,1.0)],-.08,.14,'storm',.04); [T([(-.98,y,-.2),(-.5,y+.18,-.2),(0,y,-.2),(.5,y+.18,-.2),(.98,y,-.2)],.08,'water',rad=[.4,1,1,1,.4]) for y in(-.42,-.72)]
@ic
def fire(): flame(0,-.12,-.1,1.16)
@ic
def wheat():
    for dx,a in((-.34,.32),(0,0),(.34,-.32)):
        def f():
            T([(0,-1.0,0),(0,.2,0)],.035,'wheat',nurbs=False)
            for i in range(5):
                for q in(-1,1): S(q*.1,.05+i*.17,.04,.075,.14,.07,'wheat',(0,0,-q*.45),seg=12)
            S(0,.94,.04,.07,.15,.07,'wheat',seg=12)
        group(f,dx*.35,-.05,-.1+.1*(dx==0),.92,(0,0,a))
    T([(-.24,-.42,.12),(0,-.48,.2),(.24,-.42,.12)],.06,'cloth')
@ic
def window():
    P(arc(.98,0,tau-.01,40),-.14,.1,'stoneD',.03)
    for i in range(8): P(move(smooth([(-.1,.34),(.1,.34),(.24,.68),(0,.86),(-.24,.68)],2),r=i*tau/8),-.02,.06,('violet','moon','violet','storm')[i%4],.02)
    TO(0,0,.02,.96,.07,'iron'); TO(0,0,.04,.29,.05,'iron'); S(0,0,.02,.24,.24,.06,'hot2')
@ic
def snow():
    for i in range(6): group(lambda:(P([(-.055,0),(.055,0),(.055,.96),(0,1.04),(-.055,.96)],-.05,.12,'ice2',.03),[P(move([(-.045,0),(.045,0),(.045,l),(-.045,l)],0,y,1,q*1.0),-.04,.1,'ice',.025) for y,l in((.42,.34),(.68,.24)) for q in(-1,1)]),r=(0,0,i*pi/3))
    P([(.2*cos(i*pi/3),.2*sin(i*pi/3)) for i in range(6)],0,.12,'ice2',.03)
@ic
def chest():
    BX(0,-.42,0,1.7,.72,.9,'wood',(.25,0,0),.05); P(move([(-.9,0)]+[(.9*cos(a),.62*sin(a)) for a in [pi-i*pi/14 for i in range(15)]]+[(.9,0)],0,.1),-.3,.75,'leather',.05)
    for x in(-.72,.72): BX(x,-.42,.05,.16,.8,.98,'bronze',(.25,0,0),.03); P(move([(-.09,0),(.09,0),(.09,.42),(-.09,.42)],x*.98,.1),.38,.1,'bronze',.02)
    BX(0,.04,.42,1.86,.12,.14,'gold',(0,0,0),.03); P(move(smooth([(-.2,.22),(.2,.22),(.22,-.1),(0,-.3),(-.22,-.1)],1),0,0),.5,.12,'gold',.03); P(circ(.075) if False else [(.07*cos(i/12*tau),.03+.07*sin(i/12*tau)) for i in range(12)],.62,.03,'black',.005)
@ic
def peak():
    P([(-1.0,-.72),(-.62,-.1),(-.5,.02),(-.3,.42),(-.06,.92),(.16,.52),(.34,.3),(.56,-.12),(.74,-.3),(1.0,-.72)],-.2,.3,'stone',.05)
    P([(-.34,.34),(-.06,.94),(.2,.46),(.33,.3),(.2,.16),(.1,.3),(-.02,.08),(-.14,.3),(-.24,.16)],.08,.12,'ice2',.03)
    P([(.18,-.72),(.42,-.2),(.6,.12),(.8,-.22),(1.04,-.72)],.02,.24,'stoneD',.04); P([(.44,-.16),(.6,.14),(.77,-.16),(.68,-.24),(.6,-.1),(.52,-.24)],.24,.08,'ice2',.02)
    P([(-1.04,-.72),(-.7,-.26),(-.4,-.5),(-.2,-.72)],.06,.24,'stoneD',.04)
@ic
def map():
    for i,(a,b) in enumerate(((-.95,-.32),(-.32,.32),(.32,.95))): d=.12 if i%2 else -.12; P([(a,-.68+(-d if i%2 else d)),(b,-.68-(-d if i%2 else d)),(b,.68-(-d if i%2 else d)),(a,.68+(-d if i%2 else d))],-.05,.08,'paper',.015)
    T([(-.68,-.35,.1),(-.35,.1,.1),(.05,-.12,.1),(.4,.22,.1)],.045,'ink'); P(move([(-.18,-.05),(0,-.18),(.18,-.05),(.05,.0),(.0,.2),(-.05,0)],.5,.34,1),.05,.12,'red',.01); S(-.68,-.35,.1,.1,.1,.06,'red')
# more skill icons, one for each new weapon skill; added to icons.py
def shaftI(l=1.7,r=.045,m='wood'): T([(0,-l/2,0),(0,l/2,0)],r,m)
def arrowI(l=1.7,h='steel',m='wood'):
    T([(0,-l/2+.1,0),(0,l/2-.2,0)],.045,m); P([(-.15,l/2-.34),(0,l/2+.08),(.15,l/2-.34),(0,l/2-.24)],-.05,.1,h,.03)
    for i in range(3): P([(-.03,-l/2+.1+.12*i),(-.16,-l/2+.0+.12*i),(-.16,-l/2+.1+.12*i),(-.03,-l/2+.2+.12*i)],-.02,.05,'red',.01); P([(.03,-l/2+.1+.12*i),(.16,-l/2+.0+.12*i),(.16,-l/2+.1+.12*i),(.03,-l/2+.2+.12*i)],-.02,.05,'red',.01)
def daggerI(l=1.3,b='steel',g='bronze'):
    P([(-.13,0),(-.12,l*.5),(0,l*.86),(.12,l*.5),(.13,0)],-.05,.1,b,.04); P([(-.025,.05),(-.02,l*.5),(0,l*.62),(.02,l*.5),(.025,.05)],.05,.03,'dark',.005); BX(0,-.05,0,.5,.12,.16,g); T([(0,-.1,0),(0,-.5,0)],.07,'leather'); S(0,-.56,0,.1,.1,.1,g)
def scyI(s=1): 
    T([(-.62,-1.0,0),(-.1,.0,0),(.36,.86,0)],.055,'wood'); P(moonP(1.12,.8,1,.2,2.35,.0,-.32,.0),-.04,.1,'steel',.03); BX(.36,.8,0,.2,.16,.18,'bronze',(0,0,-.5))
def bowI(m='wood'):
    T([(-.2,-1.0,0),(.3,-.66,0),(.42,-.2,0),(.3,0,0),(.42,.2,0),(.3,.66,0),(-.2,1.0,0)],.075,m,rad=[.5,1,1.2,1.3,1.2,1,.5]); T([(-.2,-1.0,0),(-.2,1.0,0)],.018,'bone')
def wandI(m='hot2'): T([(0,-.95,0),(.04,-.3,0),(-.03,.2,0)],.07,'wood',rad=[.8,1,1.1]); S(0,.42,0,.2,.2,.2,m); [T([(.05*q,.2,0),(.26*q,.34,0),(.18*q,.62,0)],.035,'bronze',rad=[1.2,1,.3]) for q in(-1,1)]
def starI(x,y,z,r,m,n=4,k=.28,a0=0): P([((r if i%2==0 else r*k)*cos(a0+i*pi/n)+x,(r if i%2==0 else r*k)*sin(a0+i*pi/n)+y) for i in range(2*n)],z,.06,m,.01)
def boltI(p,z,w,m): # a jagged streak of lightning along points
    L=[];Rr=[]
    for i,(x,y) in enumerate(p): k=w*(1-abs(i/(len(p)-1)-.35)*.9); L.append((x-k,y)); Rr.append((x+k,y))
    P(L+Rr[::-1],z,.08,m,.015)
def stoneI(x,y,s,a=0,m='stone'): P(move([(-.24,-.5),(-.24,.2),(-.14,.42),(.0,.48),(.14,.42),(.24,.2),(.24,-.5)],x,y,s,a),-.05,.24,m,.05)
@ic
def spear():
    group(lambda:(T([(0,-1.0,0),(0,.5,0)],.05,'gold'),P([(-.2,.42),(0,1.1),(.2,.42),(0,.3)],-.05,.12,'hot3',.04)),0,0,.2,1,(0,0,-.72)); 
    for i,(x,r) in enumerate(((.38,.5),(.0,.42),(-.38,.34))): group(lambda:TO(0,0,0,r,.045,'hot' if i else 'hot2',sy=.42),x*.9,x*1.02,0,1,(0,0,-.72))
@ic
def stones():
    for x,y,k,a,z,m in((-.34,.2,.8,.06,-.5,'stoneD'),(.34,.2,.8,-.06,-.5,'stoneD'),(-.74,-.06,.95,.16,-.2,'stone'),(.74,-.06,.95,-.16,-.2,'stoneD'),(0,-.16,1.3,0,.1,'stone')): group(lambda:stoneI(0,0,k,0,m),x,y,z,1,(0,0,a))
    TO(0,-.74,-.1,.98,.055,'hot2',sy=.24)
@ic
def passing():
    P(moonP(1.35,1.1,1,.55,2.2,.0,-.95,0),-.1,.06,'storm',.02); P(moonP(1.1,.98,1,.6,2.2,-.1,-1.05,0),-.02,.06,'ice2',.02); group(lambda:sword(1.6,.2),-.62,-.6,.15,.86,(0,0,-.92)); [T([(-1.0+.1*i,-.05+.3*i,-.1),(-.35+.1*i,.3+.24*i,-.1)],.03,'storm',rad=[.2,1]) for i in range(3)]
@ic
def strokes():
    for i in range(7): a=-.9+i*.3; P(move([(-.03,-.1),(.05,0),(.045,1.0),(0,1.16),(-.045,1.0)],-.0,-.6,1.3,a),-.12+.02*i,.05,('storm','ice2','ice')[i%3],.01)
    group(lambda:sword(1.5,.2),0,-.62,.2,.9,(0,0,0))
@ic
def guard():
    P(smooth([(-.7,.78),(.7,.78),(.72,-.05),(.0,-1.0),(-.72,-.05)],1),-.2,.14,'iron',.05); P(smooth([(-.55,.64),(.55,.64),(.56,-.02),(0,-.78),(-.56,-.02)],1),-.08,.06,'bronzeD',.02); group(lambda:sword(1.5,.2),0,-.6,.15,.86,(0,0,.0)); starI(.0,.32,.4,.52,'hot3',4,.18); starI(0,.32,.36,.34,'storm',4,.3,pi/4)
@ic
def cross():
    for q in(-1,1): P(moonP(1.15,.9,1,.42,2.2,q*.1,-.5,-q*.42+.26),-.1+.05*q,.07,'hot',.02); P(moonP(1.09,.97,1,.5,2.1,q*.1,-.5,-q*.42+.26),-.0+.05*q,.07,'hot2',.02)
    for q in(-1,1): group(lambda:sword(1.4,.18),q*-.5,-.56,.16,.84,(0,0,-q*.72))
@ic
def choir():
    for i in range(6): group(lambda:P([(-.085,-.1),(-.075,.42),(0,.62),(.075,.42),(.085,-.1),(.03,-.12),(.03,-.3),(-.03,-.3),(-.03,-.12)],-.04,.08,('ice2','storm')[i%2],.02),.46*sin(i*tau/6),.46*cos(i*tau/6),0,.98,(0,0,-i*tau/6))
    S(0,0,.05,.2,.2,.2,'hot3'); TO(0,0,-.05,.4,.03,'storm')
@ic
def verse():
    for i in range(5): group(lambda:P([(-.05,-1.05),(.05,0),(-.05,1.05),(-.12,0)],-.1+.03*i,.05,('ice','storm','ice2')[i%3],.01),rn(-.1,.1),rn(-.1,.1),0,1,(0,0,i*pi/5+.2))
    group(lambda:sword(1.8,.2),-.62,-.72,.2,1,(0,0,-.74)); starI(.12,.12,.34,.6,'hot3',4,.16,.3)
@ic
def reap():
    P(moonP(1.04,.72,1,-.3,4.6,0,-.05,0),-.16,.06,'ice',.02); P(moonP(.98,.86,1,-.1,4.5,0,-.05,0),-.08,.06,'ice2',.01); group(scyI,.05,.02,.12,.8)
@ic
def round_():
    for k,a in enumerate((0,pi*2/3,pi*4/3)): P(moonP(1.0,.62,1,0,1.75,0,0,a),-.1,.1,'steel',.03); P(moonP(1.12,1.02,1,-.2,1.5,0,0,a),-.16,.05,'storm',.01)
    TO(0,0,0,.24,.07,'bronze'); S(0,0,0,.12,.12,.12,'hot2')
@ic
def siphon():
    P(smooth([(0,1.0),(.3,.42),(.56,-.1),(.5,-.6),(0,-.86),(-.5,-.6),(-.56,-.1),(-.3,.42)],2),-.1,.26,'blood',.1); skull(0,-.22,.2,.5,'bone','hot')
    for q in(-1,1): T([(q*1.0,.72,0),(q*.78,.2,0),(q*.95,-.3,0),(q*.6,-.62,0)],.05,'moon',rad=[.2,1,1,.3])
@ic
def furrow():
    P([(-.2,-1.0),(-.34,-.5),(-.1,-.3),(-.26,.1),(0,.3),(-.08,.96),(.14,.34),(.0,.06),(.26,-.26),(.06,-.5),(.3,-1.0)],-.05,.08,'hot',.02); P([(-.05,-1.0),(-.14,-.52),(.04,-.28),(-.08,.1),(.05,.3),(-.02,.7),(.08,.32),(-.02,.04),(.12,-.26),(-.02,-.5),(.12,-1.0)],.04,.06,'hot3',.01)
    for q,y,s in((-1,-.55,.95),(1,-.4,.95),(-1,.2,.7),(1,.36,.62)): stoneI(q*(.66-.1*(y>0)),y,s,-q*.34,'stone' if q>0 else 'stoneD')
@ic
def crows():
    def crow(): 
        P(smooth([(-.05,-.3),(.12,-.3),(.2,.05),(.16,.3),(.36,.32),(.14,.44),(-.04,.4),(-.12,.1)],1),-.04,.12,'black',.03)
        P([(-.05,.2),(-.5,.62),(-1.0,.5),(-.8,.36),(-.86,.2),(-.6,.18),(-.6,.0),(-.34,.02),(-.08,-.06)],.0,.06,'dark',.02); P([(.12,.2),(.5,.72),(.96,.72),(.8,.52),(.84,.38),(.6,.32),(.56,.14),(.32,.1),(.1,-.04)],-.06,.05,'dark',.02); S(.14,.36,.1,.045,.045,.04,'hot')
    P(arc(.92,0,tau-.01,40),-.3,.06,'moon',.02); group(crow,-.0,-.22,.1,.98,(0,0,.1)); group(crow,.52,.58,-.05,.4,(0,0,-.2)); group(crow,-.6,.62,-.05,.34,(0,0,.2))
@ic
def harvest():
    P(arc(.96,0,tau-.01,44),-.3,.08,'moon',.02); [S(x,y,-.2,r,r,.05,'red') for x,y,r in((.3,.3,.18),(-.2,-.4,.13),(.45,-.25,.1),(-.35,.35,.09))]; group(scyI,.02,.0,.1,.92)
@ic
def fan():
    for i in range(5): a=(i-2)*.42; group(lambda:daggerI(1.3,'steel','bronze' if i%2 else 'red'),.56*sin(a),-.62+.56*cos(a),.05*abs(i-2),.76,(0,0,-a))
@ic
def shade():
    P(smooth([(0,1.0),(.42,.72),(.5,.2),(.78,-.5),(.7,-1.0),(-.7,-1.0),(-.78,-.5),(-.5,.2),(-.42,.72)],2),-.2,.16,'violet',.04); P(smooth([(0,.9),(.36,.66),(.42,.16),(.66,-.5),(.6,-.98),(-.6,-.98),(-.66,-.5),(-.42,.16),(-.36,.66)],2),-.06,.12,'black',.04)
    [P([(q*.05,.42),(q*.27,.52),(q*.24,.38),(q*.1,.34)],.08,.04,'hot3',.01) for q in(-1,1)]; group(lambda:daggerI(1.3,'steel','violet'),-.4,-.62,.2,.86,(0,0,-.66))
@ic
def dance():
    for k in range(2): P(moonP(1.02,.68,1,0,2.5,0,0,k*pi+.4),-.12,.07,'red',.02); P(moonP(.96,.82,1,.1,2.4,0,0,k*pi+.4),-.04,.07,'moon',.01)
    group(lambda:daggerI(1.2,'steel','bronze'),-.36,-.36,.1,.8,(0,0,-.78)); group(lambda:daggerI(1.2,'steel','bronze'),.36,-.36,.2,.8,(0,0,.78)); [S(x,y,.1,.08,.11,.07,'blood') for x,y in((-.8,-.6),(.82,-.5),(.0,.95))]
@ic
def marks():
    TO(0,0,0,.8,.06,'red'); TO(0,0,0,.52,.04,'moon'); [BX(.86*cos(i*pi/2),.86*sin(i*pi/2),0,.34 if i%2==0 else .08,.08 if i%2==0 else .34,.1,'red') for i in range(4)]; bell(0,-.02,.1,.42)
@ic
def veil():
    for x,y,r,m in((-.5,-.3,.44,'stoneD'),(.5,-.34,.42,'stoneD'),(0,-.1,.6,'stone'),(-.3,.36,.4,'stoneD'),(.38,.3,.42,'stone'),(.02,.62,.34,'stoneD'),(-.75,.05,.26,'stone'),(.8,.0,.25,'stoneD')): S(x,y,-.3+r*.3,r,r*.9,r*.5,m,lump=.18)
    [P([(q*.08,-.02),(q*.36,.14),(q*.32,-.06),(q*.14,-.12)],.42,.06,'soul',.01) for q in(-1,1)]
@ic
def hundred():
    for i in range(12): a=i*tau/12+rn(-.1,.1); r=rn(.7,1.05); P(move([(-.03,.2),(.035,.3),(0,r+.08)],0,0,1,a),-.1,.05,('moon','hot3','red')[i%3],.01)
    group(lambda:daggerI(1.4,'steel','bronze'),-.42,-.42,.1,.9,(0,0,-.78)); group(lambda:daggerI(1.4,'steel','bronze'),.42,-.42,.2,.9,(0,0,.78)); starI(0,.02,.45,.42,'hot3',4,.2)
@ic
def split():
    for i in range(5): a=(i-2)*.36; group(lambda:arrowI(1.6,'steel' if i%2 else 'gold'),.62*sin(a),-.62+.68*cos(a),.04*abs(i-2),.86,(0,0,-a))
@ic
def longnail():
    group(lambda:arrowI(2.5,'hot3','gold'),0,0,.15,.95,(0,0,-.785)); 
    for i,r in enumerate((.6,.46,.32)): group(lambda:TO(0,0,0,r,.04,('hot','hot2','hot3')[i],sy=.36),-.4+.42*i,-.4+.42*i,-.02,1,(0,0,-.785))
@ic
def backstep():
    group(bowI,.2,.12,.05,.82,(0,0,.0)); group(lambda:arrowI(1.5,'steel'),.12,.12,.12,.9,(0,0,-pi/2)); 
    for i in range(3): P([(-.42-.22*i,-.62),(-.62-.22*i,-.8),(-.42-.22*i,-.98),(-.3-.22*i,-.98),(-.5-.22*i,-.8),(-.3-.22*i,-.62)],0,.08,('hot3','hot2','hot')[i],.02)
@ic
def rain():
    for x,y,s in((-.62,.36,.9),(-.2,.0,1.0),(.26,.3,1.0),(.66,-.1,.86),(-.52,-.5,.6),(.14,-.62,.6)): group(lambda:arrowI(1.0,'steel'),x,y,0,s,(0,0,pi-.24))
    TO(0,-.86,-.2,.86,.045,'hot2',sy=.18)
@ic
def snare():
    TO(0,-.62,-.1,.92,.06,'iron',sy=.3); [P(move([(-.09,0),(.09,0),(0,.36)],.88*cos(i*pi/6),-.62+.27*sin(i*pi/6),1),.0+.02*(i>6),.07,'steel',.02) for i in range(12)]; bell(0,.12,.2,.62)
@ic
def sky():
    for x,y,s in((-.7,.5,.62),(.72,.42,.62),(-.42,-.3,.6),(.46,-.4,.6)): group(lambda:arrowI(1.2,'steel'),x,y,-.1,s,(0,0,pi-.2))
    group(lambda:arrowI(2.2,'hot3','gold'),.02,.12,.15,.96,(0,0,pi-.2)); P(flameP(),-.3,.05,'hot',.03) if False else flame(-.16,-.62,-.25,.5)
@ic
def flare():
    S(.18,.2,.05,.46,.46,.36,'hot2'); S(.24,.26,.3,.26,.26,.2,'hot3'); 
    for i in range(5): a=2.5+i*.36; T([(.18+.4*cos(a),.2+.4*sin(a),0),(.1+.8*cos(a+.1),.12+.8*sin(a+.1),0),(1.28*cos(3.93+(i-2)*.13),1.28*sin(3.93+(i-2)*.13),0)],.13,('hot','hot2')[i%2],rad=[1.2,.8,.05])
@ic
def chain():
    boltI([(-.75,.98),(-.2,.42),(-.5,.28),(.2,-.18),(-.12,-.3),(.72,-1.0)],.0,.13,'storm'); boltI([(-.68,.9),(-.2,.42),(-.44,.28),(.2,-.18),(-.06,-.3),(.64,-.92)],.1,.05,'ice2'); boltI([(.2,.9),(.44,.5),(.3,.42),(.78,.02)],-.1,.07,'ice'); boltI([(-.86,-.1),(-.5,-.42),(-.62,-.52),(-.3,-.92)],-.1,.07,'ice'); [starI(x,y,.16,.26,'ice2') for x,y in((-.2,.42),(.2,-.18))]
@ic
def hymn():
    TO(0,0,-.1,.94,.05,'ice'); 
    for i in range(6): a=i*pi/3; P(move([(-.1,.3),(0,.16),(.1,.3),(.07,.72),(0,1.04),(-.07,.72)],0,0,1,a),-.02,.12,'ice2',.03); P(move([(-.06,.3),(.0,.2),(.06,.3),(0,.7)],0,0,1,a+pi/6),-.05,.1,'ice',.02)
    bell(0,.02,.1,.3,'steel',crack=False)
@ic
def stars():
    for x,y,s in((.34,-.2,1),(-.44,.24,.62),(.5,.62,.46)): S(x,y,.1,.3*s,.3*s,.26*s,'stoneD',lump=.35); S(x-.02*s,y-.03*s,.02,.36*s,.36*s,.2*s,'hot'); T([(x,y,-.05),(x-.36*s,y+.5*s,-.05),(x-.62*s,y+1.0*s,-.05)],.24*s,'hot2',rad=[1.2,.7,.05]); T([(x,y,-.12),(x-.2*s,y+.6*s,-.12),(x-.46*s,y+1.14*s,-.12)],.24*s,'hot',rad=[1.4,.9,.05])
@ic
def hollow():
    for i in range(3): P(moonP(1.02,.62,1,-.1,1.8,0,0,i*tau/3),-.12,.07,'violet',.02); P(moonP(.72,.5,1,0,1.7,0,0,i*tau/3+.5),-.05,.07,'soul2' if False else 'ice',.02)
    S(0,0,.05,.34,.34,.3,'black'); TO(0,0,.1,.37,.045,'violet')
@ic
def dawn():
    P([(-.34,1.05),(.34,1.05),(.56,-.9),(-.56,-.9)],-.3,.05,'hot2',.02); P([(-.16,1.05),(.16,1.05),(.3,-.9),(-.3,-.9)],-.2,.05,'hot3',.02); bell(0,-.02,.1,.6,'gold',crack=False); TO(0,-.86,0,.86,.06,'hot2',sy=.22); [starI(x,y,.0,.2,'hot3') for x,y in((-.72,.5),(.74,.36),(-.66,-.3),(.66,-.36))]
# ---------- stage ----------
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=2.42; co=bpy.data.objects.new('c',cam); co.location=(0,0,8); co.rotation_euler=(0,0,0)
def area(loc,e,c,s): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.color=c; l.size=s; o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
STAGE=[co,area((-2.6,3.2,4.2),330,(1,.95,.86),1.6),area((3.4,-2.6,1.6),260,(1,.42,.16),1.2),area((-3.6,-1.2,1.2),120,(.35,.65,1),1.4),area((0,4,-1),170,(.6,.8,1),2)]
@ic
def sun():
    S(0,0,.05,.44,.44,.3,'hot2'); TO(0,0,.1,.5,.07,'gold')
    for i in range(12): P(move([(-.13,.6),(.13,.6),(0,1.06 if i%2==0 else .86)],r=i/12*tau),-.06,.12,'gold' if i%2==0 else 'hot',.03)
@ic
def spore():
    P(smooth([(-.17,-.95),(.17,-.95),(.13,-.1),(-.13,-.1)],1),-.12,.26,'bone',.05); S(0,.12,0,.92,.62,.5,'violet'); BX(0,-.32,0,2.2,.62,1.4,'dark') if False else None
    P(smooth([(-.92,.05),(.92,.05),(.6,-.14),(-.6,-.14)],1),-.3,.5,'soul',.05); [S(x,y,z,r,r,r*.6,'bone') for x,y,z,r in((-.42,.36,.38,.13),(.12,.5,.42,.16),(.5,.24,.4,.11),(-.1,.18,.5,.09))]
    [S(x,y,.1,r,r,r,'soul2') for x,y,r in((-.72,-.42,.08),(.62,-.5,.1),(-.5,-.75,.06),(.8,-.2,.05),(.42,-.82,.06))]
@ic
def road():
    P([(-.09,-1.0),(.09,-1.0),(.09,.95),(-.09,.95)],-.16,.2,'leather',.04); P([(-.75,.72),(.5,.72),(.88,.46),(.5,.2),(-.75,.2)],.02,.14,'bronze',.05); P([(.7,.02),(-.42,.02),(-.78,-.22),(-.42,-.46),(.7,-.46)],-.02,.14,'leatherD',.05); [S(x,y,.18,.06,.06,.05,'gold') for x,y in((-.6,.46),(.55,-.22))]
    bell(0,.98,.0,.2,'gold',crack=False,clap=False)

sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; bg=sc.world.node_tree.nodes.get('Background') or sc.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.35,.42,.5,1); bg.inputs[1].default_value=.55
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=4; sc.render.film_transparent=True; sc.render.resolution_x=sc.render.resolution_y=SZ; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
if __name__=='__main__':
    for n,f in I.items():
        if ONLY and n.strip('_') not in ONLY: continue
        random.seed(3)
        for o in list(sc.objects): sc.collection.objects.unlink(o) if o in STAGE else bpy.data.objects.remove(o)
        f(); [sc.collection.objects.link(o) for o in STAGE] if False else None
        for o in STAGE:
            try: sc.collection.objects.link(o)
            except Exception: pass
        sc.camera=STAGE[0]; sc.render.filepath=f'{OUT}/{n.strip("_")}.png'; bpy.ops.render.render(write_still=True)
