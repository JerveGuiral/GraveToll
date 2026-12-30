"""The northern road as a night diorama: the Saltpale, Mothwood and Redgate. usage: worldmap2.py out.png [width] [samples]   also writes out.json"""
import os; SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'worldmap.py')).read(); exec(SRC[:SRC.index('# ---------- six biomes')])
sin,cos,pi=math.sin,math.cos,math.pi
PL={'pale':(5.3,6.3),'moth':(13.0,10.2),'red':(20.4,7.3)}
ISL=[(5.2,6.6,5.4,3.0),(2.0,9.4,3.4,2.0),(12.8,10.4,4.6,2.9),(20.4,7.6,4.6,2.9),(17.2,11.8,3.2,1.9),(9.0,8.6,2.4,1.3),(16.8,8.6,2.2,1.2),(-1.2,2.2,3.0,1.5),(23.6,13.2,3.2,1.8),(6.2,14.4,3.4,1.5),(15.0,2.2,1.6,.7),(26.2,2.2,2.6,1.4),(9.6,1.6,.8,.45)]
def H(x,y):
    h=-9
    for cx,cy,a,b in ISL: h=max(h,1-math.hypot((x-cx)/a,(y-cy)/b))
    n=noise.noise((x*.9,y*.9,21.3))*.28+noise.noise((x*2.3,y*2.3,24.))*.12+noise.noise((x*6,y*6,29.))*.03; t=h*.95+n*.8; return max(-.6,min(.34,t*.7))+(noise.noise((x*3.4,y*3.4,22.))*.05 if t>.1 else 0)
def bio(x,y): # nearest place wins; the borders are ragged
    d=sorted((math.hypot(x-(px),(y-py)*1.15)+noise.noise((x*.8,y*.8,5.))*1.5,k) for k,(px,py) in PL.items()); return d[0][1],max(0,min(1,(6.4-d[0][0])/1.6))
def road(x,y): # the road that all of them are walking
    P=[(-1.5,1.6),(1.2,3.6),(4.0,4.9),(6.6,5.2),(9.0,7.6),(11.4,8.6),(13.6,8.7),(16.4,8.0),(18.6,5.9),(20.4,5.6)]; m=9
    for (a,b),(c,d) in zip(P,P[1:]): t=max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/((c-a)**2+(d-b)**2))); m=min(m,math.hypot(x-a-t*(c-a),y-b-t*(d-b)))
    return m
exec(SRC[SRC.index('def link(me,m):'):SRC.index('# ---------- Stiltmere ----------')])
wood2,cap,ice_,glow2,reed=B(),B(),B(),B(),B()
def blade(b,X,Y,h,col,w=.02):
    z=max(-.1,H(X,Y)); a=rn(0,6.3); l=rn(.05,.28)*h; dx,dy=math.cos(a)*l,math.sin(a)*l; r=rn(0,3.1); u,v=math.cos(r)*w,math.sin(r)*w
    b.add([(X-u,Y-v,z),(X+u,Y+v,z),(X+dx*.3-u,Y+dy*.3-v,z+h*.55),(X+dx*.3+u,Y+dy*.3+v,z+h*.55),(X+dx,Y+dy,z+h)],[(0,1,3,2),(2,3,4)],hx(col))
def terrain():
    nx,ny=560,330; xs=np.linspace(-6,31,nx); ys=np.linspace(-3,18,ny); v=[(x,y,H(x,y)) for y in ys for x in xs]; f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    me=bpy.data.meshes.new('land'); me.from_pydata(v,[],f); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); cols=[]; mud,moss=hx(0x241e18),hx(0x33452e); CO={'pale':(hx(0xa87650),hx(0xe0c0a0)),'moth':(hx(0x1c4442),hx(0x3f8a70)),'red':(hx(0x3a2a2e),hx(0x6a4a4c))}; RO={'pale':hx(0xe8cbb0),'moth':hx(0x6a6a5a),'red':hx(0x8a6a68)}
    for x,y,z in v:
        k=min(1,max(0,(z-.02)/.10)); g=noise.noise((x*2.1,y*2.1,7.))*.5+.5; bk,bw=bio(x,y); lo,hi=CO[bk]; c=[p+(q-p)*g for p,q in zip(lo,hi)]
        if bk=='pale': s_=.5+.5*sin((y*1.1+x*.35+noise.noise((x*.7,y*.7,2.))*1.6)*9.); c=[p*(.62+.5*s_) for p in c]
        c=[m+(q-m)*bw for m,q in zip(moss,c)]; w=max(0,min(1,(.36-road(x,y)+noise.noise((x*5,y*5,3.))*.12)*6)); c=[p+(q-p)*w*.8 for p,q in zip(c,RO[bk])]
        if bk=='red' and bw>.5: e=max(0,1-abs(noise.noise((x*.9,y*.9,14.)))*16)*(1-w); c=[p+(q-p)*e for p,q in zip(c,hx(0xa01018))]
        cols+=[*[p+(q-p)*k for p,q in zip(mud,c)],1]
    a.data.foreach_set('color',cols); me.polygons.foreach_set('use_smooth',[True]*len(f)); return link(me,mat('land',rough=.95))
# ---------- the Saltpale: mesas, crystals, a stopped caravan, and the scales ----------
def mesa(x,y,r,h):
    z=G(x,y)-.1; n=9; pr=[(1.1,0),(1.0,.12),(.93,.4),(.98,.45),(.86,.75),(.9,.8),(.82,1.)]; a=rn(0,6)
    for i,((r0,z0),(r1,z1)) in enumerate(zip(pr,pr[1:])): stone.add([(cos(q*math.tau/n+a)*rr*r*(1+.13*sin(q*2.4+a)),sin(q*math.tau/n+a)*rr*r*(1+.13*sin(q*2.4+a)),zz*h) for rr,zz in((r0,z0),(r1,z1)) for q in range(n)],[(q,(q+1)%n,n+(q+1)%n,n+q) for q in range(n)],hx((0x9a5a3a,0xb87048,0xa86442,0xc88058,0xb06a48,0xd89a70)[i]),M(x,y,z))
    stone.add([(cos(q*math.tau/n+a)*.84*r*(1+.13*sin(q*2.4+a)),sin(q*math.tau/n+a)*.84*r*(1+.13*sin(q*2.4+a)),h*1.005) for q in range(n)],[tuple(range(n))],hx(0xfaf0e6),M(x,y,z))
for q in((1.0,9.6,.75,1.7),(2.3,10.2,.95,2.5),(3.7,9.9,.6,1.35),(.0,9.0,.5,.9),(1.7,8.6,.45,.7),(7.6,9.0,.5,1.0),(4.7,9.4,.36,.6)): mesa(*q)
for x,y,s in((3.0,8.2,1.),(8.0,6.6,.8),(2.2,5.9,.8),(7.2,8.0,.7),(5.9,3.9,.55),(1.6,7.2,.6)):
    for _ in range(6): spire(ice_,random.choice((0xd8fff8,0x9af4ea,0xfff4f0)),x+rn(-.25,.25),y+rn(-.2,.2),G(x,y)-.05,.07*s,rn(.35,.95)*s,rn(-.35,.35),rn(-.35,.35),rn(0,1.5))
    light(x,y-.3,.5,0x66f0e2,11*s,.1)
def wagon(x,y,rz,col):
    z=G(x,y); m=lambda px,py:(x+cos(rz)*px-sin(rz)*py,y+sin(rz)*px+cos(rz)*py); box(wood,0x6a4428,x,y,z+.24,.7,.32,.14,0,0,rz)
    for i in range(5): px,_=m(-.28+.14*i,0); _,py=m(-.28+.14*i,0); wood2.add([(cos(t)*.19,sin(t)*.24,k) for k in(-.075,.075) for t in[pi*j/6 for j in range(7)]],[(j,j+1,8+j,7+j) for j in range(6)],hx(col if i%2 else 0xf0e4d0),M(px,py,z+.3)@Euler((pi/2,0,0)).to_matrix().to_4x4()@Euler((0,rz+pi/2,0)).to_matrix().to_4x4())
    for px in(-.24,.24):
        for py in(-.19,.19): a,b=m(px,py); cyl(wood,0x3a2418,a,b,z+.13,.13,.04,pi/2,0,rz,n=10)
for x,y,rz,c in((3.1,4.35,.45,0xb03a2a),(4.5,5.35,.3,0xb03a2a),(2.0,3.55,.7,0x2f7a78)): wagon(x,y,rz,c)
for x,y in((6.9,6.4),(7.6,5.7)): # tents
    n=8; z=G(x,y); [wood2.add([(cos(i*math.tau/n)*.48,sin(i*math.tau/n)*.48,.2),(cos((i+1)*math.tau/n)*.48,sin((i+1)*math.tau/n)*.48,.2),(0,0,.72)],[(0,1,2)],hx(0xe8d8c0 if i%2 else 0xc05a30),M(x,y,z)) for i in range(n)]; [beam(wood,0x4a3020,(x+cos(i*math.tau/4+.4)*.44,y+sin(i*math.tau/4+.4)*.44,z),(x+cos(i*math.tau/4+.4)*.44,y+sin(i*math.tau/4+.4)*.44,z+.22),.02) for i in range(4)]; box(glow,0xffa040,x,y-.1,z+.12,.1,.1,.12); light(x,y-.2,z+.25,0xffa050,8)
x,y=PL['pale']; y+=.5; z=G(x,y); cyl(stone,0xd8b898,x,y,z+.05,1.1,.12,n=16); cyl(stone,0xe8cfb4,x,y,z+.15,.8,.12,n=16) # the great scales
beam(metal,0xc08a40,(x,y,z+.1),(x,y,z+2.2),.075); beam(metal,0xd8a040,(x-1.05,y,z+1.88),(x+1.05,y,z+2.14),.055); [spire(metal,0xe8b850,x+cos(a)*.1,y,z+2.2+sin(a)*.1,.035,.34,0,pi/2-a,0) for a in[pi*i/6 for i in range(7)]]
for k,zz,h in((-1,1.88,1.0),(1,2.14,.72)):
    X=x+1.05*k; [beam(metal,0x8a6028,(X,y,z+zz),(X+cos(a)*.34,y+sin(a)*.34,z+zz-h),.014) for a in(.4,2.5,4.6)]; metal.add(*ring(14,[(.05,-.14),(.28,-.08),(.37,.02),(.34,.0)]),hx(0xd8a040),M(X,y,z+zz-h)); [stone.add(*ring(7,[(.4,-.8),(1,0),(.6,.7)]),hx(0xf0e6d6),M(X+rn(-.14,.14),y+rn(-.12,.12),z+zz-h+.09,0,0,0,.1,.1,.1)) for _ in range(5 if k<0 else 1)]
for a in(3.6,4.4,5.2,5.9): lantern(x+cos(a)*1.35,y+sin(a)*.95,z,.55,0xffb050,10)
for i in range(7): X=.6+.42*i; Y=6.3+.1*i; h=1.15*sin(pi*(i+.7)/7.6); [beam(stone,0xeee0c4,(X,Y+k*.4,0),(X+.06,Y+k*.34,h*.7),.04) or beam(stone,0xeee0c4,(X+.06,Y+k*.34,h*.7),(X+.08,Y+k*.05,h),.03) for k in(1,-1)] # ribs of something old
# ---------- Mothwood ----------
def shroom(x,y,h,r,col,g,spots=True,tilt=0):
    z=G(x,y)-.05; q=(x+tilt*h*.5,y,z+h); beam(cap,0xd8ccd8,(x,y,z),q,.055+r*.12); n=14; pr=[(1.0,-.02),(1.02,.05),(.88,.28),(.6,.46),(.25,.55),(.02,.57)]; cap.add([(cos(i*math.tau/n)*a*r,sin(i*math.tau/n)*a*r,b*r) for a,b in pr for i in range(n)],[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)],hx(col),M(*q,rn(-.12,.12),rn(-.12,.12)+tilt*.3))
    glow2.add([(cos(i*math.tau/n)*r*.95,sin(i*math.tau/n)*r*.95,-.01) for i in range(n)]+[(0,0,-.06)],[(i,(i+1)%n,n) for i in range(n)],hx(g),M(*q)); light(q[0],q[1]-r*.3,q[2]-.16,g,9*r+4*h,.1)
    if spots: [cap.add(*ring(7,[(.9,0),(1,.4),(.5,.8)]),hx(0xf4f0e0),M(q[0]+cos(a)*r*.72,q[1]+sin(a)*r*.72,q[2]+r*.36,0,0,0,r*.1,r*.1,r*.08)) for a in[rn(0,6.3) for _ in range(6)]]
x,y=PL['moth']
for X,Y,h,r,c,g in((x,y+1.0,2.5,1.05,0x7a48c0,0xb070ff),(x-1.8,y+.6,1.7,.72,0x2f9a9a,0x50ffe0),(x+1.75,y+.75,1.9,.8,0xd04a8a,0xff80c0),(x-.95,y+1.7,1.4,.6,0xd04a8a,0xff80c0),(x+.95,y+1.75,1.5,.6,0x2f9a9a,0x50ffe0),(x-2.9,y+.1,1.05,.46,0x7a48c0,0xb070ff),(x+2.9,y+.2,1.15,.5,0x2f9a9a,0x50ffe0),(x-1.35,y-.45,.55,.28,0xd8783a,0xffb060),(x+1.3,y-.4,.6,.3,0xd8783a,0xffb060),(x-.6,y-1.3,.3,.17,0x2f9a9a,0x50ffe0),(x+.55,y-1.2,.34,.2,0x7a48c0,0xb070ff),(x+2.3,y-.9,.45,.24,0xd04a8a,0xff80c0),(x-2.4,y-.95,.42,.22,0x2f9a9a,0x50ffe0)): shroom(X,Y,h,r,c,g)
for i in range(34):
    a=rn(0,6.3); d=rn(2.2,4.3); X,Y=x+cos(a)*d*1.05,y+.9+sin(a)*d*.62
    if H(X,Y)<.1 or Y<y-.6 or road(X,Y)<.5: continue
    h=rn(.9,2.3); beam(wood,0x2c2036,(X,Y,-.05),(X+rn(-.15,.15),Y,h),.1); [beam(wood,0x2c2036,(X,Y,h*rn(.5,.95)),(X+rn(-.5,.5),Y+rn(-.3,.3),h*rn(.9,1.25)),.03) for _ in range(4)]
    if i%3==0: cyl(glow2,0x8affcf,X+.1,Y-.12,h*.5,.08,.24,n=7,top=.4); light(X+.1,Y-.25,h*.5,0x8affcf,4,.05)
for k in(1,-1): # a great pale moth resting on the tallest cap
    q=Vector((x,y+.72,2.98)); glow2.add([(0,0,0),(k*.2,.05,.3),(k*.62,.1,.52),(k*.8,.1,.36),(k*.55,.05,.08),(k*.5,.0,-.2),(k*.22,0,-.22)],[(0,1,2,3,4,5,6)] if k>0 else [(6,5,4,3,2,1,0)],hx(0xffe0b0),Matrix.Translation(q)@Euler((-.5,0,0)).to_matrix().to_4x4())
# ---------- Redgate ----------
x,y=PL['red']; WALL=0x5a4a50; ROOF=0x4a1a20
def house(X,Y,w,d,h,rz=0,r=ROOF):
    z=G(X,Y)-.05; box(stone,0x6a5250,X,Y,z+h/2,w,d,h,0,0,rz); gable(wood2,r,X,Y,z+h,w,d,h*.6,rz,.07)
    for i in range(max(1,int(w/.26))): t=-w/2+.16+.26*i; box(glow,0xff4a28,X+cos(rz)*t+sin(rz)*(d/2+.005),Y+sin(rz)*t-cos(rz)*(d/2+.005),z+h*.58,.11,.02,.17,0,0,rz)
    light(X,Y-d/2-.25,z+h*.5,0xff4a28,7,.05)
def tower(X,Y,r,h,c=WALL): z=G(X,Y)-.05; cyl(stone,c,X,Y,z+h/2,r,h,n=9); cyl(stone,0x6a565c,X,Y,z+h+.05,r*1.16,.14,n=9); spire(wood2,ROOF,X,Y,z+h+.12,r*.85,r*2.6); box(glow,0xff4a28,X,Y-r*.97,z+h*.7,.1,.04,.18)
def wallrun(a,b,h=.62):
    d=math.hypot(b[0]-a[0],b[1]-a[1]); rz=math.atan2(b[1]-a[1],b[0]-a[0]); X,Y=(a[0]+b[0])/2,(a[1]+b[1])/2; z=G(X,Y)-.05; box(stone,WALL,X,Y,z+h/2,d,.17,h,0,0,rz); n=int(d/.22); [box(stone,0x6a565c,a[0]+(b[0]-a[0])*(i+.5)/n,a[1]+(b[1]-a[1])*(i+.5)/n,z+h+.06,.11,.19,.13,0,0,rz) for i in range(n)]
R_=[(x-2.7,y-.75),(x-2.95,y+1.0),(x-1.5,y+2.2),(x+1.5,y+2.2),(x+2.95,y+1.0),(x+2.7,y-.75)]
for a,b in zip(R_,R_[1:]): wallrun(a,b)
wallrun((x-2.7,y-.75),(x-.62,y-1.15)); wallrun((x+.62,y-1.15),(x+2.7,y-.75)); [tower(*p,.27,1.15) for p in R_]; [tower(x+k*.62,y-1.15,.3,1.55) for k in(1,-1)]
box(stone,WALL,x,y-1.15,1.22,1.1,.3,.34); [spire(metal,0x9a9aa4,x-.36+.12*i,y-1.32,.98,.022,-.42) for i in range(7)]; light(x,y-1.6,.8,0xff5030,20,.1)
for X,Y,w,d,h,rz in((x-1.9,y+.1,.8,.5,.62,.2),(x-2.0,y+.95,.7,.5,.75,-.1),(x-1.1,y+1.55,.8,.5,.8,.05),(x+1.9,y+.1,.8,.5,.62,-.2),(x+2.0,y+.95,.7,.5,.75,.1),(x+1.1,y+1.55,.8,.5,.8,-.05),(x-1.05,y-.3,.62,.42,.5,.1),(x+1.05,y-.3,.62,.42,.5,-.1)): house(X,Y,w,d,h,rz)
box(stone,0x5a4448,x,y+1.0,.95,1.15,.8,1.9); gable(wood2,0x5a161e,x,y+1.0,1.9,1.15,.8,.95,pi/2*0,.1); [box(glow,0xff3a20,x-.33+.33*i,y+.585,1.25,.16,.03,.5) for i in range(3)]; [tower(x+k*.72,y+.7,.2,2.35) for k in(1,-1)]; light(x,y+.2,1.2,0xff3a20,26,.15) # the hall
bell(x,y+.62,2.0,.24); beam(metal,0xb0b0ba,(x,y+.95,2.85),(x,y+.95,3.75),.03); metal.add([(0,-.02,0),(.42,-.02,.05),(.46,-.02,.5),(.0,-.02,.58),(0,.02,0),(.42,.02,.05),(.46,.02,.5),(.0,.02,.58)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)],hx(0xc0a8a8),M(x,y+.95,3.1))
cyl(oil,0xd01a20,x,y-.1,.36,.36,.05,n=16); cyl(stone,0x7a666a,x,y-.1,.3,.44,.14,n=16); light(x,y-.4,.6,0xff2a20,9,.1)
for X,Y in((x-.95,y-1.75),(x+.95,y-1.75),(17.2,7.4),(15.6,8.1),(10.4,8.0),(8.7,7.0),(1.6,3.3),(-.2,2.3)): lantern(X,Y,G(X,Y)-.02,.6,0xffa040,9)
random.seed(8) # the dead, still walking
for i in range(64):
    t=rn(0,1); P=[(-1.0,2.0),(1.2,3.6),(4.0,4.9),(6.6,5.2),(9.0,7.6),(11.4,8.6),(13.6,8.7),(16.4,8.0),(18.6,5.9)]; u=t*(len(P)-1); j=int(u); f=u-j; a,b=P[j],P[min(j+1,len(P)-1)]; X,Y=a[0]+(b[0]-a[0])*f+rn(-.18,.18),a[1]+(b[1]-a[1])*f+rn(-.18,.18); z=G(X,Y); c=random.choice((0x4a4640,0x5a4a3e,0x3a3e44)); cyl(wood,c,X,Y,z+.1,.045,.2,rn(-.15,.15),rn(-.1,.25),n=6,top=.6); cyl(wood,0x9a9486,X+.02,Y,z+.225,.026,.05,n=6)
# ---------- scatter ----------
for X,Y,s in((-1.6,3.0,1.7),(.2,1.6,1.3),(24.6,13.0,2.3),(22.6,13.6,1.8),(26.4,2.6,2.1),(5.4,14.4,1.7),(7.4,14.2,1.4),(25.2,12.2,1.5),(15.2,2.4,1.1)): tree(X,Y,G(X,Y),s)
k=0
while k<2600:
    X,Y=rn(-3,28),rn(-1,16); h=H(X,Y); bk,bw=bio(X,Y)
    if not(-.14<h<.26) or road(X,Y)<.4: k+=.05; continue
    if bw>.35 and bk=='red' or bw>.35 and bk=='pale' and rn(0,1)<.8: k+=1; continue
    k+=1; blade(reed,X,Y,rn(.12,.4),random.choice({'moth':(0x2f9a8a,0x7a4ab0,0x3fc0a0,0xc04a90),'pale':(0xb08a58,0x8a6440)}.get(bk if bw>.3 else '',(0x5d7446,0x7d8a52,0x46583a))),.014)
for _ in range(260):
    X,Y=rn(-3,28),rn(-1,16); h=H(X,Y)
    if -.1<h<.15: r=rn(.05,.16); stone.add(*ring(7,[(.5,-.4),(1,0),(.8,.45),(.3,.65)]),hx({'pale':0xf4e6da,'red':0x4a2c30,'moth':0x3a5450}[bio(X,Y)[0]] if bio(X,Y)[1]>.2 else 0x56636b),M(X,Y,max(h,-.02),rn(-.3,.3),rn(-.3,.3),rn(0,3),r*rn(.8,1.5),r,r*.8))
pad=B()
# ---------- build ----------
b=SRC[SRC.index('terrain(); flush(wood'):]; b=b.replace('Vector((12.75,7.3,0))','Vector((12.45,8.35,0))').replace('cd.lens=54','cd.lens=50.5').replace("flush(pad,'pad',mat('pad',.45)); ","flush(wood2,'wood2',mat('w2',.8)); flush(cap,'cap',mat('cap',.45)); flush(glow2,'glow2',mat('g2',.8,0,1.5)); ").replace("b-.95 if k!='causeway' else b-.55","b-(1.5 if k=='red' else 1.35)").replace("/tmp/worldmap.blend","/tmp/worldmap2.blend"); 
ps=bpy.data.materials
exec(b.replace("bpy.context.view_layer.update()","bpy.context.view_layer.update()",1))
