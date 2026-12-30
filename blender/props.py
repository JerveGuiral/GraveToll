"""Scenery for the raid maps, modelled in Blender. usage: props.py biome [prev]  -> /tmp/w/P/<biome>.json
Every prop faces -Y (toward the camera in the game) and stands on z=0."""
import sys,os,json,base64; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
sin,cos,pi,tau=math.sin,math.cos,math.pi,math.tau; rn=lambda a,b:random.uniform(a,b); pick=lambda *a:random.choice(a)
H=lambda c:hexc(c) if isinstance(c,int) else c
class P:
    def __init__(s): s.v=[];s.f=[];s.c=[];s.g=[];s.M=[Matrix()]
    def add(s,m,col,glow=0,jit=.13):
        v,f=m; o=len(s.v); k=1+rn(-jit,jit); T=s.M[-1]; col=col if callable(col) else H(col)
        for p in v:
            p=V(p); c=col(p) if callable(col) else col; s.v.append(T@p); s.c.append(tuple(min(1,x*k) for x in c)); s.g.append(glow)
        s.f+=[tuple(i+o for i in q) for q in f]
    def at(s,x=0,y=0,z=0,rz=0,k=1,rx=0,ry=0): s.M.append(s.M[-1]@Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@Matrix.Scale(k,4)); return s
    def __enter__(s): return s
    def __exit__(s,*a): s.M.pop()
    def bx(s,x,y,z,sx,sy,sz,col,rx=0,ry=0,rz=0,ch=None,glow=0,jit=.13): # chamfered box centred at x,y,z
        ch=min(sx,sy,sz)*.18 if ch is None else ch; M=Euler((rx,ry,rz)).to_matrix(); a,b,c=sx/2,sy/2,sz/2
        if not ch: vs=[(i*a,j*b,k*c) for k in(-1,1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; fs=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
        else:
            vs=[];
            for k,z0,ins in((0,-c,ch),(1,-c+ch,0),(2,c-ch,0),(3,c,ch)):
                aa,bb=a-ins,b-ins; e=ch*(1 if not ins else .4)
                vs+=[(-aa+e,-bb,z0),(aa-e,-bb,z0),(aa,-bb+e,z0),(aa,bb-e,z0),(aa-e,bb,z0),(-aa+e,bb,z0),(-aa,bb-e,z0),(-aa,-bb+e,z0)]
            fs=[tuple(range(7,-1,-1)),tuple(range(24,32))]+[(r*8+i,r*8+(i+1)%8,r*8+8+(i+1)%8,r*8+8+i) for r in range(3) for i in range(8)]
        s.add(([V((x,y,z))+M@V(q) for q in vs],fs),col,glow,jit)
    def beam(s,a,b,r,col,r2=None,n=6,glow=0): r2=r if r2 is None else r2; s.add(loft([(V(a),(r,r)),(V(b),(r2,r2))],n,ref=V((.13,.98,.1))),col,glow)
    def tube(s,pts,r,col,n=6,glow=0): s.add(loft([(V(p),(r,r)) if not isinstance(r,list) else (V(p),(r[i],r[i])) for i,p in enumerate(pts)],n,ref=V((.13,.98,.1))),col,glow)
    def lat(s,pr,x,y,z,col,n=12,ax=(0,0,1),glow=0): s.add(lathe(pr,(x,y,z),ax,n),col,glow)
    def rock(s,x,y,z,r,col,sq=.75,n=1): 
        a,b,c=rn(0,9),rn(0,9),rn(0,9); v,f=ell((0,0,0),(1,1,1),7,5); s.add(([V((x,y,z))+V((p.x*r*(1+.3*sin(p.y*3+a)),p.y*r*(1+.3*sin(p.z*3+b)),p.z*r*sq*(1+.28*sin(p.x*4+c)))) for p in v],f),col)
    def spk(s,a,b,c,w,col,flat=.8,n=5,glow=0): s.add(spike(a,b,c,w,flat,n,5),col,glow)
    def bell(s,x,y,z,r,col=0xa87030): s.lat([(.02,1.5*r),(.35*r,1.48*r),(.55*r,1.3*r),(.62*r,.8*r),(.75*r,.35*r),(r,.05*r),(r*1.02,0),(.88*r,.02*r),(.6*r,.4*r)],x,y,z,col,16)
    def lantern(s,x,y,z,k,col): s.bx(x,y,z,.2*k,.2*k,.26*k,col,glow=1,ch=.02); s.bx(x,y,z+.17*k,.3*k,.3*k,.06*k,0x1a1614); s.bx(x,y,z-.16*k,.26*k,.26*k,.05*k,0x1a1614); [s.bx(x+a*.11*k,y+b*.11*k,z,.03*k,.03*k,.3*k,0x1a1614,ch=0) for a in(-1,1) for b in(-1,1)]; s.lat([(.13*k,0),(.02*k,.12*k),(.01,.13*k)],x,y,z+.2*k,0x1a1614,6)
    def candle(s,x,y,z,h,r,col=0xffc870): s.lat([(r*1.4,0),(r,.03),(r,h),(r*.6,h)],x,y,z,0xcdb892,7); s.spk((x,y,z+h),(x+.02,y,z+h+r*1.6),(x,y,z+h+r*3.4),r*.75,col,1,6,1)
def boards(p,x0,x1,z0,z1,y,col,w=.24,th=.06,vert=True,gap=.012,cols=None):
    q=x0 if vert else z0; e=x1 if vert else z1
    while q<e-.02:
        d=min(rn(w*.8,w*1.2),e-q); c=mix(H(col[0]),H(col[1]),rn(0,1))
        if vert: p.bx(q+d/2,y+rn(-.012,.012),(z0+z1)/2+rn(-.02,.02),d-gap,th,z1-z0,c,0,rn(-.008,.008),0,ch=.012)
        else: p.bx((x0+x1)/2,y+rn(-.012,.012),q+d/2,x1-x0,th,d-gap,c,0,rn(-.006,.006),0,ch=.012)
        q+=d
def window(p,x,y,z,w,h,col=0xffa24a,ry=0): # glowing panes in a frame
    p.bx(x,y,z,w,.05,h,col,glow=1,ch=0); f=0x241c18
    for a in(-1,1): p.bx(x+a*(w/2+.04),y-.03,z,.08,.12,h+.16,f); p.bx(x,y-.03,z+a*(h/2+.04),w+.2,.12,.08,f)
    p.bx(x,y-.04,z,.05,.07,h,f,ch=0); p.bx(x,y-.04,z,w,.07,.05,f,ch=0)
def roof(p,w,d,z,hh,col,th='shingle',over=.4,ridge=0x2a2018,sag=.12): # gable, ridge along x
    a=math.atan2(hh,d/2); L=math.hypot(hh,d/2)+over
    for s_ in(-1,1):
        if th=='shingle':
            n=max(4,int(L/.42)); m=max(4,int((w+2*over)/.5))
            for i in range(n):
                t=(i+.5)/n*L; yy=s_*(d/2+over*cos(a)-t*cos(a)); zz=z-over*sin(a)+t*sin(a)-sag*sin(pi*i/n)
                for j in range(m): x=-w/2-over+(j+.5+(i%2)*.25)*(w+2*over)/m; rn(0,1)>.035 and p.bx(x,yy,zz+.05+rn(-.02,.02),(w+2*over)/m-.02,L/n*1.35,.07,mix(H(col[0]),H(col[1]),rn(0,1)),s_*-a if s_>0 else a,0,rn(-.05,.05),ch=.0)
        else: # thatch in thick rolls
            n=max(3,int(L/.6))
            for i in range(n):
                t=(i+.5)/n*L; yy=s_*(d/2+over*cos(a)-t*cos(a)); zz=z-over*sin(a)+t*sin(a)-sag*sin(pi*i/n); m=int((w+2*over)/.34)
                for j in range(m): x=-w/2-over+(j+.5)*(w+2*over)/m; p.bx(x,yy,zz+.06+rn(-.03,.03),(w+2*over)/m*1.05,L/n*1.5,.2,mix(H(col[0]),H(col[1]),rn(0,1)),s_*-(a-.08) if s_>0 else (a-.08),0,rn(-.12,.12),ch=0)
    p.bx(0,0,z+hh+.1,w+2*over+.1,.22,.18,ridge); 
    for s_ in(-1,1): # gable ends
        x=s_*(w/2-.02); vs=[(x-.04,-d/2,z),(x-.04,d/2,z),(x-.04,0,z+hh),(x+.04,-d/2,z),(x+.04,d/2,z),(x+.04,0,z+hh)]; p.add((vs,[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]),mix(H(col[2] if len(col)>2 else 0x3a302a),(0,0,0),.15))
        p.beam((s_*(w/2+over*.9),-d/2-over*cos(a),z-over*sin(a)),(s_*(w/2+over*.9),0,z+hh+.05),.06,ridge); p.beam((s_*(w/2+over*.9),d/2+over*cos(a),z-over*sin(a)),(s_*(w/2+over*.9),0,z+hh+.05),.06,ridge)
def house(p,w,d,h,wall,rf,th='shingle',beam=0x2a201a,base=0x5a5a58,door=0,wins=((-1.2,.9),(1.2,.9)),glow=0xffa24a,z0=.3,stilts=False,hh=None,chim=True):
    if stilts: [p.beam((a*(w/2-.2),b*(d/2-.2),-1.2),(a*(w/2-.25),b*(d/2-.25),z0),.13,beam) for a in(-1,0,1) for b in(-1,1)]
    else:
        n=int(w/.55)
        for y in(-d/2,d/2): [p.bx(-w/2+(i+.5)*w/n,y,z0/2,w/n-.03,.34,z0+.06,mix(H(base),(0,0,0),rn(0,.35)),0,0,rn(-.05,.05)) for i in range(n)]
        for x in(-w/2,w/2): p.bx(x,0,z0/2,.34,d,z0+.04,base)
    boards(p,-w/2,w/2,z0,z0+h,-d/2,wall); boards(p,-w/2,w/2,z0,z0+h,d/2,wall,w=.5)
    for x in(-w/2,w/2):
        with p.at(x,0,0,pi/2): boards(p,-d/2,d/2,z0,z0+h,0,wall,w=.34)
    for a in(-1,1):
        for b in(-1,1): p.bx(a*w/2,b*d/2,z0+h/2,.2,.2,h+.1,beam)
        p.bx(0,a*d/2-a*0,z0+h,w+.3,.2,.18,beam); p.bx(0,a*d/2,z0+.05,w+.2,.2,.14,beam)
    p.beam((-w/2,-d/2-.05,z0+.15),(-w/2+h*.55,-d/2-.05,z0+h-.1),.06,beam); p.beam((w/2,-d/2-.05,z0+.15),(w/2-h*.55,-d/2-.05,z0+h-.1),.06,beam)
    p.bx(door,-d/2-.06,z0+.95,.95,.1,1.9,0x3a2618); [p.bx(door,-d/2-.12,z0+q,.9,.03,.08,0x15110f,ch=0) for q in(.45,1.45)]; p.bx(door,-d/2-.06,z0+1.98,1.2,.2,.14,beam); [p.bx(door+q*.55,-d/2-.06,z0+.95,.12,.2,1.95,beam) for q in(-1,1)]; p.bx(door,-d/2-.45,z0-.12,1.3,.8,.16,base)
    for x,s in wins: window(p,x,-d/2-.05,z0+h*.58,.62*s,.7*s,glow)
    roof(p,w,d,z0+h,hh or d*.42,rf,th)
    if chim: p.bx(w*.28,d*.12,z0+h+(hh or d*.42)*.9,.6,.6,1.7,0x55504c); p.bx(w*.28,d*.12,z0+h+(hh or d*.42)*.9+.88,.74,.74,.16,0x3a3634)
def crate(p,x,y,z,s,col=(0x7a5a3a,0x5a4028),rz=0):
    with p.at(x,y,z,rz): 
        p.bx(0,0,s/2,s*.92,s*.92,s*.92,0x2a1c12,ch=0)
        for k in range(4):
            a=k*pi/2
            with p.at(0,0,0,a): [p.bx((i-1.5)*s*.235,-s*.47,s/2,s*.225,.05*s,s*.86,mix(H(col[0]),H(col[1]),rn(0,1)),ch=0) for i in range(4)]; [p.bx(0,-s*.5,q*s,s,.07*s,.13*s,col[1],ch=.01) for q in(.075,.925)]; p.beam((-s*.42,-s*.5,.14*s),(s*.42,-s*.5,.86*s),.05*s,col[1],n=4)
        [p.bx((i-1.5)*s*.24,0,s*.97,s*.23,s*.96,.06*s,mix(H(col[0]),H(col[1]),rn(0,1)),ch=0) for i in range(4)]
def barrel(p,x,y,z,r,h,col=(0x6a4a30,0x4a3020),band=0x2a2a2e,rx=0,rz=0,top=None):
    with p.at(x,y,z,rz,1,rx):
        n=12
        for i in range(n): a=i/n*tau; p.tube([(cos(a)*r*k,sin(a)*r*k,h*t) for t,k in((0,.84),(.25,.97),(.5,1.02),(.75,.97),(1,.84))],[r*.27]*5,mix(H(col[0]),H(col[1]),rn(0,1)),4)
        [p.lat([(r*k,-.04),(r*k+.05,-.03),(r*k+.05,.03),(r*k,.04)],0,0,h*t,band,14) for t,k in((.12,.95),(.36,1.05),(.64,1.05),(.88,.95))]; p.lat([(.01,h*.97),(r*.85,h*.97),(r*.85,h*.9)],0,0,0,top or col[1],12,glow=1 if top else 0)
def tree(p,h,r,col,n=4,leaf=None,seed=1,bend=.5,lf=1.0):
    random.seed(seed)
    def grow(a,d,l,r,k):
        m=a+d*l*.5+V((rn(-.1,.1),rn(-.1,.1),0))*l; e=a+d*l+V((rn(-.12,.12),rn(-.12,.12),0))*l; p.tube([a,m,e],[r,r*.8,r*.6],col,5 if k<n-1 else 7)
        if k==0 or leaf and k==1:
            if leaf: [p.rock(e.x+rn(-.4,.4),e.y+rn(-.4,.4),e.z+rn(-.1,.4),rn(.45,.8)*lf,pick(*leaf),.6) for _ in range(2)]
            if k==0: return
        for i in range(3 if k>1 else 2): grow(e,(d+V((rn(-1,1)*bend*1.5,rn(-1,1)*bend*1.5,rn(-.1,.4)))).normalized(),l*rn(.62,.8),r*.6,k-1)
    for i in range(5): a=i/5*tau+rn(0,1); p.spk((0,0,.25),(cos(a)*r*1.6,sin(a)*r*1.6,.12),(cos(a)*r*3.2,sin(a)*r*3.2,-.1),r*.5,col)
    grow(V((0,0,0)),V((rn(-.12,.12),rn(-.12,.12),1)).normalized(),h,r,n-1)
def pine(p,s,c1=0x2f4a48,c2=0x3f625a,snow=0xe4ecf8):
    p.beam((0,0,0),(0,0,1.2*s),.17*s,0x3a2a22); 
    for k in range(5):
        r=(1.35-k*.25)*s; z=(.8+k*.72)*s; n=11-k
        for i in range(n): a=i/n*tau+k; p.spk((cos(a)*r*.1,sin(a)*r*.1,z+.75*s),(cos(a)*r*.62,sin(a)*r*.62,z+.42*s),(cos(a)*r*1.05,sin(a)*r*1.05,z-.12*s),.34*s*(1-k*.13),mix(H(c1),H(c2),rn(0,1)),.35,4); 
        if snow: p.lat([(r*.7,.0),(r*.45,.2*s),(.02,.62*s)],0,0,z+.28*s,snow,9)
def stonewall(p,w,h,d,cs,bh=.42,bw=.8,y0=0,cap=None,seed=3,brk=0): # coursed blocks; front at y=0, going back
    random.seed(seed); z=0; r=0
    while z<h-.05:
        q=min(rn(bh*.85,bh*1.15),h-z+.1); x=-w/2-(r%2)*bw*.5*rn(.7,1)
        while x<w/2-.02:
            l=rn(bw*.75,bw*1.25); a,b=max(x,-w/2),min(x+l,w/2)
            if b-a>.08 and not(brk and z>h*(1-brk*(.5+.5*sin(x*2+seed)))): p.bx((a+b)/2,d/2+rn(-.05,.05),z+q/2,b-a-.03,d,q-.03,mix(H(cs[0]),H(cs[1]),rn(0,1)),0,0,rn(-.012,.012),ch=.045)
            x+=l
        z+=q; r+=1
    if cap: x=-w/2; n=max(2,int(w/.9)); [p.bx(-w/2+(i+.5)*w/n,d/2,h+.08,w/n-.03,d+.2,.2,mix(H(cap),(0,0,0),rn(0,.25)),ch=.05) for i in range(n)]
def cliff(p,w,h,d,cs,snow=0xdfe8f4,seed=1,ice=0): # stepped rock face with ledges
    random.seed(seed)
    for t in range(3):
        n=int(w/.8)+1; z0=h*t/3.2
        for i in range(n):
            x=-w/2+(i+rn(.2,.8))*w/n; hh=h/2.4*rn(.8,1.25); r=rn(.55,.85); y=.45+t*.38+rn(-.12,.12); a=rn(0,tau); m=5; v=[];q=[(1.08,0),(1,.45),(.86,.9),(.5,1)]
            for k,zz in q: v+=[(x+cos(a+j/m*tau)*r*k*rn(.88,1.1),y+sin(a+j/m*tau)*r*k*.9,z0+hh*zz+rn(-.08,.08)) for j in range(m)]
            p.add((v,[(e*m+j,e*m+(j+1)%m,(e+1)*m+(j+1)%m,(e+1)*m+j) for e in range(3) for j in range(m)]+[tuple(range(15,20))]),mix(H(cs[0]),H(cs[1]),rn(0,1)))
            if snow and rn(0,1)<.75: p.rock(x,y,z0+hh*.98,r*.62,snow,.32)
    if ice:
        for i in range(ice): x=rn(-w/2,w/2); z=h*rn(.4,.9); p.spk((x,.3,z),(x,.18,z-.3),(x,.16,z-rn(.6,1.2)),.1,0x9fd4f4,1,5)
def grave(p,x,y,k,col,rz=0,rx=0):
    with p.at(x,y,0,rz,k,rx): p.add(([(a*s_,b,z) for b in(-.08,.08) for a,z in((.36,0),(.36,.8),(.22,1.02),(0,1.1)) for s_ in((1,-1) if a else (1,))],[]),col) if 0 else p.bx(0,0,.45,.72,.17,.95,col,ch=.05); p.lat([(.36,-.085),(.36,.085)],0,0,.9,col,16,(0,1,0)) 
B={}
def prop(biome,name):
    def d(f): B.setdefault(biome,{})[name]=f; return f
    return d
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'proplist.py')).read())
def build(f,seed=5):
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(seed); p=P(); f(p); me=bpy.data.meshes.new('p'); me.from_pydata([tuple(v) for v in p.v],[],p.f); ob=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(ob); import bmesh; bm=bmesh.new(); bm.from_mesh(me)
    # each closed piece faces outward
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=R(38)); me.update()
    n=len(me.vertices); gv=[tuple(v.co) for v in me.vertices]; k=len(gv); fs=[tuple(q.vertices) for q in me.polygons]; bvh=BVHTree.FromPolygons(gv+[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],fs+[(k,k+1,k+2,k+3)])
    rs=np.random.RandomState(3); dirs=rs.normal(size=(26,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]; dirs=[V(d) for d in dirs]; D=.9; ao=[]
    for v in me.vertices:
        if p.g[v.index]: ao.append(1); continue
        o=v.co+v.normal*.012; hit=tot=0
        for d in dirs:
            q=d.dot(v.normal)
            if q<.1: continue
            tot+=q; h=bvh.ray_cast(o,d,D)
            if h[0] is not None: hit+=q*(1-h[3]/D)**.7
        ao.append((1-.72*(hit/tot if tot else 0))*(.84+.16*max(0,min(1,v.normal.z*.5+.5))))
    me.calc_loop_triangles(); cn=me.corner_normals; key={};PP=[];N=[];C=[];I=[]; enc=lambda x:int(round(255*max(0,min(1,(1.055*x**(1/2.4)-.055) if x>.0031308 else 12.92*x))))
    for t in me.loop_triangles:
        if t.area<1e-6: continue
        for l in t.loops:
            i=me.loops[l].vertex_index; m=cn[l].vector; n8=tuple(int(round(127*a)) for a in(m.x,m.z,-m.y)); kk=(i,n8)
            if kk not in key: key[kk]=len(PP)//3; q=me.vertices[i].co; a=ao[i]; c=p.c[i]; PP+=[int(round(256*x)) for x in(q.x,q.z,-q.y)]; N+=n8; C+=[enc(c[0]*a),enc(c[1]*a**1.1),enc(c[2]*a**1.04),255 if p.g[i] else 0]
            I.append(key[kk])
    b=lambda a,t:base64.b64encode(np.array(a,t).tobytes()).decode(); return dict(p=b(PP,'<i2'),n=b(N,'i1'),c=b(C,'u1'),i=b(I,'<u2')),len(I)//3,(PP,N,C,I)
if __name__=='__main__':
    bi=sys.argv[1]; only=[a for a in sys.argv[2:]]; out={}; info={}; os.makedirs('/tmp/w/P',exist_ok=True)
    for i,(k,f) in enumerate(B[bi].items()):
        if only and k not in only: continue
        try: out[k],info[k],_=build(f,7+i)
        except Exception as e: import traceback; print('Error',k,traceback.format_exc()[-500:])
    if only: old=json.load(open(f'/tmp/w/P/{bi}.json')); old.update(out); out=old
    json.dump(out,open(f'/tmp/w/P/{bi}.json','w')); print(bi,info,'KB',sum(len(v) for q in out.values() for v in q.values())//1024)
