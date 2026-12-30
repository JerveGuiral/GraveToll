"""The six raid grounds seen from straight above, modelled and rendered in Blender.
usage: grounds.py biome outdir size samples   writes <biome>.png (daylight) and <biome>-glow.png (only what glows)"""
import sys; A=sys.argv[:]; src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'worldmap.py')).read(); sys.argv=['x','/tmp/x.png']
exec(src.split('# ---------- land')[0]); exec('def link'+src.split('def link',1)[1].split('G=lambda')[0])
BI,OUTD,SZ,SPP=A[1],A[2],int(A[3]),int(A[4]); random.seed(11); nz=noise.noise; sin,cos,tau,pi=math.sin,math.cos,math.tau,math.pi; R=15.6
def inR(x,y,r=R): return math.hypot(x,y)<r
def shade(name,rough,scale=3,amt=.5,bump=.3,stretch=(1,1,1),metal=0,emit=0): # vertex colour with painted-in wear
    m=mat(name,rough,metal,0); t=m.node_tree; p=t.nodes['Principled BSDF']; a=[n for n in t.nodes if n.type=='VERTEX_COLOR'][0]; tc=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.62; r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=1-amt; r.inputs[4].default_value=1+amt*.7; v=t.nodes.new('ShaderNodeVectorMath'); v.operation='SCALE'; L=t.links.new
    L(tc.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(a.outputs[0],v.inputs[0]); L(r.outputs[0],v.inputs['Scale']); L(v.outputs[0],p.inputs['Base Color']); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.05; L(n.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal']); return m
def bevel(o,w,seg=2): b=o.modifiers.new('b','BEVEL'); b.width=w; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.6; return o
def land(f,colf,m,n=420,w=16.4): # a height field: f(x,y)->z, colf(x,y,z)->colour
    xs=np.linspace(-w,w,n); v=[(x,y,f(x,y)) for y in xs for x in xs]; fs=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]; me=bpy.data.meshes.new('land'); me.from_pydata(v,[],fs); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=[]
    for q in v: c+=[*colf(*q),1]
    a.data.foreach_set('color',c); me.polygons.foreach_set('use_smooth',[True]*len(fs)); return link(me,m)
def mix(a,b,t): t=max(0,min(1,t)); return tuple(p+(q-p)*t for p,q in zip(a,b))
def fbm(x,y,s,z=0): return nz((x*s,y*s,z))*.6+nz((x*s*2.3,y*s*2.3,z+5))*.28+nz((x*s*5,y*s*5,z+9))*.14
def poly(b,pts,z0,z1,col,inset=.0): # an upright slab from an outline
    n=len(pts); cx=sum(p[0] for p in pts)/n; cy=sum(p[1] for p in pts)/n; q=[(cx+(x-cx)*(1-inset),cy+(y-cy)*(1-inset)) for x,y in pts]; b.add([(x,y,z0) for x,y in pts]+[(x,y,z1) for x,y in q],[tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],hx(col) if isinstance(col,int) else col)
def voronoi(cell,jit,gap,rmax,seed=3): # irregular paving stones
    random.seed(seed); P={}; k=int(rmax/cell)+2
    for i in range(-k,k+1):
        for j in range(-k,k+1): P[i,j]=((i+(j%2)*.5+rn(-jit,jit))*cell,(j+rn(-jit,jit))*cell)
    out=[]
    for (i,j),c in P.items():
        if math.hypot(*c)>rmax: continue
        pl=[(c[0]+s*cell*2,c[1]+t*cell*2) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]
        for a in range(-2,3):
            for b in range(-2,3):
                q=P.get((i+a,j+b))
                if not q or q==c: continue
                mx,my=(c[0]+q[0])/2,(c[1]+q[1])/2; dx,dy=q[0]-c[0],q[1]-c[1]; l=math.hypot(dx,dy); dx/=l;dy/=l; mx-=dx*gap/2; my-=dy*gap/2; r=[]
                for u in range(len(pl)):
                    p,s=pl[u],pl[(u+1)%len(pl)]; d0=(p[0]-mx)*dx+(p[1]-my)*dy; d1=(s[0]-mx)*dx+(s[1]-my)*dy
                    if d0<=0: r.append(p)
                    if (d0<0)!=(d1<0): t=d0/(d0-d1); r.append((p[0]+(s[0]-p[0])*t,p[1]+(s[1]-p[1])*t))
                pl=r
                if len(pl)<3: break
        if len(pl)>2: out.append((c,pl))
    return out
def torus(b,x,y,z,Rr,r,col,n=48,m=8): 
    v=[((Rr+r*cos(j/m*tau))*cos(i/n*tau),(Rr+r*cos(j/m*tau))*sin(i/n*tau),r*sin(j/m*tau)) for i in range(n) for j in range(m)]; b.add(v,[(i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n) for j in range(m)],hx(col),M(x,y,z))
def rockat(b,x,y,z,r,col): b.add(*ring(8,[(.55,-.3),(1,.05),(.82,.5),(.4,.75)]),hx(col),M(x,y,z,rn(-.25,.25),rn(-.25,.25),rn(0,6),r*rn(.8,1.35),r,r*.8))
def path(b,pts,r,col): [beam(b,col,pts[i],pts[i+1],r) for i in range(len(pts)-1)]
def bellmark(b,x,y,s,z,col,w=.045): # the mark of the Toll House
    for q in((.95,1.0),(.62,.66)): torus(b,x,y,z,q[0]*s,w*s*.6,col,72,6)
    L=[(-.42,-.3),(-.32,-.18),(-.27,.05),(-.22,.26),(-.1,.37),(.1,.37),(.22,.26),(.27,.05),(.32,-.18),(.42,-.3),(-.42,-.3)]; path(b,[(x+u*s,y+v*s,z) for u,v in L],w*s*.7,col); path(b,[(x-.06*s,y+.3*s,z),(x+.04*s,y+.12*s,z),(x-.05*s,y,z),(x+.05*s,y-.28*s,z)],w*s*.5,col)
    for i in range(16): a=i/16*tau; path(b,[(x+cos(a)*.7*s,y+sin(a)*.7*s,z),(x+cos(a)*(.87 if i%2 else .82)*s,y+sin(a)*(.87 if i%2 else .82)*s,z)],w*s*.4,col)
pick=lambda *a:random.choice(a[0] if len(a)==1 else a); smoothK=lambda q,x,y:1 if q<7 or nz((x*.4,y*.4,5))>-.28 else -1
hot=B(); SUN=(3.2,(1,.96,.9),34,-30); SKY=((.75,.85,1),.75); ALPHA=0 # stilt and causeway leave the water out: the game draws it moving
if BI=='stilt': # wet planks over black water
    pl,rope,misc=B(),B(),B(); y=-R
    while y<R:
        h=rn(.42,.62); half=math.sqrt(max(0,R*R-(y+h/2)**2))+rn(-.5,.35); x=-half
        while x<half-.3:
            w=min(rn(2.2,5.5),half-x); c=mix(hx(0x86694a),hx(0x3e3a3a),rn(0,1)**1.2); c=mix(c,hx(0x5f6f5a),max(0,fbm(x,y,.25,2)*1.6)); hole=rn(0,1)<.035 and inR(x+w/2,y,13.5)
            if not hole:
                pl.add(BOXV,BOXF,c,M(x+w/2,y+h/2,rn(-.03,.03),rn(-.02,.02),rn(-.005,.005),rn(-.006,.006),w-.035,h-.05,.14))
                for q in(.12,w-.12):
                    for k in(.25,.75): cyl(misc,0x1d1a18,x+q,y+h*k,.075,.03,.03)
            x+=w
        y+=h
    for a in(-9.5,-3.2,3.2,9.5): box(pl,0x3a322b,a,0,-.35,.4,30,.3)
    bevel(flush(pl,'planks',shade('planks',.42,2.2,.55,.55,(.35,3.2,1))),.03)
    for cx,cy,r in((-9.6,7.4,.62),(10.4,-6.6,.55),(7.8,10.2,.5),(-11.2,-5.2,.55)):
        for k in range(4): torus(rope,cx+rn(-.03,.03),cy+rn(-.03,.03),.11+k*.05,r-k*.07,.055,0xb09a6a)
    path(rope,[(cx,cy,.11) for cx,cy in[(-13+i*.7,-11+sin(i*.8)*1.1+i*.05) for i in range(12)]],.05,0xa08a5c)
    for i in range(16): # a dropped net
        for j in range(16):
            f=lambda i,j:(9.2+i*.24+nz((i*.3,j*.3,1))*.6,4.2+j*.2+nz((i*.3,j*.3,8))*.6,.1); beam(rope,0x9a8a66,f(i,j),f(i+1,j),.012); beam(rope,0x9a8a66,f(i,j),f(i,j+1),.012)
    for i in range(60): # fish bones, scales and weed
        a,q=rn(0,tau),rn(5,14.6); x,y=cos(a)*q,sin(a)*q
        if i%5==0: g=rn(0,6); path(misc,[(x-.3*cos(g),y-.3*sin(g),.1),(x+.3*cos(g),y+.3*sin(g),.1)],.025,0xd8d0b8); [path(misc,[(x+cos(g)*k*.08-sin(g)*.1,y+sin(g)*k*.08+cos(g)*.1,.1),(x+cos(g)*k*.08+sin(g)*.1,y+sin(g)*k*.08-cos(g)*.1,.1)],.012,0xd8d0b8) for k in(-2,-1,0,1)]
        else: path(misc,[(x+rn(-.1,.1)+k*.12*cos(i),y+rn(-.1,.1)+k*.12*sin(i),.09) for k in range(5)],.025,0x4a6a3e)
    flush(rope,'rope',shade('rope',.8,14,.4,.3)); flush(misc,'misc',mat('misc',.7))
    ALPHA=1; SUN=(3.0,(.86,.93,1),36,-38)
    for x,y in((-8,-9),(9,-9.5),(-12.5,2),(12.6,1.5),(0,-13.5),(-7,11),(6,12)): light(x,y,1.5,0xff9838,90,.15)
if BI=='causeway': # sea-worn paving, tide pools and old runes
    st,weed,shell=B(),B(),B()
    for (cx,cy),p in voronoi(1.55,.24,.12,R-.2):
        if math.hypot(cx,cy)<3.0: continue
        h=.12+rn(-.07,.07)+nz((cx*.35,cy*.35,3))*.12; low=nz((cx*.22,cy*.22,7))>.34
        if low and math.hypot(cx,cy)>5: continue
        poly(st,p,-.5,h,mix(mix(hx(0x8d9da2),hx(0x5a6d74),rn(0,1)),hx(0x4e8074),max(0,nz((cx*.3,cy*.3,12))*1.5)),.05)
    for k,(r0,r1,n) in enumerate(((.0,1.15,1),(1.22,2.1,10),(2.18,3.05,16))): # the old toll circle
        if k==0: poly(st,[(cos(i/40*tau)*r1,sin(i/40*tau)*r1) for i in range(40)],-.5,.16,0x9fb0b2,.02); continue
        for i in range(n): a,b=i/n*tau+.02/r0,(i+1)/n*tau-.02/r0; poly(st,[(cos(a+(b-a)*t/6)*r1,sin(a+(b-a)*t/6)*r1) for t in range(7)]+[(cos(b-(b-a)*t/6)*r0,sin(b-(b-a)*t/6)*r0) for t in range(7)],-.5,.12+rn(-.03,.03),mix(hx(0x93a5a8),hx(0x647a80),rn(0,1)),.03)
    bevel(flush(st,'st',shade('st',.55,2.6,.5,.8)),.05)
    bellmark(hot,0,0,1.02,.165,0x35e8d0,.05)
    for i in range(16): # runes around the ring
        a=(i+.5)/16*tau; x,y=cos(a)*2.62,sin(a)*2.62; k=random.choice(([(-.12,-.18),(0,.18),(.12,-.18)],[(-.1,.18),(-.1,-.18),(.12,0),(-.1,.18)],[(0,-.2),(0,.2),(.12,.06)],[(-.12,.15),(.12,.15),(-.12,-.15),(.12,-.15)])); c,s=cos(a-pi/2),sin(a-pi/2); path(hot,[(x+u*c-v*s,y+u*s+v*c,.15) for u,v in k],.02,0x35e8d0)
    for i in range(420): # weed lying the way the tide left it
        a,q=rn(0,tau),R*math.sqrt(rn(.12,1)); x,y=cos(a)*q,sin(a)*q
        if fbm(x,y,.35,4)<.02 and q<13: continue
        L=[];g=rn(-.5,.5)
        for k in range(7): L.append((x,y,.17+.02*sin(k))); x+=.13*cos(g);y+=.13*sin(g);g+=rn(-.5,.5)
        path(weed,L,rn(.018,.04),random.choice((0x2f6a4a,0x3f7a44,0x1f5a50,0x6a7a3a)))
    for i in range(240):
        a,q=rn(0,tau),R*math.sqrt(rn(.1,1)); x,y=cos(a)*q,sin(a)*q
        if nz((x*.7,y*.7,2))>.1: rockat(shell,x,y,.15,rn(.03,.085),random.choice((0xd8d4c4,0xb8b4a8,0xe0c8b0)))
    for x,y,s in((6.3,3.1,.32),(-7.6,-2.2,.28),(3.1,-8.4,.3),(-4,9.1,.34),(11,-3,.3)): # starfish
        for k in range(5): a=k*tau/5+x; shell.add(*ring(6,[(1,0),(.15,1)]),hx(0xd86a44),Matrix.Translation((x,y,.17))@Euler((0,pi/2,a)).to_matrix().to_4x4()@Matrix.Diagonal((.045,.09,s,1)))
    flush(weed,'weed',mat('weed',.35)); flush(shell,'shell',mat('shell',.6))
    for i in range(170): a,q=rn(0,tau),rn(5,15); x,y=cos(a)*q,sin(a)*q; (nz((x*.22,y*.22,7))>.36) and hot.add(*ring(6,[(1,0),(.4,1)]),hx(random.choice((0x2ae0d0,0x3a9cff))),M(x,y,-.17,0,0,0,.035,.035,.03))
    ALPHA=1; SUN=(3.1,(.85,1,1),40,-34)
if BI=='works': # iron deck over running fire
    ir,rv,cr=B(),B(),B(); PW=2.6
    def chan(x,y): # where the molten oil runs
        a=math.atan2(y,x); q=math.hypot(x,y); return min(abs(q-9.2-.5*sin(a*5)),*[abs(((a-t-.12*sin(q*.6)+pi)%tau)-pi)*q for t in(.5,1.75,2.9,4.1,5.35)] if q>3.4 else [9])
    def f(x,y): return -.05+fbm(x,y,.9,1)*.16+fbm(x,y,3,5)*.05-max(0,1-chan(x,y)/.55)**.6*.75
    def cf(x,y,z): return mix(mix(hx(0x4c423d),hx(0x2b2524),fbm(x,y,.8,3)+.5),hx(0x7a3a1c),max(0,1-chan(x,y)/.95)*.7)
    land(f,cf,shade('rock',.8,4,.5,.7),560)
    k=int(R/PW)+1
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            x,y=(i+(j%2)*.5)*PW,j*PW
            if not inR(x,y,R-1.2) or min(chan(x+a*PW*.5,y+b*PW*.5) for a in(-1,-.5,0,.5,1) for b in(-1,-.5,0,.5,1))<.3 or rn(0,1)<.06: continue
            c=mix(hx(0x6a6260),hx(0x453a36),rn(0,1)); c=mix(c,hx(0x8a4a26),max(0,rn(-.5,.6))); tl=(rn(-.015,.015),rn(-.015,.015),rn(-.01,.01)); ir.add(BOXV,BOXF,c,M(x,y,.08,*tl,PW-.08,PW-.08,.12)); [cyl(rv,0x8a7a70,x+a*(PW/2-.16),y+b*(PW/2-.16),.15,.055,.05) for a in(-1,0,1) for b in(-1,0,1) if a or b]
            if (i*3+j*7)%4==0: [box(rv,0x1a1412,x,y+q*.2,.145,PW-.8,.09,.012) for q in range(-4,5)]
            else: [box(ir,0x5a4f4a,x+(q%2-.5)*.0+rn(-.0,.0),y+q*.24,.15,PW-.7,.05,.03) for q in range(-4,5)]
    cyl(ir,0x5a4c46,0,0,.12,3.0,.26,n=64); torus(rv,0,0,.25,2.75,.11,0x94643c,80); torus(rv,0,0,.25,1.55,.07,0x94643c,64); [cyl(rv,0xb08a60,cos(i/20*tau)*2.4,sin(i/20*tau)*2.4,.27,.1,.09,n=10) for i in range(20)]
    for i in range(10): a=i/10*tau; box(hot,0xff5a10,cos(a)*2.0,sin(a)*2.0,.25,.62,.1,.02,0,0,a)
    bevel(flush(ir,'iron',shade('iron',.45,2.4,.55,.35,metal=.35)),.03); flush(rv,'rivet',shade('rivet',.4,6,.4,.2,metal=.5))
    for i in range(700):
        x,y=rn(-R,R),rn(-R,R); (chan(x,y)>.42 and inR(x,y)) and rockat(cr,x,y,.1,rn(.03,.11),random.choice((0x3a322f,0x57483f,0x241f1e)))
    flush(cr,'coal',mat('coal',.8)); w=B(); box(w,0x0c0605,0,0,-.62,60,60,.1); flush(w,'w',mat('w',.5)); SUN=(2.9,(1,.86,.74),38,-30); SKY=((1,.85,.75),.7)
    hot2=B(); box(hot2,0xff7a1e,0,0,-.43,33,33,.02); LAVA=hot2
if BI=='reeds': # a trampled clearing in dry gold reeds
    def pathd(x,y): return min(abs(y-2.2*sin(x*.28)),abs(x+1.5-1.8*sin(y*.33)))
    def f(x,y): return fbm(x,y,.45,2)*.35+fbm(x,y,2.2,6)*.06-.12*max(0,1-pathd(x,y)/1.4)
    def cf(x,y,z): g=mix(hx(0x6a6a2e),hx(0x9a7a34),fbm(x,y,.5,8)*1.3+.5); return mix(mix(g,hx(0x4a4a22),fbm(x,y,1.6,4)+.1),mix(hx(0x7a5c3a),hx(0x5a4028),fbm(x,y,1.4,1)+.5),1.25-pathd(x,y)/1.3)
    land(f,cf,shade('mud',.85,5,.42,.6)); straw,leaf,cap=B(),B(),B()
    for i in range(15000):
        a,q=rn(0,tau),16*math.sqrt(rn(0,1)); x,y=cos(a)*q,sin(a)*q
        if pathd(x,y)<rn(.3,1.3) and rn(0,1)<.88: continue
        g=nz((x*.16,y*.16,3))*7+rn(-.45,.45); l=rn(.25,.75); z=f(x,y)+.03; w=.016; dx,dy=cos(g)*l,sin(g)*l; straw.add([(x-dy*w/l,y+dx*w/l,z),(x+dy*w/l,y-dx*w/l,z),(x+dx,y+dy,z+rn(.03,.22))],[(0,1,2),(2,1,0)],hx(random.choice((0xd8b050,0xb88c38,0xe6c874,0x8a8238,0x9c6c2a))))
    for i in range(1500):
        a,q=rn(0,tau),15.5*math.sqrt(rn(0,1)); x,y=cos(a)*q,sin(a)*q; g=rn(0,tau); s=rn(.06,.13); u=lambda p,r:(x+p*s*cos(g)-r*s*sin(g),y+p*s*sin(g)+r*s*cos(g),f(x,y)+.07+rn(0,.05)); leaf.add([u(-1,0),u(0,-.5),u(1,0),u(0,.5)],[(0,1,2,3),(3,2,1,0)],hx(random.choice((0xd8702a,0xb8461e,0xe0a03a,0x8a3a1c))))
    for i in range(24): # rings of small glowing caps
        a,q=rn(0,tau),rn(4.5,14.5); X,Y=cos(a)*q,sin(a)*q
        for k in range(random.randint(3,8)): x,y=X+rn(-.5,.5),Y+rn(-.5,.5); s=rn(.05,.12); cap.add(*ring(8,[(1,0),(.9,.3),(.5,.7),(.1,.85)]),hx(0xd8c890),M(x,y,f(x,y)+.1,0,0,0,s,s,s)); hot.add(*ring(8,[(1,0),(.9,.3),(.5,.7),(.1,.85)]),hx(0xb8f04a),M(x,y,f(x,y)+.105,0,0,0,s,s,s)); 
        light(X,Y,.4,0xc0ff50,5,.1)
    for i in range(40): x,y=rn(-15,15),rn(-15,15); inR(x,y,15) and rockat(cap,x,y,f(x,y),rn(.1,.26),random.choice((0x8a8468,0x6a6650)))
    flush(straw,'straw',mat('straw',.6)); flush(leaf,'leaf',mat('leaf',.7)); flush(cap,'cap',mat('cap',.8)); SUN=(3.9,(1,.84,.56),50,-46); SKY=((1,.92,.7),.7)
if BI=='chapel': # drowned marble, silt and coral
    ti,ti2,co_,bone=B(),B(),B(),B(); T_=1.9; k=9
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            x,y=i*T_,j*T_
            if not inR(x,y,R-.3) or math.hypot(x,y)<3.6 or (rn(0,1)<.07 and math.hypot(x,y)>6): continue
            b=ti if (i+j)%2 else ti2; c=mix(hx(0xb8b2c4),hx(0x8f88a4),rn(0,1)) if b is ti else mix(hx(0x453a63),hx(0x2e2a4a),rn(0,1)); t=(rn(-.02,.02),rn(-.02,.02)) if rn(0,1)<.75 else (rn(-.07,.07),rn(-.07,.07))
            if rn(0,1)<.2: # split tile
                q=rn(-.4,.4); h=T_/2-.03; poly(b,[(x-h,y-h),(x+q,y-h),(x+q*.3+.1,y+h),(x-h,y+h)],-.3,.06+rn(-.04,.02),c,.01); poly(b,[(x+q+.06,y-h),(x+h,y-h),(x+h,y+h),(x+q*.3+.16,y+h)],-.3,.05+rn(-.05,.02),c,.01)
            else: b.add(BOXV,BOXF,c,M(x,y,-.05+rn(-.03,.02),*t,0,T_-.06,T_-.06,.24))
    for r0,r1,n,cs in((0,.95,1,(0xd8b060,)),(1.0,2.1,8,(0x5a3a9a,0xb8b2c4)),(2.16,2.9,24,(0x2e2a4a,0xc8b070,0x8f88a4)),(2.96,3.7,16,(0xb8b2c4,0x5a3a7a))): # a rose set into the floor
        if r0==0: poly(ti,[(cos(i/40*tau)*r1,sin(i/40*tau)*r1) for i in range(40)],-.3,.08,0xb89a5a,.01); continue
        for i in range(n): a,b=i/n*tau+.02/r0,(i+1)/n*tau-.02/r0; poly(ti,[(cos(a+(b-a)*t/6)*r1,sin(a+(b-a)*t/6)*r1) for t in range(7)]+[(cos(b-(b-a)*t/6)*r0,sin(b-(b-a)*t/6)*r0) for t in range(7)],-.3,.07+rn(-.012,.012),cs[i%len(cs)],.012)
    bellmark(ti,0,0,.86,.085,0x3a2a1a,.05); bevel(flush(ti,'t1',shade('t1',.28,1.6,.35,.12)),.025); bevel(flush(ti2,'t2',shade('t2',.26,1.6,.4,.12)),.025)
    land(lambda x,y:-.12+max(-.2,fbm(x,y,.3,6))*.75+max(0,math.hypot(x,y)-11.5)*.1-max(0,1-math.hypot(x,y)/5.5)*.5,lambda x,y,z:mix(hx(0x6d6a88),hx(0x4a5a72),fbm(x,y,1.2,3)+.5),shade('silt',.9,6,.3,.4))
    for i in range(38): # coral
        a,q=rn(0,tau),rn(9.5,15.2); X,Y=cos(a)*q,sin(a)*q; c=random.choice((0xb8406a,0xc86a48,0x7a4ac0,0x3a9a9a))
        for k in range(rn(0,1)<.5 and 9 or 14): g=rn(0,tau); l=rn(.12,.4); path(co_,[(X,Y,.1),(X+cos(g)*l*.6,Y+sin(g)*l*.6,.22),(X+cos(g+rn(-.6,.6))*l,Y+sin(g+rn(-.6,.6))*l,.34)],rn(.03,.055),c)
        if i%3==0: light(X,Y,.7,c,9,.15)
    for i in range(26): a,q=rn(0,tau),rn(6,15); x,y=cos(a)*q,sin(a)*q; g=rn(0,6); path(bone,[(x,y,.13),(x+.45*cos(g),y+.45*sin(g),.13)],.045,0xd8d0c0); [rockat(bone,x+u*cos(g),y+u*sin(g),.13,.07,0xd8d0c0) for u in(0,.45)]
    flush(co_,'coral',mat('coral',.5)); flush(bone,'bone',mat('bone',.7)); SUN=(3.1,(.9,.86,1),34,-28); SKY=((.75,.72,1),.85)
if BI=='tower': # cobbles under trodden snow
    st=B(); 
    for (cx,cy),p in voronoi(.78,.22,.09,R): h=.1+rn(-.04,.04); poly(st,p,-.4,h,mix(hx(0x7d7f8c),hx(0x55565f),rn(0,1)),.07)
    bevel(flush(st,'st',shade('st',.6,4,.4,.5)),.06)
    FT=[]
    for t in range(9):
        a=rn(0,tau); x,y=cos(a)*14,sin(a)*14; g=a+pi+rn(-.5,.5)
        for k in range(34): FT.append((x+(-1)**k*.13*-sin(g),y+(-1)**k*.13*cos(g))); x+=cos(g)*.62; y+=sin(g)*.62; g+=rn(-.16,.16)
    cell={}
    for q in FT: cell.setdefault((int(q[0]//1),int(q[1]//1)),[]).append(q)
    def f(x,y):
        r=math.hypot(x,y); z=.02+fbm(x,y,.32,5)*.42+fbm(x,y,1.7,2)*.05+max(0,r-6.5)*.028-max(0,1-r/6.5)*.22
        for i in(-1,0,1):
            for j in(-1,0,1):
                for a,b in cell.get((int(x//1)+i,int(y//1)+j),()): d=math.hypot((x-a)/.17,(y-b)/.2); z-=.11*max(0,1-d*d) if d<1 else 0
        return z
    land(f,lambda x,y,z:mix(hx(0x8c9fc2),hx(0xcdd8ea),(z-.02)*3+.35),shade('snow',.7,9,.08,.35),900)
    ice=B(); [ice.add(*ring(30,[(1,-.5),(1,.5)]),hx(0x7fb4d8),M(x,y,.075,0,0,0,r*1.3,r,.05)) for x,y,r in((6.5,-4.2,1.0),(-7.4,3.8,1.25),(2.5,8.5,.9))]; flush(ice,'ice',shade('ice',.05,1.5,.3,.05))
    bellmark(hot,0,0,2.4,.17,0xffb040,.02); bk=B(); bellmark(bk,0,0,2.4,.15,0x8a6a3a,.028); flush(bk,'inlay',mat('inlay',.35,.7))
    for i in range(12): a=i/12*tau+.13; light(cos(a)*14.6,sin(a)*14.6,1.6,0xffa040,60,.12)
    SUN=(2.5,(.9,.94,1),58,-52); SKY=((.72,.82,1),.55)
if BI=='pale': # the weighing floor: rings of cut salt around a pair of scales
    st,bo,br=B(),B(),B(); land(lambda x,y:-.04+fbm(x,y,.5,2)*.22+abs(sin((y*1.2+fbm(x,y,.3,4)*3)*2.2))*.04,lambda x,y,z:mix(mix(hx(0xd8a878),hx(0xa87850),fbm(x,y,.6,5)+.4),hx(0xf0e4d6),max(0,fbm(x,y,.9,8)*2)),shade('sand',.75,10,.12,.35),420)
    for r0,r1,n,c0,c1 in((0,3.1,1,0xf4ece2,0xf4ece2),(3.2,4.6,18,0xe0c8b4,0xc0a08c),(4.7,7.0,20,0xf4ece2,0xd8c4b4),(7.1,7.9,40,0x8a6a5c,0x6a4c44),(8.0,10.6,26,0xf0e4d8,0xd4beac),(10.7,12.0,48,0xd8b4a0,0xb8907c)):
        if n==1: poly(st,[(cos(i/48*tau)*r1,sin(i/48*tau)*r1) for i in range(48)],-.5,.12,hx(c0),.01); continue
        for i in range(n):
            a,b=i/n*tau+.03/r0,(i+1)/n*tau-.03/r0; m=(a+b)/2; q=(r0+r1)/2; k=smoothK(q,cos(m)*q,sin(m)*q)
            if k<0: continue
            poly(st,[(cos(a+(b-a)*t/5)*r1,sin(a+(b-a)*t/5)*r1) for t in range(6)]+[(cos(b-(b-a)*t/5)*r0,sin(b-(b-a)*t/5)*r0) for t in range(6)],-.5,.1+rn(-.05,.04),mix(hx(c0),hx(c1),rn(0,1)),.01)
    bevel(flush(st,'st',shade('st',.5,3,.25,.6)),.05)
    G=0x36d8d0; path(hot,[(0,-1.9,.15),(0,1.8,.15)],.07,G); path(hot,[(-2.0,1.25,.15),(-1,1.5,.15),(0,1.6,.15),(1,1.5,.15),(2.0,1.25,.15)],.06,G); path(hot,[(-.8,-1.95,.15),(.8,-1.95,.15)],.08,G)
    for s in(-1,1): path(hot,[(s*2-.62,-.35,.15),(s*2,1.25,.15),(s*2+.62,-.35,.15)],.03,G); path(hot,[(s*2+cos(pi+i/10*pi)*.7,-.35+sin(pi+i/10*pi)*.5,.15) for i in range(11)]+[(s*2-.7,-.35,.15)],.05,G)
    torus(hot,0,0,.14,2.75,.05,G,96)
    for i in range(20): a=(i+.5)/20*tau; path(hot,[(cos(a)*5.3,sin(a)*5.3,.13),(cos(a)*6.4,sin(a)*6.4,.13)],.035,G) if i%2 else torus(hot,cos(a)*5.85,sin(a)*5.85,.13,.26,.035,G,20)
    for i in range(46):
        a,q=rn(0,tau),rn(6,15); x,y=cos(a)*q,sin(a)*q; g=rn(0,6); path(bo,[(x,y,.17),(x+.5*cos(g),y+.5*sin(g),.18)],.045,0xd8c8a8); [rockat(bo,x+u*cos(g),y+u*sin(g),.14,.075,0xe0d0b0) for u in(0,.5)]
    for i in range(300): a,q=rn(0,tau),R*math.sqrt(rn(.3,1)); rockat(bo,cos(a)*q,sin(a)*q,.05,rn(.03,.12),pick((0xfff4ea,0xd8b8a4,0xb08868)))
    flush(bo,'bone',mat('bone',.6)); SUN=(3.0,(1,.95,.86),52,-40); SKY=((.8,.88,1),.62)
if BI=='moth': # a ring of old roots, with wings drawn in living thread
    ro,ca,lf,my=B(),B(),B(),B(); f=lambda x,y:fbm(x,y,.45,2)*.35+fbm(x,y,2.2,6)*.07
    land(f,lambda x,y,z:mix(mix(hx(0x3a2f38),hx(0x24202c),fbm(x,y,.9,3)+.5),hx(0x2a5046),max(0,min(1,(math.hypot(x,y)-9.5)/3+fbm(x,y,.6,8)))),shade('soil',.85,8,.25,.5),480)
    for q in(3.1,8.9,9.5):
        for s in range(3 if q>4 else 1): L=[]; [L.append((cos(i/70*tau)*(q+.3*sin(i*.7+s*2)),sin(i/70*tau)*(q+.3*sin(i*.7+s*2)),.12+.09*sin(i*.5+s*2.1))) for i in range(71)]; path(ro,L,.13 if q>4 else .09,pick((0x5a463e,0x43332f,0x6a5448)))
    for i in range(34):
        a=rn(0,tau); q=rn(9.6,14.5); x,y=cos(a)*q,sin(a)*q; g=a+rn(-1,1); L=[]
        for k in range(18): L.append((x,y,f(x,y)+.05+.05*sin(k*.6))); x+=.3*cos(g); y+=.3*sin(g); g+=rn(-.3,.3)
        [beam(ro,pick((0x4a3a34,0x5a463a)),L[k],L[k+1],.1*(1-k/20)) for k in range(17)]
    def vein(b,x,y,g,w,n,col,lim): # threads that branch
        S=[(x,y,g,w)]
        while S:
            x,y,g,w=S.pop(); L=[]
            for k in range(n):
                L.append((x,y,f(x,y)+.03)); x+=.13*cos(g); y+=.13*sin(g); g+=rn(-.34,.34)
                if not lim(x,y): break
            path(b,L,w,col)
            if w>.014 and len(L)==n: S+=[(x,y,g+rn(.3,.7),w*.7),(x,y,g-rn(.3,.7),w*.7)]
    for s in(-1,1): # two great wings, seen from above
        for up,Kp,e in((1,((.35,.5),(1.5,3.0),(3.4,5.3),(5.6,6.3),(6.0,5.0),(5.1,3.4),(4.6,1.7),(3.0,.75),(1.4,.4),(.35,.3)),(3.9,4.0)),(0,((.35,-.1),(1.8,-.2),(3.6,-.5),(4.7,-1.6),(4.5,-3.1),(3.9,-4.4),(3.6,-6.0),(2.8,-5.0),(1.6,-4.3),(.8,-2.4),(.35,-.7)),(3.0,-2.6))):
            Lr=[]
            for i in range(len(Kp)-1):
                p0,p1,p2,p3=Kp[max(0,i-1)],Kp[i],Kp[i+1],Kp[min(len(Kp)-1,i+2)]
                for q in range(6): t=q/6; h=[.5*(2*p1[c]+(p2[c]-p0[c])*t+(2*p0[c]-5*p1[c]+4*p2[c]-p3[c])*t*t+(3*p1[c]-p0[c]-3*p2[c]+p3[c])*t**3) for c in(0,1)]; Lr.append((s*h[0],h[1],f(s*h[0],h[1])+.07))
            Lr.append((s*Kp[-1][0],Kp[-1][1],f(0,0)+.07)); path(hot,Lr,.06,0x56e8b8); torus(hot,s*e[0],e[1],f(s*e[0],e[1])+.08,.8 if up else .62,.075,0xff5aa8,40); torus(hot,s*e[0],e[1],f(s*e[0],e[1])+.08,.42 if up else .3,.05,0xffc870,30)
            for k in range(6,len(Lr)-6,5): x,y,_=Lr[k]; path(hot,[(s*.4,.4 if up else -.4,f(0,0)+.06)]+[(s*.4+(x-s*.4)*t,(.4 if up else -.4)+(y-(.4 if up else -.4))*t+.18*sin(t*pi),f(x*t,y*t)+.05) for t in(.25,.5,.75,.97)],.018,0x3ab894)
        path(hot,[(s*.08,1.2,.2),(s*.5,2.0,.2),(s*.75,2.9,.2)],.035,0x56e8b8)
    for k in range(9): torus(hot,0,1.1-k*.34,.16,.2-.012*k,.05,0x56e8b8,18)
    for i in range(40): a=rn(0,tau); vein(my,cos(a)*rn(6,12),sin(a)*rn(6,12),a+rn(-1,1),.03,9,pick((0xa8a0b4,0x9ab8b0)),lambda x,y:math.hypot(x,y)>3.4)
    for i in range(70):
        a=rn(0,tau); q=rn(9.2,15); x,y=cos(a)*q,sin(a)*q; c=pick((0xc8508a,0x4ac0b0,0xd8a0c8,0x7a58b0))
        for k in range(pick((3,5))): u,v=x+rn(-.35,.35),y+rn(-.35,.35); s=rn(.08,.24); ca.add(*ring(12,[(.2,-.6),(1,0),(.8,.45),(.3,.7)]),hx(c),M(u,v,f(u,v)+.18,rn(-.2,.2),rn(-.2,.2),0,s,s,s)); [rockat(ca,u+s*.5*cos(a_),v+s*.5*sin(a_),f(u,v)+.18+s*.55,s*.12,0xf0e8d8) for a_ in(1,3,5)]; rn(0,1)<.25 and cyl(hot,c,u,v,f(u,v)+.1,s*1.25,.02)
    for i in range(900): a,q=rn(0,tau),R*math.sqrt(rn(0,1)); x,y=cos(a)*q,sin(a)*q; g=rn(0,tau); s=rn(.05,.12); u=lambda p,r:(x+p*s*cos(g)-r*s*sin(g),y+p*s*sin(g)+r*s*cos(g),f(x,y)+.04+rn(0,.05)); lf.add([u(-1,0),u(0,-.5),u(1,0),u(0,.5)],[(0,1,2,3),(3,2,1,0)],hx(pick((0x6a4a5a,0x7a5a44,0x4a3440))))
    flush(ro,'root',shade('root',.7,9,.35,.4)); flush(ca,'cap',mat('cap',.35)); flush(lf,'leaf',mat('leaf',.75)); flush(my,'my',mat('my',.5)); SUN=(3.2,(.84,.94,1),44,-34); SKY=((.75,.85,1),.8)
if BI=='red': # the killing floor: every slab slopes to the drain
    st,ir,bo=B(),B(),B(); chn=lambda x,y:min([abs(math.hypot(x,y)-8.6)]+[abs(((math.atan2(y,x)-t-.05*sin(math.hypot(x,y))+pi)%tau)-pi)*math.hypot(x,y) for t in[i/8*tau+.2 for i in range(8)]]) if math.hypot(x,y)>2.6 else 9
    land(lambda x,y:-.06+fbm(x,y,.5,4)*.1,lambda x,y,z:mix(hx(0x8a0a12),hx(0x40040a),fbm(x,y,1.1,3)+.5),shade('blood',.05,3,.3,.05),300)
    for (cx,cy),p in voronoi(1.35,.2,.09,R-.2):
        d=math.hypot(cx,cy)
        if d<2.9 or chn(cx,cy)<.42: continue
        c=mix(hx(0x7a6a68),hx(0x443840),rn(0,1)); poly(st,p,-.4,.1+rn(-.05,.04)+d*.006,mix(c,hx(0x7a1418),max(0,min(.8,.9-chn(cx,cy)*.55+nz((cx*.4,cy*.4,3))))),.05)
    for i in range(20): a,b=i/20*tau+.01,(i+1)/20*tau-.01; poly(st,[(cos(a+(b-a)*t/3)*2.95,sin(a+(b-a)*t/3)*2.95) for t in range(4)]+[(cos(b-(b-a)*t/3)*2.25,sin(b-(b-a)*t/3)*2.25) for t in range(4)],-.4,.14,mix(hx(0x5a4c50),hx(0x3a3036),rn(0,1)),.02)
    bevel(flush(st,'st',shade('st',.4,3,.45,.6)),.045); cyl(hot,0xd81018,0,0,.02,2.2,.02,n=48); IR=0x2a262c
    for i in range(-5,6): h=math.sqrt(2.2**2-(i*.4)**2); box(ir,IR,i*.4,0,.08,.13,2*h,.14); 
    for i in(-3,0,3): h=math.sqrt(2.2**2-(i*.5)**2); box(ir,IR,0,i*.5,.1,2*h,.16,.14)
    torus(ir,0,0,.12,2.22,.13,0x3a343a,64); [torus(ir,cos(a)*5.6,sin(a)*5.6,.17,.42,.07,0x4a4048,28) for a in[i/4*tau+.6 for i in range(4)]]
    for i in range(6): # dropped chains
        a=rn(0,tau); q=rn(9.5,13); x,y=cos(a)*q,sin(a)*q; g=rn(0,tau)
        for k in range(22): torus(ir,x,y,.18+.03*(k%2),.12,.035,0x5a4e54,12,5); x+=.2*cos(g); y+=.2*sin(g); g+=rn(-.35,.35)
    for i in range(70):
        a,q=rn(0,tau),rn(4,15); x,y=cos(a)*q,sin(a)*q; g=rn(0,6); path(bo,[(x,y,.2),(x+.5*cos(g),y+.5*sin(g),.2)],.042,0xc8b098); [rockat(bo,x+u*cos(g),y+u*sin(g),.17,.07,0xd0b8a0) for u in(0,.5)]
    for i in range(14): a,q=rn(0,tau),rn(7,14); rockat(bo,cos(a)*q,sin(a)*q,.2,.2,0xd8c4a8)
    for i in range(8): # letters of the debt, burning around the drain
        a=(i+.5)/8*tau; c,s=cos(a),sin(a); [path(hot,[(c*(3.6+u)-s*v,s*(3.6+u)+c*v,.2) for u,v in L],.045,0xff2a20) for L in(((0,-.2),(0,.2)),((.0,0),(.7,0)),((.35,-.25 if i%2 else .0),(.6,.25)))]
    flush(ir,'iron',mat('iron',.4,.6)); flush(bo,'bone',mat('bone',.6)); SUN=(3.1,(1,.86,.84),42,-34); SKY=((1,.78,.78),.7)
hotM=mat('hot',.8,0,2.2); hotO=flush(hot,'hot',hotM) if hot.v else None; lavaO=None
if BI=='works':
    m=bpy.data.materials.new('lava'); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=1.6; r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp; e.elements[0].position=.34; e.elements[0].color=(.05,.004,0,1); e.elements[1].position=.66; e.elements[1].color=(1,.62,.12,1); q=e.elements.new(.5); q.color=(.9,.13,.008,1); g=t.nodes.new('ShaderNodeNewGeometry'); L=t.links.new; L(g.outputs['Position'],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],p.inputs['Emission Color']); L(r.outputs[0],p.inputs['Base Color']); p.inputs['Emission Strength'].default_value=2.4; lavaO=link(bpy.data.meshes.new('lv'),m); me=lavaO.data; me.from_pydata(LAVA.v,[],LAVA.f)
LO=[]
for x_,y_,z_,c,e,r in LIGHTS: l=bpy.data.lights.new('l','POINT'); l.energy=e; l.color=hx(c); l.shadow_soft_size=r; o=bpy.data.objects.new('l',l); o.location=(x_,y_,z_); sc.collection.objects.link(o); LO.append(o)
s=bpy.data.lights.new('sun','SUN'); s.energy=SUN[0]; s.color=SUN[1]; s.angle=.12; so=bpy.data.objects.new('sun',s); so.rotation_euler=Euler((math.radians(-SUN[2]*.6),math.radians(SUN[3]),0)); sc.collection.objects.link(so)
sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; bg=sc.world.node_tree.nodes.get('Background') or sc.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(*SKY[0],1); bg.inputs[1].default_value=SKY[1]
cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=31.2; co=bpy.data.objects.new('c',cd); co.location=(0,0,30); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=4; cy.sample_clamp_indirect=3; sc.render.resolution_percentage=100; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.render.image_settings.file_format='PNG'
sc.render.film_transparent=bool(ALPHA); sc.render.image_settings.color_mode='RGBA'
def shot(n,z): sc.render.resolution_x=sc.render.resolution_y=z; sc.render.filepath=f'{OUTD}/{n}.png'; bpy.ops.render.render(write_still=True)
E_=lambda v:[setattr(n.inputs['Emission Strength'],'default_value',v) for m in(hotM,lavaO.data.materials[0] if lavaO else hotM) for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
E_(0); [setattr(o,'hide_render',True) for o in LO]; shot(BI,SZ)
E_(2.2); [setattr(o,'hide_render',False) for o in LO]; so.hide_render=True; bg.inputs[1].default_value=0; shot(BI+'-glow',SZ//2); print('ground done')
