"""Seamless 12 m ground tiles for the raid maps. usage: tiles.py name outdir size samples"""
import sys; AV=sys.argv[:]; import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'grounds.py')).read(); sys.argv=['x','none','/tmp',0,0]
exec(src.split("hot=B(); SUN=")[0].replace("os.path.abspath(__file__)","os.path.abspath('%s')"%os.path.abspath(__file__)))
NM,OUTD,SZ,SPP=AV[1],AV[2],int(AV[3]),int(AV[4]); L_=12.0; random.seed(sum(map(ord,NM))); hot=B(); OBJ=[]
_sh=shade
def shade(*a,**k): # pattern sticks to the object, so copies match at the seams
    m=_sh(*a,**k); t=m.node_tree; g=[n for n in t.nodes if n.type=='NEW_GEOMETRY'][0]; tc=t.nodes.new('ShaderNodeTexCoord')
    for l in list(g.outputs['Position'].links): t.links.new(tc.outputs['Object'],l.to_socket)
    return m
def pf(x,y,s,z=0): 
    u=x/L_%1; v=y/L_%1; x=u*L_;y=v*L_; su=u*u*(3-2*u); sv=v*v*(3-2*v); f=lambda a,b:fbm(a,b,s,z); return ((f(x,y)*(1-su)+f(x-L_,y)*su)*(1-sv)+(f(x,y-L_)*(1-su)+f(x-L_,y-L_)*su)*sv)/math.sqrt(((1-su)**2+su**2)*((1-sv)**2+sv**2))
def done(b,nm,m,bev=0):
    if not b.v: return
    o=flush(b,nm,m); OBJ.append(o)
    if bev: bevel(o,bev)
    return o
def field(f,cf,m,n=300):
    xs=np.linspace(0,L_,n+1); v=[(x,y,f(x,y)) for y in xs for x in xs]; k=n+1; fs=[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(n) for i in range(n)]; me=bpy.data.meshes.new('land'); me.from_pydata(v,[],fs); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=[]
    for q in v: c+=[*cf(*q),1]
    a.data.foreach_set('color',c); me.polygons.foreach_set('use_smooth',[True]*len(fs)); o=link(me,m); OBJ.append(o); return o
def cells(n,jit,gap,seed=3): # wrapped paving
    random.seed(seed); q=L_/n; J={(i,j):(rn(-jit,jit),rn(-jit,jit)) for i in range(n) for j in range(n)}; P=lambda i,j:((i+(j%2)*.5+J[i%n,j%n][0])*q,(j+J[i%n,j%n][1])*q); out=[]
    for i in range(n):
        for j in range(n):
            c=P(i,j); pl=[(c[0]+s*q*2,c[1]+t*q*2) for s,t in((-1,-1),(1,-1),(1,1),(-1,1))]
            for a in range(-2,3):
                for b in range(-2,3):
                    if not(a or b): continue
                    z=P(i+a,j+b); mx,my=(c[0]+z[0])/2,(c[1]+z[1])/2; dx,dy=z[0]-c[0],z[1]-c[1]; l=math.hypot(dx,dy); dx/=l;dy/=l; mx-=dx*gap/2; my-=dy*gap/2; r=[]
                    for u in range(len(pl)):
                        p,s=pl[u],pl[(u+1)%len(pl)]; d0=(p[0]-mx)*dx+(p[1]-my)*dy; d1=(s[0]-mx)*dx+(s[1]-my)*dy
                        if d0<=0: r.append(p)
                        if (d0<0)!=(d1<0): t=d0/(d0-d1); r.append((p[0]+(s[0]-p[0])*t,p[1]+(s[1]-p[1])*t))
                    pl=r
                    if len(pl)<3: break
                if len(pl)<3: break
            if len(pl)>2: out.append((c,pl))
    return out
rp=lambda:(rn(0,L_),rn(0,L_)); SUN=(3.1,(1,.96,.9),36,-34); SKY=((.75,.85,1),.75); LV=0; pick=random.choice
if NM=='stilt-a':
    pl,mi=B(),B(); hs=[rn(.44,.62) for _ in range(22)]; k=L_/sum(hs); y=0
    for h in hs:
        h*=k; ws=[rn(2.2,5) for _ in range(4)]; q=L_/sum(ws); x=rn(0,3)
        for w in ws:
            w*=q; c=mix(hx(0x86694a),hx(0x3e3a3a),rn(0,1)**1.2); c=mix(c,hx(0x5f6f5a),max(0,pf(x,y,.25,2)*1.6)); pl.add(BOXV,BOXF,c,M(x+w/2,y+h/2,rn(-.03,.03),rn(-.02,.02),rn(-.005,.005),rn(-.006,.006),w-.035,h-.05,.14))
            for a in(.12,w-.12):
                for b in(.25,.75): cyl(mi,0x1d1a18,x+a,y+h*b,.075,.03,.03)
            x+=w
        y+=h
    done(pl,'planks',shade('planks',.42,2.2,.55,.55,(.35,3.2,1)),.03)
    for i in range(34):
        x,y=rp(); path(mi,[(x+rn(-.1,.1)+k*.12*cos(i),y+rn(-.1,.1)+k*.12*sin(i),.09) for k in range(5)],.025,0x4a6a3e)
    done(mi,'misc',mat('misc',.7)); box(hot,0x05080a,6,6,-.6,24,24,.1); done(hot,'dark',mat('dark',.3)); hot=B()
if NM=='stilt-b': # muddy village street
    st,sw=B(),B(); field(lambda x,y:-.02+pf(x,y,.5,2)*.3+pf(x,y,2.4,6)*.08,lambda x,y,z:mix(mix(hx(0x5a4a38),hx(0x3a342c),pf(x,y,1.1,3)+.5),hx(0x4a5a3a),pf(x,y,.6,9)*1.6),shade('mud',.35,6,.12,.35))
    for (cx,cy),p in cells(13,.24,.13):
        if pf(cx,cy,.3,14)<-.02: continue
        poly(st,p,-.4,.1+rn(-.05,.04),mix(hx(0x7c7c78),hx(0x4e5254),rn(0,1)),.09)
    done(st,'st',shade('st',.5,4,.4,.6),.06)
    for i in range(1700): x,y=rp(); g=rn(0,tau); l=rn(.12,.4); w=.012; dx,dy=cos(g)*l,sin(g)*l; sw.add([(x-dy*w/l,y+dx*w/l,.17),(x+dy*w/l,y-dx*w/l,.17),(x+dx,y+dy,.2)],[(0,1,2),(2,1,0)],hx(pick((0xa88c50,0x8a7440,0x6a5a34))))
    done(sw,'straw',mat('straw',.7))
if NM=='causeway-a':
    st,we,sh=B(),B(),B()
    for (cx,cy),p in cells(8,.24,.12): poly(st,p,-.5,.12+rn(-.07,.07),mix(mix(hx(0x8d9da2),hx(0x5a6d74),rn(0,1)),hx(0x4e8074),max(0,pf(cx,cy,.3,12)*1.5)),.05)
    done(st,'st',shade('st',.5,2.6,.5,.8),.05); box(we,0x0f2a2c,6,6,-.3,24,24,.1)
    for i in range(170):
        x,y=rp(); L=[];g=rn(-.5,.5)
        if pf(x,y,.35,4)<0: continue
        for k in range(7): L.append((x,y,.17+.02*sin(k))); x+=.13*cos(g);y+=.13*sin(g);g+=rn(-.5,.5)
        path(we,L,rn(.018,.04),pick((0x2f6a4a,0x3f7a44,0x1f5a50,0x6a7a3a)))
    for i in range(80): x,y=rp(); rockat(sh,x,y,.15,rn(.03,.085),pick((0xd8d4c4,0xb8b4a8,0xe0c8b0)))
    done(we,'weed',mat('weed',.35)); done(sh,'shell',mat('shell',.6)); SUN=(3.1,(.85,1,1),40,-34)
if NM=='causeway-b': # wet sand
    sh,we=B(),B(); W=lambda x,y:sin((y*7+sin(x*tau/L_*2)*2.2+pf(x,y,.4,3)*9)*tau/L_*2)
    field(lambda x,y:pf(x,y,.4,2)*.4+W(x,y)*.028,lambda x,y,z:mix(mix(hx(0xb8a67c),hx(0x7a7058),pf(x,y,.7,5)+.4),hx(0x4a6a64),K01(-pf(x,y,.4,2)*3.2)) if 0 else mix(mix(hx(0xb8a67c),hx(0x8a7c5c),pf(x,y,.7,5)+.4),hx(0x54706a),max(0,-pf(x,y,.4,2)*3)),shade('sand',.55,14,.1,.3),420)
    for i in range(330): x,y=rp(); rockat(sh,x,y,pf(x,y,.4,2)*.4,rn(.025,.09),pick((0xe8e0cc,0xd0c0a8,0xe0b8a0,0x6a7470,0x8a9490)))
    for i in range(12):
        x,y=rp(); s=rn(.22,.34)
        for k in range(5): a=k*tau/5+x; sh.add(*ring(6,[(1,0),(.15,1)]),hx(0xd86a44),Matrix.Translation((x,y,.06+pf(x,y,.4,2)*.4))@Euler((0,pi/2,a)).to_matrix().to_4x4()@Matrix.Diagonal((.045,.09,s,1)))
    for i in range(120):
        x,y=rp(); L=[];g=rn(0,6)
        for k in range(7): L.append((x,y,.05+pf(x,y,.4,2)*.4)); x+=.12*cos(g);y+=.12*sin(g);g+=rn(-.5,.5)
        path(we,L,rn(.015,.035),pick((0x2f6a4a,0x4a7a44,0x1f5a50)))
    done(sh,'shell',mat('shell',.6)); done(we,'weed',mat('weed',.4)); SUN=(3.3,(.95,1,.96),52,-34)
if NM=='works-a':
    ir,rv=B(),B(); PW=2.4; n=5; box(rv,0x100908,6,6,-.3,24,24,.1)
    for i in range(n):
        for j in range(n):
            x,y=(i+(j%2)*.5+.5)*PW,(j+.5)*PW; c=mix(hx(0x6a6260),hx(0x453a36),rn(0,1)); c=mix(c,hx(0x8a4a26),max(0,rn(-.5,.6))); ir.add(BOXV,BOXF,c,M(x,y,.08,rn(-.015,.015),rn(-.015,.015),rn(-.01,.01),PW-.08,PW-.08,.12)); [cyl(rv,0x8a7a70,x+a*(PW/2-.16),y+b*(PW/2-.16),.15,.055,.05) for a in(-1,0,1) for b in(-1,0,1) if a or b]
            if (i*3+j*7)%4==0: [box(rv,0x1a1412,x,y+q*.2,.145,PW-.8,.09,.012) for q in range(-4,5)]
            else: [box(ir,0x5a4f4a,x,y+q*.24,.15,PW-.7,.05,.03) for q in range(-4,5)]
    done(ir,'iron',shade('iron',.45,2.4,.55,.35,metal=.35),.03); done(rv,'rivet',mat('rivet',.45,.4)); cr=B()
    for i in range(260): x,y=rp(); rockat(cr,x,y,.16,rn(.02,.07),pick((0x3a322f,0x57483f,0x241f1e)))
    done(cr,'coal',mat('coal',.8)); SUN=(2.9,(1,.86,.74),38,-30); SKY=((1,.85,.75),.7)
if NM=='works-b': # slag that has not finished cooling
    cr=B(); ck=lambda x,y:abs(pf(x,y,.32,7)); field(lambda x,y:pf(x,y,.8,1)*.35+pf(x,y,3,5)*.08-max(0,1-ck(x,y)/.035)*.3,lambda x,y,z:mix(mix(hx(0x4c423d),hx(0x2b2524),pf(x,y,.8,3)+.5),hx(0x7a3a1c),max(0,1-ck(x,y)/.08)*.8),shade('rock',.8,5,.15,.6),420)
    for i in range(520): x,y=rp(); ck(x,y)>.06 and rockat(cr,x,y,pf(x,y,.8,1)*.35,rn(.03,.14),pick((0x3a322f,0x57483f,0x241f1e,0x6a5a50)))
    for i in range(9000):
        x,y=rp()
        if ck(x,y)<.02: hot.add(*ring(5,[(1,0),(.5,.5)]),hx(pick((0xff6a18,0xff9a30,0xd83a08))),M(x,y,pf(x,y,.8,1)*.35-.16,0,0,rn(0,6),.06,.04,.03))
    done(cr,'coal',mat('coal',.8)); LV=1; SUN=(2.9,(1,.86,.74),38,-30); SKY=((1,.85,.75),.7)
if NM in('reeds-a','reeds-b'):
    b_=NM=='reeds-b'; sw,lf,st=B(),B(),B(); rut=lambda x,y:max(0,1-abs(((y+pf(x,y,.3,4)*1.5)%3)-1.5)/.4) if b_ else 0; f=lambda x,y:pf(x,y,.45,2)*.3+pf(x,y,2.2,6)*.06
    field(f,(lambda x,y,z:mix(mix(hx(0x86683f),hx(0x5a4028),pf(x,y,1.1,3)+.45),hx(0x9a7a34),max(0,pf(x,y,.5,8)*1.5))) if b_ else (lambda x,y,z:mix(mix(hx(0x7a7430),hx(0x9a7a34),pf(x,y,.5,8)*1.3+.5),hx(0x4a4a22),pf(x,y,1.6,4)+.05)),shade('mud',.85,7,.15,.5),360)
    for i in range(1500 if b_ else 11000):
        x,y=rp(); g=pf(x,y,.2,3)*7+rn(-.45,.45); l=rn(.2,.65); z=f(x,y)+.03; w=.016; dx,dy=cos(g)*l,sin(g)*l; sw.add([(x-dy*w/l,y+dx*w/l,z),(x+dy*w/l,y-dx*w/l,z),(x+dx,y+dy,z+rn(.03,.22))],[(0,1,2),(2,1,0)],hx(pick((0xd8b050,0xb88c38,0xe6c874,0x8a8238,0x9c6c2a))))
    for i in range(420):
        x,y=rp(); g=rn(0,tau); s=rn(.06,.13); u=lambda p,r:(x+p*s*cos(g)-r*s*sin(g),y+p*s*sin(g)+r*s*cos(g),f(x,y)+.07+rn(0,.05)); lf.add([u(-1,0),u(0,-.5),u(1,0),u(0,.5)],[(0,1,2,3),(3,2,1,0)],hx(pick((0xd8702a,0xb8461e,0xe0a03a,0x8a3a1c))))
    for i in range(190 if b_ else 30): x,y=rp(); rockat(st,x,y,f(x,y),rn(.04,.16),pick((0x8a8468,0x6a6650,0x9a8a70)))
    done(sw,'straw',mat('straw',.6)); done(lf,'leaf',mat('leaf',.7)); done(st,'stone',mat('stone',.8)); SUN=(3.9,(1,.84,.56),50,-46); SKY=((1,.92,.7),.7)
if NM=='chapel-a':
    ti,ti2=B(),B(); T_=2.0
    for i in range(6):
        for j in range(6):
            x,y=(i+.5)*T_,(j+.5)*T_; b=ti if (i+j)%2 else ti2; c=mix(hx(0xb8b2c4),hx(0x8f88a4),rn(0,1)) if b is ti else mix(hx(0x453a63),hx(0x2e2a4a),rn(0,1)); t=(rn(-.02,.02),rn(-.02,.02)); h=T_/2-.03
            if rn(0,1)<.28: q=rn(-.4,.4); poly(b,[(x-h,y-h),(x+q,y-h),(x+q*.3+.1,y+h),(x-h,y+h)],-.3,.06+rn(-.04,.02),c,.01); poly(b,[(x+q+.06,y-h),(x+h,y-h),(x+h,y+h),(x+q*.3+.16,y+h)],-.3,.05+rn(-.05,.02),c,.01)
            else: b.add(BOXV,BOXF,c,M(x,y,-.05+rn(-.03,.02),*t,0,T_-.06,T_-.06,.24))
    done(ti,'t1',shade('t1',.28,1.6,.35,.12),.025); done(ti2,'t2',shade('t2',.26,1.6,.4,.12),.025); field(lambda x,y:-.1+max(-.2,pf(x,y,.4,6))*.6,lambda x,y,z:mix(hx(0x6d6a88),hx(0x4a5a72),pf(x,y,1.2,3)+.5),shade('silt',.9,8,.1,.3)); SUN=(3.1,(.9,.86,1),34,-28); SKY=((.75,.72,1),.85)
if NM=='chapel-b': # crypt floor
    st,bo=B(),B()
    for (cx,cy),p in cells(9,.2,.1): 
        if rn(0,1)>.05: poly(st,p,-.5,.08+rn(-.06,.05),mix(hx(0x625c86),hx(0x37345a),rn(0,1)),.04)
    done(st,'st',shade('st',.5,2.8,.45,.6),.05); field(lambda x,y:-.08+max(-.2,pf(x,y,.4,6))*.55,lambda x,y,z:mix(hx(0x4a4868),hx(0x33405a),pf(x,y,1.2,3)+.5),shade('silt',.9,8,.1,.3))
    for i in range(34): x,y=rp(); g=rn(0,6); path(bo,[(x,y,.15),(x+.4*cos(g),y+.4*sin(g),.15)],.035,0xc8c0b8); [rockat(bo,x+u*cos(g),y+u*sin(g),.13,.06,0xc8c0b8) for u in(0,.4)]
    for i in range(140): x,y=rp(); rockat(bo,x,y,.1,rn(.03,.11),pick((0x4a4668,0x6a6688,0x2e2c4a)))
    done(bo,'bone',mat('bone',.7)); SUN=(2.8,(.86,.84,1),40,-28); SKY=((.75,.72,1),.8)
if NM in('crag-a','crag-b','tower-a'):
    st,ic=B(),B(); a_=NM=='crag-a'; tw=NM=='tower-a'; n=15 if tw else 7
    for (cx,cy),p in cells(n,.23,.09 if tw else .16): poly(st,p,-.6,.1+rn(-.06,.06),mix(hx(0x7d7f8c),hx(0x55565f),rn(0,1)) if tw else mix(hx(0x6a7480),hx(0x3f4854),rn(0,1)),.07)
    done(st,'st',shade('st',.6,3,.45,.7),.06); lv={'crag-a':.13,'crag-b':-.03,'tower-a':.06}[NM]
    FT=[]
    for t in range(5 if a_ or tw else 1):
        x,y=rp(); g=rn(0,tau)
        for k in range(18): FT.append(((x+(-1)**k*.13*-sin(g))%L_,(y+(-1)**k*.13*cos(g))%L_)); x+=cos(g)*.62; y+=sin(g)*.62; g+=rn(-.16,.16)
    ce={}
    for q in FT: ce.setdefault((int(q[0]),int(q[1])),[]).append(q)
    def f(x,y):
        z=lv+pf(x,y,.32,5)*.5+pf(x,y,1.7,2)*.06
        for i in(-1,0,1):
            for j in(-1,0,1):
                for a,b in ce.get(((int(x)+i)%12,(int(y)+j)%12),()):
                    d=math.hypot((x-a)/.17,(y-b)/.2); z-=.11*max(0,1-d*d) if d<1 else 0
        return z
    field(f,lambda x,y,z:mix(hx(0x8c9fc2),hx(0xd6e0f0),(z-.02)*3+.45),shade('snow',.7,9,.05,.3),500)
    for i in range(110 if not tw else 20): x,y=rp(); rockat(ic,x,y,max(.05,f(x,y)-.03),rn(.03,.12),pick((0x6a7480,0x4a525e,0x9ac8e8)))
    done(ic,'ice',mat('ice',.4)); SUN=(2.6,(.9,.94,1),56,-50); SKY=((.72,.82,1),.6)
if NM=='pale-a': # salt crust, cracked into plates that curl at the rim
    st,cr=B(),B(); field(lambda x,y:-.1+pf(x,y,.6,3)*.12,lambda x,y,z:mix(hx(0xb89a84),hx(0x5fa8a0),max(0,pf(x,y,.35,6)*2.2)),shade('brine',.18,5,.15,.2))
    for (cx,cy),p in cells(6,.3,.09):
        c=mix(hx(0xf0e6da),hx(0xd8bfae),rn(0,1)); c=mix(c,hx(0xe8b8a8),max(0,pf(cx,cy,.3,9)*1.4)); z=.06+rn(-.03,.04); poly(st,p,-.4,z,c,.03); n=len(p); q=lambda P,k:(cx+(P[0]-cx)*k,cy+(P[1]-cy)*k)
        for i in range(n): a,b=p[i],p[(i+1)%n]; u=[q(a,.99),q(b,.99),q(b,.9),q(a,.9)]; st.add([(*u[0],z-.02),(*u[1],z-.02),(*u[2],z),(*u[3],z)]+[(*q(a,.955),z+.055),(*q(b,.955),z+.055)],[(0,1,5,4),(3,4,5,2),(4,5,2,3)],mix(c,(1,1,1),.35))
    done(st,'st',shade('st',.6,3.4,.22,.6),.02)
    for i in range(420): x,y=rp(); rockat(cr,x,y,.07,rn(.015,.06),pick((0xfff8ee,0xf0dccb,0xe8c0b0)))
    done(cr,'cr',mat('cr',.35)); SUN=(3.0,(1,.95,.86),52,-40); SKY=((.8,.88,1),.62)
if NM=='pale-b': # wind-cut sand over salt, with old bones coming up
    bo=B(); W=lambda x,y:abs(sin((y*6+x*2+pf(x,y,.4,3)*9)*tau/L_*2)); f=lambda x,y:pf(x,y,.4,2)*.4+W(x,y)*.055+pf(x,y,3,6)*.03
    field(f,lambda x,y,z:mix(mix(hx(0xd8a878),hx(0xa87850),pf(x,y,.7,5)+.4),hx(0xf0e4d6),max(0,min(1,W(x,y)*1.4-.75))),shade('sand',.75,16,.1,.35),420)
    for i in range(16):
        x,y=rp(); g=rn(0,6); path(bo,[(x,y,f(x,y)+.03),(x+.42*cos(g),y+.42*sin(g),f(x,y)+.05)],.032,0xd8c8a8); [rockat(bo,x+u*cos(g),y+u*sin(g),f(x,y)+.02,.055,0xe0d0b0) for u in(0,.42)]
    for i in range(6):
        x,y=rp(); g=rn(0,6)
        for k in range(5): path(bo,[(x+k*.12*cos(g)+.02*sin(g)*q*0-sin(g)*q*.05,y+k*.12*sin(g)+cos(g)*q*.05,f(x,y)+.02+.12*sin(q/6*pi)) for q in range(7)],.02,0xd8c8a8)
    for i in range(260): x,y=rp(); rockat(bo,x,y,f(x,y),rn(.02,.08),pick((0xb08860,0x8a6648,0xe8d8c4)))
    done(bo,'bone',mat('bone',.7)); SUN=(3.2,(1,.93,.8),58,-42); SKY=((.8,.88,1),.6)
if NM=='moth-a': # forest floor: moss, roots and small caps
    mo,ro,ca,gl=B(),B(),B(),B(); f=lambda x,y:pf(x,y,.45,2)*.4+pf(x,y,2.2,6)*.08
    field(f,lambda x,y,z:mix(mix(hx(0x1f3a34),hx(0x35543a),pf(x,y,.9,3)+.5),hx(0x33283c),max(0,pf(x,y,.5,8)*2)),shade('soil',.9,8,.3,.6),400)
    for i in range(7000):
        x,y=rp()
        if pf(x,y,.6,11)<.02: continue
        l=rn(.05,.13); g=rn(0,tau); mo.add([(x-.012,y,f(x,y)),(x+.012,y,f(x,y)),(x+cos(g)*l,y+sin(g)*l,f(x,y)+rn(.05,.12))],[(0,1,2),(2,1,0)],hx(pick((0x4a7a4a,0x3a6a50,0x6a8a4a,0x2f5a4c))))
    for i in range(26):
        x,y=rp(); g=rn(0,tau); L=[]
        for k in range(16): L.append((x,y,f(x,y)+.03+.03*sin(k*.7))); x+=.24*cos(g); y+=.24*sin(g); g+=rn(-.35,.35)
        [beam(ro,pick((0x4a3a34,0x3a2c2c,0x5a463a)),L[k],L[k+1],.07*(1-k/17)) for k in range(15)]
    for i in range(30):
        x,y=rp(); c=pick((0xc8508a,0x4ac0b0,0xd8a0c8,0x7a58b0))
        for k in range(pick((3,5,7))): u,v=x+rn(-.3,.3),y+rn(-.3,.3); s=rn(.05,.13); ca.add(*ring(10,[(.2,-.6),(1,0),(.8,.45),(.3,.7)]),hx(c),M(u,v,f(u,v)+.12,rn(-.2,.2),rn(-.2,.2),0,s,s,s)); [rockat(ca,u+s*.5*cos(a),v+s*.5*sin(a),f(u,v)+.12+s*.55,s*.12,0xf0e8d8) for a in(1,3,5)]
    for i in range(500): x,y=rp(); g=rn(0,tau); s=rn(.05,.11); u=lambda p,r:(x+p*s*cos(g)-r*s*sin(g),y+p*s*sin(g)+r*s*cos(g),f(x,y)+.05+rn(0,.05)); ro.add([u(-1,0),u(0,-.5),u(1,0),u(0,.5)],[(0,1,2,3),(3,2,1,0)],hx(pick((0x5a3a4a,0x6a4a3a,0x3a2a3a,0x7a5a44))))
    done(mo,'moss',mat('moss',.7)); done(ro,'root',shade('root',.75,9,.3,.4)); done(ca,'cap',mat('cap',.35)); SUN=(3.2,(.82,.95,1),46,-36); SKY=((.75,.85,1),.8)
if NM=='moth-b': # a trodden path where the threads run just under the skin
    lf,my=B(),B(); f=lambda x,y:pf(x,y,.5,2)*.25+pf(x,y,2.4,6)*.06
    field(f,lambda x,y,z:mix(mix(hx(0x4a3a3e),hx(0x2c2430),pf(x,y,1.0,3)+.5),hx(0x6a5a50),max(0,pf(x,y,.5,8)*1.4)),shade('soil',.85,8,.25,.5),360)
    for i in range(20):
        x,y=rp(); g=rn(0,tau); st_=[(x,y,g,.028)]
        while st_:
            x,y,g,w=st_.pop(); L=[]
            for k in range(9): L.append((x,y,f(x,y)+.02)); x+=.11*cos(g); y+=.11*sin(g); g+=rn(-.4,.4)
            path(my,L,w,pick((0xa8a0b4,0x8888a0,0x94b0a8)))
            if w>.012: st_+=[(x,y,g+rn(.3,.8),w*.66),(x,y,g-rn(.3,.8),w*.66)]
    for i in range(800): x,y=rp(); g=rn(0,tau); s=rn(.05,.12); u=lambda p,r:(x+p*s*cos(g)-r*s*sin(g),y+p*s*sin(g)+r*s*cos(g),f(x,y)+.04+rn(0,.05)); lf.add([u(-1,0),u(0,-.5),u(1,0),u(0,.5)],[(0,1,2,3),(3,2,1,0)],hx(pick((0x6a4a5a,0x7a5a44,0x4a3440,0x8a6a4a))))
    done(my,'my',mat('my',.5)); done(lf,'leaf',mat('leaf',.75)); SUN=(3.2,(.86,.94,1),44,-34); SKY=((.75,.85,1),.8)
if NM in('red-a','red-b'): # city stone with blood in every joint
    st,ch=B(),B(); a_=NM=='red-a'; box(ch,0x5a0508,6,6,-.3,24,24,.1); rf=.03 if a_ else .05
    if a_:
        for (cx,cy),p in cells(16,.2,.1): poly(st,p,-.4,.1+rn(-.05,.04),mix(mix(hx(0x6a5a5c),hx(0x3a3036),rn(0,1)),hx(0x6a1a1c),max(0,pf(cx,cy,.4,12)*1.9)),.16)
    else:
        for i in range(8):
            for j in range(6):
                w,h=1.5,2.0; x,y=(i+.5+(j%2)*.5)*w,(j+.5)*h; c=mix(mix(hx(0x7a6a68),hx(0x4a3e44),rn(0,1)),hx(0x7a2022),max(0,pf(x,y,.4,12)*1.6)); st.add(BOXV,BOXF,c,M(x,y,.02+rn(-.03,.03),rn(-.01,.01),rn(-.01,.01),0,w-.1,h-.1,.2)); rn(0,1)<.3 and [box(ch,0x2a1418,x,y+q*.22,.142,w-.5,.07,.012) for q in(-2,-1,0,1,2)]
    done(st,'st',shade('st',.42,3.4,.5,.6),rf); field(lambda x,y:-.02+pf(x,y,.45,4)*.24,lambda x,y,z:mix(hx(0x7a0a10),hx(0x3a0408),pf(x,y,1.1,3)+.5),shade('blood',.06,4,.3,.06)); done(ch,'ch',mat('ch',.3))
    bo=B()
    for i in range(24): x,y=rp(); g=rn(0,6); path(bo,[(x,y,.13),(x+.3*cos(g),y+.3*sin(g),.14)],.026,0xc8b098); [rockat(bo,x+u*cos(g),y+u*sin(g),.12,.045,0xd0b8a0) for u in(0,.3)]
    done(bo,'bone',mat('bone',.6)); SUN=(3.1,(1,.86,.84),42,-34); SKY=((1,.78,.78),.7)
hotM=mat('hot',.8,0,2.2); hotO=done(hot,'hot',hotM)
for o in OBJ:
    for i in(-1,0,1):
        for j in(-1,0,1):
            if i or j: d=o.copy(); d.location=(i*L_,j*L_,0); sc.collection.objects.link(d)
s=bpy.data.lights.new('sun','SUN'); s.energy=SUN[0]; s.color=SUN[1]; s.angle=.12; so=bpy.data.objects.new('sun',s); so.rotation_euler=Euler((math.radians(-SUN[2]*.6),math.radians(SUN[3]),0)); sc.collection.objects.link(so)
sc.world=bpy.data.worlds.new('w'); sc.world.use_nodes=True; bg=sc.world.node_tree.nodes.get('Background') or sc.world.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(*SKY[0],1); bg.inputs[1].default_value=SKY[1]
cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=L_; co=bpy.data.objects.new('c',cd); co.location=(L_/2,L_/2,30); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_denoising=True; cy.max_bounces=4; cy.sample_clamp_indirect=3; sc.render.resolution_percentage=100; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.render.image_settings.file_format='PNG'
def shot(n,z): sc.render.resolution_x=sc.render.resolution_y=z; sc.render.filepath=f'{OUTD}/{n}.png'; bpy.ops.render.render(write_still=True)
E_=lambda v:[setattr(n.inputs['Emission Strength'],'default_value',v) for n in hotM.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
E_(0); shot(NM,SZ)
if LV: E_(2.2); so.hide_render=True; bg.inputs[1].default_value=0; shot(NM+'-glow',SZ//2)
print('tile done')
